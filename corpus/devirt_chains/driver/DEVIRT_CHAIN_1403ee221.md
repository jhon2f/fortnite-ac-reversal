# Devirtualized pseudocode — chain driver_1403ee221

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ee221` |
| seed | `0xcadc107188b5911f` |
| insns_emulated | `3947` |
| expected_insns | `1365` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25978` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1330 |
| raw mem_writes | 6358 |
| stmts after lifting | 2802 |
| constant-only writes before fold | 1441 |
| constant-only writes after fold  | 1441 |
| byte-stores coalesced | 136 |
| stmts killed by DCE | 889 |
| CSE duplicate RHS avoided | 77 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.52 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd2597a
```

## CSE common sub-expressions

```
    t1 = (v3923 + v3068)
    t2 = (v3940 - v3930)
    t3 = (v3913 + v3942)
    t4 = (v4278 - v3930)
    t5 = (v4280 - v4251)
    t6 = (v4296 + v4288)
    t7 = (v4251 + v3930)
    t8 = (v4653 + v3068)
    t9 = (v4687 + v4668)
   t10 = (v4716 - v4710)
   t11 = (v4936 & v4592)
   t12 = (v4874 & v4592)
   t13 = (v4852 >> 0x27)
   t14 = zext<?>(v4970)
   t15 = zext<?>(v4986)
   t16 = zext<?>(v5010)
   t17 = (v5011 << 0x27)
   t18 = (v5044 - v4929)
   t19 = (v5054 + v5046)
   t20 = (v5066 + v5076)
   t21 = (v5381 ^ v5377)
   t22 = (v5383 * v5377)
   t23 = (v5394 >> 0x3c)
   t24 = (v5403 >> 0x20)
   t25 = (v5405 >> (zext<64>(extract<7:0>(v5396)) & 0x3f))
   t26 = (v5421 ^ v5419)
   t27 = (v5423 * v5419)
   t28 = (v5434 >> 0x3c)
   t29 = (v5443 >> 0x20)
   t30 = (v5445 >> (zext<64>(extract<7:0>(v5436)) & 0x3f))
   t31 = (v5412 ^ v5390)
   t32 = (v5459 * v5377)
   t33 = (v5452 ^ v5430)
   t34 = (v5470 * v5419)
   t35 = (v5483 ^ v5481)
   t36 = (v5485 * v5481)
   t37 = (v5496 >> 0x3c)
   t38 = (v5505 >> 0x20)
   t39 = (v5507 >> (zext<64>(extract<7:0>(v5498)) & 0x3f))
   t40 = (v5514 ^ v5492)
   t41 = (v5521 * v5481)
   t42 = (v5528 ^ v5466)
   t43 = (v5541 ^ v5539)
   t44 = (v5543 * v5539)
   t45 = (v5554 >> 0x3c)
   t46 = (v5563 >> 0x20)
   t47 = (v5565 >> (zext<64>(extract<7:0>(v5556)) & 0x3f))
   t48 = (v5579 ^ v5532)
   t49 = (v5572 ^ v5550)
   t50 = (v5588 * v5539)
   t51 = (v5595 ^ v5466)
   t52 = (v5606 ^ v5599)
   t53 = (v5477 ^ v5466)
   t54 = (v5633 + v5615)
   t55 = (v5608 | v5581)
   t56 = concat(0x0, ((v5655 == 1) ? 0x1 : 0x0))
   t57 = (v5661 ^ v5659)
   t58 = (v5663 * v5659)
   t59 = (v5674 >> 0x3c)
   t60 = (v5683 >> 0x20)
   t61 = (v5685 >> (zext<64>(extract<7:0>(v5676)) & 0x3f))
   t62 = (v5692 ^ v5670)
   t63 = (v5712 * v5659)
   t64 = (v5719 ^ v5466)
   t65 = zext<?>(v5742)
   t66 = concat(0x0, ((v5738 == 1) ? 0x1 : 0x0))
   t67 = zext<?>(v5749)
   t68 = (v5772 ^ v5770)
   t69 = (v5776 * v5770)
   t70 = (v5787 >> 0x3c)
   t71 = (v5796 >> 0x20)
   t72 = (v5798 >> (zext<64>(extract<7:0>(v5789)) & 0x3f))
   t73 = (v5814 ^ v5812)
   t74 = (v5816 * v5812)
   t75 = (v5827 >> 0x3c)
   t76 = (v5836 >> 0x20)
   t77 = (v5838 >> (zext<64>(extract<7:0>(v5829)) & 0x3f))
   t78 = (v5805 ^ v5783)
   t79 = (v5852 * v5770)
   t80 = (v5845 ^ v5823)
   t81 = (v5863 * v5812)
   t82 = (v5859 ^ v5870)
   t83 = (v5881 ^ v5874)
   t84 = (v5892 ^ v5890)
   t85 = (v5894 * v5890)
   t86 = (v5905 >> 0x3c)
   t87 = (v5914 >> 0x20)
   t88 = (v5916 >> (zext<64>(extract<7:0>(v5907)) & 0x3f))
   t89 = (v5923 ^ v5901)
   t90 = (v5930 * v5890)
   t91 = (v5937 ^ v5870)
   t92 = (v5948 ^ v5941)
   t93 = (v5635 * v5757)
   t94 = (v5950 | v5883)
   t95 = concat(0x0, ((v5973 == 1) ? 0x1 : 0x0))
   t96 = (v5979 ^ v5977)
   t97 = (v5992 * v5977)
   t98 = (v6003 >> 0x3c)
   t99 = (v6012 >> 0x20)
  t100 = (v6014 >> (zext<64>(extract<7:0>(v6005)) & 0x3f))
  t101 = (v6021 ^ v5999)
  t102 = (v6028 * v5977)
  t103 = (v6035 ^ v5870)
  t104 = concat(0x0, ((v6061 == 1) ? 0x1 : 0x0))
  t105 = (v6069 ^ v6067)
  t106 = (v6071 * v6067)
  t107 = (v6082 >> 0x3c)
  t108 = (v6091 >> 0x20)
  t109 = (v6093 >> (zext<64>(extract<7:0>(v6084)) & 0x3f))
  t110 = zext<?>(v6107)
  t111 = (v6100 ^ v6078)
  t112 = (v6126 * v6067)
  t113 = (v6133 ^ v5870)
  t114 = (v6155 - v5957)
  t115 = (v6165 + v6157)
  t116 = (v6167 * v6108)
  t117 = (v6175 + v5957)
  t118 = (v6468 - v6179)
  t119 = (v6574 - v6179)
  t120 = (v6581 - v6478)
  t121 = (v6639 + v6589)
  t122 = (v6478 + v6649)
  t123 = (v6653 + v6179)
  t124 = (v6674 - v6666)
  t125 = (v7025 - v6179)
  t126 = (v7027 - v6478)
  t127 = (v7035 - v6649)
  t128 = (v7101 + v7051)
  t129 = (v7442 - v6179)
  t130 = (v7444 - v6478)
  t131 = (v7452 - v6649)
  t132 = (v7484 + v7476)
  t133 = (v6179 + v2818)
  t134 = (v7494 + v6653)
  t135 = (v7526 + v7518)
  t136 = -(v7597)
  t137 = (v7643 + v7609)
  t138 = -(v7645)
  t139 = (v7645 + v7663)
  t140 = (v7663 + v7609)
  t141 = -(v7675)
  t142 = -(v7758)
  t143 = (v7758 + v7768)
  t144 = -(v7772)
  t145 = (v7772 + v7790)
  t146 = (v7790 + v7768)
  t147 = -(v7802)
  t148 = (v7958 ^ v7954)
  t149 = (v7960 * v7954)
  t150 = (v7971 >> 0x3c)
  t151 = (v7980 >> 0x20)
  t152 = (v7982 >> (zext<64>(extract<7:0>(v7973)) & 0x3f))
  t153 = (v7956 ^ v8009)
  t154 = (v8011 * v8009)
  t155 = (v8022 >> 0x3c)
  t156 = (v8031 >> 0x20)
  t157 = (v8033 >> (zext<64>(extract<7:0>(v8024)) & 0x3f))
  t158 = (v7989 ^ v7967)
  t159 = (v8047 * v7954)
  t160 = (v8040 ^ v8018)
  t161 = (v8058 * v8009)
  t162 = (v8065 ^ v8054)
  t163 = (v8076 ^ v8069)
  t164 = (v8085 + v8078)
  t165 = (v8133 & v8111)
  t166 = (v8087 + v8097)
  t167 = (v8142 & v8111)
  t168 = (v8087 >> 0x29)
  t169 = zext<?>(v8175)
  t170 = (v8176 << 0x29)
  t171 = (v8184 | v8144)
  t172 = (v8198 * v8191)
  t173 = (v8204 * v8191)
  t174 = (v8200 + v8212)
  t175 = (v8206 + v8212)
  t176 = (v8220 * v5750)
  t177 = (v8228 - v8254)
  t178 = (v8258 * v6108)
  t179 = (v8277 - v8254)
  t180 = (v8281 - v8266)
  t181 = (v8289 + v8210)
  t182 = (v8254 + v8099)
  t183 = (v8305 + v8266)
  t184 = (v8321 + v8313)
  t185 = (v8323 + v8351)
  t186 = -(v8378)
  t187 = (v8487 - v8388)
  t188 = (v8511 + v8388)
  t189 = (v8483 + v8515)
  t190 = -(v8515)
  t191 = (v8593 - v8578)
  t192 = (v8611 + v8601)
  t193 = (v8621 + v8609)
  t194 = -(v8625)
  t195 = (v8655 ^ v8069)
  t196 = (v8664 + v8657)
  t197 = (v8676 + v8666)
  t198 = (v8688 & v8696)
  t199 = (v8666 >> 0x29)
  t200 = zext<?>(v8720)
  t201 = (v8721 << 0x29)
  t202 = (v8740 | v8698)
  t203 = (v8764 * v8747)
  t204 = (v8770 * v8747)
  t205 = (v8766 + v8756)
  t206 = (v8776 * v8784)
  t207 = (v8772 + v8756)
  t208 = (v8790 - v8786)
  t209 = (v8756 + v3068)
  t210 = (v8806 - v8786)
  t211 = (v8786 + v8678)
  t212 = (v8798 * v8830)
  t213 = (v8814 - v8832)
  t214 = (v8822 + v8832)
  t215 = (v8852 + v8844)
  t216 = (v8854 + v8864)
  t217 = (v8929 - v8922)
  t218 = (v8939 + v8931)
  t219 = (v8949 + v5615)
  t220 = (v8959 * v8784)
  t221 = (v8978 * v8784)
  t222 = (v8984 * v8784)
  t223 = (v9001 * v8784)
  t224 = (v8951 * v8784)
  t225 = (v9011 * v8784)
  t226 = (v9017 * v8961)
  t227 = (v8961 | v8830)
  t228 = (v9023 | v8862)
  t229 = (v9030 * v8941)
  t230 = (v9043 + v9037)
  t231 = (v9070 - v9072)
  t232 = (v9072 + v9082)
  t233 = -(v9086)
  t234 = (v9086 + v9104)
  t235 = (v9104 + v9082)
  t236 = -(v9116)
  t237 = (v9157 + v3068)
  t238 = (v9172 + v9164)
  t239 = (v9182 + v8980)
  t240 = (v9184 * v8830)
  t241 = (v8980 - v9192)
  t242 = (v9174 + v9196)
  t243 = (v9218 + v9196)
  t244 = (v9238 + v9236)
  t245 = (v9252 + v9196)
  t246 = (v9290 + v9282)
  t247 = (v9192 + v8963)
  t248 = (v9324 + v9316)
  t249 = (v9377 + v9003)
  t250 = (v9379 * v8830)
  t251 = (v9003 - v9389)
  t252 = (v9369 + v9393)
  t253 = (v9393 + v3133)
  t254 = (v9431 + v9423)
  t255 = (v9389 + v8986)
  t256 = (v9457 + v9449)
  t257 = (v9492 - v9007)
  t258 = (v9502 + v9494)
  t259 = (v9504 * v9387)
  t260 = (v9516 - v9007)
  t261 = (v9518 - v9512)
  t262 = (v9536 + v9534)
  t263 = (v9007 + v9248)
  t264 = (v9546 + v9512)
  t265 = (v9562 + v9554)
  t266 = (v9595 + v9019)
  t267 = (v9597 * v9387)
  t268 = (v9019 - v9605)
  t269 = (v9617 + v9609)
  t270 = (v9609 - v9627)
  t271 = (v9639 + v9631)
  t272 = (v9631 - v9649)
  t273 = (v9661 + v9653)
  t274 = (v9695 + v9687)
  t275 = (v9013 + v9357)
  t276 = (v9709 + v9605)
  t277 = (v9717 + v9627)
  t278 = (v9725 + v9649)
  t279 = (v9765 + v9757)
  t280 = (v9767 + v7553)
  t281 = (v9951 * v9949)
  t282 = (v9957 >> 0x20)
  t283 = (v9966 >> 0x3c)
  t284 = (v9959 >> (zext<64>(extract<7:0>(v9968)) & 0x3f))
  t285 = (v9975 ^ v9953)
  t286 = (v9984 * v9949)
  t287 = (v9991 ^ v9945)
  t288 = (v9947 << 0x30)
  t289 = (v10002 | v9841)
  t290 = (v10016 * v9995)
  t291 = -(v10018)
  t292 = (v10034 * v9995)
  t293 = (v10040 ^ v9945)
  t294 = (v10042 ^ v10036)
  t295 = (v10056 * v9995)
  t296 = (v10062 - v10058)
  t297 = extract<63:56>(v2048)
  t298 = extract<55:48>(v2048)
  t299 = extract<47:40>(v2048)
  t300 = extract<39:32>(v2048)
  t301 = extract<31:24>(v2048)
  t302 = extract<23:16>(v2048)
  t303 = extract<15:8>(v2048)
  t304 = extract<63:56>(v2050)
  t305 = extract<55:48>(v2050)
  t306 = extract<47:40>(v2050)
  t307 = extract<39:32>(v2050)
  t308 = extract<31:24>(v2050)
  t309 = extract<23:16>(v2050)
  t310 = extract<15:8>(v2050)
  t311 = extract<63:56>(v2054)
  t312 = extract<55:48>(v2054)
  t313 = extract<47:40>(v2054)
  t314 = extract<39:32>(v2054)
  t315 = extract<31:24>(v2054)
  t316 = extract<23:16>(v2054)
  t317 = extract<15:8>(v2054)
  t318 = extract<63:56>(v2058)
  t319 = extract<55:48>(v2058)
  t320 = extract<47:40>(v2058)
  t321 = extract<39:32>(v2058)
  t322 = extract<31:24>(v2058)
  t323 = extract<23:16>(v2058)
  t324 = extract<15:8>(v2058)
  t325 = extract<63:56>(v2056)
  t326 = extract<55:48>(v2056)
  t327 = extract<47:40>(v2056)
  t328 = extract<39:32>(v2056)
  t329 = extract<31:24>(v2056)
  t330 = extract<23:16>(v2056)
  t331 = extract<15:8>(v2056)
  t332 = extract<63:56>(v2051)
  t333 = extract<55:48>(v2051)
  t334 = extract<47:40>(v2051)
  t335 = extract<39:32>(v2051)
  t336 = extract<31:24>(v2051)
  t337 = extract<23:16>(v2051)
  t338 = extract<15:8>(v2051)
  t339 = extract<63:56>(v2053)
  t340 = extract<55:48>(v2053)
  t341 = extract<47:40>(v2053)
  t342 = extract<39:32>(v2053)
  t343 = extract<31:24>(v2053)
  t344 = extract<23:16>(v2053)
  t345 = extract<15:8>(v2053)
  t346 = extract<63:56>(v2055)
  t347 = extract<55:48>(v2055)
  t348 = extract<47:40>(v2055)
  t349 = extract<39:32>(v2055)
  t350 = extract<31:24>(v2055)
  t351 = extract<23:16>(v2055)
  t352 = extract<15:8>(v2055)
  t353 = extract<63:56>(v2057)
  t354 = extract<55:48>(v2057)
  t355 = extract<47:40>(v2057)
  t356 = extract<39:32>(v2057)
  t357 = extract<31:24>(v2057)
  t358 = extract<23:16>(v2057)
  t359 = extract<15:8>(v2057)
  t360 = extract<63:56>(v2403)
  t361 = extract<55:48>(v2403)
  t362 = extract<47:40>(v2403)
  t363 = extract<39:32>(v2403)
  t364 = extract<31:24>(v2403)
  t365 = extract<23:16>(v2403)
  t366 = extract<15:8>(v2403)
  t367 = extract<63:56>(v2059)
  t368 = extract<55:48>(v2059)
  t369 = extract<47:40>(v2059)
  t370 = extract<39:32>(v2059)
  t371 = extract<31:24>(v2059)
  t372 = extract<23:16>(v2059)
  t373 = extract<15:8>(v2059)
  t374 = extract<63:56>(v2049)
  t375 = extract<55:48>(v2049)
  t376 = extract<47:40>(v2049)
  t377 = extract<39:32>(v2049)
  t378 = extract<31:24>(v2049)
  t379 = extract<23:16>(v2049)
  t380 = extract<15:8>(v2049)
  t381 = extract<63:56>(v2831)
  t382 = extract<55:48>(v2831)
  t383 = extract<47:40>(v2831)
  t384 = extract<39:32>(v2831)
  t385 = extract<31:24>(v2831)
  t386 = extract<23:16>(v2831)
  t387 = extract<15:8>(v2831)
  t388 = extract<63:56>(v2844)
  t389 = extract<55:48>(v2844)
  t390 = extract<47:40>(v2844)
  t391 = extract<39:32>(v2844)
  t392 = extract<31:24>(v2844)
  t393 = extract<23:16>(v2844)
  t394 = extract<15:8>(v2844)
  t395 = extract<63:56>(v2982)
  t396 = extract<55:48>(v2982)
  t397 = extract<47:40>(v2982)
  t398 = extract<39:32>(v2982)
  t399 = extract<31:24>(v2982)
  t400 = extract<23:16>(v2982)
  t401 = extract<15:8>(v2982)
  t402 = extract<63:56>(v3001)
  t403 = extract<55:48>(v3001)
  t404 = extract<47:40>(v3001)
  t405 = extract<39:32>(v3001)
  t406 = extract<31:24>(v3001)
  t407 = extract<23:16>(v3001)
  t408 = extract<15:8>(v3001)
  t409 = extract<63:56>(v3027)
  t410 = extract<55:48>(v3027)
  t411 = extract<47:40>(v3027)
  t412 = extract<39:32>(v3027)
  t413 = extract<31:24>(v3027)
  t414 = extract<23:16>(v3027)
  t415 = extract<15:8>(v3027)
  t416 = extract<63:56>(v3055)
  t417 = extract<55:48>(v3055)
  t418 = extract<47:40>(v3055)
  t419 = extract<39:32>(v3055)
  t420 = extract<31:24>(v3055)
  t421 = extract<23:16>(v3055)
  t422 = extract<15:8>(v3055)
  t423 = extract<63:56>(v3068)
  t424 = extract<55:48>(v3068)
  t425 = extract<47:40>(v3068)
  t426 = extract<39:32>(v3068)
  t427 = extract<31:24>(v3068)
  t428 = extract<23:16>(v3068)
  t429 = extract<15:8>(v3068)
  t430 = extract<63:56>(v3081)
  t431 = extract<55:48>(v3081)
  t432 = extract<47:40>(v3081)
  t433 = extract<39:32>(v3081)
  t434 = extract<31:24>(v3081)
  t435 = extract<23:16>(v3081)
  t436 = extract<15:8>(v3081)
  t437 = extract<63:56>(v3094)
  t438 = extract<55:48>(v3094)
  t439 = extract<47:40>(v3094)
  t440 = extract<39:32>(v3094)
  t441 = extract<31:24>(v3094)
  t442 = extract<23:16>(v3094)
  t443 = extract<15:8>(v3094)
  t444 = extract<63:56>(v3107)
  t445 = extract<55:48>(v3107)
  t446 = extract<47:40>(v3107)
  t447 = extract<39:32>(v3107)
  t448 = extract<31:24>(v3107)
  t449 = extract<23:16>(v3107)
  t450 = extract<15:8>(v3107)
  t451 = extract<63:56>(v3053)
  t452 = extract<55:48>(v3053)
  t453 = extract<47:40>(v3053)
  t454 = extract<39:32>(v3053)
  t455 = extract<31:24>(v3053)
  t456 = extract<23:16>(v3053)
  t457 = extract<15:8>(v3053)
  t458 = extract<63:56>(v3520)
  t459 = extract<55:48>(v3520)
  t460 = extract<47:40>(v3520)
  t461 = extract<39:32>(v3520)
  t462 = extract<31:24>(v3520)
  t463 = extract<23:16>(v3520)
  t464 = extract<15:8>(v3520)
  t465 = extract<63:56>(v3584)
  t466 = extract<55:48>(v3584)
  t467 = extract<47:40>(v3584)
  t468 = extract<39:32>(v3584)
  t469 = extract<31:24>(v3584)
  t470 = extract<23:16>(v3584)
  t471 = extract<15:8>(v3584)
  t472 = extract<63:56>(v3889)
  t473 = extract<55:48>(v3889)
  t474 = extract<47:40>(v3889)
  t475 = extract<39:32>(v3889)
  t476 = extract<31:24>(v3889)
  t477 = extract<23:16>(v3889)
  t478 = extract<15:8>(v3889)
  t479 = extract<31:0>(v4954)
  t480 = (v4947 - v4940)
  t481 = (extract<31:0>(v4954) + zext<?>(v4980))
  t482 = (v4986 - (v4970 + zext<?>(v5004)))
  t483 = extract<63:56>(v5026)
  t484 = extract<55:48>(v5026)
  t485 = extract<47:40>(v5026)
  t486 = extract<39:32>(v5026)
  t487 = extract<31:24>(v5026)
  t488 = extract<23:16>(v5026)
  t489 = extract<15:8>(v5026)
  t490 = extract<63:56>(v5080)
  t491 = extract<55:48>(v5080)
  t492 = extract<47:40>(v5080)
  t493 = extract<39:32>(v5080)
  t494 = extract<31:24>(v5080)
  t495 = extract<23:16>(v5080)
  t496 = extract<15:8>(v5080)
  t497 = extract<63:56>(v5615)
  t498 = extract<55:48>(v5615)
  t499 = extract<47:40>(v5615)
  t500 = extract<39:32>(v5615)
  t501 = extract<31:24>(v5615)
  t502 = extract<23:16>(v5615)
  t503 = extract<15:8>(v5615)
  t504 = (v5723 - v5730)
  t505 = zext<?>(v3899)
  t506 = (extract<31:0>(v5747) & extract<31:0>(v5657))
  t507 = extract<63:56>(v5750)
  t508 = extract<55:48>(v5750)
  t509 = extract<47:40>(v5750)
  t510 = extract<39:32>(v5750)
  t511 = extract<31:24>(v5749)
  t512 = extract<23:16>(v5749)
  t513 = extract<15:8>(v5749)
  t514 = extract<63:56>(v5774)
  t515 = extract<55:48>(v5774)
  t516 = extract<47:40>(v5774)
  t517 = extract<39:32>(v5774)
  t518 = extract<31:24>(v5742)
  t519 = extract<23:16>(v5742)
  t520 = extract<15:8>(v5742)
  t521 = (v6039 - v6046)
  t522 = (extract<31:0>(v6065) & extract<31:0>(v5975))
  t523 = extract<63:56>(v6108)
  t524 = extract<55:48>(v6108)
  t525 = extract<47:40>(v6108)
  t526 = extract<39:32>(v6108)
  t527 = extract<31:24>(v6107)
  t528 = extract<23:16>(v6107)
  t529 = extract<15:8>(v6107)
  t530 = extract<63:56>(v6137)
  t531 = extract<55:48>(v6137)
  t532 = extract<47:40>(v6137)
  t533 = extract<39:32>(v6137)
  t534 = extract<31:24>(v6137)
  t535 = extract<23:16>(v6137)
  t536 = extract<15:8>(v6137)
  t537 = extract<63:56>(v6653)
  t538 = extract<55:48>(v6653)
  t539 = extract<47:40>(v6653)
  t540 = extract<39:32>(v6653)
  t541 = extract<31:24>(v6653)
  t542 = extract<23:16>(v6653)
  t543 = extract<15:8>(v6653)
  t544 = extract<63:56>(v7553)
  t545 = extract<55:48>(v7553)
  t546 = extract<47:40>(v7553)
  t547 = extract<39:32>(v7553)
  t548 = extract<31:24>(v7553)
  t549 = extract<23:16>(v7553)
  t550 = extract<15:8>(v7553)
  t551 = extract<63:56>(v7561)
  t552 = extract<55:48>(v7561)
  t553 = extract<47:40>(v7561)
  t554 = extract<39:32>(v7561)
  t555 = extract<31:24>(v7561)
  t556 = extract<23:16>(v7561)
  t557 = extract<15:8>(v7561)
  t558 = extract<63:56>(v7726)
  t559 = extract<55:48>(v7726)
  t560 = extract<47:40>(v7726)
  t561 = extract<39:32>(v7726)
  t562 = extract<31:24>(v7726)
  t563 = extract<23:16>(v7726)
  t564 = extract<15:8>(v7726)
  t565 = extract<63:56>(v7822)
  t566 = extract<55:48>(v7822)
  t567 = extract<47:40>(v7822)
  t568 = extract<39:32>(v7822)
  t569 = extract<31:24>(v7822)
  t570 = extract<23:16>(v7822)
  t571 = extract<15:8>(v7822)
  t572 = extract<63:56>(v7952)
  t573 = extract<55:48>(v7952)
  t574 = extract<47:40>(v7952)
  t575 = extract<39:32>(v7952)
  t576 = extract<31:24>(v7952)
  t577 = extract<23:16>(v7952)
  t578 = extract<15:8>(v7952)
  t579 = (v8144 - v8135)
  t580 = ((extract<31:0>(v8160) + 0x3f) + zext<?>(v8169))
  t581 = extract<63:56>(v8355)
  t582 = extract<55:48>(v8355)
  t583 = extract<47:40>(v8355)
  t584 = extract<39:32>(v8355)
  t585 = extract<31:24>(v8355)
  t586 = extract<23:16>(v8355)
  t587 = extract<15:8>(v8355)
  t588 = extract<63:56>(v8545)
  t589 = extract<55:48>(v8545)
  t590 = extract<47:40>(v8545)
  t591 = extract<39:32>(v8545)
  t592 = extract<31:24>(v8545)
  t593 = extract<23:16>(v8545)
  t594 = extract<15:8>(v8545)
  t595 = (v8698 - v8115)
  t596 = ((extract<31:0>(v8705) + 0x3f) + zext<?>(v8714))
  t597 = extract<63:56>(v8647)
  t598 = extract<55:48>(v8647)
  t599 = extract<47:40>(v8647)
  t600 = extract<39:32>(v8647)
  t601 = extract<31:24>(v8647)
  t602 = extract<23:16>(v8647)
  t603 = extract<15:8>(v8647)
  t604 = extract<63:56>(v8868)
  t605 = extract<55:48>(v8868)
  t606 = extract<47:40>(v8868)
  t607 = extract<39:32>(v8868)
  t608 = extract<31:24>(v8868)
  t609 = extract<23:16>(v8868)
  t610 = extract<15:8>(v8868)
  t611 = extract<63:56>(v8901)
  t612 = extract<55:48>(v8901)
  t613 = extract<47:40>(v8901)
  t614 = extract<39:32>(v8901)
  t615 = extract<31:24>(v8901)
  t616 = extract<23:16>(v8901)
  t617 = extract<15:8>(v8901)
  t618 = extract<63:56>(v8963)
  t619 = extract<55:48>(v8963)
  t620 = extract<47:40>(v8963)
  t621 = extract<39:32>(v8963)
  t622 = extract<31:24>(v8963)
  t623 = extract<23:16>(v8963)
  t624 = extract<15:8>(v8963)
  t625 = extract<63:56>(v8986)
  t626 = extract<55:48>(v8986)
  t627 = extract<47:40>(v8986)
  t628 = extract<39:32>(v8986)
  t629 = extract<31:24>(v8986)
  t630 = extract<23:16>(v8986)
  t631 = extract<15:8>(v8986)
  t632 = extract<63:56>(v9051)
  t633 = extract<55:48>(v9051)
  t634 = extract<47:40>(v9051)
  t635 = extract<39:32>(v9051)
  t636 = extract<31:24>(v9051)
  t637 = extract<23:16>(v9051)
  t638 = extract<15:8>(v9051)
  t639 = extract<63:56>(v9136)
  t640 = extract<55:48>(v9136)
  t641 = extract<47:40>(v9136)
  t642 = extract<39:32>(v9136)
  t643 = extract<31:24>(v9136)
  t644 = extract<23:16>(v9136)
  t645 = extract<15:8>(v9136)
  t646 = extract<63:56>(v9338)
  t647 = extract<55:48>(v9338)
  t648 = extract<47:40>(v9338)
  t649 = extract<39:32>(v9338)
  t650 = extract<31:24>(v9338)
  t651 = extract<23:16>(v9338)
  t652 = extract<15:8>(v9338)
  t653 = extract<63:56>(v9473)
  t654 = extract<55:48>(v9473)
  t655 = extract<47:40>(v9473)
  t656 = extract<39:32>(v9473)
  t657 = extract<31:24>(v9473)
  t658 = extract<23:16>(v9473)
  t659 = extract<15:8>(v9473)
  t660 = extract<63:56>(v9576)
  t661 = extract<55:48>(v9576)
  t662 = extract<47:40>(v9576)
  t663 = extract<39:32>(v9576)
  t664 = extract<31:24>(v9576)
  t665 = extract<23:16>(v9576)
  t666 = extract<15:8>(v9576)
  t667 = extract<63:56>(v9823)
  t668 = extract<55:48>(v9823)
  t669 = extract<47:40>(v9823)
  t670 = extract<39:32>(v9823)
  t671 = extract<31:24>(v9823)
  t672 = extract<23:16>(v9823)
  t673 = extract<15:8>(v9823)
  t674 = extract<63:56>(v9831)
  t675 = extract<55:48>(v9831)
  t676 = extract<47:40>(v9831)
  t677 = extract<39:32>(v9831)
  t678 = extract<31:24>(v9831)
  t679 = extract<23:16>(v9831)
  t680 = extract<15:8>(v9831)
  t681 = extract<63:56>(v9863)
  t682 = extract<55:48>(v9863)
  t683 = extract<47:40>(v9863)
  t684 = extract<39:32>(v9863)
  t685 = extract<31:24>(v9863)
  t686 = extract<23:16>(v9863)
  t687 = extract<15:8>(v9863)
  t688 = extract<63:56>(v9861)
  t689 = extract<55:48>(v9861)
  t690 = extract<47:40>(v9861)
  t691 = extract<39:32>(v9861)
  t692 = extract<31:24>(v9861)
  t693 = extract<23:16>(v9861)
  t694 = extract<15:8>(v9861)
  t695 = extract<7:0>(v10009)
  t696 = (0x2 * extract<7:0>(v10009))
  t697 = (0x3 * extract<7:0>(v10009))
  t698 = (0x4 * extract<7:0>(v10009))
  t699 = (0x5 * extract<7:0>(v10009))
  t700 = (0x6 * extract<7:0>(v10009))
  t701 = (0x7 * extract<7:0>(v10009))
  t702 = (0x8 * extract<7:0>(v10009))
  t703 = (0x9 * extract<7:0>(v10009))
  t704 = (0xa * extract<7:0>(v10009))
  t705 = (0xb * extract<7:0>(v10009))
  t706 = (0xc * extract<7:0>(v10009))
  t707 = (0xd * extract<7:0>(v10009))
  t708 = (0xe * extract<7:0>(v10009))
  t709 = (0xf * extract<7:0>(v10009))
  t710 = (0x10 * extract<7:0>(v10009))
  t711 = (0x11 * extract<7:0>(v10009))
  t712 = (0x12 * extract<7:0>(v10009))
  t713 = (0x13 * extract<7:0>(v10009))
  t714 = (0x14 * extract<7:0>(v10009))
  t715 = (0x15 * extract<7:0>(v10009))
  t716 = (0x16 * extract<7:0>(v10009))
  t717 = (0x17 * extract<7:0>(v10009))
  t718 = (0x18 * extract<7:0>(v10009))
  t719 = (0x19 * extract<7:0>(v10009))
  t720 = (0x1a * extract<7:0>(v10009))
  t721 = (0x1b * extract<7:0>(v10009))
  t722 = (0x1c * extract<7:0>(v10009))
  t723 = (0x1d * extract<7:0>(v10009))
  t724 = (0x1e * extract<7:0>(v10009))
  t725 = (0x1f * extract<7:0>(v10009))
  t726 = (0x20 * extract<7:0>(v10009))
  t727 = (0x21 * extract<7:0>(v10009))
  t728 = (0x22 * extract<7:0>(v10009))
  t729 = (0x23 * extract<7:0>(v10009))
  t730 = (0x24 * extract<7:0>(v10009))
  t731 = (0x25 * extract<7:0>(v10009))
  t732 = (0x26 * extract<7:0>(v10009))
  t733 = (0x27 * extract<7:0>(v10009))
  t734 = (0x28 * extract<7:0>(v10009))
  t735 = (0x29 * extract<7:0>(v10009))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140181acd: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141e4b2b5: mov rbp, rsp
    rbp = v2796;

    // 0x141e4b2bf: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141e4b2ca: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141e4b2d3: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141e4b2dc: mov r13, qword ptr [r12 + 0x1a8]
    r13 = v2757;

    // 0x141e4b31b: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x141e4b32d: mov rcx, r11
    rcx = v2921;

    // 0x141e4b34c: imul rdx, r9
    rdx = v2941;

    // 0x141e4b356: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x141e4b377: mov r14, qword ptr [r12 + 0x88]
    r14 = v2058;

    // 0x141e4b386: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x141e4b395: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x141e4b3a4: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x141e4b3b0: mov r15, qword ptr [r12 + 0xf8]
    r15 = v2053;

    // 0x141e4b3b8: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x141e4b3c4: mov r8, qword ptr [r12 + 0x120]
    r8 = v2057;

    // 0x141e4b3d0: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x141e4b3df: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x141e4b3ee: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x141e4b3fd: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2729;

    // 0x141e4b40c: mov rdx, qword ptr [r12 + 0x1a0]
    rdx = v2742;

    // 0x141e4b436: mov rdi, r11
    rdi = v2921;

    // 0x141e4b449: imul r8, r9
    r8 = v3180;

    // 0x141e4b46e: mov rdi, r11
    rdi = v2921;

    // 0x141e4b481: imul r8, r9
    r8 = v3242;

    // 0x141e4b4a6: mov rdi, r11
    rdi = v2921;

    // 0x141e4b4b9: imul r8, r9
    r8 = v3304;

    // 0x141e4b4de: mov rsi, r11
    rsi = v2921;

    // 0x141e4b4f1: imul rdi, r9
    rdi = v3366;

    // 0x141e4b516: mov rsi, r11
    rsi = v2921;

    // 0x141e4b529: imul rdi, r9
    rdi = v3428;

    // 0x141e4b54e: mov rsi, r11
    rsi = v2921;

    // 0x141e4b561: imul rdi, r9
    rdi = v3490;

    // 0x141e4b575: mov rax, qword ptr [rbp - 0xc0]
    rax = v3094;

    // 0x141e4b58d: mov rsi, r11
    rsi = v2921;

    // 0x141e4b5a0: imul rdi, r9
    rdi = v3554;

    // 0x141e4b5b4: mov rax, qword ptr [rbp - 0xb8]
    rax = v3081;

    // 0x141e4b5cc: mov rsi, r11
    rsi = v2921;

    // 0x141e4b5df: imul rdi, r9
    rdi = v3618;

    // 0x141e4b604: mov rsi, r11
    rsi = v2921;

    // 0x141e4b617: imul rdi, r9
    rdi = v3688;

    // 0x141e4b63c: mov rsi, r11
    rsi = v2921;

    // 0x141e4b653: imul rdi, r9
    rdi = v3769;

    // 0x141e4b690: imul rdi, r9
    rdi = v3859;

    // 0x141e4b6a4: mov rax, qword ptr [rbp - 0x10]
    rax = v2831;

    // 0x141e4b6d3: add r8, qword ptr [rbp - 0x58]
    r8 = t1;

    // 0x141e4b6d7: mov r9, qword ptr [rbp - 0x90]
    r9 = v3014;

    // 0x141e4b6de: mov r11, r9
    r11 = v3938;

    // 0x141e4b6e1: sub r11, r8
    r11 = t2;

    // 0x141e4b6ee: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3040;

    // 0x141e4b6f2: mov r14, rsi
    r14 = v3952;

    // 0x141e4b6f5: xor r14, rbx
    r14 = v3950;

    // 0x141e4b6fc: mov rcx, r14
    rcx = v3963;

    // 0x141e4b703: mov rax, r14
    rax = v3963;

    // 0x141e4b70d: add rdi, r11
    rdi = t3;

    // 0x141e4b721: mov rbx, rsi
    rbx = v3952;

    // 0x141e4b724: xor rbx, r11
    rbx = v4011;

    // 0x141e4b72b: mov rcx, rbx
    rcx = v4022;

    // 0x141e4b732: mov r14, rbx
    r14 = v4022;

    // 0x141e4b75d: mov r14, rsi
    r14 = v3952;

    // 0x141e4b760: xor r14, rbx
    r14 = v4078;

    // 0x141e4b767: mov rcx, r14
    rcx = v4089;

    // 0x141e4b76e: mov r15, r14
    r15 = v4089;

    // 0x141e4b795: or rcx, r11
    rcx = v4071;

    // 0x141e4b7a5: mov r14, rsi
    r14 = v3952;

    // 0x141e4b7a8: xor r14, r11
    r14 = v4172;

    // 0x141e4b7af: mov rcx, r14
    rcx = v4183;

    // 0x141e4b7b6: mov r15, r14
    r15 = v4183;

    // 0x141e4b7e1: imul rdi, rax
    rdi = v3992;

    // 0x141e4b7e5: mov r14, rax
    r14 = v4244;

    // 0x141e4b801: mov rcx, r10
    rcx = v4276;

    // 0x141e4b804: sub rcx, r8
    rcx = t4;

    // 0x141e4b807: sub rcx, rdi
    rcx = t5;

    // 0x141e4b814: add r11, rcx
    r11 = t6;

    // 0x141e4b817: add rdi, r8
    rdi = t7;

    // 0x141e4b81a: mov r8, qword ptr [rbp - 0x50]
    r8 = v2885;

    // 0x141e4b81e: or r8, rax
    r8 = v4274;

    // 0x141e4b821: mov rsi, rax
    rsi = v4274;

    // 0x141e4b828: add rdi, r11
    rdi = v4306;

    // 0x141e4b843: mov rbx, r13
    rbx = v2857;

    // 0x141e4b866: mov rcx, r14
    rcx = v4255;

    // 0x141e4b869: imul r11, r14
    r11 = v4371;

    // 0x141e4b86d: mov r15, r10
    r15 = v4276;

    // 0x141e4b870: mov r13, r10
    r13 = v4276;

    // 0x141e4b873: mov rax, r9
    rax = v3938;

    // 0x141e4b879: mov r14, r15
    r14 = v4391;

    // 0x141e4b87c: mov r9, r15
    r9 = v4391;

    // 0x141e4b899: mov r10, rax
    r10 = v4389;

    // 0x141e4b8a3: add rdi, r15
    rdi = v4450;

    // 0x141e4b8e3: imul r15, rcx
    r15 = v4508;

    // 0x141e4b8f7: add r11, r14
    r11 = v4544;

    // 0x141e4b93d: or r15, r14
    r15 = v4594;

    // 0x141e4b94d: add r14, qword ptr [rbp - 0x58]
    r14 = t8;

    // 0x141e4b951: sub r14, r15
    r14 = v4660;

    // 0x141e4b965: add r12, r14
    r12 = t9;

    // 0x141e4b968: mov rdx, rcx
    rdx = v4379;

    // 0x141e4b96f: imul r12, rcx
    r12 = v4689;

    // 0x141e4b973: mov rcx, r13
    rcx = v4387;

    // 0x141e4b976: sub rcx, r15
    rcx = v4714;

    // 0x141e4b979: lea r14, [r12 + r15]
    r14 = v4710;

    // 0x141e4b97d: sub rcx, r12
    rcx = t10;

    // 0x141e4b995: mov r10, qword ptr [rbp - 0x20]
    r10 = v2917;

    // 0x141e4b9c9: imul r14, rdx
    r14 = v4769;

    // 0x141e4b9d0: imul r9, qword ptr [rbp - 8]
    r9 = v4808;

    // 0x141e4b9d5: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2921;

    // 0x141e4b9ec: mov rdx, rcx
    rdx = v4738;

    // 0x141e4b9ef: mov r8, rcx
    r8 = v4738;

    // 0x141e4b9f2: mov r13, qword ptr [rbp - 0x48]
    r13 = v3055;

    // 0x141e4b9f6: or r8, r13
    r8 = v4852;

    // 0x141e4b9f9: lea r15, [rcx + r13]
    r15 = v4852;

    // 0x141e4ba04: mov r12, r15
    r12 = v4861;

    // 0x141e4ba0a: mov r11, rsi
    r11 = v4323;

    // 0x141e4ba35: mov rcx, r13
    rcx = v4852;

    // 0x141e4ba38: mov rsi, rax
    rsi = v4592;

    // 0x141e4ba3b: and rcx, rax
    rcx = t11;

    // 0x141e4ba3e: and r12, rax
    r12 = t12;

    // 0x141e4ba41: shr r13, 0x27
    r13 = t13;

    // 0x141e4ba4b: or eax, r13d
    rax = t14;

    // 0x141e4ba51: adc edx, r13d
    rdx = t15;

    // 0x141e4ba5a: sbb edx, eax
    rdx = t16;

    // 0x141e4ba5c: shl rdx, 0x27
    rdx = t17;

    // 0x141e4ba60: or rdx, r15
    rdx = v5019;

    // 0x141e4ba6a: mov rax, rdx
    rax = v5026;

    // 0x141e4ba6d: sub rax, r10
    rax = t18;

    // 0x141e4ba7a: add rdx, rax
    rdx = t19;

    // 0x141e4ba8a: mov r13, qword ptr [rbp - 8]
    r13 = v2915;

    // 0x141e4ba8e: imul rdx, r13
    rdx = v5056;

    // 0x141e4ba92: add rax, rdx
    rax = t20;

    // 0x141e4baa6: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2917;

    // 0x141e4baaa: mov r9, rcx
    r9 = v5108;

    // 0x141e4baad: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3014;

    // 0x141e4bad7: imul rax, r13
    rax = v5149;

    // 0x141e4badb: mov r15, qword ptr [rbp - 0x70]
    r15 = v4391;

    // 0x141e4badf: mov r9, r15
    r9 = v5161;

    // 0x141e4baff: add rdx, r10
    rdx = v5199;

    // 0x141e4bb33: mov r14, rsi
    r14 = v5112;

    // 0x141e4bb4c: mov r11, qword ptr [rbp - 0x68]
    r11 = v4379;

    // 0x141e4bb50: imul r10, r11
    r10 = v5258;

    // 0x141e4bb57: imul r9, r13
    r9 = v5308;

    // 0x141e4bb6b: mov rcx, r15
    rcx = v5161;

    // 0x141e4bb7e: imul rax, r13
    rax = v5349;

    // 0x141e4bb92: mov rbx, qword ptr [rbp - 0x10]
    rbx = v2831;

    // 0x141e4bb96: mov r14, rbx
    r14 = v5379;

    // 0x141e4bb99: xor r14, rdi
    r14 = t21;

    // 0x141e4bb9c: imul r14, rdi
    r14 = t22;

    // 0x141e4bba0: mov rcx, r14
    rcx = v5390;

    // 0x141e4bba3: shr rcx, 0x3c
    rcx = t23;

    // 0x141e4bba7: mov r8, r14
    r8 = v5390;

    // 0x141e4bbaa: shr r8, 0x20
    r8 = t24;

    // 0x141e4bbae: shr r8, cl
    r8 = t25;

    // 0x141e4bbbb: mov r15, rbx
    r15 = v5379;

    // 0x141e4bbbe: xor r15, rax
    r15 = t26;

    // 0x141e4bbc1: imul r15, rax
    r15 = t27;

    // 0x141e4bbc5: mov rcx, r15
    rcx = v5430;

    // 0x141e4bbc8: shr rcx, 0x3c
    rcx = t28;

    // 0x141e4bbcc: mov rsi, r15
    rsi = v5430;

    // 0x141e4bbcf: shr rsi, 0x20
    rsi = t29;

    // 0x141e4bbd3: shr rsi, cl
    rsi = t30;

    // 0x141e4bbd6: xor r8, r14
    r8 = t31;

    // 0x141e4bbd9: imul r8, rdi
    r8 = t32;

    // 0x141e4bbdd: xor rsi, r15
    rsi = t33;

    // 0x141e4bbe0: imul rsi, rax
    rsi = t34;

    // 0x141e4bbee: mov r14, rbx
    r14 = v5379;

    // 0x141e4bbf1: xor r14, rax
    r14 = t35;

    // 0x141e4bbf4: imul r14, rax
    r14 = t36;

    // 0x141e4bbf8: mov rcx, r14
    rcx = v5492;

    // 0x141e4bbfb: shr rcx, 0x3c
    rcx = t37;

    // 0x141e4bbff: mov rdi, r14
    rdi = v5492;

    // 0x141e4bc02: shr rdi, 0x20
    rdi = t38;

    // 0x141e4bc06: shr rdi, cl
    rdi = t39;

    // 0x141e4bc09: xor rdi, r14
    rdi = t40;

    // 0x141e4bc0c: imul rdi, rax
    rdi = t41;

    // 0x141e4bc10: xor rdi, r8
    rdi = t42;

    // 0x141e4bc1d: mov r14, rbx
    r14 = v5379;

    // 0x141e4bc20: xor r14, rax
    r14 = t43;

    // 0x141e4bc23: imul r14, rax
    r14 = t44;

    // 0x141e4bc27: mov rcx, r14
    rcx = v5550;

    // 0x141e4bc2a: shr rcx, 0x3c
    rcx = t45;

    // 0x141e4bc2e: mov r15, r14
    r15 = v5550;

    // 0x141e4bc31: shr r15, 0x20
    r15 = t46;

    // 0x141e4bc35: shr r15, cl
    r15 = t47;

    // 0x141e4bc42: xor rcx, rdi
    rcx = t48;

    // 0x141e4bc45: xor r15, r14
    r15 = t49;

    // 0x141e4bc48: imul r15, rax
    r15 = t50;

    // 0x141e4bc4c: xor r15, r8
    r15 = t51;

    // 0x141e4bc59: xor rax, r15
    rax = t52;

    // 0x141e4bc5c: xor rsi, r8
    rsi = t53;

    // 0x141e4bc6d: add rdi, rsi
    rdi = t54;

    // 0x141e4bc73: or rax, rcx
    rax = t55;

    // 0x141e4bc76: sete r14b
    r14 = t56;

    // 0x141e4bc84: mov r15, rbx
    r15 = v5379;

    // 0x141e4bc87: xor r15, rax
    r15 = t57;

    // 0x141e4bc8a: imul r15, rax
    r15 = t58;

    // 0x141e4bc8e: mov rcx, r15
    rcx = v5670;

    // 0x141e4bc91: shr rcx, 0x3c
    rcx = t59;

    // 0x141e4bc95: mov r12, r15
    r12 = v5670;

    // 0x141e4bc98: shr r12, 0x20
    r12 = t60;

    // 0x141e4bc9c: shr r12, cl
    r12 = t61;

    // 0x141e4bcad: xor r12, r15
    r12 = t62;

    // 0x141e4bcb0: imul r12, rax
    r12 = t63;

    // 0x141e4bcb4: xor r12, r8
    r12 = t64;

    // 0x141e4bcce: movzx ecx, byte ptr [rax + r10]
    rcx = t65;

    // 0x141e4bcd8: sete al
    rax = t66;

    // 0x141e4bcdb: and eax, r14d
    rax = t67;

    // 0x141e4bcde: mov rsi, rax
    rsi = v5750;

    // 0x141e4bcef: mov r10, rcx
    r10 = v5743;

    // 0x141e4bcf2: mov rbx, rcx
    rbx = v5743;

    // 0x141e4bcf5: xor r10, r9
    r10 = t68;

    // 0x141e4bcf8: imul r10, r9
    r10 = t69;

    // 0x141e4bcfc: mov rcx, r10
    rcx = v5783;

    // 0x141e4bcff: shr rcx, 0x3c
    rcx = t70;

    // 0x141e4bd03: mov r8, r10
    r8 = v5783;

    // 0x141e4bd06: shr r8, 0x20
    r8 = t71;

    // 0x141e4bd0a: shr r8, cl
    r8 = t72;

    // 0x141e4bd17: mov r14, rbx
    r14 = v5774;

    // 0x141e4bd1a: xor r14, rax
    r14 = t73;

    // 0x141e4bd1d: imul r14, rax
    r14 = t74;

    // 0x141e4bd21: mov rcx, r14
    rcx = v5823;

    // 0x141e4bd24: shr rcx, 0x3c
    rcx = t75;

    // 0x141e4bd28: mov rdx, r14
    rdx = v5823;

    // 0x141e4bd2b: shr rdx, 0x20
    rdx = t76;

    // 0x141e4bd2f: shr rdx, cl
    rdx = t77;

    // 0x141e4bd32: xor r8, r10
    r8 = t78;

    // 0x141e4bd35: imul r8, r9
    r8 = t79;

    // 0x141e4bd39: xor rdx, r14
    rdx = t80;

    // 0x141e4bd3c: imul rdx, rax
    rdx = t81;

    // 0x141e4bd40: xor r8, rdx
    r8 = t82;

    // 0x141e4bd4d: xor rax, r8
    rax = t83;

    // 0x141e4bd5a: mov r9, rbx
    r9 = v5774;

    // 0x141e4bd5d: xor r9, r8
    r9 = t84;

    // 0x141e4bd60: imul r9, r8
    r9 = t85;

    // 0x141e4bd64: mov rcx, r9
    rcx = v5901;

    // 0x141e4bd67: shr rcx, 0x3c
    rcx = t86;

    // 0x141e4bd6b: mov r10, r9
    r10 = v5901;

    // 0x141e4bd6e: shr r10, 0x20
    r10 = t87;

    // 0x141e4bd72: shr r10, cl
    r10 = t88;

    // 0x141e4bd75: xor r10, r9
    r10 = t89;

    // 0x141e4bd78: imul r10, r8
    r10 = t90;

    // 0x141e4bd7c: xor r10, rdx
    r10 = t91;

    // 0x141e4bd89: xor rcx, r10
    rcx = t92;

    // 0x141e4bd8c: imul rdi, rsi
    rdi = t93;

    // 0x141e4bd93: or rcx, rax
    rcx = t94;

    // 0x141e4bd96: sete r8b
    r8 = t95;

    // 0x141e4bda4: mov r9, rbx
    r9 = v5774;

    // 0x141e4bdae: xor r9, rax
    r9 = t96;

    // 0x141e4bdb1: imul r9, rax
    r9 = t97;

    // 0x141e4bdb5: mov rcx, r9
    rcx = v5999;

    // 0x141e4bdb8: shr rcx, 0x3c
    rcx = t98;

    // 0x141e4bdbc: mov r10, r9
    r10 = v5999;

    // 0x141e4bdbf: shr r10, 0x20
    r10 = t99;

    // 0x141e4bdc3: shr r10, cl
    r10 = t100;

    // 0x141e4bdc6: xor r10, r9
    r10 = t101;

    // 0x141e4bdc9: imul r10, rax
    r10 = t102;

    // 0x141e4bdcd: xor r10, rdx
    r10 = t103;

    // 0x141e4bddf: sete cl
    rcx = t104;

    // 0x141e4bde2: mov rsi, rcx
    rsi = v6063;

    // 0x141e4bdef: mov r9, rbx
    r9 = v5774;

    // 0x141e4bdf2: xor r9, rax
    r9 = t105;

    // 0x141e4bdf5: imul r9, rax
    r9 = t106;

    // 0x141e4bdf9: mov rcx, r9
    rcx = v6078;

    // 0x141e4bdfc: shr rcx, 0x3c
    rcx = t107;

    // 0x141e4be00: mov r10, r9
    r10 = v6078;

    // 0x141e4be03: shr r10, 0x20
    r10 = t108;

    // 0x141e4be07: shr r10, cl
    r10 = t109;

    // 0x141e4be0a: and esi, r8d
    rsi = t110;

    // 0x141e4be11: xor r10, r9
    r10 = t111;

    // 0x141e4be14: imul r10, rax
    r10 = t112;

    // 0x141e4be18: xor r10, rdx
    r10 = t113;

    // 0x141e4be22: mov rax, r10
    rax = v6137;

    // 0x141e4be25: sub rax, rdi
    rax = t114;

    // 0x141e4be32: add r14, rax
    r14 = t115;

    // 0x141e4be35: imul r14, rsi
    r14 = t116;

    // 0x141e4be39: add r14, rdi
    r14 = t117;

    // 0x141e4be46: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4566;

    // 0x141e4be4a: mov rax, rsi
    rax = v6189;

    // 0x141e4be4d: xor rax, r8
    rax = v6187;

    // 0x141e4be54: mov rcx, rax
    rcx = v6200;

    // 0x141e4be5b: mov rdi, rax
    rdi = v6200;

    // 0x141e4be72: mov r9, rsi
    r9 = v6189;

    // 0x141e4be75: xor r9, rax
    r9 = v6236;

    // 0x141e4be7c: mov rcx, r9
    rcx = v6247;

    // 0x141e4be83: mov rdx, r9
    rdx = v6247;

    // 0x141e4bea5: mov r8, rsi
    r8 = v6189;

    // 0x141e4bea8: xor r8, rax
    r8 = v6298;

    // 0x141e4beaf: mov rcx, r8
    rcx = v6309;

    // 0x141e4beb6: mov r9, r8
    r9 = v6309;

    // 0x141e4bef1: xor rsi, rax
    rsi = v6381;

    // 0x141e4bef8: mov rcx, rsi
    rcx = v6390;

    // 0x141e4beff: mov r8, rsi
    r8 = v6390;

    // 0x141e4bf20: mov r15, qword ptr [rbp - 0x88]
    r15 = v4343;

    // 0x141e4bf3b: sub rbx, r14
    rbx = t118;

    // 0x141e4bf3e: imul rbx, rcx
    rbx = v6470;

    // 0x141e4bf55: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3040;

    // 0x141e4bf59: xor rdx, rax
    rdx = v6498;

    // 0x141e4bf60: mov rcx, rdx
    rcx = v6509;

    // 0x141e4bf67: mov rdi, rdx
    rdi = v6509;

    // 0x141e4bf86: sub rdi, r14
    rdi = t119;

    // 0x141e4bf89: sub rdi, rbx
    rdi = t120;

    // 0x141e4bf96: mov r11, qword ptr [rbp - 0xa0]
    r11 = v3120;

    // 0x141e4bf9d: mov r8, r11
    r8 = v6599;

    // 0x141e4bfa7: mov rcx, r8
    rcx = v6610;

    // 0x141e4bfae: mov rdx, r8
    rdx = v6610;

    // 0x141e4bfb5: shr rdx, cl
    rdx = v6625;

    // 0x141e4bfc2: add r9, rdi
    r9 = t121;

    // 0x141e4bfc5: imul r9, rsi
    r9 = v6641;

    // 0x141e4bfc9: lea rcx, [rbx + r9]
    rcx = t122;

    // 0x141e4bfd1: add rcx, r14
    rcx = t123;

    // 0x141e4bfde: sub rdi, rcx
    rdi = t124;

    // 0x141e4bff2: mov r10, r11
    r10 = v6599;

    // 0x141e4bffc: mov rcx, r10
    rcx = v6706;

    // 0x141e4c003: mov rax, r10
    rax = v6706;

    // 0x141e4c021: mov r10, r11
    r10 = v6599;

    // 0x141e4c024: mov r12, r11
    r12 = v6599;

    // 0x141e4c02e: mov rcx, r10
    rcx = v6766;

    // 0x141e4c035: mov r11, r10
    r11 = v6766;

    // 0x141e4c03c: shr r11, cl
    r11 = v6781;

    // 0x141e4c066: mov r13, qword ptr [rbp - 0x38]
    r13 = v4323;

    // 0x141e4c089: mov r10, r12
    r10 = v6757;

    // 0x141e4c093: mov rcx, r10
    rcx = v6879;

    // 0x141e4c09a: mov r11, r10
    r11 = v6879;

    // 0x141e4c0d8: mov r8, r12
    r8 = v6757;

    // 0x141e4c0e2: mov rcx, r8
    rcx = v6967;

    // 0x141e4c0e9: mov r10, r8
    r10 = v6967;

    // 0x141e4c101: mov r8, r10
    r8 = v7007;

    // 0x141e4c104: sub r8, r14
    r8 = t125;

    // 0x141e4c107: sub r8, rbx
    r8 = t126;

    // 0x141e4c10a: sub r8, r9
    r8 = t127;

    // 0x141e4c10d: sub r8, rdi
    r8 = v7043;

    // 0x141e4c11a: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3133;

    // 0x141e4c121: mov r11, rdx
    r11 = v7061;

    // 0x141e4c12b: mov rcx, r11
    rcx = v7072;

    // 0x141e4c132: mov rax, r11
    rax = v7072;

    // 0x141e4c146: add rsi, r8
    rsi = t128;

    // 0x141e4c15a: mov r10, rdx
    r10 = v7061;

    // 0x141e4c164: mov rcx, r10
    rcx = v7133;

    // 0x141e4c16b: mov r11, r10
    r11 = v7133;

    // 0x141e4c196: mov r11, rdx
    r11 = v7061;

    // 0x141e4c1a0: mov rcx, r11
    rcx = v7200;

    // 0x141e4c1a7: mov r12, r11
    r12 = v7200;

    // 0x141e4c1e4: mov r10, rdx
    r10 = v7061;

    // 0x141e4c1ee: mov rcx, r10
    rcx = v7291;

    // 0x141e4c1f5: mov r12, r10
    r12 = v7291;

    // 0x141e4c22a: mov r12, rdx
    r12 = v7061;

    // 0x141e4c234: mov rcx, r12
    rcx = v7375;

    // 0x141e4c23b: mov rdx, r12
    rdx = v7375;

    // 0x141e4c25d: mov rax, rdx
    rax = v7424;

    // 0x141e4c260: sub rax, r14
    rax = t129;

    // 0x141e4c263: sub rax, rbx
    rax = t130;

    // 0x141e4c266: sub rax, r9
    rax = t131;

    // 0x141e4c269: sub rax, rdi
    rax = v7460;

    // 0x141e4c26c: sub rax, rsi
    rax = v7468;

    // 0x141e4c279: add rcx, rax
    rcx = t132;

    // 0x141e4c27c: add r14, qword ptr [rbp - 0xc8]
    r14 = t133;

    // 0x141e4c283: add r14, qword ptr [rbp - 0x60]
    r14 = t134;

    // 0x141e4c287: add r14, rdi
    r14 = v7502;

    // 0x141e4c28a: add r14, rsi
    r14 = v7510;

    // 0x141e4c297: add rax, r14
    rax = t135;

    // 0x141e4c29e: mov r14, r8
    r14 = v7406;

    // 0x141e4c2a5: add rax, rcx
    rax = v7528;

    // 0x141e4c2a8: mov rdi, rax
    rdi = v7553;

    // 0x141e4c2b9: mov r13, qword ptr [rbp - 0x88]
    r13 = v4343;

    // 0x141e4c2d0: mov rdx, rax
    rdx = v7587;

    // 0x141e4c2d3: mov r10, qword ptr [rbp - 0x10]
    r10 = v2831;

    // 0x141e4c2d7: sub rdx, r10
    rdx = t136;

    // 0x141e4c2da: mov rbx, qword ptr [rbp - 0x18]
    rbx = v6450;

    // 0x141e4c2de: imul rdx, rbx
    rdx = v7599;

    // 0x141e4c2e5: mov r11, r13
    r11 = v7576;

    // 0x141e4c2ee: mov r8, qword ptr [rbp - 0x98]
    r8 = v4339;

    // 0x141e4c2f5: mov rsi, r8
    rsi = v7632;

    // 0x141e4c2fb: mov rcx, r10
    rcx = v7597;

    // 0x141e4c2fe: add rcx, rdx
    rcx = t137;

    // 0x141e4c301: sub rsi, rcx
    rsi = t138;

    // 0x141e4c304: mov r10, qword ptr [rbp - 8]
    r10 = v6545;

    // 0x141e4c308: imul rsi, r10
    rsi = v7653;

    // 0x141e4c30c: add rcx, rsi
    rcx = t139;

    // 0x141e4c30f: add rsi, rdx
    rsi = t140;

    // 0x141e4c312: or r14, r15
    r14 = v6949;

    // 0x141e4c315: mov rdx, r14
    rdx = v7683;

    // 0x141e4c318: mov r9, qword ptr [rbp - 0x28]
    r9 = v6842;

    // 0x141e4c31c: or rdx, r9
    rdx = v7692;

    // 0x141e4c31f: neg rsi
    rsi = t141;

    // 0x141e4c326: mov r15, rdx
    r15 = v7694;

    // 0x141e4c32d: add rsi, rcx
    rsi = v7667;

    // 0x141e4c330: mov r13, qword ptr [rbp - 0xf0]
    r13 = v2673;

    // 0x141e4c33f: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2844;

    // 0x141e4c343: sub rax, rcx
    rax = t142;

    // 0x141e4c346: imul rax, rbx
    rax = v7760;

    // 0x141e4c34a: add rcx, rax
    rcx = t143;

    // 0x141e4c34d: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v4738;

    // 0x141e4c354: sub rdx, rcx
    rdx = t144;

    // 0x141e4c357: imul rdx, r10
    rdx = v7782;

    // 0x141e4c35b: add rcx, rdx
    rcx = t145;

    // 0x141e4c35e: add rdx, rax
    rdx = t146;

    // 0x141e4c361: neg rdx
    rdx = t147;

    // 0x141e4c368: add rdx, rcx
    rdx = v7794;

    // 0x141e4c37a: or rcx, qword ptr [rbp - 0x50]
    rcx = v2885;

    // 0x141e4c37e: mov rax, qword ptr [rbp - 0x110]
    rax = v2949;

    // 0x141e4c385: sub rax, r8
    rax = v7861;

    // 0x141e4c388: or rcx, r9
    rcx = v7692;

    // 0x141e4c38b: or rcx, r14
    rcx = v7683;

    // 0x141e4c38e: or rcx, r10
    rcx = v7661;

    // 0x141e4c391: imul rax, rcx
    rax = v7863;

    // 0x141e4c395: mov rdx, rcx
    rdx = v7885;

    // 0x141e4c39c: add rax, r8
    rax = v7892;

    // 0x141e4c3a3: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v4472;

    // 0x141e4c3aa: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2982;

    // 0x141e4c3ae: sub rcx, rbx
    rcx = v7930;

    // 0x141e4c3b1: imul rcx, rdx
    rcx = v7932;

    // 0x141e4c3b5: add rcx, rbx
    rcx = v7940;

    // 0x141e4c3b8: mov r9, rcx
    r9 = v7944;

    // 0x141e4c3c5: mov r8, qword ptr [rbp - 0xd8]
    r8 = v5774;

    // 0x141e4c3cc: mov rsi, r8
    rsi = v7956;

    // 0x141e4c3cf: xor rsi, rax
    rsi = t148;

    // 0x141e4c3d2: imul rsi, rax
    rsi = t149;

    // 0x141e4c3d6: mov rcx, rsi
    rcx = v7967;

    // 0x141e4c3d9: shr rcx, 0x3c
    rcx = t150;

    // 0x141e4c3dd: mov rdx, rsi
    rdx = v7967;

    // 0x141e4c3e0: shr rdx, 0x20
    rdx = t151;

    // 0x141e4c3e4: shr rdx, cl
    rdx = t152;

    // 0x141e4c3eb: mov r15, r13
    r15 = v7734;

    // 0x141e4c3f8: xor r8, r9
    r8 = t153;

    // 0x141e4c3fb: imul r8, r9
    r8 = t154;

    // 0x141e4c3ff: mov rcx, r8
    rcx = v8018;

    // 0x141e4c402: shr rcx, 0x3c
    rcx = t155;

    // 0x141e4c406: mov r10, r8
    r10 = v8018;

    // 0x141e4c409: shr r10, 0x20
    r10 = t156;

    // 0x141e4c40d: shr r10, cl
    r10 = t157;

    // 0x141e4c410: xor rdx, rsi
    rdx = t158;

    // 0x141e4c413: imul rdx, rax
    rdx = t159;

    // 0x141e4c417: xor r10, r8
    r10 = t160;

    // 0x141e4c41a: imul r10, r9
    r10 = t161;

    // 0x141e4c41e: xor r10, rdx
    r10 = t162;

    // 0x141e4c42b: xor rax, r10
    rax = t163;

    // 0x141e4c438: add r11, rax
    r11 = t164;

    // 0x141e4c445: mov r12, qword ptr [rbp - 0x20]
    r12 = v2917;

    // 0x141e4c457: mov rsi, r12
    rsi = v8097;

    // 0x141e4c468: mov rax, r12
    rax = v8097;

    // 0x141e4c472: mov rax, r11
    rax = v8087;

    // 0x141e4c475: and rax, rdi
    rax = t165;

    // 0x141e4c478: lea rcx, [r11 + r12]
    rcx = t166;

    // 0x141e4c47c: and rcx, rdi
    rcx = t167;

    // 0x141e4c47f: mov r13, r12
    r13 = v8097;

    // 0x141e4c486: shr r11, 0x29
    r11 = t168;

    // 0x141e4c48d: adc r11d, r13d
    r11 = t169;

    // 0x141e4c490: shl r11, 0x29
    r11 = t170;

    // 0x141e4c494: or r11, rcx
    r11 = t171;

    // 0x141e4c4a1: imul rax, r11
    rax = t172;

    // 0x141e4c4af: imul rcx, r11
    rcx = t173;

    // 0x141e4c4c0: add rax, rsi
    rax = t174;

    // 0x141e4c4c3: add rcx, rsi
    rcx = t175;

    // 0x141e4c4c6: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6450;

    // 0x141e4c4ca: mov r8, rsi
    r8 = v8236;

    // 0x141e4c4cd: or r8, qword ptr [rbp - 0x28]
    r8 = v8238;

    // 0x141e4c4d1: or r8, r14
    r8 = v8240;

    // 0x141e4c4d4: imul rax, qword ptr [rbp - 0x48]
    rax = t176;

    // 0x141e4c4d9: sub rcx, rax
    rcx = t177;

    // 0x141e4c4dc: imul rcx, qword ptr [rbp - 0x40]
    rcx = t178;

    // 0x141e4c4e8: sub rdx, rax
    rdx = t179;

    // 0x141e4c4eb: sub rdx, rcx
    rdx = t180;

    // 0x141e4c4ee: add rdx, r11
    rdx = t181;

    // 0x141e4c4f1: add rax, r9
    rax = t182;

    // 0x141e4c4f4: add rax, rcx
    rax = t183;

    // 0x141e4c501: add rcx, rax
    rcx = t184;

    // 0x141e4c504: mov rdi, qword ptr [rbp - 8]
    rdi = v6545;

    // 0x141e4c50f: imul rdx, r8
    rdx = v8297;

    // 0x141e4c513: add rcx, rdx
    rcx = t185;

    // 0x141e4c51d: mov r12, r15
    r12 = v8007;

    // 0x141e4c520: mov rax, rbx
    rax = v7928;

    // 0x141e4c523: mov r11, qword ptr [rbp - 0x118]
    r11 = v3027;

    // 0x141e4c52a: sub rax, r11
    rax = t186;

    // 0x141e4c52d: imul rax, rsi
    rax = v8380;

    // 0x141e4c531: mov r15, rsi
    r15 = v8236;

    // 0x141e4c539: mov r14, qword ptr [rbp - 0x108]
    r14 = v4601;

    // 0x141e4c545: mov rbx, qword ptr [rbp - 0x98]
    rbx = v4339;

    // 0x141e4c55a: and rsi, r8
    rsi = v8411;

    // 0x141e4c57a: mov rcx, r11
    rcx = v8378;

    // 0x141e4c57d: mov rdx, rbx
    rdx = v8445;

    // 0x141e4c580: sub rdx, r11
    rdx = t186;

    // 0x141e4c583: sub rdx, rax
    rdx = t187;

    // 0x141e4c586: add rdx, r9
    rdx = v8495;

    // 0x141e4c589: imul rdx, rdi
    rdx = v8503;

    // 0x141e4c58d: add rdx, rax
    rdx = t188;

    // 0x141e4c590: add rcx, rdx
    rcx = t189;

    // 0x141e4c593: neg rdx
    rdx = t190;

    // 0x141e4c596: mov r9, qword ptr [rbp - 0x10]
    r9 = v7694;

    // 0x141e4c59e: add rdx, rcx
    rdx = v8523;

    // 0x141e4c5a1: mov r14, r12
    r14 = v8374;

    // 0x141e4c5ac: mov rbx, qword ptr [rbp - 0x30]
    rbx = v3040;

    // 0x141e4c5b0: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v5026;

    // 0x141e4c5b7: sub rcx, rbx
    rcx = v8568;

    // 0x141e4c5ba: imul rcx, r15
    rcx = v8570;

    // 0x141e4c5c8: mov r8, qword ptr [rbp - 0x88]
    r8 = v4343;

    // 0x141e4c5d2: sub rax, rbx
    rax = v8586;

    // 0x141e4c5d5: sub rax, rcx
    rax = t191;

    // 0x141e4c5d8: mov rdx, rcx
    rdx = v8578;

    // 0x141e4c5e5: add rcx, rax
    rcx = t192;

    // 0x141e4c5e8: imul rcx, rdi
    rcx = v8613;

    // 0x141e4c5ec: add rcx, rdx
    rcx = t193;

    // 0x141e4c5ef: lea rax, [rcx + rbx]
    rax = v8625;

    // 0x141e4c5f3: neg rcx
    rcx = t194;

    // 0x141e4c5fa: add rcx, rax
    rcx = v8633;

    // 0x141e4c607: xor rax, r10
    rax = t195;

    // 0x141e4c614: add rdx, rax
    rdx = t196;

    // 0x141e4c621: mov r9, qword ptr [rbp - 0x20]
    r9 = v2917;

    // 0x141e4c637: add r9, rdx
    r9 = t197;

    // 0x141e4c644: and r9, rdi
    r9 = t198;

    // 0x141e4c647: shr rdx, 0x29
    rdx = t199;

    // 0x141e4c64f: adc edx, r13d
    rdx = t200;

    // 0x141e4c65a: shl rdx, 0x29
    rdx = t201;

    // 0x141e4c65e: or rdx, r9
    rdx = t202;

    // 0x141e4c678: imul rsi, rdx
    rsi = t203;

    // 0x141e4c686: imul r9, rdx
    r9 = t204;

    // 0x141e4c68a: add rsi, rcx
    rsi = t205;

    // 0x141e4c68d: mov r10, qword ptr [rbp - 0x48]
    r10 = v5750;

    // 0x141e4c691: imul rsi, r10
    rsi = t206;

    // 0x141e4c695: add r9, rcx
    r9 = t207;

    // 0x141e4c698: sub r9, rsi
    r9 = t208;

    // 0x141e4c69b: add rcx, qword ptr [rbp - 0x58]
    rcx = t209;

    // 0x141e4c69f: sub rcx, rsi
    rcx = t210;

    // 0x141e4c6a2: add rsi, rax
    rsi = t211;

    // 0x141e4c6a5: mov r13, qword ptr [rbp - 0x40]
    r13 = v6108;

    // 0x141e4c6a9: imul r9, r13
    r9 = t212;

    // 0x141e4c6ad: sub rcx, r9
    rcx = t213;

    // 0x141e4c6b0: add rsi, r9
    rsi = t214;

    // 0x141e4c6bd: add rax, rsi
    rax = t215;

    // 0x141e4c6c0: mov r12, qword ptr [rbp - 0x78]
    r12 = v8333;

    // 0x141e4c6c4: imul rcx, r12
    rcx = v8836;

    // 0x141e4c6c8: add rax, rcx
    rax = t216;

    // 0x141e4c6d2: mov rax, qword ptr [rbp - 0xb8]
    rax = v3081;

    // 0x141e4c6d9: sub rax, rbx
    rax = v8887;

    // 0x141e4c6dc: imul rax, qword ptr [rbp - 0x50]
    rax = v8889;

    // 0x141e4c6e1: add rax, rbx
    rax = v8897;

    // 0x141e4c6f8: mov rax, qword ptr [rbp - 0xc0]
    rax = v3094;

    // 0x141e4c6ff: sub rax, rdx
    rax = t217;

    // 0x141e4c70c: add rsi, rax
    rsi = t218;

    // 0x141e4c719: add rax, qword ptr [rbp - 0x70]
    rax = t219;

    // 0x141e4c727: mov rcx, r10
    rcx = v8784;

    // 0x141e4c72a: imul rdi, r10
    rdi = t220;

    // 0x141e4c73c: imul r15, r10
    r15 = t221;

    // 0x141e4c74a: imul rdi, r10
    rdi = t222;

    // 0x141e4c75c: imul rbx, r10
    rbx = t223;

    // 0x141e4c760: imul rax, r10
    rax = t224;

    // 0x141e4c76e: imul rdi, r10
    rdi = t225;

    // 0x141e4c77c: imul r10, rcx
    r10 = t226;

    // 0x141e4c780: or rcx, r13
    rcx = t227;

    // 0x141e4c783: or rcx, r12
    rcx = t228;

    // 0x141e4c786: imul rcx, rsi
    rcx = t229;

    // 0x141e4c797: add rsi, rcx
    rsi = t230;

    // 0x141e4c7a1: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3001;

    // 0x141e4c7a8: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3107;

    // 0x141e4c7af: sub rcx, rdx
    rcx = t231;

    // 0x141e4c7b2: imul rcx, qword ptr [rbp - 0x18]
    rcx = v9074;

    // 0x141e4c7b7: add rdx, rcx
    rdx = t232;

    // 0x141e4c7ba: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v4472;

    // 0x141e4c7c1: sub rsi, rdx
    rsi = t233;

    // 0x141e4c7c4: imul rsi, qword ptr [rbp - 8]
    rsi = v9096;

    // 0x141e4c7c9: add rdx, rsi
    rdx = t234;

    // 0x141e4c7cc: add rsi, rcx
    rsi = t235;

    // 0x141e4c7cf: neg rsi
    rsi = t236;

    // 0x141e4c7d7: add rsi, rdx
    rsi = v9108;

    // 0x141e4c7ee: add rcx, qword ptr [rbp - 0x58]
    rcx = t237;

    // 0x141e4c7fc: add rdx, rcx
    rdx = t238;

    // 0x141e4c809: add rcx, r15
    rcx = t239;

    // 0x141e4c80c: imul rcx, r13
    rcx = t240;

    // 0x141e4c810: sub r15, rcx
    r15 = t241;

    // 0x141e4c813: add rdx, r15
    rdx = t242;

    // 0x141e4c816: mov r9, qword ptr [rbp - 0x28]
    r9 = v6842;

    // 0x141e4c81e: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3120;

    // 0x141e4c825: add rsi, r15
    rsi = t243;

    // 0x141e4c828: sub rsi, rdx
    rsi = v9220;

    // 0x141e4c82b: mov r11, rsi
    r11 = v9228;

    // 0x141e4c838: add rsi, r11
    rsi = t244;

    // 0x141e4c83b: mov r12, qword ptr [rbp - 0xc8]
    r12 = v2818;

    // 0x141e4c842: mov r8, qword ptr [rbp - 0xe0]
    r8 = v7424;

    // 0x141e4c84c: add r8, r15
    r8 = t245;

    // 0x141e4c84f: mov r15, qword ptr [rbp - 0xd0]
    r15 = v6949;

    // 0x141e4c85a: sub r8, rdx
    r8 = v9260;

    // 0x141e4c85d: sub r8, rsi
    r8 = v9274;

    // 0x141e4c86a: add r11, r8
    r11 = t246;

    // 0x141e4c86d: add rcx, qword ptr [rbp - 0x30]
    rcx = t247;

    // 0x141e4c871: add rcx, rdx
    rcx = v9300;

    // 0x141e4c874: add rcx, rsi
    rcx = v9308;

    // 0x141e4c881: add rdx, rcx
    rdx = t248;

    // 0x141e4c889: add rdx, r11
    rdx = v9326;

    // 0x141e4c893: mov r11, qword ptr [rbp - 0x90]
    r11 = v3014;

    // 0x141e4c8b4: add rcx, rbx
    rcx = t249;

    // 0x141e4c8b7: mov r8, r13
    r8 = v8830;

    // 0x141e4c8ba: imul rcx, r13
    rcx = t250;

    // 0x141e4c8be: sub rbx, rcx
    rbx = t251;

    // 0x141e4c8c1: add rdx, rbx
    rdx = t252;

    // 0x141e4c8c4: add rbx, qword ptr [rbp - 0xb0]
    rbx = t253;

    // 0x141e4c8cf: mov r13, r9
    r13 = v9212;

    // 0x141e4c8d2: sub rbx, rdx
    rbx = v9409;

    // 0x141e4c8df: add rsi, rbx
    rsi = t254;

    // 0x141e4c8e2: add rcx, qword ptr [rbp - 0x20]
    rcx = t255;

    // 0x141e4c8e6: add rcx, rdx
    rcx = v9441;

    // 0x141e4c8f3: add rdx, rcx
    rdx = t256;

    // 0x141e4c8f6: mov r9, r15
    r9 = v9268;

    // 0x141e4c8fd: add rdx, rsi
    rdx = v9459;

    // 0x141e4c907: mov rdx, qword ptr [rbp - 0x100]
    rdx = v6137;

    // 0x141e4c90e: sub rdx, rax
    rdx = t257;

    // 0x141e4c91b: add rcx, rdx
    rcx = t258;

    // 0x141e4c91e: imul rcx, r8
    rcx = t259;

    // 0x141e4c922: mov rdx, qword ptr [rbp - 0x68]
    rdx = v7007;

    // 0x141e4c926: sub rdx, rax
    rdx = t260;

    // 0x141e4c929: sub rdx, rcx
    rdx = t261;

    // 0x141e4c92c: mov rsi, rdx
    rsi = v9526;

    // 0x141e4c939: add rdx, rsi
    rdx = t262;

    // 0x141e4c93c: add rax, r12
    rax = t263;

    // 0x141e4c93f: add rax, rcx
    rax = t264;

    // 0x141e4c94c: add rcx, rax
    rcx = t265;

    // 0x141e4c953: add rcx, rdx
    rcx = v9564;

    // 0x141e4c967: add rax, r10
    rax = t266;

    // 0x141e4c96a: imul rax, r8
    rax = t267;

    // 0x141e4c96e: sub r10, rax
    r10 = t268;

    // 0x141e4c97b: add rcx, r10
    rcx = t269;

    // 0x141e4c97e: imul rcx, qword ptr [rbp - 0x18]
    rcx = v9619;

    // 0x141e4c983: sub r10, rcx
    r10 = t270;

    // 0x141e4c990: add rdx, r10
    rdx = t271;

    // 0x141e4c993: imul rdx, qword ptr [rbp - 8]
    rdx = v9641;

    // 0x141e4c998: sub r10, rdx
    r10 = t272;

    // 0x141e4c9a5: add rsi, r10
    rsi = t273;

    // 0x141e4c9ac: sub r10, rsi
    r10 = v9653;

    // 0x141e4c9b3: sub r10, r9
    r10 = v9675;

    // 0x141e4c9c0: add r8, r10
    r8 = t274;

    // 0x141e4c9c8: add rdi, r11
    rdi = t275;

    // 0x141e4c9cb: add rdi, rax
    rdi = t276;

    // 0x141e4c9ce: add rdi, rcx
    rdi = t277;

    // 0x141e4c9d1: add rdi, rdx
    rdi = t278;

    // 0x141e4c9d4: add rdi, rsi
    rdi = v9733;

    // 0x141e4c9d7: add rdi, r9
    rdi = v9741;

    // 0x141e4c9da: add rdi, r8
    rdi = v9749;

    // 0x141e4c9e7: add rax, rdi
    rax = t279;

    // 0x141e4c9ea: add rax, qword ptr [rbp - 0x60]
    rax = t280;

    // 0x141e4c9ee: mov r12, r14
    r12 = v8553;

    // 0x141e4c9f8: pop rbp
    rbp = v2057;

    // 0x140423e48: mov rsp, r12
    rsp = v9783;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7726;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7822;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7909;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7952;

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
    r9 = v8545;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8647;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8868;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8901;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9051;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9136;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v9817;

    // 0x14014ff7b: mov rax, rcx
    rax = v9811;

    // 0x14014ff88: mov r10, rsi
    r10 = v9945;

    // 0x14014ff8b: imul r10, r8
    r10 = t281;

    // 0x14014ff8f: mov rbx, r10
    rbx = v9953;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t282;

    // 0x14014ff96: mov rcx, r10
    rcx = v9953;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t283;

    // 0x14014ff9d: shr rbx, cl
    rbx = t284;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v9867;

    // 0x14014ffa3: xor rbx, r10
    rbx = t285;

    // 0x14014ffa6: imul rbx, r8
    rbx = t286;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t287;

    // 0x14014ffad: shl rax, 0x30
    rax = t288;

    // 0x14014ffb1: or rax, r9
    rax = t289;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t290;

    // 0x14014ffc9: neg rcx
    rcx = t291;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t292;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t293;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t294;

    // 0x14014fff8: imul rdx, rbx
    rdx = t295;

    // 0x140150003: sub r9, rdx
    r9 = t296;

    // 0x140150006: mov rdx, rax
    rdx = v10009;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t297;
    *(uint8_t*)0x7fff001fee4e = t298;
    *(uint8_t*)0x7fff001fee4d = t299;
    *(uint8_t*)0x7fff001fee4c = t300;
    *(uint8_t*)0x7fff001fee4b = t301;
    *(uint8_t*)0x7fff001fee4a = t302;
    *(uint8_t*)0x7fff001fee49 = t303;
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
    *(uint8_t*)0x7fff001fee77 = t304;
    *(uint8_t*)0x7fff001fee76 = t305;
    *(uint8_t*)0x7fff001fee75 = t306;
    *(uint8_t*)0x7fff001fee74 = t307;
    *(uint8_t*)0x7fff001fee73 = t308;
    *(uint8_t*)0x7fff001fee72 = t309;
    *(uint8_t*)0x7fff001fee71 = t310;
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
    *(uint8_t*)0x7fff001fee97 = t311;
    *(uint8_t*)0x7fff001fee96 = t312;
    *(uint8_t*)0x7fff001fee95 = t313;
    *(uint8_t*)0x7fff001fee94 = t314;
    *(uint8_t*)0x7fff001fee93 = t315;
    *(uint8_t*)0x7fff001fee92 = t316;
    *(uint8_t*)0x7fff001fee91 = t317;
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
    *(uint8_t*)0x7fff001feecf = t318;
    *(uint8_t*)0x7fff001feece = t319;
    *(uint8_t*)0x7fff001feecd = t320;
    *(uint8_t*)0x7fff001feecc = t321;
    *(uint8_t*)0x7fff001feecb = t322;
    *(uint8_t*)0x7fff001feeca = t323;
    *(uint8_t*)0x7fff001feec9 = t324;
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
    *(uint8_t*)0x7fff001fee27 = t325;
    *(uint8_t*)0x7fff001fee26 = t326;
    *(uint8_t*)0x7fff001fee25 = t327;
    *(uint8_t*)0x7fff001fee24 = t328;
    *(uint8_t*)0x7fff001fee23 = t329;
    *(uint8_t*)0x7fff001fee22 = t330;
    *(uint8_t*)0x7fff001fee21 = t331;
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
    *(uint8_t*)0x7fff001fef2f = t332;
    *(uint8_t*)0x7fff001fef2e = t333;
    *(uint8_t*)0x7fff001fef2d = t334;
    *(uint8_t*)0x7fff001fef2c = t335;
    *(uint8_t*)0x7fff001fef2b = t336;
    *(uint8_t*)0x7fff001fef2a = t337;
    *(uint8_t*)0x7fff001fef29 = t338;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t339;
    *(uint8_t*)0x7fff001fef3e = t340;
    *(uint8_t*)0x7fff001fef3d = t341;
    *(uint8_t*)0x7fff001fef3c = t342;
    *(uint8_t*)0x7fff001fef3b = t343;
    *(uint8_t*)0x7fff001fef3a = t344;
    *(uint8_t*)0x7fff001fef39 = t345;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t346;
    *(uint8_t*)0x7fff001fef46 = t347;
    *(uint8_t*)0x7fff001fef45 = t348;
    *(uint8_t*)0x7fff001fef44 = t349;
    *(uint8_t*)0x7fff001fef43 = t350;
    *(uint8_t*)0x7fff001fef42 = t351;
    *(uint8_t*)0x7fff001fef41 = t352;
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
    *(uint8_t*)0x7fff001fef67 = t353;
    *(uint8_t*)0x7fff001fef66 = t354;
    *(uint8_t*)0x7fff001fef65 = t355;
    *(uint8_t*)0x7fff001fef64 = t356;
    *(uint8_t*)0x7fff001fef63 = t357;
    *(uint8_t*)0x7fff001fef62 = t358;
    *(uint8_t*)0x7fff001fef61 = t359;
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
    *(uint8_t*)0x7fff001fef97 = t360;
    *(uint8_t*)0x7fff001fef96 = t361;
    *(uint8_t*)0x7fff001fef95 = t362;
    *(uint8_t*)0x7fff001fef94 = t363;
    *(uint8_t*)0x7fff001fef93 = t364;
    *(uint8_t*)0x7fff001fef92 = t365;
    *(uint8_t*)0x7fff001fef91 = t366;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t367;
    *(uint8_t*)0x7fff001fef9e = t368;
    *(uint8_t*)0x7fff001fef9d = t369;
    *(uint8_t*)0x7fff001fef9c = t370;
    *(uint8_t*)0x7fff001fef9b = t371;
    *(uint8_t*)0x7fff001fef9a = t372;
    *(uint8_t*)0x7fff001fef99 = t373;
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
    *(uint8_t*)0x7fff001fefb7 = t374;
    *(uint8_t*)0x7fff001fefb6 = t375;
    *(uint8_t*)0x7fff001fefb5 = t376;
    *(uint8_t*)0x7fff001fefb4 = t377;
    *(uint8_t*)0x7fff001fefb3 = t378;
    *(uint8_t*)0x7fff001fefb2 = t379;
    *(uint8_t*)0x7fff001fefb1 = t380;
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

    // 0x1403ee238: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140181ade: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140181aec: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x140181afe: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x140181b13: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2757;

    // 0x141e4b2b4: push rbp
    *(uint8_t*)0x7fff001fee37 = t353;
    *(uint8_t*)0x7fff001fee36 = t354;
    *(uint8_t*)0x7fff001fee35 = t355;
    *(uint8_t*)0x7fff001fee34 = t356;
    *(uint8_t*)0x7fff001fee33 = t357;
    *(uint8_t*)0x7fff001fee32 = t358;
    *(uint8_t*)0x7fff001fee31 = t359;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141e4b2c3: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x96;
    *(uint8_t*)0x7fff001fed6e = 0x35;
    *(uint8_t*)0x7fff001fed6d = 0x3d;
    *(uint8_t*)0x7fff001fed6c = 0x82;
    *(uint8_t*)0x7fff001fed6b = 0x20;
    *(uint8_t*)0x7fff001fed6a = 0x1;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v2818;

    // 0x141e4b2cf: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t381;
    *(uint8_t*)0x7fff001fee26 = t382;
    *(uint8_t*)0x7fff001fee25 = t383;
    *(uint8_t*)0x7fff001fee24 = t384;
    *(uint8_t*)0x7fff001fee23 = t385;
    *(uint8_t*)0x7fff001fee22 = t386;
    *(uint8_t*)0x7fff001fee21 = t387;
    *(uint64_t*)0x7fff001fee20 = v2831;

    // 0x141e4b2d8: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t388;
    *(uint8_t*)0x7fff001fedb6 = t389;
    *(uint8_t*)0x7fff001fedb5 = t390;
    *(uint8_t*)0x7fff001fedb4 = t391;
    *(uint8_t*)0x7fff001fedb3 = t392;
    *(uint8_t*)0x7fff001fedb2 = t393;
    *(uint8_t*)0x7fff001fedb1 = t394;
    *(uint64_t*)0x7fff001fedb0 = v2844;

    // 0x141e4b2fd: cmp r13, rax
    *(bytes<0>*)<sym> = 0x5a69b75f71ed258d;

    // 0x141e4b303: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v2885;

    // 0x141e4b314: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x5a69b75f71ed258e;

    // 0x141e4b345: mov qword ptr [rbp - 0x110], rbx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x60;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x4;
    *(uint64_t*)0x7fff001fed20 = v2949;

    // 0x141e4b35b: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t395;
    *(uint8_t*)0x7fff001fedbe = t396;
    *(uint8_t*)0x7fff001fedbd = t397;
    *(uint8_t*)0x7fff001fedbc = t398;
    *(uint8_t*)0x7fff001fedbb = t399;
    *(uint8_t*)0x7fff001fedba = t400;
    *(uint8_t*)0x7fff001fedb9 = t401;
    *(uint64_t*)0x7fff001fedb8 = v2982;

    // 0x141e4b37f: mov qword ptr [rbp - 0x120], r14
    *(uint8_t*)0x7fff001fed17 = t402;
    *(uint8_t*)0x7fff001fed16 = t403;
    *(uint8_t*)0x7fff001fed15 = t404;
    *(uint8_t*)0x7fff001fed14 = t405;
    *(uint8_t*)0x7fff001fed13 = t406;
    *(uint8_t*)0x7fff001fed12 = t407;
    *(uint8_t*)0x7fff001fed11 = t408;
    *(uint64_t*)0x7fff001fed10 = v3001;

    // 0x141e4b38e: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x40;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x3d;
    *(uint64_t*)0x7fff001feda0 = v3014;

    // 0x141e4b39d: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t409;
    *(uint8_t*)0x7fff001fed1e = t410;
    *(uint8_t*)0x7fff001fed1d = t411;
    *(uint8_t*)0x7fff001fed1c = t412;
    *(uint8_t*)0x7fff001fed1b = t413;
    *(uint8_t*)0x7fff001fed1a = t414;
    *(uint8_t*)0x7fff001fed19 = t415;
    *(uint64_t*)0x7fff001fed18 = v3027;

    // 0x141e4b3ac: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3040;

    // 0x141e4b3c0: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t416;
    *(uint8_t*)0x7fff001fedee = t417;
    *(uint8_t*)0x7fff001feded = t418;
    *(uint8_t*)0x7fff001fedec = t419;
    *(uint8_t*)0x7fff001fedeb = t420;
    *(uint8_t*)0x7fff001fedea = t421;
    *(uint8_t*)0x7fff001fede9 = t422;
    *(uint64_t*)0x7fff001fede8 = v3055;

    // 0x141e4b3cc: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t423;
    *(uint8_t*)0x7fff001fedde = t424;
    *(uint8_t*)0x7fff001feddd = t425;
    *(uint8_t*)0x7fff001feddc = t426;
    *(uint8_t*)0x7fff001feddb = t427;
    *(uint8_t*)0x7fff001fedda = t428;
    *(uint8_t*)0x7fff001fedd9 = t429;
    *(uint64_t*)0x7fff001fedd8 = v3068;

    // 0x141e4b3d8: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t430;
    *(uint8_t*)0x7fff001fed7e = t431;
    *(uint8_t*)0x7fff001fed7d = t432;
    *(uint8_t*)0x7fff001fed7c = t433;
    *(uint8_t*)0x7fff001fed7b = t434;
    *(uint8_t*)0x7fff001fed7a = t435;
    *(uint8_t*)0x7fff001fed79 = t436;
    *(uint64_t*)0x7fff001fed78 = v3081;

    // 0x141e4b3e7: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t437;
    *(uint8_t*)0x7fff001fed76 = t438;
    *(uint8_t*)0x7fff001fed75 = t439;
    *(uint8_t*)0x7fff001fed74 = t440;
    *(uint8_t*)0x7fff001fed73 = t441;
    *(uint8_t*)0x7fff001fed72 = t442;
    *(uint8_t*)0x7fff001fed71 = t443;
    *(uint64_t*)0x7fff001fed70 = v3094;

    // 0x141e4b3f6: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = t444;
    *(uint8_t*)0x7fff001fed0e = t445;
    *(uint8_t*)0x7fff001fed0d = t446;
    *(uint8_t*)0x7fff001fed0c = t447;
    *(uint8_t*)0x7fff001fed0b = t448;
    *(uint8_t*)0x7fff001fed0a = t449;
    *(uint8_t*)0x7fff001fed09 = t450;
    *(uint64_t*)0x7fff001fed08 = v3107;

    // 0x141e4b405: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0xcc;
    *(uint8_t*)0x7fff001fed96 = 0x21;
    *(uint8_t*)0x7fff001fed95 = 0x61;
    *(uint8_t*)0x7fff001fed94 = 0x1a;
    *(uint8_t*)0x7fff001fed93 = 0x74;
    *(uint8_t*)0x7fff001fed92 = 0x61;
    *(uint8_t*)0x7fff001fed91 = 0x70;
    *(uint64_t*)0x7fff001fed90 = v3120;

    // 0x141e4b414: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0xdf;
    *(uint8_t*)0x7fff001fed86 = 0x9e;
    *(uint8_t*)0x7fff001fed85 = 0xaa;
    *(uint8_t*)0x7fff001fed84 = 0x31;
    *(uint8_t*)0x7fff001fed83 = 0x6e;
    *(uint8_t*)0x7fff001fed82 = 0x79;
    *(uint8_t*)0x7fff001fed81 = 0xe3;
    *(uint64_t*)0x7fff001fed80 = v3133;

    // 0x141e4b425: mov qword ptr [rdi + rsi], r8
    *(uint8_t*)0x7fff001fecf7 = t423;
    *(uint8_t*)0x7fff001fecf6 = t424;
    *(uint8_t*)0x7fff001fecf5 = t425;
    *(uint8_t*)0x7fff001fecf4 = t426;
    *(uint8_t*)0x7fff001fecf3 = t427;
    *(uint8_t*)0x7fff001fecf2 = t428;
    *(uint8_t*)0x7fff001fecf1 = t429;
    *(uint64_t*)0x7fff001fecf0 = v3068;

    // 0x141e4b45d: mov qword ptr [rdi + rsi], rax
    *(uint8_t*)0x7fff001fecf7 = t416;
    *(uint8_t*)0x7fff001fecf6 = t417;
    *(uint8_t*)0x7fff001fecf5 = t418;
    *(uint8_t*)0x7fff001fecf4 = t419;
    *(uint8_t*)0x7fff001fecf3 = t420;
    *(uint8_t*)0x7fff001fecf2 = t421;
    *(uint8_t*)0x7fff001fecf1 = t422;
    *(uint64_t*)0x7fff001fecf0 = v3055;

    // 0x141e4b495: mov qword ptr [rdi + rsi], rcx
    *(uint8_t*)0x7fff001fecf7 = t395;
    *(uint8_t*)0x7fff001fecf6 = t396;
    *(uint8_t*)0x7fff001fecf5 = t397;
    *(uint8_t*)0x7fff001fecf4 = t398;
    *(uint8_t*)0x7fff001fecf3 = t399;
    *(uint8_t*)0x7fff001fecf2 = t400;
    *(uint8_t*)0x7fff001fecf1 = t401;
    *(uint64_t*)0x7fff001fecf0 = v2982;

    // 0x141e4b4cd: mov qword ptr [rdi + rsi], r15
    *(uint8_t*)0x7fff001fecf7 = t451;
    *(uint8_t*)0x7fff001fecf6 = t452;
    *(uint8_t*)0x7fff001fecf5 = t453;
    *(uint8_t*)0x7fff001fecf4 = t454;
    *(uint8_t*)0x7fff001fecf3 = t455;
    *(uint8_t*)0x7fff001fecf2 = t456;
    *(uint8_t*)0x7fff001fecf1 = t457;
    *(uint64_t*)0x7fff001fecf0 = v3053;

    // 0x141e4b505: mov qword ptr [rsi + rcx], rbx
    *(uint64_t*)0x7fff001fecf0 = v2949;

    // 0x141e4b53d: mov qword ptr [rsi + rcx], r14
    *(uint8_t*)0x7fff001fecf7 = t402;
    *(uint8_t*)0x7fff001fecf6 = t403;
    *(uint8_t*)0x7fff001fecf5 = t404;
    *(uint8_t*)0x7fff001fecf4 = t405;
    *(uint8_t*)0x7fff001fecf3 = t406;
    *(uint8_t*)0x7fff001fecf2 = t407;
    *(uint8_t*)0x7fff001fecf1 = t408;
    *(uint64_t*)0x7fff001fecf0 = v3001;

    // 0x141e4b57c: mov qword ptr [rsi + rcx], rax
    *(uint8_t*)0x7fff001fecf7 = t458;
    *(uint8_t*)0x7fff001fecf6 = t459;
    *(uint8_t*)0x7fff001fecf5 = t460;
    *(uint8_t*)0x7fff001fecf4 = t461;
    *(uint8_t*)0x7fff001fecf3 = t462;
    *(uint8_t*)0x7fff001fecf2 = t463;
    *(uint8_t*)0x7fff001fecf1 = t464;
    *(uint64_t*)0x7fff001fecf0 = v3520;

    // 0x141e4b5bb: mov qword ptr [rsi + rcx], rax
    *(uint8_t*)0x7fff001fecf7 = t465;
    *(uint8_t*)0x7fff001fecf6 = t466;
    *(uint8_t*)0x7fff001fecf5 = t467;
    *(uint8_t*)0x7fff001fecf4 = t468;
    *(uint8_t*)0x7fff001fecf3 = t469;
    *(uint8_t*)0x7fff001fecf2 = t470;
    *(uint8_t*)0x7fff001fecf1 = t471;
    *(uint64_t*)0x7fff001fecf0 = v3584;

    // 0x141e4b63f: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v2921;

    // 0x141e4b657: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v2915;

    // 0x141e4b65e: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v2917;

    // 0x141e4b66f: movups xmmword ptr [rsi + rcx], xmm0
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint8_t*)0x7fff001fecf8 = 0x0;
    *(uint128_t*)0x7fff001fecf0 = 0x0;

    // 0x141e4b6a8: mov qword ptr [rsi + rcx], rax
    *(uint8_t*)0x7fff001fecf7 = t472;
    *(uint8_t*)0x7fff001fecf6 = t473;
    *(uint8_t*)0x7fff001fecf5 = t474;
    *(uint8_t*)0x7fff001fecf4 = t475;
    *(uint8_t*)0x7fff001fecf3 = t476;
    *(uint8_t*)0x7fff001fecf2 = t477;
    *(uint8_t*)0x7fff001fecf1 = t478;
    *(uint64_t*)0x7fff001fecf0 = v3889;

    // 0x141e4b782: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4007;

    // 0x141e4b7d4: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e4b7f4: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xd298792baa377ae4;

    // 0x141e4b87f: mov qword ptr [rbp - 0x70], r15
    *(uint64_t*)0x7fff001fedc0 = v4391;

    // 0x141e4b8b4: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4472;

    // 0x141e4b908: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v4566;

    // 0x141e4b90c: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4339;

    // 0x141e4b928: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4601;

    // 0x141e4b92f: cmp r14, r10
    *(bytes<0>*)<sym> = v4594;

    // 0x141e4b954: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v2673;

    // 0x141e4b96b: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v4379;

    // 0x141e4b9fd: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4738;

    // 0x141e4ba0d: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v4323;

    // 0x141e4ba4b: or eax, r13d
    *(bytes<0>*)<sym> = t479;

    // 0x141e4ba4e: cmp r12, rcx
    *(bytes<0>*)<sym> = t480;

    // 0x141e4ba51: adc edx, r13d
    *(bytes<0>*)<sym> = t481;

    // 0x141e4ba57: cmp r12, r15
    *(bytes<0>*)<sym> = v4947;

    // 0x141e4ba5a: sbb edx, eax
    *(bytes<0>*)<sym> = t482;

    // 0x141e4ba63: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t483;
    *(uint8_t*)0x7fff001fed3e = t484;
    *(uint8_t*)0x7fff001fed3d = t485;
    *(uint8_t*)0x7fff001fed3c = t486;
    *(uint8_t*)0x7fff001fed3b = t487;
    *(uint8_t*)0x7fff001fed3a = t488;
    *(uint8_t*)0x7fff001fed39 = t489;
    *(uint64_t*)0x7fff001fed38 = v5026;

    // 0x141e4ba95: mov qword ptr [r14 + r9], rax
    *(uint8_t*)0x7fff001fecef = t490;
    *(uint8_t*)0x7fff001fecee = t491;
    *(uint8_t*)0x7fff001feced = t492;
    *(uint8_t*)0x7fff001fecec = t493;
    *(uint8_t*)0x7fff001feceb = t494;
    *(uint8_t*)0x7fff001fecea = t495;
    *(uint8_t*)0x7fff001fece9 = t496;
    *(uint64_t*)0x7fff001fece8 = v5080;

    // 0x141e4bb1c: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = 0xb9;
    *(uint8_t*)0x7fff001fedae = 0xf7;
    *(uint8_t*)0x7fff001fedad = 0x55;
    *(uint8_t*)0x7fff001fedac = 0x60;
    *(uint8_t*)0x7fff001fedab = 0xaa;
    *(uint8_t*)0x7fff001fedaa = 0x55;
    *(uint8_t*)0x7fff001feda9 = 0xfd;
    *(uint64_t*)0x7fff001feda8 = v4343;

    // 0x141e4bc5f: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t497;
    *(uint8_t*)0x7fff001fedc6 = t498;
    *(uint8_t*)0x7fff001fedc5 = t499;
    *(uint8_t*)0x7fff001fedc4 = t500;
    *(uint8_t*)0x7fff001fedc3 = t501;
    *(uint8_t*)0x7fff001fedc2 = t502;
    *(uint8_t*)0x7fff001fedc1 = t503;
    *(uint64_t*)0x7fff001fedc0 = v5615;

    // 0x141e4bca9: mov qword ptr [rcx + rdx], r9
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v5320;

    // 0x141e4bcc1: cmp r12, rax
    *(bytes<0>*)<sym> = t504;

    // 0x141e4bcce: movzx ecx, byte ptr [rax + r10]
    *(bytes<0>*)<sym> = t505;

    // 0x141e4bcdb: and eax, r14d
    *(bytes<0>*)<sym> = t506;

    // 0x141e4bce1: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t507;
    *(uint8_t*)0x7fff001fedee = t508;
    *(uint8_t*)0x7fff001feded = t509;
    *(uint8_t*)0x7fff001fedec = t510;
    *(uint8_t*)0x7fff001fedeb = t511;
    *(uint8_t*)0x7fff001fedea = t512;
    *(uint8_t*)0x7fff001fede9 = t513;
    *(uint64_t*)0x7fff001fede8 = v5750;

    // 0x141e4bda7: mov qword ptr [rbp - 0xd8], rbx
    *(uint8_t*)0x7fff001fed5f = t514;
    *(uint8_t*)0x7fff001fed5e = t515;
    *(uint8_t*)0x7fff001fed5d = t516;
    *(uint8_t*)0x7fff001fed5c = t517;
    *(uint8_t*)0x7fff001fed5b = t518;
    *(uint8_t*)0x7fff001fed5a = t519;
    *(uint8_t*)0x7fff001fed59 = t520;
    *(uint64_t*)0x7fff001fed58 = v5774;

    // 0x141e4bddc: cmp r10, rax
    *(bytes<0>*)<sym> = t521;

    // 0x141e4be0a: and esi, r8d
    *(bytes<0>*)<sym> = t522;

    // 0x141e4be0d: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t523;
    *(uint8_t*)0x7fff001fedf6 = t524;
    *(uint8_t*)0x7fff001fedf5 = t525;
    *(uint8_t*)0x7fff001fedf4 = t526;
    *(uint8_t*)0x7fff001fedf3 = t527;
    *(uint8_t*)0x7fff001fedf2 = t528;
    *(uint8_t*)0x7fff001fedf1 = t529;
    *(uint64_t*)0x7fff001fedf0 = v6108;

    // 0x141e4be1b: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = t530;
    *(uint8_t*)0x7fff001fed36 = t531;
    *(uint8_t*)0x7fff001fed35 = t532;
    *(uint8_t*)0x7fff001fed34 = t533;
    *(uint8_t*)0x7fff001fed33 = t534;
    *(uint8_t*)0x7fff001fed32 = t535;
    *(uint8_t*)0x7fff001fed31 = t536;
    *(uint64_t*)0x7fff001fed30 = v6137;

    // 0x141e4bf2d: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6450;

    // 0x141e4bf77: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6545;

    // 0x141e4bfcd: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t537;
    *(uint8_t*)0x7fff001fedd6 = t538;
    *(uint8_t*)0x7fff001fedd5 = t539;
    *(uint8_t*)0x7fff001fedd4 = t540;
    *(uint8_t*)0x7fff001fedd3 = t541;
    *(uint8_t*)0x7fff001fedd2 = t542;
    *(uint8_t*)0x7fff001fedd1 = t543;
    *(uint64_t*)0x7fff001fedd0 = v6653;

    // 0x141e4c071: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6842;

    // 0x141e4c0bb: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x7b25e8fcf12eb349;

    // 0x141e4c0fd: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0xdf;
    *(uint8_t*)0x7fff001fedce = 0xe7;
    *(uint8_t*)0x7fff001fedcd = 0xf7;
    *(uint8_t*)0x7fff001fedcc = 0x7b;
    *(uint8_t*)0x7fff001fedcb = 0xa3;
    *(uint8_t*)0x7fff001fedca = 0x7a;
    *(uint8_t*)0x7fff001fedc9 = 0x1b;
    *(uint64_t*)0x7fff001fedc8 = v7007;

    // 0x141e4c1cc: mov qword ptr [rbp - 0xd0], r15
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v6949;

    // 0x141e4c219: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xf3492cfa5c71adbf;

    // 0x141e4c256: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0xc1;
    *(uint8_t*)0x7fff001fed56 = 0x3c;
    *(uint8_t*)0x7fff001fed55 = 0x57;
    *(uint8_t*)0x7fff001fed54 = 0x4e;
    *(uint8_t*)0x7fff001fed53 = 0xb3;
    *(uint8_t*)0x7fff001fed52 = 0xda;
    *(uint8_t*)0x7fff001fed51 = 0x69;
    *(uint64_t*)0x7fff001fed50 = v7424;

    // 0x141e4c2a1: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7406;

    // 0x141e4c2ab: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t544;
    *(uint8_t*)0x7fff001fedd6 = t545;
    *(uint8_t*)0x7fff001fedd5 = t546;
    *(uint8_t*)0x7fff001fedd4 = t547;
    *(uint8_t*)0x7fff001fedd3 = t548;
    *(uint8_t*)0x7fff001fedd2 = t549;
    *(uint8_t*)0x7fff001fedd1 = t550;
    *(uint64_t*)0x7fff001fedd0 = v7553;

    // 0x141e4c329: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7694;

    // 0x141e4c337: mov qword ptr [r13], rdi
    *(uint8_t*)0x7fff001fee47 = t551;
    *(uint8_t*)0x7fff001fee46 = t552;
    *(uint8_t*)0x7fff001fee45 = t553;
    *(uint8_t*)0x7fff001fee44 = t554;
    *(uint8_t*)0x7fff001fee43 = t555;
    *(uint8_t*)0x7fff001fee42 = t556;
    *(uint8_t*)0x7fff001fee41 = t557;
    *(uint64_t*)0x7fff001fee40 = v7561;

    // 0x141e4c33b: mov qword ptr [r13 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t558;
    *(uint8_t*)0x7fff001fee4e = t559;
    *(uint8_t*)0x7fff001fee4d = t560;
    *(uint8_t*)0x7fff001fee4c = t561;
    *(uint8_t*)0x7fff001fee4b = t562;
    *(uint8_t*)0x7fff001fee4a = t563;
    *(uint8_t*)0x7fff001fee49 = t564;
    *(uint64_t*)0x7fff001fee48 = v7726;

    // 0x141e4c36b: mov qword ptr [r13 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t565;
    *(uint8_t*)0x7fff001fee76 = t566;
    *(uint8_t*)0x7fff001fee75 = t567;
    *(uint8_t*)0x7fff001fee74 = t568;
    *(uint8_t*)0x7fff001fee73 = t569;
    *(uint8_t*)0x7fff001fee72 = t570;
    *(uint8_t*)0x7fff001fee71 = t571;
    *(uint64_t*)0x7fff001fee70 = v7822;

    // 0x141e4c398: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7885;

    // 0x141e4c39f: mov qword ptr [r13 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7909;

    // 0x141e4c3e7: mov qword ptr [r13 + 0x50], r9
    *(uint8_t*)0x7fff001fee97 = t572;
    *(uint8_t*)0x7fff001fee96 = t573;
    *(uint8_t*)0x7fff001fee95 = t574;
    *(uint8_t*)0x7fff001fee94 = t575;
    *(uint8_t*)0x7fff001fee93 = t576;
    *(uint8_t*)0x7fff001fee92 = t577;
    *(uint8_t*)0x7fff001fee91 = t578;
    *(uint64_t*)0x7fff001fee90 = v7952;

    // 0x141e4c46e: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x1;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xf0;
    *(uint64_t*)0x7fff001fedb0 = v8115;

    // 0x141e4c48a: cmp rcx, rax
    *(bytes<0>*)<sym> = t579;

    // 0x141e4c48d: adc r11d, r13d
    *(bytes<0>*)<sym> = t580;

    // 0x141e4c50b: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v8333;

    // 0x141e4c516: mov qword ptr [r15 + 0xa8], rcx
    *(uint8_t*)0x7fff001feeef = t581;
    *(uint8_t*)0x7fff001feeee = t582;
    *(uint8_t*)0x7fff001feeed = t583;
    *(uint8_t*)0x7fff001feeec = t584;
    *(uint8_t*)0x7fff001feeeb = t585;
    *(uint8_t*)0x7fff001feeea = t586;
    *(uint8_t*)0x7fff001feee9 = t587;
    *(uint64_t*)0x7fff001feee8 = v8355;

    // 0x141e4c560: cmp rsi, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e4c56d: cmp rsi, rbx
    *(bytes<0>*)<sym> = v8413;

    // 0x141e4c5a4: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t588;
    *(uint8_t*)0x7fff001fef2e = t589;
    *(uint8_t*)0x7fff001fef2d = t590;
    *(uint8_t*)0x7fff001fef2c = t591;
    *(uint8_t*)0x7fff001fef2b = t592;
    *(uint8_t*)0x7fff001fef2a = t593;
    *(uint8_t*)0x7fff001fef29 = t594;
    *(uint64_t*)0x7fff001fef28 = v8545;

    // 0x141e4c64b: cmp r9, qword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = t595;

    // 0x141e4c64f: adc edx, r13d
    *(bytes<0>*)<sym> = t596;

    // 0x141e4c652: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t597;
    *(uint8_t*)0x7fff001fef36 = t598;
    *(uint8_t*)0x7fff001fef35 = t599;
    *(uint8_t*)0x7fff001fef34 = t600;
    *(uint8_t*)0x7fff001fef33 = t601;
    *(uint8_t*)0x7fff001fef32 = t602;
    *(uint8_t*)0x7fff001fef31 = t603;
    *(uint64_t*)0x7fff001fef30 = v8647;

    // 0x141e4c6cb: mov qword ptr [r14 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t604;
    *(uint8_t*)0x7fff001fef66 = t605;
    *(uint8_t*)0x7fff001fef65 = t606;
    *(uint8_t*)0x7fff001fef64 = t607;
    *(uint8_t*)0x7fff001fef63 = t608;
    *(uint8_t*)0x7fff001fef62 = t609;
    *(uint8_t*)0x7fff001fef61 = t610;
    *(uint64_t*)0x7fff001fef60 = v8868;

    // 0x141e4c6e4: mov qword ptr [r14 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t611;
    *(uint8_t*)0x7fff001fef96 = t612;
    *(uint8_t*)0x7fff001fef95 = t613;
    *(uint8_t*)0x7fff001fef94 = t614;
    *(uint8_t*)0x7fff001fef93 = t615;
    *(uint8_t*)0x7fff001fef92 = t616;
    *(uint8_t*)0x7fff001fef91 = t617;
    *(uint64_t*)0x7fff001fef90 = v8901;

    // 0x141e4c72e: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t618;
    *(uint8_t*)0x7fff001fee06 = t619;
    *(uint8_t*)0x7fff001fee05 = t620;
    *(uint8_t*)0x7fff001fee04 = t621;
    *(uint8_t*)0x7fff001fee03 = t622;
    *(uint8_t*)0x7fff001fee02 = t623;
    *(uint8_t*)0x7fff001fee01 = t624;
    *(uint64_t*)0x7fff001fee00 = v8963;

    // 0x141e4c74e: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t625;
    *(uint8_t*)0x7fff001fee16 = t626;
    *(uint8_t*)0x7fff001fee15 = t627;
    *(uint8_t*)0x7fff001fee14 = t628;
    *(uint8_t*)0x7fff001fee13 = t629;
    *(uint8_t*)0x7fff001fee12 = t630;
    *(uint8_t*)0x7fff001fee11 = t631;
    *(uint64_t*)0x7fff001fee10 = v8986;

    // 0x141e4c79a: mov qword ptr [r14 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t632;
    *(uint8_t*)0x7fff001fef9e = t633;
    *(uint8_t*)0x7fff001fef9d = t634;
    *(uint8_t*)0x7fff001fef9c = t635;
    *(uint8_t*)0x7fff001fef9b = t636;
    *(uint8_t*)0x7fff001fef9a = t637;
    *(uint8_t*)0x7fff001fef99 = t638;
    *(uint64_t*)0x7fff001fef98 = v9051;

    // 0x141e4c7da: mov qword ptr [r14 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t639;
    *(uint8_t*)0x7fff001fefb6 = t640;
    *(uint8_t*)0x7fff001fefb5 = t641;
    *(uint8_t*)0x7fff001fefb4 = t642;
    *(uint8_t*)0x7fff001fefb3 = t643;
    *(uint8_t*)0x7fff001fefb2 = t644;
    *(uint8_t*)0x7fff001fefb1 = t645;
    *(uint64_t*)0x7fff001fefb0 = v9136;

    // 0x141e4c88c: mov qword ptr [r14 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t646;
    *(uint8_t*)0x7fff001fefde = t647;
    *(uint8_t*)0x7fff001fefdd = t648;
    *(uint8_t*)0x7fff001fefdc = t649;
    *(uint8_t*)0x7fff001fefdb = t650;
    *(uint8_t*)0x7fff001fefda = t651;
    *(uint8_t*)0x7fff001fefd9 = t652;
    *(uint64_t*)0x7fff001fefd8 = v9338;

    // 0x141e4c900: mov qword ptr [r14 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t653;
    *(uint8_t*)0x7fff001fefe6 = t654;
    *(uint8_t*)0x7fff001fefe5 = t655;
    *(uint8_t*)0x7fff001fefe4 = t656;
    *(uint8_t*)0x7fff001fefe3 = t657;
    *(uint8_t*)0x7fff001fefe2 = t658;
    *(uint8_t*)0x7fff001fefe1 = t659;
    *(uint64_t*)0x7fff001fefe0 = v9473;

    // 0x141e4c956: mov qword ptr [r14 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = t660;
    *(uint8_t*)0x7fff001fefee = t661;
    *(uint8_t*)0x7fff001fefed = t662;
    *(uint8_t*)0x7fff001fefec = t663;
    *(uint8_t*)0x7fff001fefeb = t664;
    *(uint8_t*)0x7fff001fefea = t665;
    *(uint8_t*)0x7fff001fefe9 = t666;
    *(uint64_t*)0x7fff001fefe8 = v9576;

    // 0x140423e4b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0x3e;
    *(uint64_t*)0x7fff001fee38 = 0x140423e50;

    // 0x140423e58: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0x3e;
    *(uint64_t*)0x7fff001feff8 = 0x140423e5c;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t667;
    *(uint8_t*)0x7fff001feff6 = t668;
    *(uint8_t*)0x7fff001feff5 = t669;
    *(uint8_t*)0x7fff001feff4 = t670;
    *(uint8_t*)0x7fff001feff3 = t671;
    *(uint8_t*)0x7fff001feff2 = t672;
    *(uint8_t*)0x7fff001feff1 = t673;
    *(uint64_t*)0x7fff001feff0 = v9823;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t674;
    *(uint8_t*)0x7fff001fefee = t675;
    *(uint8_t*)0x7fff001fefed = t676;
    *(uint8_t*)0x7fff001fefec = t677;
    *(uint8_t*)0x7fff001fefeb = t678;
    *(uint8_t*)0x7fff001fefea = t679;
    *(uint8_t*)0x7fff001fefe9 = t680;
    *(uint64_t*)0x7fff001fefe8 = v9831;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t681;
    *(uint8_t*)0x7fff001fefe6 = t682;
    *(uint8_t*)0x7fff001fefe5 = t683;
    *(uint8_t*)0x7fff001fefe4 = t684;
    *(uint8_t*)0x7fff001fefe3 = t685;
    *(uint8_t*)0x7fff001fefe2 = t686;
    *(uint8_t*)0x7fff001fefe1 = t687;
    *(uint64_t*)0x7fff001fefe0 = v9863;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t688;
    *(uint8_t*)0x7fff001fefde = t689;
    *(uint8_t*)0x7fff001fefdd = t690;
    *(uint8_t*)0x7fff001fefdc = t691;
    *(uint8_t*)0x7fff001fefdb = t692;
    *(uint8_t*)0x7fff001fefda = t693;
    *(uint8_t*)0x7fff001fefd9 = t694;
    *(uint64_t*)0x7fff001fefd8 = v9861;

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
    *(uint8_t*)0x0 = t695;
    *(uint8_t*)0x0 = t695;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t696;
    *(uint8_t*)0x0 = t696;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t697;
    *(uint8_t*)0x0 = t697;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t698;
    *(uint8_t*)0x0 = t698;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t699;
    *(uint8_t*)0x0 = t699;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t700;
    *(uint8_t*)0x0 = t700;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t701;
    *(uint8_t*)0x0 = t701;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t702;
    *(uint8_t*)0x0 = t702;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t703;
    *(uint8_t*)0x0 = t703;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t704;
    *(uint8_t*)0x0 = t704;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t705;
    *(uint8_t*)0x0 = t705;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t706;
    *(uint8_t*)0x0 = t706;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t707;
    *(uint8_t*)0x0 = t707;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t708;
    *(uint8_t*)0x0 = t708;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t709;
    *(uint8_t*)0x0 = t709;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t710;
    *(uint8_t*)0x0 = t710;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t711;
    *(uint8_t*)0x0 = t711;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t712;
    *(uint8_t*)0x0 = t712;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t713;
    *(uint8_t*)0x0 = t713;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t714;
    *(uint8_t*)0x0 = t714;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t715;
    *(uint8_t*)0x0 = t715;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t716;
    *(uint8_t*)0x0 = t716;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t717;
    *(uint8_t*)0x0 = t717;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t718;
    *(uint8_t*)0x0 = t718;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t719;
    *(uint8_t*)0x0 = t719;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t720;
    *(uint8_t*)0x0 = t720;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t721;
    *(uint8_t*)0x0 = t721;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t722;
    *(uint8_t*)0x0 = t722;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t723;
    *(uint8_t*)0x0 = t723;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t724;
    *(uint8_t*)0x0 = t724;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t725;
    *(uint8_t*)0x0 = t725;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t726;
    *(uint8_t*)0x0 = t726;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t727;
    *(uint8_t*)0x0 = t727;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t728;
    *(uint8_t*)0x0 = t728;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t729;
    *(uint8_t*)0x0 = t729;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t730;
    *(uint8_t*)0x0 = t730;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t731;
    *(uint8_t*)0x0 = t731;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t732;
    *(uint8_t*)0x0 = t732;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t733;
    *(uint8_t*)0x0 = t733;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t734;
    *(uint8_t*)0x0 = t734;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t735;
    *(uint8_t*)0x0 = t735;
```
