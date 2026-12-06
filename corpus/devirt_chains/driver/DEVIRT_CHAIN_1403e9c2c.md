# Devirtualized pseudocode — chain driver_1403e9c2c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403e9c2c` |
| seed | `0x3cd5b283d0311893` |
| insns_emulated | `4000` |
| expected_insns | `1434` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25958` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1377 |
| raw mem_writes | 6384 |
| stmts after lifting | 2907 |
| constant-only writes before fold | 1405 |
| constant-only writes after fold  | 1405 |
| byte-stores coalesced | 140 |
| stmts killed by DCE | 841 |
| CSE duplicate RHS avoided | 73 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 4.26 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd2595a
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2058), 0x1)
    t2 = zext<?>(v2965)
    t3 = concat(extract<63:8>(v2966), 0x1)
    t4 = (v4151 - v4026)
    t5 = (v4153 + v4144)
    t6 = (v4169 + v4161)
    t7 = (v4192 - v4179)
    t8 = (v4219 + v4211)
    t9 = (v4248 - v4179)
   t10 = (v4179 + v4026)
   t11 = (v4292 + v4284)
   t12 = (v5384 & v5369)
   t13 = (v5411 >> 0x1a)
   t14 = (v5413 & v5369)
   t15 = (v5543 >> 0x34)
   t16 = (v5529 & v5638)
   t17 = (v5654 >> 0x27)
   t18 = (v5510 >> 0x26)
   t19 = zext<?>(v5757)
   t20 = (v5531 & v5638)
   t21 = (v5789 << 0x27)
   t22 = (v5797 | v5774)
   t23 = (v5832 - v5804)
   t24 = (v5824 + v5834)
   t25 = (v5863 + v5834)
   t26 = (v5870 - v5880)
   t27 = (v5892 + v5884)
   t28 = (v5906 + v5880)
   t29 = (v5937 ^ v5933)
   t30 = (v5939 * v5933)
   t31 = (v5950 >> 0x3c)
   t32 = (v5959 >> 0x20)
   t33 = (v5961 >> (zext<64>(extract<7:0>(v5952)) & 0x3f))
   t34 = (v5968 ^ v5946)
   t35 = (v5986 ^ v5984)
   t36 = (v5988 * v5984)
   t37 = (v5999 >> 0x3c)
   t38 = (v6008 >> 0x20)
   t39 = (v6010 >> (zext<64>(extract<7:0>(v6001)) & 0x3f))
   t40 = (v5982 * v5933)
   t41 = (v6017 ^ v5995)
   t42 = (v6028 * v5984)
   t43 = (v6041 ^ v6039)
   t44 = (v6043 * v6039)
   t45 = (v6054 >> 0x3c)
   t46 = (v6063 >> 0x20)
   t47 = (v6065 >> (zext<64>(extract<7:0>(v6056)) & 0x3f))
   t48 = (v6072 ^ v6050)
   t49 = (v6079 * v6039)
   t50 = (v6086 ^ v6035)
   t51 = (v6097 ^ v6090)
   t52 = (v6108 ^ v6106)
   t53 = (v6110 * v6106)
   t54 = (v6121 >> 0x3c)
   t55 = (v6130 >> 0x20)
   t56 = (v6132 >> (zext<64>(extract<7:0>(v6123)) & 0x3f))
   t57 = (v6139 ^ v6117)
   t58 = (v6146 * v6106)
   t59 = (v6153 ^ v6035)
   t60 = (v6164 ^ v6157)
   t61 = (v6024 ^ v6035)
   t62 = (v6191 + v6173)
   t63 = (v6166 | v6099)
   t64 = concat(0x0, ((v6213 == 1) ? 0x1 : 0x0))
   t65 = (v6219 ^ v6217)
   t66 = (v6221 * v6217)
   t67 = (v6232 >> 0x3c)
   t68 = (v6241 >> 0x20)
   t69 = (v6243 >> (zext<64>(extract<7:0>(v6234)) & 0x3f))
   t70 = (v6250 ^ v6228)
   t71 = (v6257 * v6217)
   t72 = (v6264 ^ v6035)
   t73 = concat(0x0, ((v6283 == 1) ? 0x1 : 0x0))
   t74 = zext<?>(v6289)
   t75 = (v6314 ^ v6310)
   t76 = (v6316 * v6310)
   t77 = (v6327 >> 0x3c)
   t78 = (v6336 >> 0x20)
   t79 = (v6338 >> (zext<64>(extract<7:0>(v6329)) & 0x3f))
   t80 = (v6345 ^ v6323)
   t81 = (v6361 ^ v6359)
   t82 = (v6363 * v6359)
   t83 = (v6374 >> 0x3c)
   t84 = (v6383 >> 0x20)
   t85 = (v6385 >> (zext<64>(extract<7:0>(v6376)) & 0x3f))
   t86 = (v6352 * v6310)
   t87 = (v6392 ^ v6370)
   t88 = (v6403 * v6359)
   t89 = (v6410 ^ v6399)
   t90 = (v6423 ^ v6421)
   t91 = (v6427 * v6421)
   t92 = (v6438 >> 0x3c)
   t93 = (v6447 >> 0x20)
   t94 = (v6449 >> (zext<64>(extract<7:0>(v6440)) & 0x3f))
   t95 = (v6463 ^ v6414)
   t96 = (v6456 ^ v6434)
   t97 = (v6472 * v6421)
   t98 = (v6479 ^ v6399)
   t99 = (v6490 ^ v6483)
  t100 = (v6193 * v6297)
  t101 = (v6525 - v6499)
  t102 = (v6492 | v6465)
  t103 = concat(0x0, ((v6544 == 1) ? 0x1 : 0x0))
  t104 = (v6550 ^ v6548)
  t105 = (v6552 * v6548)
  t106 = (v6563 >> 0x3c)
  t107 = (v6572 >> 0x20)
  t108 = (v6574 >> (zext<64>(extract<7:0>(v6565)) & 0x3f))
  t109 = (v6581 ^ v6559)
  t110 = (v6588 * v6548)
  t111 = concat(0x0, (0x1 & ((v6544 == 1) ? 0x1 : 0x0)))
  t112 = (v6595 ^ v6399)
  t113 = concat(0x0, ((v6630 == 1) ? 0x1 : 0x0))
  t114 = zext<?>(v6637)
  t115 = (v6642 ^ v6640)
  t116 = (v6644 * v6640)
  t117 = (v6655 >> 0x3c)
  t118 = (v6664 >> 0x20)
  t119 = (v6666 >> (zext<64>(extract<7:0>(v6657)) & 0x3f))
  t120 = zext<?>(v6680)
  t121 = (v6673 ^ v6651)
  t122 = (v6699 * v6640)
  t123 = (v6706 ^ v6399)
  t124 = (v6535 + v6499)
  t125 = (v6710 - v6717)
  t126 = (v6733 + v6725)
  t127 = (v6747 ^ v6743)
  t128 = (v6749 * v6743)
  t129 = (v6760 >> 0x3c)
  t130 = (v6769 >> 0x20)
  t131 = (v6771 >> (zext<64>(extract<7:0>(v6762)) & 0x3f))
  t132 = (v6735 * v6681)
  t133 = (v6785 + v6717)
  t134 = (v6778 ^ v6756)
  t135 = (v6797 * v6743)
  t136 = (v6810 ^ v6808)
  t137 = (v6812 * v6808)
  t138 = (v6823 >> 0x3c)
  t139 = (v6832 >> 0x20)
  t140 = (v6834 >> (zext<64>(extract<7:0>(v6825)) & 0x3f))
  t141 = (v6841 ^ v6819)
  t142 = (v6848 * v6808)
  t143 = (v6804 ^ v6855)
  t144 = (v6868 ^ v6866)
  t145 = (v6872 * v6866)
  t146 = (v6883 >> 0x3c)
  t147 = (v6892 >> 0x20)
  t148 = (v6894 >> (zext<64>(extract<7:0>(v6885)) & 0x3f))
  t149 = (v6908 ^ v6859)
  t150 = (v6901 ^ v6879)
  t151 = (v6917 * v6866)
  t152 = (v6924 ^ v6855)
  t153 = (v6935 ^ v6928)
  t154 = (v6937 | v6910)
  t155 = (v6953 ^ v6951)
  t156 = (v6955 * v6951)
  t157 = (v6966 >> 0x3c)
  t158 = (v6975 >> 0x20)
  t159 = (v6977 >> (zext<64>(extract<7:0>(v6968)) & 0x3f))
  t160 = (v6984 ^ v6962)
  t161 = (v6991 * v6951)
  t162 = (v6998 ^ v6855)
  t163 = (v7009 ^ v7002)
  t164 = (v7044 - v6789)
  t165 = (v7011 | v6944)
  t166 = concat(0x0, ((v7083 == 1) ? 0x1 : 0x0))
  t167 = (v7093 ^ v7091)
  t168 = (v7095 * v7091)
  t169 = (v7106 >> 0x3c)
  t170 = (v7115 >> 0x20)
  t171 = (v7117 >> (zext<64>(extract<7:0>(v7108)) & 0x3f))
  t172 = (v7124 ^ v7102)
  t173 = (v7138 * v7091)
  t174 = (v7145 ^ v6855)
  t175 = (v7167 - v6789)
  t176 = (v7227 + v7177)
  t177 = (v7494 - v7486)
  t178 = (v7551 - v7543)
  t179 = (v6789 + v3524)
  t180 = (v7593 + v7585)
  t181 = (v7626 * v7628)
  t182 = (v7634 * v7628)
  t183 = (v7628 - v7640)
  t184 = (v7676 * v7642)
  t185 = (v7678 + v7640)
  t186 = -(v7682)
  t187 = (v7678 + v7692)
  t188 = (v7642 - v7696)
  t189 = (v7704 * v7712)
  t190 = (v7630 - v7682)
  t191 = (v7718 - v7714)
  t192 = (v7752 - v7692)
  t193 = (v7768 - v7714)
  t194 = (v7776 - v7692)
  t195 = (v7636 - v7682)
  t196 = (v7792 - v7714)
  t197 = (v7800 - v7692)
  t198 = (v7692 + v7682)
  t199 = (v7816 + v7714)
  t200 = concat(extract<63:8>(v7906), 0x4)
  t201 = zext<?>(v7949)
  t202 = zext<?>(v7979)
  t203 = (v7989 - v7987)
  t204 = zext<?>(v7999)
  t205 = (v8007 * v7991)
  t206 = (v8050 * v8058)
  t207 = -(v8080)
  t208 = (v8044 - v8080)
  t209 = concat(extract<63:8>(v7906), 0x5)
  t210 = concat(extract<63:8>(v8080), ((v7083 == 0) ? 0x1 : 0x0))
  t211 = concat(extract<63:8>(v8080), (((v7083 == 0) ? 0x1 : 0x0) | 0x1))
  t212 = concat(extract<63:8>(v8080), ((((v7083 == 0) ? 0x1 : 0x0) | 0x1) & 0x5))
  t213 = zext<?>(v8193)
  t214 = (v8203 - v8205)
  t215 = (v8207 * v8196)
  t216 = (v8215 + v8205)
  t217 = (v8247 * v8196)
  t218 = (v8251 + v2798)
  t219 = zext<?>(v8291)
  t220 = zext<?>(v8299)
  t221 = (v8029 + v7987)
  t222 = (v8340 * v8196)
  t223 = zext<?>(v8371)
  t224 = zext<?>(v8376)
  t225 = zext<?>(v8384)
  t226 = (v8412 >> 0x16)
  t227 = zext<?>(v8421)
  t228 = zext<?>(v8424)
  t229 = zext<?>(v8432)
  t230 = zext<?>(v8435)
  t231 = concat(0x0, (((~(v8469) & ~(v8473)) == 1) ? 0x1 : 0x0))
  t232 = zext<?>(v8487)
  t233 = zext<?>(v8503)
  t234 = zext<?>(v8512)
  t235 = (v8504 << 0x16)
  t236 = (v8543 >> 0x2c)
  t237 = zext<?>(v8554)
  t238 = concat(0x0, (((~(v8626) & ~(v8630)) == 1) ? 0x1 : 0x0))
  t239 = zext<?>(v8668)
  t240 = zext<?>(v8677)
  t241 = concat(0x0, ((v8698 == 1) ? 0x1 : 0x0))
  t242 = zext<?>(v8702)
  t243 = zext<?>(v8710)
  t244 = zext<?>(v8718)
  t245 = zext<?>(v8727)
  t246 = zext<?>(v8744)
  t247 = (v8527 & v8753)
  t248 = (v8745 << 0x2c)
  t249 = (v8755 | v8762)
  t250 = (v8778 - v8769)
  t251 = (v8780 * v8058)
  t252 = (v8788 + v8769)
  t253 = (v8800 * v8776)
  t254 = (v8802 - v8792)
  t255 = zext<?>(v8822)
  t256 = zext<?>(v8827)
  t257 = zext<?>(v8837)
  t258 = (v8852 >> 0x1c)
  t259 = zext<?>(v8861)
  t260 = zext<?>(v8864)
  t261 = zext<?>(v8883)
  t262 = zext<?>(v8886)
  t263 = concat(0x0, (((~(v8920) & ~(v8924)) == 1) ? 0x1 : 0x0))
  t264 = zext<?>(v8938)
  t265 = zext<?>(v8954)
  t266 = zext<?>(v8963)
  t267 = (v8955 << 0x1c)
  t268 = (v8820 >> 0x38)
  t269 = concat(0x0, extract<7:0>(v8992))
  t270 = concat(extract<63:8>(v8865), 0x0)
  t271 = concat(0x0, (((~(v9051) & ~(v9055)) == 1) ? 0x1 : 0x0))
  t272 = zext<?>(v9152)
  t273 = zext<?>(v9161)
  t274 = concat(extract<63:8>(v9162), ((v9175 == 1) ? 0x1 : 0x0))
  t275 = concat(0x0, ((((~(v8920) & ~(v8924)) == 1) ? 0x1 : 0x0) & ((v9175 == 1) ? 0x1 : 0x0)))
  t276 = concat(0x0, (((((~(v8920) & ~(v8924)) == 1) ? 0x1 : 0x0) & ((v9175 == 1) ? 0x1 : 0x0)) | (((~(v9051) & ~(v9055)) == 1) ? 0x1 : 0x0)))
  t277 = concat(0x0, ((((((~(v8920) & ~(v8924)) == 1) ? 0x1 : 0x0) & ((v9175 == 1) ? 0x1 : 0x0)) | (((~(v9051) & ~(v9055)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8992)))
  t278 = concat(0x0, (extract<7:0>(v8992) - ((((((~(v8920) & ~(v8924)) == 1) ? 0x1 : 0x0) & ((v9175 == 1) ? 0x1 : 0x0)) | (((~(v9051) & ~(v9055)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8992))))
  t279 = (v9225 & v8978)
  t280 = zext<?>(v9235)
  t281 = (v9236 << 0x38)
  t282 = (v9227 - v8792)
  t283 = (v9245 + v9238)
  t284 = (v9261 * v8806)
  t285 = (v9263 - v8792)
  t286 = -(v9346)
  t287 = (v9356 * v9358)
  t288 = (v9346 + v9360)
  t289 = (v9372 - v9364)
  t290 = (v9360 + v9384)
  t291 = (v9348 - v9388)
  t292 = -(v9364)
  t293 = (v9364 + v9384)
  t294 = (v9404 - v9384)
  t295 = (v9422 * v9424)
  t296 = (v9412 + v9426)
  t297 = (v9414 - v9426)
  t298 = (v9396 - v9426)
  t299 = (v9505 * v8058)
  t300 = -(v9513)
  t301 = (v9549 + v9547)
  t302 = -(v9551)
  t303 = (v9580 + v9572)
  t304 = (v9605 * v9358)
  t305 = (v9611 + v9607)
  t306 = (v9607 - v9621)
  t307 = (v9590 * v9625)
  t308 = (v9625 - v9633)
  t309 = (v9656 + v9648)
  t310 = (v9711 - v9713)
  t311 = (v9715 * v9723)
  t312 = (v9725 + v9713)
  t313 = (v9748 - v9750)
  t314 = (v9752 * v9723)
  t315 = (v9760 + v9750)
  t316 = (v9783 - v9785)
  t317 = (v9787 * v9723)
  t318 = (v9795 + v9785)
  t319 = (v9820 - v9818)
  t320 = (v9830 * v9358)
  t321 = (v9818 + v9832)
  t322 = -(v9836)
  t323 = (v9822 - v9832)
  t324 = (v9836 + v9854)
  t325 = (v9858 - v9854)
  t326 = (v9844 - v9854)
  t327 = (v9594 * v9874)
  t328 = (v9866 + v9890)
  t329 = (v9882 - v9890)
  t330 = (v9874 - v9890)
  t331 = (v9971 - v9963)
  t332 = (v9989 + v9981)
  t333 = (v10054 + v7149)
  t334 = (v10109 * v9358)
  t335 = (v10123 + v10115)
  t336 = (v10145 + v10137)
  t337 = (v10111 + v10070)
  t338 = (v10159 + v9621)
  t339 = (v10167 + v9633)
  t340 = (v10207 + v10199)
  t341 = (v10209 + v7607)
  t342 = (v10391 * v10389)
  t343 = (v10397 >> 0x20)
  t344 = (v10406 >> 0x3c)
  t345 = (v10399 >> (zext<64>(extract<7:0>(v10408)) & 0x3f))
  t346 = (v10415 ^ v10393)
  t347 = (v10424 * v10389)
  t348 = (v10431 ^ v10385)
  t349 = (v10387 << 0x30)
  t350 = (v10442 | v10281)
  t351 = (v10456 * v10435)
  t352 = -(v10458)
  t353 = (v10474 * v10435)
  t354 = (v10480 ^ v10385)
  t355 = (v10482 ^ v10476)
  t356 = (v10496 * v10435)
  t357 = (v10502 - v10498)
  t358 = extract<63:56>(v2048)
  t359 = extract<55:48>(v2048)
  t360 = extract<47:40>(v2048)
  t361 = extract<39:32>(v2048)
  t362 = extract<31:24>(v2048)
  t363 = extract<23:16>(v2048)
  t364 = extract<15:8>(v2048)
  t365 = extract<63:56>(v2050)
  t366 = extract<55:48>(v2050)
  t367 = extract<47:40>(v2050)
  t368 = extract<39:32>(v2050)
  t369 = extract<31:24>(v2050)
  t370 = extract<23:16>(v2050)
  t371 = extract<15:8>(v2050)
  t372 = extract<63:56>(v2054)
  t373 = extract<55:48>(v2054)
  t374 = extract<47:40>(v2054)
  t375 = extract<39:32>(v2054)
  t376 = extract<31:24>(v2054)
  t377 = extract<23:16>(v2054)
  t378 = extract<15:8>(v2054)
  t379 = extract<63:56>(v2058)
  t380 = extract<55:48>(v2058)
  t381 = extract<47:40>(v2058)
  t382 = extract<39:32>(v2058)
  t383 = extract<31:24>(v2058)
  t384 = extract<23:16>(v2058)
  t385 = extract<15:8>(v2058)
  t386 = extract<63:56>(v2056)
  t387 = extract<55:48>(v2056)
  t388 = extract<47:40>(v2056)
  t389 = extract<39:32>(v2056)
  t390 = extract<31:24>(v2056)
  t391 = extract<23:16>(v2056)
  t392 = extract<15:8>(v2056)
  t393 = extract<63:56>(v2051)
  t394 = extract<55:48>(v2051)
  t395 = extract<47:40>(v2051)
  t396 = extract<39:32>(v2051)
  t397 = extract<31:24>(v2051)
  t398 = extract<23:16>(v2051)
  t399 = extract<15:8>(v2051)
  t400 = extract<63:56>(v2053)
  t401 = extract<55:48>(v2053)
  t402 = extract<47:40>(v2053)
  t403 = extract<39:32>(v2053)
  t404 = extract<31:24>(v2053)
  t405 = extract<23:16>(v2053)
  t406 = extract<15:8>(v2053)
  t407 = extract<63:56>(v2055)
  t408 = extract<55:48>(v2055)
  t409 = extract<47:40>(v2055)
  t410 = extract<39:32>(v2055)
  t411 = extract<31:24>(v2055)
  t412 = extract<23:16>(v2055)
  t413 = extract<15:8>(v2055)
  t414 = extract<63:56>(v2057)
  t415 = extract<55:48>(v2057)
  t416 = extract<47:40>(v2057)
  t417 = extract<39:32>(v2057)
  t418 = extract<31:24>(v2057)
  t419 = extract<23:16>(v2057)
  t420 = extract<15:8>(v2057)
  t421 = extract<63:56>(v2403)
  t422 = extract<55:48>(v2403)
  t423 = extract<47:40>(v2403)
  t424 = extract<39:32>(v2403)
  t425 = extract<31:24>(v2403)
  t426 = extract<23:16>(v2403)
  t427 = extract<15:8>(v2403)
  t428 = extract<63:56>(v2059)
  t429 = extract<55:48>(v2059)
  t430 = extract<47:40>(v2059)
  t431 = extract<39:32>(v2059)
  t432 = extract<31:24>(v2059)
  t433 = extract<23:16>(v2059)
  t434 = extract<15:8>(v2059)
  t435 = extract<63:56>(v2049)
  t436 = extract<55:48>(v2049)
  t437 = extract<47:40>(v2049)
  t438 = extract<39:32>(v2049)
  t439 = extract<31:24>(v2049)
  t440 = extract<23:16>(v2049)
  t441 = extract<15:8>(v2049)
  t442 = extract<31:0>(v2921)
  t443 = extract<63:56>(v3537)
  t444 = extract<55:48>(v3537)
  t445 = extract<47:40>(v3537)
  t446 = extract<39:32>(v3537)
  t447 = extract<31:24>(v3537)
  t448 = extract<23:16>(v3537)
  t449 = extract<15:8>(v3537)
  t450 = extract<63:56>(v3550)
  t451 = extract<55:48>(v3550)
  t452 = extract<47:40>(v3550)
  t453 = extract<39:32>(v3550)
  t454 = extract<31:24>(v3550)
  t455 = extract<23:16>(v3550)
  t456 = extract<15:8>(v3550)
  t457 = extract<63:56>(v3576)
  t458 = extract<55:48>(v3576)
  t459 = extract<47:40>(v3576)
  t460 = extract<39:32>(v3576)
  t461 = extract<31:24>(v3576)
  t462 = extract<23:16>(v3576)
  t463 = extract<15:8>(v3576)
  t464 = extract<63:56>(v3589)
  t465 = extract<55:48>(v3589)
  t466 = extract<47:40>(v3589)
  t467 = extract<39:32>(v3589)
  t468 = extract<31:24>(v3589)
  t469 = extract<23:16>(v3589)
  t470 = extract<15:8>(v3589)
  t471 = extract<63:56>(v3615)
  t472 = extract<55:48>(v3615)
  t473 = extract<47:40>(v3615)
  t474 = extract<39:32>(v3615)
  t475 = extract<31:24>(v3615)
  t476 = extract<23:16>(v3615)
  t477 = extract<15:8>(v3615)
  t478 = extract<63:56>(v3628)
  t479 = extract<55:48>(v3628)
  t480 = extract<47:40>(v3628)
  t481 = extract<39:32>(v3628)
  t482 = extract<31:24>(v3628)
  t483 = extract<23:16>(v3628)
  t484 = extract<15:8>(v3628)
  t485 = extract<63:56>(v3641)
  t486 = extract<55:48>(v3641)
  t487 = extract<47:40>(v3641)
  t488 = extract<39:32>(v3641)
  t489 = extract<31:24>(v3641)
  t490 = extract<23:16>(v3641)
  t491 = extract<15:8>(v3641)
  t492 = extract<63:56>(v3654)
  t493 = extract<55:48>(v3654)
  t494 = extract<47:40>(v3654)
  t495 = extract<39:32>(v3654)
  t496 = extract<31:24>(v3654)
  t497 = extract<23:16>(v3654)
  t498 = extract<15:8>(v3654)
  t499 = extract<63:56>(v3667)
  t500 = extract<55:48>(v3667)
  t501 = extract<47:40>(v3667)
  t502 = extract<39:32>(v3667)
  t503 = extract<31:24>(v3667)
  t504 = extract<23:16>(v3667)
  t505 = extract<15:8>(v3667)
  t506 = extract<63:56>(v3680)
  t507 = extract<55:48>(v3680)
  t508 = extract<47:40>(v3680)
  t509 = extract<39:32>(v3680)
  t510 = extract<31:24>(v3680)
  t511 = extract<23:16>(v3680)
  t512 = extract<15:8>(v3680)
  t513 = extract<63:56>(v3693)
  t514 = extract<55:48>(v3693)
  t515 = extract<47:40>(v3693)
  t516 = extract<39:32>(v3693)
  t517 = extract<31:24>(v3693)
  t518 = extract<23:16>(v3693)
  t519 = extract<15:8>(v3693)
  t520 = (extract<31:0>(v5656) + zext<?>(v5751))
  t521 = extract<63:56>(v5804)
  t522 = extract<55:48>(v5804)
  t523 = extract<47:40>(v5804)
  t524 = extract<39:32>(v5804)
  t525 = extract<31:24>(v5804)
  t526 = extract<23:16>(v5804)
  t527 = extract<15:8>(v5804)
  t528 = extract<63:56>(v5914)
  t529 = extract<55:48>(v5914)
  t530 = extract<47:40>(v5914)
  t531 = extract<39:32>(v5914)
  t532 = extract<31:24>(v5914)
  t533 = extract<23:16>(v5914)
  t534 = extract<15:8>(v5914)
  t535 = extract<63:56>(v6173)
  t536 = extract<55:48>(v6173)
  t537 = extract<47:40>(v6173)
  t538 = extract<39:32>(v6173)
  t539 = extract<31:24>(v6173)
  t540 = extract<23:16>(v6173)
  t541 = extract<15:8>(v6173)
  t542 = (v6268 - v6275)
  t543 = (extract<31:0>(v6287) & extract<31:0>(v6215))
  t544 = extract<63:56>(v6290)
  t545 = extract<55:48>(v6290)
  t546 = extract<47:40>(v6290)
  t547 = extract<39:32>(v6290)
  t548 = extract<31:24>(v6289)
  t549 = extract<23:16>(v6289)
  t550 = extract<15:8>(v6289)
  t551 = (v6608 - v6615)
  t552 = (0x1 & ((v6544 == 1) ? 0x1 : 0x0))
  t553 = zext<?>(v6636)
  t554 = (extract<31:0>(v6634) & v6637)
  t555 = extract<63:56>(v6681)
  t556 = extract<55:48>(v6681)
  t557 = extract<47:40>(v6681)
  t558 = extract<39:32>(v6681)
  t559 = extract<31:24>(v6680)
  t560 = extract<23:16>(v6680)
  t561 = extract<15:8>(v6680)
  t562 = ((v7083 == 0) ? 0x1 : 0x0)
  t563 = extract<63:56>(v7149)
  t564 = extract<55:48>(v7149)
  t565 = extract<47:40>(v7149)
  t566 = extract<39:32>(v7149)
  t567 = extract<31:24>(v7149)
  t568 = extract<23:16>(v7149)
  t569 = extract<15:8>(v7149)
  t570 = extract<63:56>(v7607)
  t571 = extract<55:48>(v7607)
  t572 = extract<47:40>(v7607)
  t573 = extract<39:32>(v7607)
  t574 = extract<31:24>(v7607)
  t575 = extract<23:16>(v7607)
  t576 = extract<15:8>(v7607)
  t577 = extract<63:56>(v7906)
  t578 = extract<55:48>(v7906)
  t579 = extract<47:40>(v7906)
  t580 = extract<39:32>(v7906)
  t581 = extract<31:24>(v7906)
  t582 = extract<23:16>(v7906)
  t583 = extract<15:8>(v7906)
  t584 = (v6680 | 0x4)
  t585 = (v7949 & 0x5)
  t586 = (v7979 & 0x1)
  t587 = extract<63:56>(v8058)
  t588 = extract<55:48>(v8058)
  t589 = extract<47:40>(v8058)
  t590 = extract<39:32>(v8058)
  t591 = extract<63:56>(v8148)
  t592 = extract<55:48>(v8148)
  t593 = extract<47:40>(v8148)
  t594 = extract<39:32>(v8148)
  t595 = extract<31:24>(v8148)
  t596 = extract<23:16>(v8148)
  t597 = extract<15:8>(v8148)
  t598 = ((((v7083 == 0) ? 0x1 : 0x0) | 0x1) & 0x5)
  t599 = zext<?>(v8192)
  t600 = extract<63:56>(v8219)
  t601 = extract<55:48>(v8219)
  t602 = extract<47:40>(v8219)
  t603 = extract<39:32>(v8219)
  t604 = extract<31:24>(v8219)
  t605 = extract<23:16>(v8219)
  t606 = extract<15:8>(v8219)
  t607 = extract<63:56>(v8196)
  t608 = extract<55:48>(v8196)
  t609 = extract<47:40>(v8196)
  t610 = extract<39:32>(v8196)
  t611 = extract<31:24>(v8193)
  t612 = extract<23:16>(v8193)
  t613 = extract<15:8>(v8193)
  t614 = extract<63:56>(v8266)
  t615 = extract<55:48>(v8266)
  t616 = extract<47:40>(v8266)
  t617 = extract<39:32>(v8266)
  t618 = extract<31:24>(v8266)
  t619 = extract<23:16>(v8266)
  t620 = extract<15:8>(v8266)
  t621 = extract<31:0>(v8289)
  t622 = extract<31:24>(v8289)
  t623 = extract<23:16>(v8289)
  t624 = extract<15:8>(v8289)
  t625 = extract<7:0>(v8289)
  t626 = extract<63:56>(v8319)
  t627 = extract<55:48>(v8319)
  t628 = extract<47:40>(v8319)
  t629 = extract<39:32>(v8319)
  t630 = extract<31:24>(v8319)
  t631 = extract<23:16>(v8319)
  t632 = extract<15:8>(v8319)
  t633 = extract<63:56>(v8352)
  t634 = extract<55:48>(v8352)
  t635 = extract<47:40>(v8352)
  t636 = extract<39:32>(v8352)
  t637 = extract<31:24>(v8352)
  t638 = extract<23:16>(v8352)
  t639 = extract<15:8>(v8352)
  t640 = (v8371 & 0x3fffff)
  t641 = (v8299 & 0x3fffff)
  t642 = extract<31:0>(v8414)
  t643 = (v8421 & 0x3fffff)
  t644 = -(v8384)
  t645 = (v8432 & 0x3fffff)
  t646 = -(extract<31:0>(v8475))
  t647 = (0x3fffff & v8503)
  t648 = extract<31:0>(v8545)
  t649 = (v8512 - v8487)
  t650 = extract<63:56>(v8655)
  t651 = extract<55:48>(v8655)
  t652 = extract<47:40>(v8655)
  t653 = extract<39:32>(v8655)
  t654 = extract<31:24>(v8655)
  t655 = extract<23:16>(v8655)
  t656 = extract<15:8>(v8655)
  t657 = (v8435 + extract<31:0>(v8475))
  t658 = -(v8668)
  t659 = (v8677 & 0x3fffff)
  t660 = (extract<31:0>(v8700) & extract<31:0>(v8475))
  t661 = (v8702 | extract<31:0>(v8649))
  t662 = (v8710 + v8554)
  t663 = (v8727 - v8718)
  t664 = extract<31:0>(v8820)
  t665 = (v8822 & 0xfffffff)
  t666 = (v8299 & 0xfffffff)
  t667 = extract<31:0>(v8854)
  t668 = (v8861 & 0xfffffff)
  t669 = -(v8837)
  t670 = (v8883 & 0xfffffff)
  t671 = -(extract<31:0>(v8926))
  t672 = (0xfffffff & v8954)
  t673 = (v8963 - v8938)
  t674 = extract<63:56>(v9059)
  t675 = extract<55:48>(v9059)
  t676 = extract<47:40>(v9059)
  t677 = extract<39:32>(v9059)
  t678 = extract<31:24>(v9059)
  t679 = extract<23:16>(v9059)
  t680 = extract<15:8>(v9059)
  t681 = extract<63:56>(v9072)
  t682 = extract<55:48>(v9072)
  t683 = extract<47:40>(v9072)
  t684 = extract<39:32>(v9072)
  t685 = extract<31:24>(v9072)
  t686 = extract<23:16>(v9072)
  t687 = extract<15:8>(v9072)
  t688 = extract<63:56>(v9085)
  t689 = extract<55:48>(v9085)
  t690 = extract<47:40>(v9085)
  t691 = extract<39:32>(v9085)
  t692 = extract<31:24>(v9085)
  t693 = extract<23:16>(v9085)
  t694 = extract<15:8>(v9085)
  t695 = extract<63:56>(v9098)
  t696 = extract<55:48>(v9098)
  t697 = extract<47:40>(v9098)
  t698 = extract<39:32>(v9098)
  t699 = extract<31:24>(v9098)
  t700 = extract<23:16>(v9098)
  t701 = extract<15:8>(v9098)
  t702 = extract<63:56>(v9111)
  t703 = extract<55:48>(v9111)
  t704 = extract<47:40>(v9111)
  t705 = extract<39:32>(v9111)
  t706 = extract<31:24>(v9111)
  t707 = extract<23:16>(v9111)
  t708 = extract<15:8>(v9111)
  t709 = extract<63:56>(v9124)
  t710 = extract<55:48>(v9124)
  t711 = extract<47:40>(v9124)
  t712 = extract<39:32>(v9124)
  t713 = extract<31:24>(v9124)
  t714 = extract<23:16>(v9124)
  t715 = extract<15:8>(v9124)
  t716 = extract<63:56>(v9137)
  t717 = extract<55:48>(v9137)
  t718 = extract<47:40>(v9137)
  t719 = extract<39:32>(v9137)
  t720 = extract<31:24>(v9137)
  t721 = extract<23:16>(v9137)
  t722 = extract<15:8>(v9137)
  t723 = (v8886 + extract<31:0>(v8926))
  t724 = -(v9152)
  t725 = (v9161 & 0xfffffff)
  t726 = (extract<7:0>(v8992) - ((((((~(v8920) & ~(v8924)) == 1) ? 0x1 : 0x0) & ((v9175 == 1) ? 0x1 : 0x0)) | (((~(v9051) & ~(v9055)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8992)))
  t727 = zext<?>(v9234)
  t728 = extract<63:56>(v9319)
  t729 = extract<55:48>(v9319)
  t730 = extract<47:40>(v9319)
  t731 = extract<39:32>(v9319)
  t732 = extract<31:24>(v9319)
  t733 = extract<23:16>(v9319)
  t734 = extract<15:8>(v9319)
  t735 = extract<63:56>(v9480)
  t736 = extract<55:48>(v9480)
  t737 = extract<47:40>(v9480)
  t738 = extract<39:32>(v9480)
  t739 = extract<31:24>(v9480)
  t740 = extract<23:16>(v9480)
  t741 = extract<15:8>(v9480)
  t742 = extract<63:56>(v9551)
  t743 = extract<55:48>(v9551)
  t744 = extract<47:40>(v9551)
  t745 = extract<39:32>(v9551)
  t746 = extract<31:24>(v9551)
  t747 = extract<23:16>(v9551)
  t748 = extract<15:8>(v9551)
  t749 = extract<63:56>(v9633)
  t750 = extract<55:48>(v9633)
  t751 = extract<47:40>(v9633)
  t752 = extract<39:32>(v9633)
  t753 = extract<31:24>(v9633)
  t754 = extract<23:16>(v9633)
  t755 = extract<15:8>(v9633)
  t756 = extract<63:56>(v9690)
  t757 = extract<55:48>(v9690)
  t758 = extract<47:40>(v9690)
  t759 = extract<39:32>(v9690)
  t760 = extract<31:24>(v9690)
  t761 = extract<23:16>(v9690)
  t762 = extract<15:8>(v9690)
  t763 = extract<63:56>(v9729)
  t764 = extract<55:48>(v9729)
  t765 = extract<47:40>(v9729)
  t766 = extract<39:32>(v9729)
  t767 = extract<31:24>(v9729)
  t768 = extract<23:16>(v9729)
  t769 = extract<15:8>(v9729)
  t770 = extract<63:56>(v9764)
  t771 = extract<55:48>(v9764)
  t772 = extract<47:40>(v9764)
  t773 = extract<39:32>(v9764)
  t774 = extract<31:24>(v9764)
  t775 = extract<23:16>(v9764)
  t776 = extract<15:8>(v9764)
  t777 = extract<63:56>(v9799)
  t778 = extract<55:48>(v9799)
  t779 = extract<47:40>(v9799)
  t780 = extract<39:32>(v9799)
  t781 = extract<31:24>(v9799)
  t782 = extract<23:16>(v9799)
  t783 = extract<15:8>(v9799)
  t784 = extract<63:56>(v9942)
  t785 = extract<55:48>(v9942)
  t786 = extract<47:40>(v9942)
  t787 = extract<39:32>(v9942)
  t788 = extract<31:24>(v9942)
  t789 = extract<23:16>(v9942)
  t790 = extract<15:8>(v9942)
  t791 = extract<63:56>(v10003)
  t792 = extract<55:48>(v10003)
  t793 = extract<47:40>(v10003)
  t794 = extract<39:32>(v10003)
  t795 = extract<31:24>(v10003)
  t796 = extract<23:16>(v10003)
  t797 = extract<15:8>(v10003)
  t798 = extract<63:56>(v10263)
  t799 = extract<55:48>(v10263)
  t800 = extract<47:40>(v10263)
  t801 = extract<39:32>(v10263)
  t802 = extract<31:24>(v10263)
  t803 = extract<23:16>(v10263)
  t804 = extract<15:8>(v10263)
  t805 = extract<63:56>(v10271)
  t806 = extract<55:48>(v10271)
  t807 = extract<47:40>(v10271)
  t808 = extract<39:32>(v10271)
  t809 = extract<31:24>(v10271)
  t810 = extract<23:16>(v10271)
  t811 = extract<15:8>(v10271)
  t812 = extract<63:56>(v10303)
  t813 = extract<55:48>(v10303)
  t814 = extract<47:40>(v10303)
  t815 = extract<39:32>(v10303)
  t816 = extract<31:24>(v10303)
  t817 = extract<23:16>(v10303)
  t818 = extract<15:8>(v10303)
  t819 = extract<63:56>(v10301)
  t820 = extract<55:48>(v10301)
  t821 = extract<47:40>(v10301)
  t822 = extract<39:32>(v10301)
  t823 = extract<31:24>(v10301)
  t824 = extract<23:16>(v10301)
  t825 = extract<15:8>(v10301)
  t826 = extract<7:0>(v10449)
  t827 = (0x2 * extract<7:0>(v10449))
  t828 = (0x3 * extract<7:0>(v10449))
  t829 = (0x4 * extract<7:0>(v10449))
  t830 = (0x5 * extract<7:0>(v10449))
  t831 = (0x6 * extract<7:0>(v10449))
  t832 = (0x7 * extract<7:0>(v10449))
  t833 = (0x8 * extract<7:0>(v10449))
  t834 = (0x9 * extract<7:0>(v10449))
  t835 = (0xa * extract<7:0>(v10449))
  t836 = (0xb * extract<7:0>(v10449))
  t837 = (0xc * extract<7:0>(v10449))
  t838 = (0xd * extract<7:0>(v10449))
  t839 = (0xe * extract<7:0>(v10449))
  t840 = (0xf * extract<7:0>(v10449))
  t841 = (0x10 * extract<7:0>(v10449))
  t842 = (0x11 * extract<7:0>(v10449))
  t843 = (0x12 * extract<7:0>(v10449))
  t844 = (0x13 * extract<7:0>(v10449))
  t845 = (0x14 * extract<7:0>(v10449))
  t846 = (0x15 * extract<7:0>(v10449))
  t847 = (0x16 * extract<7:0>(v10449))
  t848 = (0x17 * extract<7:0>(v10449))
  t849 = (0x18 * extract<7:0>(v10449))
  t850 = (0x19 * extract<7:0>(v10449))
  t851 = (0x1a * extract<7:0>(v10449))
  t852 = (0x1b * extract<7:0>(v10449))
  t853 = (0x1c * extract<7:0>(v10449))
  t854 = (0x1d * extract<7:0>(v10449))
  t855 = (0x1e * extract<7:0>(v10449))
  t856 = (0x1f * extract<7:0>(v10449))
  t857 = (0x20 * extract<7:0>(v10449))
  t858 = (0x21 * extract<7:0>(v10449))
  t859 = (0x22 * extract<7:0>(v10449))
  t860 = (0x23 * extract<7:0>(v10449))
  t861 = (0x24 * extract<7:0>(v10449))
  t862 = (0x25 * extract<7:0>(v10449))
  t863 = (0x26 * extract<7:0>(v10449))
  t864 = (0x27 * extract<7:0>(v10449))
  t865 = (0x28 * extract<7:0>(v10449))
  t866 = (0x29 * extract<7:0>(v10449))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141462d95: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14250d938: mov rbp, rsp
    rbp = v2770;

    // 0x14250d942: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x14250d94a: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x14250d964: mov rdi, rax
    rdi = v2798;

    // 0x14250d99e: mov r8, rdx
    r8 = v2866;

    // 0x14250d9c8: setb sil
    rsi = t1;

    // 0x14250d9da: mov rax, r9
    rax = v2792;

    // 0x14250d9e8: mov rcx, rax
    rcx = v2937;

    // 0x14250d9fb: mov ecx, esi
    rcx = t2;

    // 0x14250d9fd: or cl, r8b
    rcx = t3;

    // 0x14250da03: imul rdx, rcx
    rdx = v2957;

    // 0x14250da38: mov rdx, rax
    rdx = v2937;

    // 0x14250da4b: imul rsi, rcx
    rsi = v3048;

    // 0x14250da66: mov rdx, rax
    rdx = v2937;

    // 0x14250da79: imul rsi, rcx
    rsi = v3108;

    // 0x14250da90: mov rdx, rax
    rdx = v2937;

    // 0x14250daa3: imul rsi, rcx
    rsi = v3157;

    // 0x14250daca: imul rdx, rcx
    rdx = v3204;

    // 0x14250daff: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x14250db07: mov rax, rcx
    rax = v3287;

    // 0x14250db0a: mov rdx, rcx
    rdx = v3287;

    // 0x14250db3f: mov rsi, rax
    rsi = v3347;

    // 0x14250db42: mov rdi, rdx
    rdi = v3348;

    // 0x14250db4f: mov rax, rcx
    rax = v3338;

    // 0x14250db55: mov r8, rdx
    r8 = v3361;

    // 0x14250db5b: add rax, rsi
    rax = v3352;

    // 0x14250db67: mov r10, r12
    r10 = v2673;

    // 0x14250db91: mov rcx, rax
    rcx = v3375;

    // 0x14250dba0: mov rdi, rax
    rdi = v3375;

    // 0x14250dbbd: mov r9, qword ptr [r10]
    r9 = v2710;

    // 0x14250dbc7: mov r9, qword ptr [r10 + 8]
    r9 = v2048;

    // 0x14250dbd2: mov r9, qword ptr [r10 + 0x30]
    r9 = v2050;

    // 0x14250dbe5: mov r9, qword ptr [r10 + 0x50]
    r9 = v2054;

    // 0x14250dbed: mov r9, qword ptr [r10 + 0x88]
    r9 = v2058;

    // 0x14250dbfb: mov r9, qword ptr [r10 + 0xc0]
    r9 = v2390;

    // 0x14250dc09: mov r9, qword ptr [r10 + 0xe8]
    r9 = v2051;

    // 0x14250dc17: mov r9, qword ptr [r10 + 0xf8]
    r9 = v2053;

    // 0x14250dc25: mov r9, qword ptr [r10 + 0x100]
    r9 = v2055;

    // 0x14250dc33: mov r9, qword ptr [r10 + 0x120]
    r9 = v2057;

    // 0x14250dc41: mov r9, qword ptr [r10 + 0x150]
    r9 = v2403;

    // 0x14250dc4f: mov r9, qword ptr [r10 + 0x158]
    r9 = v2059;

    // 0x14250dc5a: mov r9, qword ptr [r10 + 0x170]
    r9 = v2049;

    // 0x14250dc72: mov r9, qword ptr [rbp - 0x20]
    r9 = v3008;

    // 0x14250dc9b: mov rdx, rax
    rdx = v3375;

    // 0x14250dce8: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3068;

    // 0x14250dcec: mov rax, qword ptr [rax + rcx]
    rax = v3708;

    // 0x14250dd01: mov rax, qword ptr [rax + r14]
    rax = v3708;

    // 0x14250dd16: mov rax, qword ptr [rax + r15]
    rax = v3708;

    // 0x14250dd2b: mov rax, qword ptr [rax + r13]
    rax = v3708;

    // 0x14250dd5c: mov rcx, rsi
    rcx = v4006;

    // 0x14250dd66: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3274;

    // 0x14250dd6a: imul rcx, rbx
    rcx = v4028;

    // 0x14250dd6e: mov rsi, qword ptr [rbp - 0x68]
    rsi = v2798;

    // 0x14250dd7f: mov r14, qword ptr [rbp - 0x70]
    r14 = v2794;

    // 0x14250dd89: mov r11, rsi
    r11 = v4044;

    // 0x14250dd9c: mov r9, qword ptr [rbp - 0x30]
    r9 = v2898;

    // 0x14250dda4: add rsi, rcx
    rsi = v4038;

    // 0x14250ddb2: mov r8, qword ptr [rbp - 0x28]
    r8 = v2866;

    // 0x14250ddd2: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3641;

    // 0x14250ddd9: sub rdx, r10
    rdx = t4;

    // 0x14250dddc: add rdx, rcx
    rdx = t5;

    // 0x14250dde9: add rcx, rdx
    rcx = t6;

    // 0x14250ddec: imul rcx, rbx
    rcx = v4171;

    // 0x14250de04: sub rdx, rcx
    rdx = t7;

    // 0x14250de11: add rsi, rdx
    rsi = t8;

    // 0x14250de21: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2792;

    // 0x14250de2b: sub rdi, rcx
    rdi = t9;

    // 0x14250de2e: add rcx, r10
    rcx = t10;

    // 0x14250de35: add rcx, rsi
    rcx = v4264;

    // 0x14250de38: sub rdi, rsi
    rdi = v4256;

    // 0x14250de45: add rdx, rdi
    rdx = t11;

    // 0x14250de50: mov rax, qword ptr [rbp - 0xb8]
    rax = v3602;

    // 0x14250de57: mov rsi, rax
    rsi = v4308;

    // 0x14250de67: mov rdi, r14
    rdi = v4054;

    // 0x14250de7d: imul r8, rbx
    r8 = v4341;

    // 0x14250deb8: mov rcx, rdi
    rcx = v4399;

    // 0x14250ded5: mov r13, rdx
    r13 = v4306;

    // 0x14250ded8: xor r13, r15
    r13 = v4427;

    // 0x14250dedf: mov rcx, r13
    rcx = v4438;

    // 0x14250dee6: mov r12, r13
    r12 = v4438;

    // 0x14250defa: mov r11, rdx
    r11 = v4306;

    // 0x14250defd: xor r11, r10
    r11 = v4467;

    // 0x14250df04: mov rcx, r11
    rcx = v4478;

    // 0x14250df0b: mov rax, r11
    rax = v4478;

    // 0x14250df3d: mov r11, rdx
    r11 = v4306;

    // 0x14250df40: xor r11, r10
    r11 = v4545;

    // 0x14250df47: mov rcx, r11
    rcx = v4556;

    // 0x14250df4e: mov r13, r11
    r13 = v4556;

    // 0x14250df79: mov r11, rdx
    r11 = v4306;

    // 0x14250df7c: xor r11, r10
    r11 = v4612;

    // 0x14250df83: mov rcx, r11
    rcx = v4623;

    // 0x14250df8a: mov r13, r11
    r13 = v4623;

    // 0x14250dfba: add rcx, rbx
    rcx = v4692;

    // 0x14250dfca: mov rax, rdx
    rax = v4306;

    // 0x14250dfd1: mov r10, rdx
    r10 = v4306;

    // 0x14250dfdc: mov r15, rdx
    r15 = v4306;

    // 0x14250e011: mov r11, r15
    r11 = v4748;

    // 0x14250e018: mov r10, qword ptr [rbp - 0x70]
    r10 = v2794;

    // 0x14250e034: sub r14, rbx
    r14 = v4877;

    // 0x14250e05c: mov rdx, rcx
    rdx = v4938;

    // 0x14250e05f: add rax, r9
    rax = v4895;

    // 0x14250e070: mov rbx, r10
    rbx = v4835;

    // 0x14250e097: mov r11, qword ptr [rbp - 0x18]
    r11 = v3274;

    // 0x14250e09b: imul rcx, r11
    rcx = v4986;

    // 0x14250e0d9: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2898;

    // 0x14250e0e1: add rcx, r8
    rcx = v5080;

    // 0x14250e0eb: sub rax, r8
    rax = v5070;

    // 0x14250e0ff: mov r10, rdx
    r10 = v4944;

    // 0x14250e109: add rcx, r9
    rcx = v5123;

    // 0x14250e13a: imul rdx, r11
    rdx = v5195;

    // 0x14250e141: mov rax, rsi
    rax = v5078;

    // 0x14250e147: mov r8, rdx
    r8 = v5207;

    // 0x14250e14a: mov r9, qword ptr [rbp - 0x58]
    r9 = v2792;

    // 0x14250e151: mov rcx, rax
    rcx = v5229;

    // 0x14250e17b: mov rdx, rsi
    rdx = v5268;

    // 0x14250e192: sub rcx, rax
    rcx = v5292;

    // 0x14250e1a6: add rdx, rsi
    rdx = v5310;

    // 0x14250e1ac: add r8, rax
    r8 = v5330;

    // 0x14250e1b4: add r8, rdx
    r8 = v5338;

    // 0x14250e1c3: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3287;

    // 0x14250e1ca: mov rax, rcx
    rax = v5371;

    // 0x14250e1d0: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3654;

    // 0x14250e1d7: mov rdx, r8
    rdx = v5382;

    // 0x14250e1da: and rdx, rsi
    rdx = t12;

    // 0x14250e1dd: mov rdi, rcx
    rdi = v5371;

    // 0x14250e1e0: mov r14, rcx
    r14 = v5371;

    // 0x14250e1ea: mov rcx, r8
    rcx = v5382;

    // 0x14250e1ed: shr rcx, 0x1a
    rcx = t13;

    // 0x14250e1f1: and rcx, rsi
    rcx = t14;

    // 0x14250e1fc: mov r10, rdx
    r10 = v5386;

    // 0x14250e1ff: mov r11, rdx
    r11 = v5386;

    // 0x14250e20a: mov rdx, r10
    rdx = v5446;

    // 0x14250e211: mov r15, rcx
    r15 = v5420;

    // 0x14250e218: mov r12, r15
    r12 = v5461;

    // 0x14250e21f: add r12, r11
    r12 = v5442;

    // 0x14250e222: mov rbx, r12
    rbx = v5474;

    // 0x14250e225: add r12, rdx
    r12 = v5452;

    // 0x14250e238: mov r9, r12
    r9 = v5484;

    // 0x14250e23b: mov r13, qword ptr [rbp - 0xe0]
    r13 = v3628;

    // 0x14250e242: lea rdx, [r12 + r13]
    rdx = v5510;

    // 0x14250e249: add r12, r12
    r12 = v5514;

    // 0x14250e24c: mov r8, rdx
    r8 = v5512;

    // 0x14250e24f: sub rdx, r12
    rdx = v5512;

    // 0x14250e255: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3654;

    // 0x14250e25c: shr rdi, 0x34
    rdi = t15;

    // 0x14250e276: mov r12, qword ptr [rbp - 0x28]
    r12 = v2866;

    // 0x14250e27a: mov rax, qword ptr [rbp - 0x48]
    rax = v4946;

    // 0x14250e286: mov rax, qword ptr [rbp - 0x20]
    rax = v5148;

    // 0x14250e29f: and r8, rax
    r8 = t16;

    // 0x14250e2a2: mov rcx, r13
    rcx = v5510;

    // 0x14250e2a5: shr rcx, 0x27
    rcx = t17;

    // 0x14250e2a9: mov r14, rsi
    r14 = v5501;

    // 0x14250e2ca: shr r13, 0x26
    r13 = t18;

    // 0x14250e2d7: adc r14d, ecx
    r14 = t19;

    // 0x14250e2da: add r14d, ebx
    r14 = t19;

    // 0x14250e2dd: and rdx, rax
    rdx = t20;

    // 0x14250e2e3: sbb r14d, esi
    r14 = t19;

    // 0x14250e2e6: shl r14, 0x27
    r14 = t21;

    // 0x14250e2ea: or r14, rdx
    r14 = t22;

    // 0x14250e2f7: mov r15, qword ptr [rbp - 0x70]
    r15 = v2794;

    // 0x14250e30b: mov rax, qword ptr [rbp - 0xb8]
    rax = v3602;

    // 0x14250e312: sub rax, r14
    rax = t23;

    // 0x14250e31c: add rcx, rax
    rcx = t24;

    // 0x14250e32c: add rdx, rax
    rdx = t25;

    // 0x14250e32f: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3274;

    // 0x14250e333: imul rcx, rbx
    rcx = v5853;

    // 0x14250e337: sub rdx, rcx
    rdx = t26;

    // 0x14250e344: add rsi, rdx
    rsi = t27;

    // 0x14250e34b: add rsi, r14
    rsi = v5804;

    // 0x14250e34e: add rsi, rcx
    rsi = t28;

    // 0x14250e362: mov r13, qword ptr [rbp - 0x40]
    r13 = v3576;

    // 0x14250e366: mov rdx, r13
    rdx = v5935;

    // 0x14250e369: xor rdx, rax
    rdx = t29;

    // 0x14250e36c: imul rdx, rax
    rdx = t30;

    // 0x14250e370: mov rcx, rdx
    rcx = v5946;

    // 0x14250e373: shr rcx, 0x3c
    rcx = t31;

    // 0x14250e377: mov rsi, rdx
    rsi = v5946;

    // 0x14250e37a: shr rsi, 0x20
    rsi = t32;

    // 0x14250e37e: shr rsi, cl
    rsi = t33;

    // 0x14250e381: xor rsi, rdx
    rsi = t34;

    // 0x14250e384: mov r9, rsi
    r9 = v5975;

    // 0x14250e391: mov rdi, r13
    rdi = v5935;

    // 0x14250e394: xor rdi, rsi
    rdi = t35;

    // 0x14250e397: imul rdi, rsi
    rdi = t36;

    // 0x14250e39b: mov rcx, rdi
    rcx = v5995;

    // 0x14250e39e: shr rcx, 0x3c
    rcx = t37;

    // 0x14250e3a2: mov rdx, rdi
    rdx = v5995;

    // 0x14250e3a5: shr rdx, 0x20
    rdx = t38;

    // 0x14250e3a9: shr rdx, cl
    rdx = t39;

    // 0x14250e3ac: imul r9, rax
    r9 = t40;

    // 0x14250e3b0: xor rdx, rdi
    rdx = t41;

    // 0x14250e3b3: imul rdx, rsi
    rdx = t42;

    // 0x14250e3c1: mov rsi, r13
    rsi = v5935;

    // 0x14250e3c4: xor rsi, rax
    rsi = t43;

    // 0x14250e3c7: imul rsi, rax
    rsi = t44;

    // 0x14250e3cb: mov rcx, rsi
    rcx = v6050;

    // 0x14250e3ce: shr rcx, 0x3c
    rcx = t45;

    // 0x14250e3d2: mov r8, rsi
    r8 = v6050;

    // 0x14250e3d5: shr r8, 0x20
    r8 = t46;

    // 0x14250e3d9: shr r8, cl
    r8 = t47;

    // 0x14250e3dc: xor r8, rsi
    r8 = t48;

    // 0x14250e3df: imul r8, rax
    r8 = t49;

    // 0x14250e3e3: xor r8, rdx
    r8 = t50;

    // 0x14250e3f0: xor rdi, r8
    rdi = t51;

    // 0x14250e3fd: mov rsi, r13
    rsi = v5935;

    // 0x14250e400: xor rsi, rax
    rsi = t52;

    // 0x14250e403: imul rsi, rax
    rsi = t53;

    // 0x14250e407: mov rcx, rsi
    rcx = v6117;

    // 0x14250e40a: shr rcx, 0x3c
    rcx = t54;

    // 0x14250e40e: mov r8, rsi
    r8 = v6117;

    // 0x14250e411: shr r8, 0x20
    r8 = t55;

    // 0x14250e415: shr r8, cl
    r8 = t56;

    // 0x14250e418: xor r8, rsi
    r8 = t57;

    // 0x14250e41b: imul r8, rax
    r8 = t58;

    // 0x14250e41f: xor r8, rdx
    r8 = t59;

    // 0x14250e42c: xor rcx, r8
    rcx = t60;

    // 0x14250e42f: xor r9, rdx
    r9 = t61;

    // 0x14250e443: add rax, r9
    rax = t62;

    // 0x14250e448: or rcx, rdi
    rcx = t63;

    // 0x14250e44b: sete sil
    rsi = t64;

    // 0x14250e459: mov r8, r13
    r8 = v5935;

    // 0x14250e45c: xor r8, rdi
    r8 = t65;

    // 0x14250e45f: imul r8, rdi
    r8 = t66;

    // 0x14250e463: mov rcx, r8
    rcx = v6228;

    // 0x14250e466: shr rcx, 0x3c
    rcx = t67;

    // 0x14250e46a: mov r9, r8
    r9 = v6228;

    // 0x14250e46d: shr r9, 0x20
    r9 = t68;

    // 0x14250e471: shr r9, cl
    r9 = t69;

    // 0x14250e474: xor r9, r8
    r9 = t70;

    // 0x14250e477: imul r9, rdi
    r9 = t71;

    // 0x14250e47b: xor r9, rdx
    r9 = t72;

    // 0x14250e490: sete cl
    rcx = t73;

    // 0x14250e493: and ecx, esi
    rcx = t74;

    // 0x14250e495: mov r11, rcx
    r11 = v6290;

    // 0x14250e4a9: mov r10, qword ptr [rbp - 0x78]
    r10 = v3680;

    // 0x14250e4ad: mov rdi, r10
    rdi = v6312;

    // 0x14250e4b0: xor rdi, rsi
    rdi = t75;

    // 0x14250e4b3: imul rdi, rsi
    rdi = t76;

    // 0x14250e4b7: mov rcx, rdi
    rcx = v6323;

    // 0x14250e4ba: shr rcx, 0x3c
    rcx = t77;

    // 0x14250e4be: mov rdx, rdi
    rdx = v6323;

    // 0x14250e4c1: shr rdx, 0x20
    rdx = t78;

    // 0x14250e4c5: shr rdx, cl
    rdx = t79;

    // 0x14250e4c8: xor rdx, rdi
    rdx = t80;

    // 0x14250e4d5: mov r9, r10
    r9 = v6312;

    // 0x14250e4d8: xor r9, r8
    r9 = t81;

    // 0x14250e4db: imul r9, r8
    r9 = t82;

    // 0x14250e4df: mov rcx, r9
    rcx = v6370;

    // 0x14250e4e2: shr rcx, 0x3c
    rcx = t83;

    // 0x14250e4e6: mov rdi, r9
    rdi = v6370;

    // 0x14250e4e9: shr rdi, 0x20
    rdi = t84;

    // 0x14250e4ed: shr rdi, cl
    rdi = t85;

    // 0x14250e4f0: imul rdx, rsi
    rdx = t86;

    // 0x14250e4f4: xor rdi, r9
    rdi = t87;

    // 0x14250e4f7: imul rdi, r8
    rdi = t88;

    // 0x14250e4fb: xor rdi, rdx
    rdi = t89;

    // 0x14250e508: mov r8, r10
    r8 = v6312;

    // 0x14250e50b: mov r14, r10
    r14 = v6312;

    // 0x14250e50e: xor r8, rsi
    r8 = t90;

    // 0x14250e511: imul r8, rsi
    r8 = t91;

    // 0x14250e515: mov rcx, r8
    rcx = v6434;

    // 0x14250e518: shr rcx, 0x3c
    rcx = t92;

    // 0x14250e51c: mov r9, r8
    r9 = v6434;

    // 0x14250e51f: shr r9, 0x20
    r9 = t93;

    // 0x14250e523: shr r9, cl
    r9 = t94;

    // 0x14250e530: xor rcx, rdi
    rcx = t95;

    // 0x14250e533: xor r9, r8
    r9 = t96;

    // 0x14250e536: imul r9, rsi
    r9 = t97;

    // 0x14250e53a: xor r9, rdx
    r9 = t98;

    // 0x14250e547: xor rdi, r9
    rdi = t99;

    // 0x14250e54a: imul rax, r11
    rax = t100;

    // 0x14250e551: mov r10, rbx
    r10 = v5878;

    // 0x14250e565: sub rsi, rax
    rsi = t101;

    // 0x14250e568: imul rsi, r8
    rsi = v6527;

    // 0x14250e56c: or rdi, rcx
    rdi = t102;

    // 0x14250e56f: sete bl
    rbx = t103;

    // 0x14250e57c: mov r8, r14
    r8 = v6425;

    // 0x14250e57f: xor r8, rdi
    r8 = t104;

    // 0x14250e582: imul r8, rdi
    r8 = t105;

    // 0x14250e586: mov rcx, r8
    rcx = v6559;

    // 0x14250e589: shr rcx, 0x3c
    rcx = t106;

    // 0x14250e58d: mov r9, r8
    r9 = v6559;

    // 0x14250e590: shr r9, 0x20
    r9 = t107;

    // 0x14250e594: shr r9, cl
    r9 = t108;

    // 0x14250e597: xor r9, r8
    r9 = t109;

    // 0x14250e59a: imul r9, rdi
    r9 = t110;

    // 0x14250e59e: mov r8, r10
    r8 = v6505;

    // 0x14250e5a1: and r8b, bl
    r8 = t111;

    // 0x14250e5a4: xor r9, rdx
    r9 = t112;

    // 0x14250e5b6: sete dil
    rdi = t113;

    // 0x14250e5ba: mov r11, rdi
    r11 = v6632;

    // 0x14250e5bd: movzx edi, r8b
    rdi = t114;

    // 0x14250e5cb: mov r9, r14
    r9 = v6425;

    // 0x14250e5ce: xor r9, r8
    r9 = t115;

    // 0x14250e5d1: imul r9, r8
    r9 = t116;

    // 0x14250e5d5: mov rcx, r9
    rcx = v6651;

    // 0x14250e5d8: shr rcx, 0x3c
    rcx = t117;

    // 0x14250e5dc: mov r10, r9
    r10 = v6651;

    // 0x14250e5df: shr r10, 0x20
    r10 = t118;

    // 0x14250e5e3: shr r10, cl
    r10 = t119;

    // 0x14250e5e6: and r11d, edi
    r11 = t120;

    // 0x14250e5ed: xor r10, r9
    r10 = t121;

    // 0x14250e5f0: imul r10, r8
    r10 = t122;

    // 0x14250e5f4: xor r10, rdx
    r10 = t123;

    // 0x14250e5f7: add rsi, rax
    rsi = t124;

    // 0x14250e5fa: sub r10, rsi
    r10 = t125;

    // 0x14250e607: add rax, r10
    rax = t126;

    // 0x14250e614: mov r9, qword ptr [rbp - 0x60]
    r9 = v3550;

    // 0x14250e618: mov r8, r9
    r8 = v6745;

    // 0x14250e61b: xor r8, rdi
    r8 = t127;

    // 0x14250e61e: imul r8, rdi
    r8 = t128;

    // 0x14250e622: mov rcx, r8
    rcx = v6756;

    // 0x14250e625: shr rcx, 0x3c
    rcx = t129;

    // 0x14250e629: mov rdx, r8
    rdx = v6756;

    // 0x14250e62c: shr rdx, 0x20
    rdx = t130;

    // 0x14250e630: shr rdx, cl
    rdx = t131;

    // 0x14250e633: imul rax, r11
    rax = t132;

    // 0x14250e637: add rax, rsi
    rax = t133;

    // 0x14250e63a: xor rdx, r8
    rdx = t134;

    // 0x14250e63d: imul rdx, rdi
    rdx = t135;

    // 0x14250e64b: mov r8, r9
    r8 = v6745;

    // 0x14250e64e: xor r8, rsi
    r8 = t136;

    // 0x14250e651: imul r8, rsi
    r8 = t137;

    // 0x14250e655: mov rcx, r8
    rcx = v6819;

    // 0x14250e658: shr rcx, 0x3c
    rcx = t138;

    // 0x14250e65c: mov rdi, r8
    rdi = v6819;

    // 0x14250e65f: shr rdi, 0x20
    rdi = t139;

    // 0x14250e663: shr rdi, cl
    rdi = t140;

    // 0x14250e666: xor rdi, r8
    rdi = t141;

    // 0x14250e669: imul rdi, rsi
    rdi = t142;

    // 0x14250e66d: xor rdx, rdi
    rdx = t143;

    // 0x14250e67a: mov r8, r9
    r8 = v6745;

    // 0x14250e67d: mov r10, r9
    r10 = v6745;

    // 0x14250e680: xor r8, rsi
    r8 = t144;

    // 0x14250e683: imul r8, rsi
    r8 = t145;

    // 0x14250e687: mov rcx, r8
    rcx = v6879;

    // 0x14250e68a: shr rcx, 0x3c
    rcx = t146;

    // 0x14250e68e: mov r9, r8
    r9 = v6879;

    // 0x14250e691: shr r9, 0x20
    r9 = t147;

    // 0x14250e695: shr r9, cl
    r9 = t148;

    // 0x14250e6a2: xor rcx, rdx
    rcx = t149;

    // 0x14250e6a5: xor r9, r8
    r9 = t150;

    // 0x14250e6a8: imul r9, rsi
    r9 = t151;

    // 0x14250e6ac: xor r9, rdi
    r9 = t152;

    // 0x14250e6b9: xor r8, r9
    r8 = t153;

    // 0x14250e6bc: or r8, rcx
    r8 = t154;

    // 0x14250e6c9: mov rsi, r10
    rsi = v6870;

    // 0x14250e6cc: xor rsi, rdx
    rsi = t155;

    // 0x14250e6cf: imul rsi, rdx
    rsi = t156;

    // 0x14250e6d3: mov rcx, rsi
    rcx = v6962;

    // 0x14250e6d6: shr rcx, 0x3c
    rcx = t157;

    // 0x14250e6da: mov r9, rsi
    r9 = v6962;

    // 0x14250e6dd: shr r9, 0x20
    r9 = t158;

    // 0x14250e6e1: shr r9, cl
    r9 = t159;

    // 0x14250e6e4: xor r9, rsi
    r9 = t160;

    // 0x14250e6e7: imul r9, rdx
    r9 = t161;

    // 0x14250e6eb: xor r9, rdi
    r9 = t162;

    // 0x14250e6f8: xor rcx, r9
    rcx = t163;

    // 0x14250e6fb: mov r13, r15
    r13 = v5813;

    // 0x14250e707: mov r14, qword ptr [rbp - 0x30]
    r14 = v2898;

    // 0x14250e71b: sub rsi, rax
    rsi = t164;

    // 0x14250e72d: or rcx, r8
    rcx = t165;

    // 0x14250e730: sete r12b
    r12 = t166;

    // 0x14250e742: mov r9, r10
    r9 = v6870;

    // 0x14250e745: xor r9, r8
    r9 = t167;

    // 0x14250e748: imul r9, r8
    r9 = t168;

    // 0x14250e74c: mov rcx, r9
    rcx = v7102;

    // 0x14250e74f: shr rcx, 0x3c
    rcx = t169;

    // 0x14250e753: mov r11, r9
    r11 = v7102;

    // 0x14250e756: shr r11, 0x20
    r11 = t170;

    // 0x14250e75a: shr r11, cl
    r11 = t171;

    // 0x14250e760: xor r11, r9
    r11 = t172;

    // 0x14250e763: imul r11, r8
    r11 = t173;

    // 0x14250e767: xor r11, rdi
    r11 = t174;

    // 0x14250e771: mov r9, r11
    r9 = v7149;

    // 0x14250e774: sub r9, rax
    r9 = t175;

    // 0x14250e777: sub r9, rsi
    r9 = v7169;

    // 0x14250e784: mov r14, qword ptr [rbp - 0xa0]
    r14 = v4306;

    // 0x14250e78b: mov r11, r14
    r11 = v7187;

    // 0x14250e78e: xor r11, r10
    r11 = v7185;

    // 0x14250e795: mov rcx, r11
    rcx = v7198;

    // 0x14250e79c: mov r8, r11
    r8 = v7198;

    // 0x14250e7b0: add rdi, r9
    rdi = t176;

    // 0x14250e7c4: mov r10, r14
    r10 = v7187;

    // 0x14250e7c7: mov rbx, r14
    rbx = v7187;

    // 0x14250e7ca: xor r10, r9
    r10 = v7248;

    // 0x14250e7d1: mov rcx, r10
    rcx = v7261;

    // 0x14250e7d8: mov r11, r10
    r11 = v7261;

    // 0x14250e803: xor r14, r11
    r14 = v7317;

    // 0x14250e80a: mov rcx, r14
    rcx = v7326;

    // 0x14250e811: mov r10, r14
    r10 = v7326;

    // 0x14250e82f: mov r14, rbx
    r14 = v7252;

    // 0x14250e832: xor r14, r11
    r14 = v7373;

    // 0x14250e839: mov rcx, r14
    rcx = v7384;

    // 0x14250e840: mov r15, r14
    r15 = v7384;

    // 0x14250e871: mov r14, r12
    r14 = v7131;

    // 0x14250e882: mov rbx, qword ptr [rbp - 0x28]
    rbx = v2866;

    // 0x14250e889: lea r10, [rax + rsi]
    r10 = v6789;

    // 0x14250e88d: add r10, rdi
    r10 = v7484;

    // 0x14250e89a: sub r11, r10
    r11 = t177;

    // 0x14250e8a5: mov r15, r9
    r15 = v7504;

    // 0x14250e8ab: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4700;

    // 0x14250e8b2: mov r8, qword ptr [rbp - 0x48]
    r8 = v5606;

    // 0x14250e8c8: add r10, r11
    r10 = v7486;

    // 0x14250e8d5: sub rcx, r10
    rcx = t178;

    // 0x14250e8d8: add rax, qword ptr [rbp - 0xc0]
    rax = t179;

    // 0x14250e8df: add rax, rsi
    rax = v7561;

    // 0x14250e8e2: add rax, rdi
    rax = v7569;

    // 0x14250e8e5: add rax, r11
    rax = v7577;

    // 0x14250e8f2: add rsi, rax
    rsi = t180;

    // 0x14250e8f9: add rsi, rcx
    rsi = v7595;

    // 0x14250e90a: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3537;

    // 0x14250e911: imul rax, rdi
    rax = t181;

    // 0x14250e91f: imul rsi, rdi
    rsi = t182;

    // 0x14250e923: mov r10, qword ptr [rbp - 0x40]
    r10 = v3576;

    // 0x14250e927: sub rdi, r10
    rdi = t183;

    // 0x14250e933: mov rdx, r12
    rdx = v7523;

    // 0x14250e939: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v6290;

    // 0x14250e940: imul rcx, rdi
    rcx = t184;

    // 0x14250e944: lea r9, [rcx + r10]
    r9 = t185;

    // 0x14250e948: sub rdx, r9
    rdx = t186;

    // 0x14250e94b: imul rdx, qword ptr [rbp - 0x50]
    rdx = v7684;

    // 0x14250e950: add rcx, rdx
    rcx = t187;

    // 0x14250e953: sub rdi, rcx
    rdi = t188;

    // 0x14250e956: mov r11, qword ptr [rbp - 0x18]
    r11 = v6681;

    // 0x14250e95a: imul rdi, r11
    rdi = t189;

    // 0x14250e95e: sub rax, r9
    rax = t190;

    // 0x14250e96a: mov r8, r12
    r8 = v7523;

    // 0x14250e970: sub rax, rdi
    rax = t191;

    // 0x14250e973: sub rax, rdx
    rax = t192;

    // 0x14250e976: sub r8, r9
    r8 = t186;

    // 0x14250e979: sub r8, rdi
    r8 = t193;

    // 0x14250e97c: sub r8, rdx
    r8 = t194;

    // 0x14250e97f: sub rsi, r9
    rsi = t195;

    // 0x14250e982: sub rsi, rdi
    rsi = t196;

    // 0x14250e985: sub rsi, rdx
    rsi = t197;

    // 0x14250e988: add rdx, r9
    rdx = t198;

    // 0x14250e98b: add rdx, rdi
    rdx = t199;

    // 0x14250e98e: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7054;

    // 0x14250e992: or rcx, r14
    rcx = v7456;

    // 0x14250e999: mov rdi, rcx
    rdi = v7834;

    // 0x14250e99c: sub r8, rax
    r8 = v7784;

    // 0x14250e99f: sub rsi, rax
    rsi = v7808;

    // 0x14250e9a2: add rdx, rax
    rdx = v7824;

    // 0x14250e9b0: sub rsi, r8
    rsi = v7855;

    // 0x14250e9b3: add rdx, r8
    rdx = v7863;

    // 0x14250e9ba: add rdx, rsi
    rdx = v7894;

    // 0x14250e9ca: mov dl, byte ptr [rbp - 1]
    rdx = t200;

    // 0x14250e9d7: mov r8, r11
    r8 = v7712;

    // 0x14250e9da: or r11d, eax
    r11 = t201;

    // 0x14250e9dd: or r11d, edi
    r11 = t201;

    // 0x14250e9e0: mov r9, rdi
    r9 = v7845;

    // 0x14250e9ea: and r11d, ecx
    r11 = t202;

    // 0x14250e9ed: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v3667;

    // 0x14250e9f4: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3550;

    // 0x14250e9f8: sub rcx, rsi
    rcx = t203;

    // 0x14250e9fb: and r11d, 1
    r11 = t204;

    // 0x14250e9ff: or r11d, ebx
    r11 = t204;

    // 0x14250ea09: imul r11, rcx
    r11 = t205;

    // 0x14250ea0d: mov r14, r11
    r14 = v8025;

    // 0x14250ea13: mov r11, rax
    r11 = v8031;

    // 0x14250ea20: mov rcx, qword ptr [rbp - 0x148]
    rcx = v3563;

    // 0x14250ea2b: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v4306;

    // 0x14250ea32: sub rcx, rdi
    rcx = v8042;

    // 0x14250ea35: or r11, r8
    r11 = v7947;

    // 0x14250ea3c: imul rcx, r11
    rcx = t206;

    // 0x14250ea40: add rcx, rdi
    rcx = v8076;

    // 0x14250ea43: mov r8, qword ptr [rbp - 0xf8]
    r8 = v4129;

    // 0x14250ea4a: sub r8, rcx
    r8 = t207;

    // 0x14250ea51: sub rax, rcx
    rax = t208;

    // 0x14250ea54: sub rax, r8
    rax = v8102;

    // 0x14250ea57: add r8, rcx
    r8 = v8080;

    // 0x14250ea5a: or rbx, r15
    rbx = v7510;

    // 0x14250ea65: add r8, rax
    r8 = v8118;

    // 0x14250ea72: or dl, al
    rdx = t209;

    // 0x14250ea74: mov cl, byte ptr [rbp - 2]
    rcx = t210;

    // 0x14250ea77: or cl, al
    rcx = t211;

    // 0x14250ea79: and cl, dl
    rcx = t212;

    // 0x14250ea7b: movzx edx, cl
    rdx = t213;

    // 0x14250ea7e: or rdx, rbx
    rdx = v8194;

    // 0x14250ea81: mov rax, qword ptr [rbp - 0xb0]
    rax = v3589;

    // 0x14250ea88: mov rcx, qword ptr [rbp - 0x140]
    rcx = v3953;

    // 0x14250ea8f: sub rax, rcx
    rax = t214;

    // 0x14250ea92: imul rax, rdx
    rax = t215;

    // 0x14250ea96: add rax, rcx
    rax = t216;

    // 0x14250eab2: imul rax, rdx
    rax = t217;

    // 0x14250eaba: add rax, qword ptr [rbp - 0x68]
    rax = t218;

    // 0x14250eac2: mov r13, r12
    r13 = v7523;

    // 0x14250eac8: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3680;

    // 0x14250eacc: or eax, ecx
    rax = t219;

    // 0x14250eace: lea ebx, [r12 + rcx]
    rbx = t220;

    // 0x14250ead5: mov r12d, ebx
    r12 = t220;

    // 0x14250eadb: add r14, rsi
    r14 = t221;

    // 0x14250eae2: mov rax, r10
    rax = v7640;

    // 0x14250eae5: sub rax, r13
    rax = v8338;

    // 0x14250eae8: imul rax, rdx
    rax = t222;

    // 0x14250eaec: add rax, r13
    rax = v8348;

    // 0x14250eaf3: mov esi, ecx
    rsi = t223;

    // 0x14250eafa: and esi, eax
    rsi = t224;

    // 0x14250eafc: and ebx, eax
    rbx = t225;

    // 0x14250eb0a: mov rdi, r13
    rdi = v8285;

    // 0x14250eb11: mov rax, rcx
    rax = v8289;

    // 0x14250eb14: shr rax, 0x16
    rax = t226;

    // 0x14250eb18: mov r11d, eax
    r11 = t227;

    // 0x14250eb1b: and r11d, r10d
    r11 = t228;

    // 0x14250eb1e: lea r8d, [rdi + rax]
    r8 = t229;

    // 0x14250eb22: or eax, edi
    rax = t230;

    // 0x14250eb31: seta r9b
    r9 = t231;

    // 0x14250eb35: add r8d, edx
    r8 = t229;

    // 0x14250eb38: mov ebx, r8d
    rbx = t229;

    // 0x14250eb3b: and ebx, r10d
    rbx = t232;

    // 0x14250eb41: sub r8d, r9d
    r8 = t233;

    // 0x14250eb44: and r10d, r8d
    r10 = t234;

    // 0x14250eb47: shl r8, 0x16
    r8 = t235;

    // 0x14250eb4b: or r15, r8
    r15 = v8520;

    // 0x14250eb4e: mov rsi, r13
    rsi = v8285;

    // 0x14250eb55: mov r8, rcx
    r8 = v8289;

    // 0x14250eb58: shr r8, 0x2c
    r8 = t236;

    // 0x14250eb5f: or r14d, r8d
    r14 = t237;

    // 0x14250eb84: mov rdx, qword ptr [rbp - 0x138]
    rdx = v5094;

    // 0x14250eb8b: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5623;

    // 0x14250eb97: seta cl
    rcx = t238;

    // 0x14250eba4: mov rdi, qword ptr [rbp - 0x128]
    rdi = v5350;

    // 0x14250ebab: mov r10, qword ptr [rbp - 0x118]
    r10 = v5914;

    // 0x14250ebb6: add eax, r9d
    rax = t239;

    // 0x14250ebb9: neg eax
    rax = t240;

    // 0x14250ebc2: sete dl
    rdx = t241;

    // 0x14250ebc5: and edx, r9d
    rdx = t242;

    // 0x14250ebc8: or edx, ecx
    rdx = t243;

    // 0x14250ebca: add edx, r14d
    rdx = t244;

    // 0x14250ebcd: add esi, r8d
    rsi = t245;

    // 0x14250ebd0: add esi, r11d
    rsi = t245;

    // 0x14250ebd3: sub esi, edx
    rsi = t246;

    // 0x14250ebdf: and r15, rax
    r15 = t247;

    // 0x14250ebe2: shl rsi, 0x2c
    rsi = t248;

    // 0x14250ebe6: or r15, rsi
    r15 = t249;

    // 0x14250ebe9: mov rax, qword ptr [rbp - 0x150]
    rax = v3615;

    // 0x14250ebf0: mov rsi, rax
    rsi = v8776;

    // 0x14250ebf3: sub rsi, r15
    rsi = t250;

    // 0x14250ebf6: imul rsi, qword ptr [rbp - 0x28]
    rsi = t251;

    // 0x14250ebfb: add rsi, r15
    rsi = t252;

    // 0x14250ec08: imul rdi, rax
    rdi = t253;

    // 0x14250ec0c: mov r15, rax
    r15 = v8776;

    // 0x14250ec0f: sub rdi, rsi
    rdi = t254;

    // 0x14250ec17: mov r10, qword ptr [rbp - 0x78]
    r10 = v3680;

    // 0x14250ec1b: mov ecx, r10d
    rcx = t255;

    // 0x14250ec23: and ecx, edx
    rcx = t256;

    // 0x14250ec25: mov r11d, dword ptr [rbp - 0x34]
    r11 = t220;

    // 0x14250ec29: and r11d, edx
    r11 = t257;

    // 0x14250ec2f: mov rax, r10
    rax = v8820;

    // 0x14250ec32: shr rax, 0x1c
    rax = t258;

    // 0x14250ec36: mov r8d, eax
    r8 = t259;

    // 0x14250ec39: and r8d, edx
    r8 = t260;

    // 0x14250ec42: mov rbx, r13
    rbx = v8285;

    // 0x14250ec49: lea r9d, [rbx + rax]
    r9 = t261;

    // 0x14250ec4d: or eax, ebx
    rax = t262;

    // 0x14250ec5c: seta cl
    rcx = t263;

    // 0x14250ec5f: add r9d, edx
    r9 = t261;

    // 0x14250ec62: mov r11d, r9d
    r11 = t261;

    // 0x14250ec65: and r11d, r14d
    r11 = t264;

    // 0x14250ec6b: sub r9d, ecx
    r9 = t265;

    // 0x14250ec6e: and r14d, r9d
    r14 = t266;

    // 0x14250ec71: shl r9, 0x1c
    r9 = t267;

    // 0x14250ec75: or r12, r9
    r12 = v8971;

    // 0x14250ec7c: shr r10, 0x38
    r10 = t268;

    // 0x14250ec83: or r9b, r10b
    r9 = t269;

    // 0x14250ec89: seta r8b
    r8 = t270;

    // 0x14250eca0: mov r8, qword ptr [rbp - 0x158]
    r8 = v3393;

    // 0x14250eca7: mov r11, qword ptr [rbp - 0x30]
    r11 = v7607;

    // 0x14250ecae: mov r11, qword ptr [rbp - 0x90]
    r11 = v7906;

    // 0x14250ecb9: mov r11, qword ptr [rbp - 0x68]
    r11 = v8319;

    // 0x14250ecc1: mov r11, qword ptr [rbp - 0x98]
    r11 = v8148;

    // 0x14250eccc: mov r11, qword ptr [rbp - 0x40]
    r11 = v8352;

    // 0x14250ecd4: mov r11, qword ptr [rbp - 0xb0]
    r11 = v8219;

    // 0x14250ece2: mov r11, qword ptr [rbp - 0x58]
    r11 = v8266;

    // 0x14250eced: seta bl
    rbx = t271;

    // 0x14250ecf0: add eax, ecx
    rax = t272;

    // 0x14250ecf2: neg eax
    rax = t273;

    // 0x14250ecf9: sete al
    rax = t274;

    // 0x14250ecfc: add r13b, r10b
    r13 = t269;

    // 0x14250ecff: add r13b, dl
    r13 = t269;

    // 0x14250ed02: and cl, al
    rcx = t275;

    // 0x14250ed04: or cl, bl
    rcx = t276;

    // 0x14250ed06: add cl, r9b
    rcx = t277;

    // 0x14250ed09: sub r13b, cl
    r13 = t278;

    // 0x14250ed16: and rax, r12
    rax = t279;

    // 0x14250ed19: movzx ecx, r13b
    rcx = t280;

    // 0x14250ed1d: shl rcx, 0x38
    rcx = t281;

    // 0x14250ed21: sub rax, rsi
    rax = t282;

    // 0x14250ed24: add rax, rcx
    rax = t283;

    // 0x14250ed31: imul rcx, r15
    rcx = t284;

    // 0x14250ed35: sub rcx, rsi
    rcx = t285;

    // 0x14250ed38: lea rdx, [rsi + rdi]
    rdx = v8792;

    // 0x14250ed3c: sub rax, rdi
    rax = v9253;

    // 0x14250ed3f: sub rcx, rdi
    rcx = v9267;

    // 0x14250ed4a: add rdx, rax
    rdx = v9275;

    // 0x14250ed4d: sub rcx, rax
    rcx = v9285;

    // 0x14250ed50: mov r13, qword ptr [rbp - 0x88]
    r13 = v7536;

    // 0x14250ed5b: add rcx, rdx
    rcx = v9297;

    // 0x14250ed6f: mov rax, qword ptr [rbp - 0xe8]
    rax = v3287;

    // 0x14250ed7a: mov rdi, qword ptr [rbp - 0x130]
    rdi = v5804;

    // 0x14250ed81: sub rax, rdi
    rax = t286;

    // 0x14250ed84: mov rdx, rax
    rdx = v9348;

    // 0x14250ed87: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v6290;

    // 0x14250ed8e: imul rdx, rbx
    rdx = t287;

    // 0x14250ed92: add rdi, rdx
    rdi = t288;

    // 0x14250ed95: mov rsi, qword ptr [rbp - 0x160]
    rsi = v4006;

    // 0x14250ed9c: sub rsi, rdi
    rsi = t289;

    // 0x14250ed9f: mov r10, qword ptr [rbp - 0x50]
    r10 = v6507;

    // 0x14250eda3: imul rsi, r10
    rsi = v9374;

    // 0x14250eda7: add rdx, rsi
    rdx = t290;

    // 0x14250edaa: sub rax, rdx
    rax = t291;

    // 0x14250edad: sub rcx, rdi
    rcx = t292;

    // 0x14250edb0: lea rdx, [rdi + rsi]
    rdx = t293;

    // 0x14250edb4: sub rcx, rsi
    rcx = t294;

    // 0x14250edb7: mov rsi, rax
    rsi = v9396;

    // 0x14250edba: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6681;

    // 0x14250edbe: imul rsi, rdi
    rsi = t295;

    // 0x14250edc2: add rdx, rsi
    rdx = t296;

    // 0x14250edc5: sub rcx, rsi
    rcx = t297;

    // 0x14250edc8: sub rax, rsi
    rax = t298;

    // 0x14250edcb: mov r11, qword ptr [rbp - 0x10]
    r11 = v7845;

    // 0x14250edd3: add rdx, rcx
    rdx = v9430;

    // 0x14250edd6: sub rax, rcx
    rax = v9446;

    // 0x14250edde: add rax, rdx
    rax = v9460;

    // 0x14250ede8: mov r12, r8
    r12 = v9057;

    // 0x14250edeb: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3628;

    // 0x14250edf2: mov rax, qword ptr [rbp - 0xf8]
    rax = v4129;

    // 0x14250edf9: sub rcx, rax
    rcx = v9501;

    // 0x14250edfc: imul rcx, qword ptr [rbp - 0x28]
    rcx = t299;

    // 0x14250ee01: mov r15, qword ptr [rbp - 0xa0]
    r15 = v4306;

    // 0x14250ee08: sub r15, rax
    r15 = v9517;

    // 0x14250ee0b: add rax, rcx
    rax = v9513;

    // 0x14250ee0e: sub r15, rcx
    r15 = t300;

    // 0x14250ee11: mov rsi, qword ptr [rbp - 0x20]
    rsi = v8636;

    // 0x14250ee15: mov rcx, rsi
    rcx = v9543;

    // 0x14250ee18: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v6173;

    // 0x14250ee1f: mov r8, qword ptr [rbp - 0xc0]
    r8 = v3524;

    // 0x14250ee26: add r8, rdx
    r8 = t301;

    // 0x14250ee2d: mov rdx, rsi
    rdx = v9543;

    // 0x14250ee30: sub rdx, r8
    rdx = t302;

    // 0x14250ee3d: add rsi, rdx
    rsi = t303;

    // 0x14250ee40: mov rdx, rdi
    rdx = v9424;

    // 0x14250ee43: mov r8, rdi
    r8 = v9424;

    // 0x14250ee46: or r8, r11
    r8 = v9592;

    // 0x14250ee57: imul r9, rbx
    r9 = t304;

    // 0x14250ee65: add rdi, r9
    rdi = t305;

    // 0x14250ee68: imul rdi, r10
    rdi = v9613;

    // 0x14250ee6c: sub r9, rdi
    r9 = t306;

    // 0x14250ee6f: imul rdx, r9
    rdx = t307;

    // 0x14250ee77: sub r9, rdx
    r9 = t308;

    // 0x14250ee84: add r10, r9
    r10 = t309;

    // 0x14250ee8b: mov r14, qword ptr [rbp - 0xc8]
    r14 = v7510;

    // 0x14250ee92: or r11, r14
    r11 = v9670;

    // 0x14250ee95: or r11, r13
    r11 = v9313;

    // 0x14250ee9c: add r11, rax
    r11 = v9527;

    // 0x14250ee9f: mov rdx, r12
    rdx = v9499;

    // 0x14250eeaa: mov rax, qword ptr [rbp - 0xa8]
    rax = v3654;

    // 0x14250eeb1: mov r11, qword ptr [rbp - 0x168]
    r11 = v3923;

    // 0x14250eeb8: sub rax, r11
    rax = t310;

    // 0x14250eebb: mov r15, qword ptr [rbp - 0x48]
    r15 = v8196;

    // 0x14250eebf: imul rax, r15
    rax = t311;

    // 0x14250eec3: add rax, r11
    rax = t312;

    // 0x14250eece: mov rax, qword ptr [rbp - 0xf0]
    rax = v3667;

    // 0x14250eed5: mov r11, qword ptr [rbp - 0x178]
    r11 = v3908;

    // 0x14250eedc: sub rax, r11
    rax = t313;

    // 0x14250eedf: imul rax, r15
    rax = t314;

    // 0x14250eee3: add rax, r11
    rax = t315;

    // 0x14250eeee: mov rax, qword ptr [rbp - 0x78]
    rax = v3680;

    // 0x14250eef2: mov r11, qword ptr [rbp - 0x170]
    r11 = v3938;

    // 0x14250eef9: sub rax, r11
    rax = t316;

    // 0x14250eefc: imul rax, r15
    rax = t317;

    // 0x14250ef00: add rax, r11
    rax = t318;

    // 0x14250ef0b: mov r15, qword ptr [rbp - 0x100]
    r15 = v3641;

    // 0x14250ef12: mov r12, qword ptr [rbp - 0x180]
    r12 = v3693;

    // 0x14250ef19: sub r12, r15
    r12 = t319;

    // 0x14250ef1c: mov rax, r12
    rax = v9822;

    // 0x14250ef1f: imul rax, rbx
    rax = t320;

    // 0x14250ef23: add r15, rax
    r15 = t321;

    // 0x14250ef26: sub rcx, r15
    rcx = t322;

    // 0x14250ef29: mov r11, rcx
    r11 = v9844;

    // 0x14250ef2c: imul r11, qword ptr [rbp - 0x50]
    r11 = v9852;

    // 0x14250ef31: sub r12, rax
    r12 = t323;

    // 0x14250ef34: add r15, r11
    r15 = t324;

    // 0x14250ef37: sub r12, r11
    r12 = t325;

    // 0x14250ef3a: sub rcx, r11
    rcx = t326;

    // 0x14250ef3d: imul r8, r12
    r8 = t327;

    // 0x14250ef41: add r15, r8
    r15 = t328;

    // 0x14250ef44: sub rcx, r8
    rcx = t329;

    // 0x14250ef47: sub r12, r8
    r12 = t330;

    // 0x14250ef4e: add r15, rcx
    r15 = v9894;

    // 0x14250ef51: sub r12, rcx
    r12 = v9910;

    // 0x14250ef58: add r12, r15
    r12 = v9922;

    // 0x14250ef62: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v6173;

    // 0x14250ef69: add rcx, rsi
    rcx = v9961;

    // 0x14250ef76: sub rax, rcx
    rax = t331;

    // 0x14250ef79: add rsi, qword ptr [rbp - 0x40]
    rsi = v9551;

    // 0x14250ef87: add rcx, rsi
    rcx = t332;

    // 0x14250ef8e: add rcx, rax
    rcx = v9991;

    // 0x14250ef91: mov r12, rdx
    r12 = v9698;

    // 0x14250efc7: add rax, qword ptr [rbp - 0x120]
    rax = t333;

    // 0x14250efd6: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3524;

    // 0x14250efdd: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3602;

    // 0x14250eff4: add rcx, rax
    rcx = v10082;

    // 0x14250f009: imul rax, rbx
    rax = t334;

    // 0x14250f00d: sub r9, r10
    r9 = v9648;

    // 0x14250f01a: add rcx, r9
    rcx = t335;

    // 0x14250f021: sub r9, rcx
    r9 = v10115;

    // 0x14250f02e: add rdx, r9
    rdx = t336;

    // 0x14250f035: add rax, rsi
    rax = t337;

    // 0x14250f038: add rax, rdi
    rax = t338;

    // 0x14250f03b: add rax, qword ptr [rbp - 0x18]
    rax = t339;

    // 0x14250f03f: add rax, r10
    rax = v10175;

    // 0x14250f042: add rax, rcx
    rax = v10183;

    // 0x14250f045: add rax, rdx
    rax = v10191;

    // 0x14250f052: add rcx, rax
    rcx = t340;

    // 0x14250f055: add rcx, qword ptr [rbp - 0x30]
    rcx = t341;

    // 0x14250f060: pop rbp
    rbp = v2057;

    // 0x1403c683e: mov rsp, r12
    rsp = v10011;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9072;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9085;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v9098;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v9111;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v9124;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9319;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9480;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v9690;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9729;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9764;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9799;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9942;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v10257;

    // 0x14014ff7b: mov rax, rcx
    rax = v10251;

    // 0x14014ff88: mov r10, rsi
    r10 = v10385;

    // 0x14014ff8b: imul r10, r8
    r10 = t342;

    // 0x14014ff8f: mov rbx, r10
    rbx = v10393;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t343;

    // 0x14014ff96: mov rcx, r10
    rcx = v10393;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t344;

    // 0x14014ff9d: shr rbx, cl
    rbx = t345;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v10307;

    // 0x14014ffa3: xor rbx, r10
    rbx = t346;

    // 0x14014ffa6: imul rbx, r8
    rbx = t347;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t348;

    // 0x14014ffad: shl rax, 0x30
    rax = t349;

    // 0x14014ffb1: or rax, r9
    rax = t350;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t351;

    // 0x14014ffc9: neg rcx
    rcx = t352;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t353;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t354;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t355;

    // 0x14014fff8: imul rdx, rbx
    rdx = t356;

    // 0x140150003: sub r9, rdx
    r9 = t357;

    // 0x140150006: mov rdx, rax
    rdx = v10449;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t358;
    *(uint8_t*)0x7fff001fee4e = t359;
    *(uint8_t*)0x7fff001fee4d = t360;
    *(uint8_t*)0x7fff001fee4c = t361;
    *(uint8_t*)0x7fff001fee4b = t362;
    *(uint8_t*)0x7fff001fee4a = t363;
    *(uint8_t*)0x7fff001fee49 = t364;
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
    *(uint8_t*)0x7fff001fee77 = t365;
    *(uint8_t*)0x7fff001fee76 = t366;
    *(uint8_t*)0x7fff001fee75 = t367;
    *(uint8_t*)0x7fff001fee74 = t368;
    *(uint8_t*)0x7fff001fee73 = t369;
    *(uint8_t*)0x7fff001fee72 = t370;
    *(uint8_t*)0x7fff001fee71 = t371;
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
    *(uint8_t*)0x7fff001fee97 = t372;
    *(uint8_t*)0x7fff001fee96 = t373;
    *(uint8_t*)0x7fff001fee95 = t374;
    *(uint8_t*)0x7fff001fee94 = t375;
    *(uint8_t*)0x7fff001fee93 = t376;
    *(uint8_t*)0x7fff001fee92 = t377;
    *(uint8_t*)0x7fff001fee91 = t378;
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
    *(uint8_t*)0x7fff001feecf = t379;
    *(uint8_t*)0x7fff001feece = t380;
    *(uint8_t*)0x7fff001feecd = t381;
    *(uint8_t*)0x7fff001feecc = t382;
    *(uint8_t*)0x7fff001feecb = t383;
    *(uint8_t*)0x7fff001feeca = t384;
    *(uint8_t*)0x7fff001feec9 = t385;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t386;
    *(uint8_t*)0x7fff001fee26 = t387;
    *(uint8_t*)0x7fff001fee25 = t388;
    *(uint8_t*)0x7fff001fee24 = t389;
    *(uint8_t*)0x7fff001fee23 = t390;
    *(uint8_t*)0x7fff001fee22 = t391;
    *(uint8_t*)0x7fff001fee21 = t392;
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
    *(uint8_t*)0x7fff001fef2f = t393;
    *(uint8_t*)0x7fff001fef2e = t394;
    *(uint8_t*)0x7fff001fef2d = t395;
    *(uint8_t*)0x7fff001fef2c = t396;
    *(uint8_t*)0x7fff001fef2b = t397;
    *(uint8_t*)0x7fff001fef2a = t398;
    *(uint8_t*)0x7fff001fef29 = t399;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t400;
    *(uint8_t*)0x7fff001fef3e = t401;
    *(uint8_t*)0x7fff001fef3d = t402;
    *(uint8_t*)0x7fff001fef3c = t403;
    *(uint8_t*)0x7fff001fef3b = t404;
    *(uint8_t*)0x7fff001fef3a = t405;
    *(uint8_t*)0x7fff001fef39 = t406;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t407;
    *(uint8_t*)0x7fff001fef46 = t408;
    *(uint8_t*)0x7fff001fef45 = t409;
    *(uint8_t*)0x7fff001fef44 = t410;
    *(uint8_t*)0x7fff001fef43 = t411;
    *(uint8_t*)0x7fff001fef42 = t412;
    *(uint8_t*)0x7fff001fef41 = t413;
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
    *(uint8_t*)0x7fff001fef67 = t414;
    *(uint8_t*)0x7fff001fef66 = t415;
    *(uint8_t*)0x7fff001fef65 = t416;
    *(uint8_t*)0x7fff001fef64 = t417;
    *(uint8_t*)0x7fff001fef63 = t418;
    *(uint8_t*)0x7fff001fef62 = t419;
    *(uint8_t*)0x7fff001fef61 = t420;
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
    *(uint8_t*)0x7fff001fef97 = t421;
    *(uint8_t*)0x7fff001fef96 = t422;
    *(uint8_t*)0x7fff001fef95 = t423;
    *(uint8_t*)0x7fff001fef94 = t424;
    *(uint8_t*)0x7fff001fef93 = t425;
    *(uint8_t*)0x7fff001fef92 = t426;
    *(uint8_t*)0x7fff001fef91 = t427;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t428;
    *(uint8_t*)0x7fff001fef9e = t429;
    *(uint8_t*)0x7fff001fef9d = t430;
    *(uint8_t*)0x7fff001fef9c = t431;
    *(uint8_t*)0x7fff001fef9b = t432;
    *(uint8_t*)0x7fff001fef9a = t433;
    *(uint8_t*)0x7fff001fef99 = t434;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t435;
    *(uint8_t*)0x7fff001fefb6 = t436;
    *(uint8_t*)0x7fff001fefb5 = t437;
    *(uint8_t*)0x7fff001fefb4 = t438;
    *(uint8_t*)0x7fff001fefb3 = t439;
    *(uint8_t*)0x7fff001fefb2 = t440;
    *(uint8_t*)0x7fff001fefb1 = t441;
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

    // 0x1403e9c43: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141462da6: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141462db7: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14250d937: push rbp
    *(uint8_t*)0x7fff001fee37 = t414;
    *(uint8_t*)0x7fff001fee36 = t415;
    *(uint8_t*)0x7fff001fee35 = t416;
    *(uint8_t*)0x7fff001fee34 = t417;
    *(uint8_t*)0x7fff001fee33 = t418;
    *(uint8_t*)0x7fff001fee32 = t419;
    *(uint8_t*)0x7fff001fee31 = t420;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14250d960: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v2792;

    // 0x14250d967: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v2798;

    // 0x14250d982: cmp r10, rax
    *(bytes<0>*)<sym> = 0xbc9109abc7ce0511;

    // 0x14250d998: cmp r10, rax
    *(bytes<0>*)<sym> = 0xbc9109abc7ce0512;

    // 0x14250d9a1: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2866;

    // 0x14250d9b1: cmp r10, rax
    *(bytes<0>*)<sym> = 0xf59208b4162fd708;

    // 0x14250d9b7: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v2898;

    // 0x14250d9c5: cmp r10, rax
    *(bytes<0>*)<sym> = 0xf59208b4162fd707;

    // 0x14250d9fb: mov ecx, esi
    *(bytes<0>*)<sym> = t442;

    // 0x14250da27: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3008;

    // 0x14250da55: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v3068;

    // 0x14250dade: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x96;
    *(uint8_t*)0x7fff001fedc6 = 0xe4;
    *(uint8_t*)0x7fff001fedc5 = 0x47;
    *(uint8_t*)0x7fff001fedc4 = 0x6a;
    *(uint8_t*)0x7fff001fedc3 = 0x1d;
    *(uint8_t*)0x7fff001fedc2 = 0xd3;
    *(uint8_t*)0x7fff001fedc1 = 0x71;
    *(uint64_t*)0x7fff001fedc0 = v2794;

    // 0x14250dae2: cmp r10, rax
    *(bytes<0>*)<sym> = 0xd48c4ca36329e99;

    // 0x14250dae5: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x14250daf5: cmp r10, rax
    *(bytes<0>*)<sym> = 0xd48c4ca36329e9a;

    // 0x14250dafb: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3274;

    // 0x14250db0d: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3287;

    // 0x14250db9d: mov dword ptr [rbp - 0x50], edi
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x14250dbb0: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14250dbb6: mov qword ptr [rbp - 0x158], r10
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x7f;
    *(uint8_t*)0x7fff001fecdc = 0xff;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x1f;
    *(uint8_t*)0x7fff001fecd9 = 0xee;
    *(uint64_t*)0x7fff001fecd8 = v3393;

    // 0x14250dbc0: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0xc9;
    *(uint8_t*)0x7fff001fed76 = 0xb;
    *(uint8_t*)0x7fff001fed75 = 0xf;
    *(uint8_t*)0x7fff001fed74 = 0x2c;
    *(uint8_t*)0x7fff001fed73 = 0x14;
    *(uint8_t*)0x7fff001fed72 = 0x59;
    *(uint8_t*)0x7fff001fed71 = 0x11;
    *(uint64_t*)0x7fff001fed70 = v3524;

    // 0x14250dbcb: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = t443;
    *(uint8_t*)0x7fff001feda6 = t444;
    *(uint8_t*)0x7fff001feda5 = t445;
    *(uint8_t*)0x7fff001feda4 = t446;
    *(uint8_t*)0x7fff001feda3 = t447;
    *(uint8_t*)0x7fff001feda2 = t448;
    *(uint8_t*)0x7fff001feda1 = t449;
    *(uint64_t*)0x7fff001feda0 = v3537;

    // 0x14250dbd6: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = t450;
    *(uint8_t*)0x7fff001fedd6 = t451;
    *(uint8_t*)0x7fff001fedd5 = t452;
    *(uint8_t*)0x7fff001fedd4 = t453;
    *(uint8_t*)0x7fff001fedd3 = t454;
    *(uint8_t*)0x7fff001fedd2 = t455;
    *(uint8_t*)0x7fff001fedd1 = t456;
    *(uint64_t*)0x7fff001fedd0 = v3550;

    // 0x14250dbde: mov qword ptr [rbp - 0x148], r9
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x60;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x4;
    *(uint64_t*)0x7fff001fece8 = v3563;

    // 0x14250dbe9: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t457;
    *(uint8_t*)0x7fff001fedf6 = t458;
    *(uint8_t*)0x7fff001fedf5 = t459;
    *(uint8_t*)0x7fff001fedf4 = t460;
    *(uint8_t*)0x7fff001fedf3 = t461;
    *(uint8_t*)0x7fff001fedf2 = t462;
    *(uint8_t*)0x7fff001fedf1 = t463;
    *(uint64_t*)0x7fff001fedf0 = v3576;

    // 0x14250dbf4: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = t464;
    *(uint8_t*)0x7fff001fed86 = t465;
    *(uint8_t*)0x7fff001fed85 = t466;
    *(uint8_t*)0x7fff001fed84 = t467;
    *(uint8_t*)0x7fff001fed83 = t468;
    *(uint8_t*)0x7fff001fed82 = t469;
    *(uint8_t*)0x7fff001fed81 = t470;
    *(uint64_t*)0x7fff001fed80 = v3589;

    // 0x14250dc02: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x40;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x3d;
    *(uint64_t*)0x7fff001fed78 = v3602;

    // 0x14250dc10: mov qword ptr [rbp - 0x150], r9
    *(uint8_t*)0x7fff001fece7 = t471;
    *(uint8_t*)0x7fff001fece6 = t472;
    *(uint8_t*)0x7fff001fece5 = t473;
    *(uint8_t*)0x7fff001fece4 = t474;
    *(uint8_t*)0x7fff001fece3 = t475;
    *(uint8_t*)0x7fff001fece2 = t476;
    *(uint8_t*)0x7fff001fece1 = t477;
    *(uint64_t*)0x7fff001fece0 = v3615;

    // 0x14250dc1e: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = t478;
    *(uint8_t*)0x7fff001fed56 = t479;
    *(uint8_t*)0x7fff001fed55 = t480;
    *(uint8_t*)0x7fff001fed54 = t481;
    *(uint8_t*)0x7fff001fed53 = t482;
    *(uint8_t*)0x7fff001fed52 = t483;
    *(uint8_t*)0x7fff001fed51 = t484;
    *(uint64_t*)0x7fff001fed50 = v3628;

    // 0x14250dc2c: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = t485;
    *(uint8_t*)0x7fff001fed36 = t486;
    *(uint8_t*)0x7fff001fed35 = t487;
    *(uint8_t*)0x7fff001fed34 = t488;
    *(uint8_t*)0x7fff001fed33 = t489;
    *(uint8_t*)0x7fff001fed32 = t490;
    *(uint8_t*)0x7fff001fed31 = t491;
    *(uint64_t*)0x7fff001fed30 = v3641;

    // 0x14250dc3a: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = t492;
    *(uint8_t*)0x7fff001fed8e = t493;
    *(uint8_t*)0x7fff001fed8d = t494;
    *(uint8_t*)0x7fff001fed8c = t495;
    *(uint8_t*)0x7fff001fed8b = t496;
    *(uint8_t*)0x7fff001fed8a = t497;
    *(uint8_t*)0x7fff001fed89 = t498;
    *(uint64_t*)0x7fff001fed88 = v3654;

    // 0x14250dc48: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = t499;
    *(uint8_t*)0x7fff001fed46 = t500;
    *(uint8_t*)0x7fff001fed45 = t501;
    *(uint8_t*)0x7fff001fed44 = t502;
    *(uint8_t*)0x7fff001fed43 = t503;
    *(uint8_t*)0x7fff001fed42 = t504;
    *(uint8_t*)0x7fff001fed41 = t505;
    *(uint64_t*)0x7fff001fed40 = v3667;

    // 0x14250dc56: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = t506;
    *(uint8_t*)0x7fff001fedbe = t507;
    *(uint8_t*)0x7fff001fedbd = t508;
    *(uint8_t*)0x7fff001fedbc = t509;
    *(uint8_t*)0x7fff001fedbb = t510;
    *(uint8_t*)0x7fff001fedba = t511;
    *(uint8_t*)0x7fff001fedb9 = t512;
    *(uint64_t*)0x7fff001fedb8 = v3680;

    // 0x14250dc61: mov qword ptr [rbp - 0x180], r9
    *(uint8_t*)0x7fff001fecb7 = t513;
    *(uint8_t*)0x7fff001fecb6 = t514;
    *(uint8_t*)0x7fff001fecb5 = t515;
    *(uint8_t*)0x7fff001fecb4 = t516;
    *(uint8_t*)0x7fff001fecb3 = t517;
    *(uint8_t*)0x7fff001fecb2 = t518;
    *(uint8_t*)0x7fff001fecb1 = t519;
    *(uint64_t*)0x7fff001fecb0 = v3693;

    // 0x14250dc76: mov qword ptr [r10 + rbx], r9
    *(uint8_t*)0x7fff001fedb7 = 0xd3;
    *(uint8_t*)0x7fff001fedb6 = 0x90;
    *(uint8_t*)0x7fff001fedb5 = 0x71;
    *(uint8_t*)0x7fff001fedb4 = 0x25;
    *(uint8_t*)0x7fff001fedb3 = 0x9;
    *(uint8_t*)0x7fff001fedb2 = 0x75;
    *(uint8_t*)0x7fff001fedb1 = 0xc;
    *(uint64_t*)0x7fff001fedb0 = v3708;

    // 0x14250dc7a: cmp edx, r12d
    *(bytes<0>*)<sym> = 0x365797;

    // 0x14250dcbd: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14250dcca: test edi, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14250dcdb: cmp ecx, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = 0x17b469;

    // 0x14250dcf0: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0xd3;
    *(uint8_t*)0x7fff001fecbe = 0x90;
    *(uint8_t*)0x7fff001fecbd = 0x71;
    *(uint8_t*)0x7fff001fecbc = 0x25;
    *(uint8_t*)0x7fff001fecbb = 0x9;
    *(uint8_t*)0x7fff001fecba = 0x75;
    *(uint8_t*)0x7fff001fecb9 = 0xc;
    *(uint64_t*)0x7fff001fecb8 = v3908;

    // 0x14250dd05: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0xd3;
    *(uint8_t*)0x7fff001fecce = 0x90;
    *(uint8_t*)0x7fff001feccd = 0x71;
    *(uint8_t*)0x7fff001feccc = 0x25;
    *(uint8_t*)0x7fff001feccb = 0x9;
    *(uint8_t*)0x7fff001fecca = 0x75;
    *(uint8_t*)0x7fff001fecc9 = 0xc;
    *(uint64_t*)0x7fff001fecc8 = v3923;

    // 0x14250dd1a: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0xd3;
    *(uint8_t*)0x7fff001fecc6 = 0x90;
    *(uint8_t*)0x7fff001fecc5 = 0x71;
    *(uint8_t*)0x7fff001fecc4 = 0x25;
    *(uint8_t*)0x7fff001fecc3 = 0x9;
    *(uint8_t*)0x7fff001fecc2 = 0x75;
    *(uint8_t*)0x7fff001fecc1 = 0xc;
    *(uint64_t*)0x7fff001fecc0 = v3938;

    // 0x14250dd2f: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0xd3;
    *(uint8_t*)0x7fff001fecf6 = 0x90;
    *(uint8_t*)0x7fff001fecf5 = 0x71;
    *(uint8_t*)0x7fff001fecf4 = 0x25;
    *(uint8_t*)0x7fff001fecf3 = 0x9;
    *(uint8_t*)0x7fff001fecf2 = 0x75;
    *(uint8_t*)0x7fff001fecf1 = 0xc;
    *(uint64_t*)0x7fff001fecf0 = v3953;

    // 0x14250dd55: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = 0xad;
    *(uint8_t*)0x7fff001fecd6 = 0xb2;
    *(uint8_t*)0x7fff001fecd5 = 0x35;
    *(uint8_t*)0x7fff001fecd4 = 0xed;
    *(uint8_t*)0x7fff001fecd3 = 0x1a;
    *(uint8_t*)0x7fff001fecd2 = 0x76;
    *(uint8_t*)0x7fff001fecd1 = 0x57;
    *(uint64_t*)0x7fff001fecd0 = v4006;

    // 0x14250ddbe: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4129;

    // 0x14250de00: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v4071;

    // 0x14250dfbd: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v4700;

    // 0x14250dfdf: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4306;

    // 0x14250dff1: cmp r11d, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x14250dffc: test r10d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14250e062: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v4946;

    // 0x14250e0e4: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint8_t*)0x7fff001fecfb = 0x40;
    *(uint8_t*)0x7fff001fecfa = 0x33;
    *(uint8_t*)0x7fff001fecf9 = 0x7a;
    *(uint64_t*)0x7fff001fecf8 = v5094;

    // 0x14250e102: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4944;

    // 0x14250e10c: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v5148;

    // 0x14250e1b7: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0xcd;
    *(uint8_t*)0x7fff001fed0e = 0x81;
    *(uint8_t*)0x7fff001fed0d = 0x3a;
    *(uint8_t*)0x7fff001fed0c = 0x98;
    *(uint8_t*)0x7fff001fed0b = 0x1;
    *(uint8_t*)0x7fff001fed0a = 0x8b;
    *(uint8_t*)0x7fff001fed09 = 0xfc;
    *(uint64_t*)0x7fff001fed08 = v5350;

    // 0x14250e282: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v5606;

    // 0x14250e28e: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5623;

    // 0x14250e2b2: cmp r11, rbx
    *(bytes<0>*)<sym> = v5442;

    // 0x14250e2b9: cmp rsi, rbx
    *(bytes<0>*)<sym> = v5501;

    // 0x14250e2d4: cmp r8, r9
    *(bytes<0>*)<sym> = v5647;

    // 0x14250e2d7: adc r14d, ecx
    *(bytes<0>*)<sym> = t520;

    // 0x14250e2e0: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14250e315: mov qword ptr [rbp - 0x130], r14
    *(uint8_t*)0x7fff001fed07 = t521;
    *(uint8_t*)0x7fff001fed06 = t522;
    *(uint8_t*)0x7fff001fed05 = t523;
    *(uint8_t*)0x7fff001fed04 = t524;
    *(uint8_t*)0x7fff001fed03 = t525;
    *(uint8_t*)0x7fff001fed02 = t526;
    *(uint8_t*)0x7fff001fed01 = t527;
    *(uint64_t*)0x7fff001fed00 = v5804;

    // 0x14250e351: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t528;
    *(uint8_t*)0x7fff001fed1e = t529;
    *(uint8_t*)0x7fff001fed1d = t530;
    *(uint8_t*)0x7fff001fed1c = t531;
    *(uint8_t*)0x7fff001fed1b = t532;
    *(uint8_t*)0x7fff001fed1a = t533;
    *(uint8_t*)0x7fff001fed19 = t534;
    *(uint64_t*)0x7fff001fed18 = v5914;

    // 0x14250e432: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = t535;
    *(uint8_t*)0x7fff001fed5e = t536;
    *(uint8_t*)0x7fff001fed5d = t537;
    *(uint8_t*)0x7fff001fed5c = t538;
    *(uint8_t*)0x7fff001fed5b = t539;
    *(uint8_t*)0x7fff001fed5a = t540;
    *(uint8_t*)0x7fff001fed59 = t541;
    *(uint64_t*)0x7fff001fed58 = v6173;

    // 0x14250e488: cmp r9, rcx
    *(bytes<0>*)<sym> = t542;

    // 0x14250e493: and ecx, esi
    *(bytes<0>*)<sym> = t543;

    // 0x14250e498: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t544;
    *(uint8_t*)0x7fff001fed66 = t545;
    *(uint8_t*)0x7fff001fed65 = t546;
    *(uint8_t*)0x7fff001fed64 = t547;
    *(uint8_t*)0x7fff001fed63 = t548;
    *(uint8_t*)0x7fff001fed62 = t549;
    *(uint8_t*)0x7fff001fed61 = t550;
    *(uint64_t*)0x7fff001fed60 = v6290;

    // 0x14250e557: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6507;

    // 0x14250e5b3: cmp r9, rcx
    *(bytes<0>*)<sym> = t551;

    // 0x14250e5bd: movzx edi, r8b
    *(bytes<0>*)<sym> = t552;
    *(bytes<0>*)<sym> = t553;

    // 0x14250e5e6: and r11d, edi
    *(bytes<0>*)<sym> = t554;

    // 0x14250e5e9: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = t555;
    *(uint8_t*)0x7fff001fee1e = t556;
    *(uint8_t*)0x7fff001fee1d = t557;
    *(uint8_t*)0x7fff001fee1c = t558;
    *(uint8_t*)0x7fff001fee1b = t559;
    *(uint8_t*)0x7fff001fee1a = t560;
    *(uint8_t*)0x7fff001fee19 = t561;
    *(uint64_t*)0x7fff001fee18 = v6681;

    // 0x14250e704: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x4;

    // 0x14250e722: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v7054;

    // 0x14250e734: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = t562;
    *(uint8_t*)0x7fff001fee2e = t562;

    // 0x14250e76a: mov qword ptr [rbp - 0x120], r11
    *(uint8_t*)0x7fff001fed17 = t563;
    *(uint8_t*)0x7fff001fed16 = t564;
    *(uint8_t*)0x7fff001fed15 = t565;
    *(uint8_t*)0x7fff001fed14 = t566;
    *(uint8_t*)0x7fff001fed13 = t567;
    *(uint8_t*)0x7fff001fed12 = t568;
    *(uint8_t*)0x7fff001fed11 = t569;
    *(uint64_t*)0x7fff001fed10 = v7149;

    // 0x14250e874: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v7131;

    // 0x14250e8fc: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t570;
    *(uint8_t*)0x7fff001fee06 = t571;
    *(uint8_t*)0x7fff001fee05 = t572;
    *(uint8_t*)0x7fff001fee04 = t573;
    *(uint8_t*)0x7fff001fee03 = t574;
    *(uint8_t*)0x7fff001fee02 = t575;
    *(uint8_t*)0x7fff001fee01 = t576;
    *(uint64_t*)0x7fff001fee00 = v7607;

    // 0x14250e9a5: mov qword ptr [rbp - 0xc8], r15
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v7510;

    // 0x14250e9bd: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t577;
    *(uint8_t*)0x7fff001feda6 = t578;
    *(uint8_t*)0x7fff001feda5 = t579;
    *(uint8_t*)0x7fff001feda4 = t580;
    *(uint8_t*)0x7fff001feda3 = t581;
    *(uint8_t*)0x7fff001feda2 = t582;
    *(uint8_t*)0x7fff001feda1 = t583;
    *(uint64_t*)0x7fff001feda0 = v7906;

    // 0x14250e9da: or r11d, eax
    *(bytes<0>*)<sym> = t584;

    // 0x14250e9e3: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7845;

    // 0x14250e9ea: and r11d, ecx
    *(bytes<0>*)<sym> = t585;

    // 0x14250e9fb: and r11d, 1
    *(bytes<0>*)<sym> = t586;

    // 0x14250ea02: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7536;

    // 0x14250ea38: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = t587;
    *(uint8_t*)0x7fff001fee0e = t588;
    *(uint8_t*)0x7fff001fee0d = t589;
    *(uint8_t*)0x7fff001fee0c = t590;
    *(uint8_t*)0x7fff001fee0b = t559;
    *(uint8_t*)0x7fff001fee0a = t560;
    *(uint8_t*)0x7fff001fee09 = t561;
    *(uint64_t*)0x7fff001fee08 = v8058;

    // 0x14250ea61: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v8126;

    // 0x14250ea68: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t591;
    *(uint8_t*)0x7fff001fed9e = t592;
    *(uint8_t*)0x7fff001fed9d = t593;
    *(uint8_t*)0x7fff001fed9c = t594;
    *(uint8_t*)0x7fff001fed9b = t595;
    *(uint8_t*)0x7fff001fed9a = t596;
    *(uint8_t*)0x7fff001fed99 = t597;
    *(uint64_t*)0x7fff001fed98 = v8148;

    // 0x14250ea7b: movzx edx, cl
    *(bytes<0>*)<sym> = t598;
    *(bytes<0>*)<sym> = t599;

    // 0x14250ea99: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t600;
    *(uint8_t*)0x7fff001fed86 = t601;
    *(uint8_t*)0x7fff001fed85 = t602;
    *(uint8_t*)0x7fff001fed84 = t603;
    *(uint8_t*)0x7fff001fed83 = t604;
    *(uint8_t*)0x7fff001fed82 = t605;
    *(uint8_t*)0x7fff001fed81 = t606;
    *(uint64_t*)0x7fff001fed80 = v8219;

    // 0x14250eab6: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t607;
    *(uint8_t*)0x7fff001fedee = t608;
    *(uint8_t*)0x7fff001feded = t609;
    *(uint8_t*)0x7fff001fedec = t610;
    *(uint8_t*)0x7fff001fedeb = t611;
    *(uint8_t*)0x7fff001fedea = t612;
    *(uint8_t*)0x7fff001fede9 = t613;
    *(uint64_t*)0x7fff001fede8 = v8196;

    // 0x14250eabe: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t614;
    *(uint8_t*)0x7fff001fedde = t615;
    *(uint8_t*)0x7fff001feddd = t616;
    *(uint8_t*)0x7fff001feddc = t617;
    *(uint8_t*)0x7fff001feddb = t618;
    *(uint8_t*)0x7fff001fedda = t619;
    *(uint8_t*)0x7fff001fedd9 = t620;
    *(uint64_t*)0x7fff001fedd8 = v8266;

    // 0x14250eacc: or eax, ecx
    *(bytes<0>*)<sym> = t621;

    // 0x14250eace: lea ebx, [r12 + rcx]
    *(bytes<0>*)<sym> = t621;

    // 0x14250ead2: mov dword ptr [rbp - 0x34], ebx
    *(uint8_t*)0x7fff001fedff = t622;
    *(uint8_t*)0x7fff001fedfe = t623;
    *(uint8_t*)0x7fff001fedfd = t624;
    *(uint8_t*)0x7fff001fedfc = t625;
    *(uint32_t*)0x7fff001fedfc = v8299;

    // 0x14250eade: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = t626;
    *(uint8_t*)0x7fff001fedce = t627;
    *(uint8_t*)0x7fff001fedcd = t628;
    *(uint8_t*)0x7fff001fedcc = t629;
    *(uint8_t*)0x7fff001fedcb = t630;
    *(uint8_t*)0x7fff001fedca = t631;
    *(uint8_t*)0x7fff001fedc9 = t632;
    *(uint64_t*)0x7fff001fedc8 = v8319;

    // 0x14250eaef: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t633;
    *(uint8_t*)0x7fff001fedf6 = t634;
    *(uint8_t*)0x7fff001fedf5 = t635;
    *(uint8_t*)0x7fff001fedf4 = t636;
    *(uint8_t*)0x7fff001fedf3 = t637;
    *(uint8_t*)0x7fff001fedf2 = t638;
    *(uint8_t*)0x7fff001fedf1 = t639;
    *(uint64_t*)0x7fff001fedf0 = v8352;

    // 0x14250eaf3: mov esi, ecx
    *(bytes<0>*)<sym> = t621;

    // 0x14250eafa: and esi, eax
    *(bytes<0>*)<sym> = t640;

    // 0x14250eafc: and ebx, eax
    *(bytes<0>*)<sym> = t641;

    // 0x14250eb18: mov r11d, eax
    *(bytes<0>*)<sym> = t642;

    // 0x14250eb1b: and r11d, r10d
    *(bytes<0>*)<sym> = t643;

    // 0x14250eb1e: lea r8d, [rdi + rax]
    *(bytes<0>*)<sym> = t642;

    // 0x14250eb22: or eax, edi
    *(bytes<0>*)<sym> = t642;

    // 0x14250eb26: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14250eb2e: cmp r15d, ebx
    *(bytes<0>*)<sym> = t644;

    // 0x14250eb3b: and ebx, r10d
    *(bytes<0>*)<sym> = t645;

    // 0x14250eb41: sub r8d, r9d
    *(bytes<0>*)<sym> = t646;

    // 0x14250eb44: and r10d, r8d
    *(bytes<0>*)<sym> = t647;

    // 0x14250eb5f: or r14d, r8d
    *(bytes<0>*)<sym> = t648;

    // 0x14250eb64: cmp r11d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14250eb6f: test edi, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14250eb81: cmp r10d, ebx
    *(bytes<0>*)<sym> = t649;

    // 0x14250eb93: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v8636;

    // 0x14250ebb2: mov qword ptr [rdx + rdi], r10
    *(uint8_t*)0x7fff001ff00f = t650;
    *(uint8_t*)0x7fff001ff00e = t651;
    *(uint8_t*)0x7fff001ff00d = t652;
    *(uint8_t*)0x7fff001ff00c = t653;
    *(uint8_t*)0x7fff001ff00b = t654;
    *(uint8_t*)0x7fff001ff00a = t655;
    *(uint8_t*)0x7fff001ff009 = t656;
    *(uint64_t*)0x7fff001ff008 = v8655;

    // 0x14250ebb6: add eax, r9d
    *(bytes<0>*)<sym> = t657;

    // 0x14250ebb9: neg eax
    *(bytes<0>*)<sym> = t658;

    // 0x14250ebbd: test eax, 0x3fffff
    *(bytes<0>*)<sym> = t659;

    // 0x14250ebc5: and edx, r9d
    *(bytes<0>*)<sym> = t660;

    // 0x14250ebc8: or edx, ecx
    *(bytes<0>*)<sym> = t661;

    // 0x14250ebca: add edx, r14d
    *(bytes<0>*)<sym> = t662;

    // 0x14250ebcd: add esi, r8d
    *(bytes<0>*)<sym> = t648;

    // 0x14250ebd3: sub esi, edx
    *(bytes<0>*)<sym> = t663;

    // 0x14250ec1b: mov ecx, r10d
    *(bytes<0>*)<sym> = t664;

    // 0x14250ec23: and ecx, edx
    *(bytes<0>*)<sym> = t665;

    // 0x14250ec29: and r11d, edx
    *(bytes<0>*)<sym> = t666;

    // 0x14250ec36: mov r8d, eax
    *(bytes<0>*)<sym> = t667;

    // 0x14250ec39: and r8d, edx
    *(bytes<0>*)<sym> = t668;

    // 0x14250ec49: lea r9d, [rbx + rax]
    *(bytes<0>*)<sym> = t667;

    // 0x14250ec4d: or eax, ebx
    *(bytes<0>*)<sym> = t667;

    // 0x14250ec51: cmp ecx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14250ec59: cmp r12d, r11d
    *(bytes<0>*)<sym> = t669;

    // 0x14250ec65: and r11d, r14d
    *(bytes<0>*)<sym> = t670;

    // 0x14250ec6b: sub r9d, ecx
    *(bytes<0>*)<sym> = t671;

    // 0x14250ec6e: and r14d, r9d
    *(bytes<0>*)<sym> = t672;

    // 0x14250ec86: cmp r8d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14250ec8f: test ebx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14250ec9d: cmp r14d, r11d
    *(bytes<0>*)<sym> = t673;

    // 0x14250ecab: mov qword ptr [r8], r11
    *(uint8_t*)0x7fff001fee47 = t674;
    *(uint8_t*)0x7fff001fee46 = t675;
    *(uint8_t*)0x7fff001fee45 = t676;
    *(uint8_t*)0x7fff001fee44 = t677;
    *(uint8_t*)0x7fff001fee43 = t678;
    *(uint8_t*)0x7fff001fee42 = t679;
    *(uint8_t*)0x7fff001fee41 = t680;
    *(uint64_t*)0x7fff001fee40 = v9059;

    // 0x14250ecb5: mov qword ptr [r8 + 8], r11
    *(uint8_t*)0x7fff001fee4f = t681;
    *(uint8_t*)0x7fff001fee4e = t682;
    *(uint8_t*)0x7fff001fee4d = t683;
    *(uint8_t*)0x7fff001fee4c = t684;
    *(uint8_t*)0x7fff001fee4b = t685;
    *(uint8_t*)0x7fff001fee4a = t686;
    *(uint8_t*)0x7fff001fee49 = t687;
    *(uint64_t*)0x7fff001fee48 = v9072;

    // 0x14250ecbd: mov qword ptr [r8 + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = t688;
    *(uint8_t*)0x7fff001fee76 = t689;
    *(uint8_t*)0x7fff001fee75 = t690;
    *(uint8_t*)0x7fff001fee74 = t691;
    *(uint8_t*)0x7fff001fee73 = t692;
    *(uint8_t*)0x7fff001fee72 = t693;
    *(uint8_t*)0x7fff001fee71 = t694;
    *(uint64_t*)0x7fff001fee70 = v9085;

    // 0x14250ecc8: mov qword ptr [r8 + 0x48], r11
    *(uint8_t*)0x7fff001fee8f = t695;
    *(uint8_t*)0x7fff001fee8e = t696;
    *(uint8_t*)0x7fff001fee8d = t697;
    *(uint8_t*)0x7fff001fee8c = t698;
    *(uint8_t*)0x7fff001fee8b = t699;
    *(uint8_t*)0x7fff001fee8a = t700;
    *(uint8_t*)0x7fff001fee89 = t701;
    *(uint64_t*)0x7fff001fee88 = v9098;

    // 0x14250ecd0: mov qword ptr [r8 + 0x50], r11
    *(uint8_t*)0x7fff001fee97 = t702;
    *(uint8_t*)0x7fff001fee96 = t703;
    *(uint8_t*)0x7fff001fee95 = t704;
    *(uint8_t*)0x7fff001fee94 = t705;
    *(uint8_t*)0x7fff001fee93 = t706;
    *(uint8_t*)0x7fff001fee92 = t707;
    *(uint8_t*)0x7fff001fee91 = t708;
    *(uint64_t*)0x7fff001fee90 = v9111;

    // 0x14250ecdb: mov qword ptr [r8 + 0x88], r11
    *(uint8_t*)0x7fff001feecf = t709;
    *(uint8_t*)0x7fff001feece = t710;
    *(uint8_t*)0x7fff001feecd = t711;
    *(uint8_t*)0x7fff001feecc = t712;
    *(uint8_t*)0x7fff001feecb = t713;
    *(uint8_t*)0x7fff001feeca = t714;
    *(uint8_t*)0x7fff001feec9 = t715;
    *(uint64_t*)0x7fff001feec8 = v9124;

    // 0x14250ece6: mov qword ptr [r8 + 0xa8], r11
    *(uint8_t*)0x7fff001feeef = t716;
    *(uint8_t*)0x7fff001feeee = t717;
    *(uint8_t*)0x7fff001feeed = t718;
    *(uint8_t*)0x7fff001feeec = t719;
    *(uint8_t*)0x7fff001feeeb = t720;
    *(uint8_t*)0x7fff001feeea = t721;
    *(uint8_t*)0x7fff001feee9 = t722;
    *(uint64_t*)0x7fff001feee8 = v9137;

    // 0x14250ecf0: add eax, ecx
    *(bytes<0>*)<sym> = t723;

    // 0x14250ecf2: neg eax
    *(bytes<0>*)<sym> = t724;

    // 0x14250ecf4: test eax, 0xfffffff
    *(bytes<0>*)<sym> = t725;

    // 0x14250ed19: movzx ecx, r13b
    *(bytes<0>*)<sym> = t726;
    *(bytes<0>*)<sym> = t727;

    // 0x14250ed5e: mov qword ptr [r8 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t728;
    *(uint8_t*)0x7fff001fef2e = t729;
    *(uint8_t*)0x7fff001fef2d = t730;
    *(uint8_t*)0x7fff001fef2c = t731;
    *(uint8_t*)0x7fff001fef2b = t732;
    *(uint8_t*)0x7fff001fef2a = t733;
    *(uint8_t*)0x7fff001fef29 = t734;
    *(uint64_t*)0x7fff001fef28 = v9319;

    // 0x14250ede1: mov qword ptr [r8 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t735;
    *(uint8_t*)0x7fff001fef36 = t736;
    *(uint8_t*)0x7fff001fef35 = t737;
    *(uint8_t*)0x7fff001fef34 = t738;
    *(uint8_t*)0x7fff001fef33 = t739;
    *(uint8_t*)0x7fff001fef32 = t740;
    *(uint8_t*)0x7fff001fef31 = t741;
    *(uint64_t*)0x7fff001fef30 = v9480;

    // 0x14250ee29: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t742;
    *(uint8_t*)0x7fff001fedf6 = t743;
    *(uint8_t*)0x7fff001fedf5 = t744;
    *(uint8_t*)0x7fff001fedf4 = t745;
    *(uint8_t*)0x7fff001fedf3 = t746;
    *(uint8_t*)0x7fff001fedf2 = t747;
    *(uint8_t*)0x7fff001fedf1 = t748;
    *(uint64_t*)0x7fff001fedf0 = v9551;

    // 0x14250ee73: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t749;
    *(uint8_t*)0x7fff001fee1e = t750;
    *(uint8_t*)0x7fff001fee1d = t751;
    *(uint8_t*)0x7fff001fee1c = t752;
    *(uint8_t*)0x7fff001fee1b = t753;
    *(uint8_t*)0x7fff001fee1a = t754;
    *(uint8_t*)0x7fff001fee19 = t755;
    *(uint64_t*)0x7fff001fee18 = v9633;

    // 0x14250eea2: mov qword ptr [r12 + 0xf8], r11
    *(uint8_t*)0x7fff001fef3f = t756;
    *(uint8_t*)0x7fff001fef3e = t757;
    *(uint8_t*)0x7fff001fef3d = t758;
    *(uint8_t*)0x7fff001fef3c = t759;
    *(uint8_t*)0x7fff001fef3b = t760;
    *(uint8_t*)0x7fff001fef3a = t761;
    *(uint8_t*)0x7fff001fef39 = t762;
    *(uint64_t*)0x7fff001fef38 = v9690;

    // 0x14250eec6: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t763;
    *(uint8_t*)0x7fff001fef66 = t764;
    *(uint8_t*)0x7fff001fef65 = t765;
    *(uint8_t*)0x7fff001fef64 = t766;
    *(uint8_t*)0x7fff001fef63 = t767;
    *(uint8_t*)0x7fff001fef62 = t768;
    *(uint8_t*)0x7fff001fef61 = t769;
    *(uint64_t*)0x7fff001fef60 = v9729;

    // 0x14250eee6: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t770;
    *(uint8_t*)0x7fff001fef96 = t771;
    *(uint8_t*)0x7fff001fef95 = t772;
    *(uint8_t*)0x7fff001fef94 = t773;
    *(uint8_t*)0x7fff001fef93 = t774;
    *(uint8_t*)0x7fff001fef92 = t775;
    *(uint8_t*)0x7fff001fef91 = t776;
    *(uint64_t*)0x7fff001fef90 = v9764;

    // 0x14250ef03: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t777;
    *(uint8_t*)0x7fff001fef9e = t778;
    *(uint8_t*)0x7fff001fef9d = t779;
    *(uint8_t*)0x7fff001fef9c = t780;
    *(uint8_t*)0x7fff001fef9b = t781;
    *(uint8_t*)0x7fff001fef9a = t782;
    *(uint8_t*)0x7fff001fef99 = t783;
    *(uint64_t*)0x7fff001fef98 = v9799;

    // 0x14250ef5b: mov qword ptr [rdx + 0x170], r12
    *(uint8_t*)0x7fff001fefb7 = t784;
    *(uint8_t*)0x7fff001fefb6 = t785;
    *(uint8_t*)0x7fff001fefb5 = t786;
    *(uint8_t*)0x7fff001fefb4 = t787;
    *(uint8_t*)0x7fff001fefb3 = t788;
    *(uint8_t*)0x7fff001fefb2 = t789;
    *(uint8_t*)0x7fff001fefb1 = t790;
    *(uint64_t*)0x7fff001fefb0 = v9942;

    // 0x14250ef94: mov qword ptr [rdx + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t791;
    *(uint8_t*)0x7fff001fefde = t792;
    *(uint8_t*)0x7fff001fefdd = t793;
    *(uint8_t*)0x7fff001fefdc = t794;
    *(uint8_t*)0x7fff001fefdb = t795;
    *(uint8_t*)0x7fff001fefda = t796;
    *(uint8_t*)0x7fff001fefd9 = t797;
    *(uint64_t*)0x7fff001fefd8 = v10003;

    // 0x14250efb6: mov qword ptr [rdx + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v10035;

    // 0x14250eff7: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v10090;

    // 0x1403c6841: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x68;
    *(uint64_t*)0x7fff001fee38 = 0x1403c6846;

    // 0x1403c684e: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x68;
    *(uint64_t*)0x7fff001feff8 = 0x1403c6852;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t798;
    *(uint8_t*)0x7fff001feff6 = t799;
    *(uint8_t*)0x7fff001feff5 = t800;
    *(uint8_t*)0x7fff001feff4 = t801;
    *(uint8_t*)0x7fff001feff3 = t802;
    *(uint8_t*)0x7fff001feff2 = t803;
    *(uint8_t*)0x7fff001feff1 = t804;
    *(uint64_t*)0x7fff001feff0 = v10263;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t805;
    *(uint8_t*)0x7fff001fefee = t806;
    *(uint8_t*)0x7fff001fefed = t807;
    *(uint8_t*)0x7fff001fefec = t808;
    *(uint8_t*)0x7fff001fefeb = t809;
    *(uint8_t*)0x7fff001fefea = t810;
    *(uint8_t*)0x7fff001fefe9 = t811;
    *(uint64_t*)0x7fff001fefe8 = v10271;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t812;
    *(uint8_t*)0x7fff001fefe6 = t813;
    *(uint8_t*)0x7fff001fefe5 = t814;
    *(uint8_t*)0x7fff001fefe4 = t815;
    *(uint8_t*)0x7fff001fefe3 = t816;
    *(uint8_t*)0x7fff001fefe2 = t817;
    *(uint8_t*)0x7fff001fefe1 = t818;
    *(uint64_t*)0x7fff001fefe0 = v10303;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t819;
    *(uint8_t*)0x7fff001fefde = t820;
    *(uint8_t*)0x7fff001fefdd = t821;
    *(uint8_t*)0x7fff001fefdc = t822;
    *(uint8_t*)0x7fff001fefdb = t823;
    *(uint8_t*)0x7fff001fefda = t824;
    *(uint8_t*)0x7fff001fefd9 = t825;
    *(uint64_t*)0x7fff001fefd8 = v10301;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t826;
    *(uint8_t*)0x0 = t826;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t827;
    *(uint8_t*)0x0 = t827;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t828;
    *(uint8_t*)0x0 = t828;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t829;
    *(uint8_t*)0x0 = t829;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t830;
    *(uint8_t*)0x0 = t830;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t831;
    *(uint8_t*)0x0 = t831;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t832;
    *(uint8_t*)0x0 = t832;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t833;
    *(uint8_t*)0x0 = t833;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t834;
    *(uint8_t*)0x0 = t834;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t835;
    *(uint8_t*)0x0 = t835;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t836;
    *(uint8_t*)0x0 = t836;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t837;
    *(uint8_t*)0x0 = t837;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t838;
    *(uint8_t*)0x0 = t838;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t839;
    *(uint8_t*)0x0 = t839;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t840;
    *(uint8_t*)0x0 = t840;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t841;
    *(uint8_t*)0x0 = t841;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t842;
    *(uint8_t*)0x0 = t842;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t843;
    *(uint8_t*)0x0 = t843;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t844;
    *(uint8_t*)0x0 = t844;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t845;
    *(uint8_t*)0x0 = t845;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t846;
    *(uint8_t*)0x0 = t846;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t847;
    *(uint8_t*)0x0 = t847;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t848;
    *(uint8_t*)0x0 = t848;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t849;
    *(uint8_t*)0x0 = t849;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t850;
    *(uint8_t*)0x0 = t850;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t851;
    *(uint8_t*)0x0 = t851;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t852;
    *(uint8_t*)0x0 = t852;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t853;
    *(uint8_t*)0x0 = t853;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t854;
    *(uint8_t*)0x0 = t854;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t855;
    *(uint8_t*)0x0 = t855;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t856;
    *(uint8_t*)0x0 = t856;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t857;
    *(uint8_t*)0x0 = t857;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t858;
    *(uint8_t*)0x0 = t858;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t859;
    *(uint8_t*)0x0 = t859;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t860;
    *(uint8_t*)0x0 = t860;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t861;
    *(uint8_t*)0x0 = t861;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t862;
    *(uint8_t*)0x0 = t862;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t863;
    *(uint8_t*)0x0 = t863;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t864;
    *(uint8_t*)0x0 = t864;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t865;
    *(uint8_t*)0x0 = t865;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t866;
    *(uint8_t*)0x0 = t866;
```
