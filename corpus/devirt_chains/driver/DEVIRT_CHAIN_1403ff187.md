# Devirtualized pseudocode — chain driver_1403ff187

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ff187` |
| seed | `0x51dcf924845a364a` |
| insns_emulated | `3951` |
| expected_insns | `1382` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xba9d5c7a0ce26819` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1319 |
| raw mem_writes | 6401 |
| stmts after lifting | 2852 |
| constant-only writes before fold | 1691 |
| constant-only writes after fold  | 1691 |
| byte-stores coalesced | 145 |
| stmts killed by DCE | 934 |
| CSE duplicate RHS avoided | 61 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.57 |

## Final register state (meta.final_regs)

```
   rax = 0xba9d5c7a0ce254c5
   rcx = 0xf66c33e9a536556f
   rdx = 0xd95ba821729bf9c0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xba9d5c7a0ce2681b
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x1)
    t2 = (v4338 ^ v3502)
    t3 = (v5098 ^ v5094)
    t4 = (v5100 * v5094)
    t5 = (v5111 >> 0x3c)
    t6 = (v5120 >> 0x20)
    t7 = (v5122 >> (zext<64>(extract<7:0>(v5113)) & 0x3f))
    t8 = (v5129 ^ v5107)
    t9 = (v5169 * v5094)
   t10 = (v5182 ^ v5180)
   t11 = (v5184 * v5180)
   t12 = (v5195 >> 0x3c)
   t13 = (v5204 >> 0x20)
   t14 = (v5206 >> (zext<64>(extract<7:0>(v5197)) & 0x3f))
   t15 = (v5213 ^ v5191)
   t16 = (v5220 * v5180)
   t17 = (v5227 ^ v5176)
   t18 = (v5240 ^ v5238)
   t19 = (v5242 * v5238)
   t20 = (v5253 >> 0x3c)
   t21 = (v5262 >> 0x20)
   t22 = (v5264 >> (zext<64>(extract<7:0>(v5255)) & 0x3f))
   t23 = (v5278 ^ v5231)
   t24 = (v5271 ^ v5249)
   t25 = (v5287 * v5238)
   t26 = (v5294 ^ v5176)
   t27 = (v5305 ^ v5298)
   t28 = (v5307 | v5280)
   t29 = concat(extract<63:8>(v5378), ((v5383 == 1) ? 0x1 : 0x0))
   t30 = (v5397 ^ v5393)
   t31 = (v5399 * v5393)
   t32 = (v5410 >> 0x3c)
   t33 = (v5419 >> 0x20)
   t34 = (v5421 >> (zext<64>(extract<7:0>(v5412)) & 0x3f))
   t35 = (v5428 ^ v5406)
   t36 = (v5458 * v5393)
   t37 = concat(0x0, (0x1 & ((v5383 == 1) ? 0x1 : 0x0)))
   t38 = (v5465 ^ v5176)
   t39 = concat(0x0, ((v5493 == 1) ? 0x1 : 0x0))
   t40 = zext<?>(v5519)
   t41 = zext<?>(v5522)
   t42 = (v5545 ^ v5543)
   t43 = (v5547 * v5543)
   t44 = (v5558 >> 0x3c)
   t45 = (v5567 >> 0x20)
   t46 = (v5569 >> (zext<64>(extract<7:0>(v5560)) & 0x3f))
   t47 = (v5576 ^ v5554)
   t48 = (v5583 * v5543)
   t49 = (v5590 ^ v5176)
   t50 = (v5620 - v5612)
   t51 = (v5630 + v5622)
   t52 = (v5632 * v5530)
   t53 = (v5744 + v5612)
   t54 = (v6071 - v6014)
   t55 = (v6085 - v6014)
   t56 = (v6087 - v6081)
   t57 = (v6143 + v6095)
   t58 = (v6081 + v6235)
   t59 = (v6250 + v6014)
   t60 = (v6260 - v6252)
   t61 = (v6573 - v6014)
   t62 = (v6575 - v6081)
   t63 = (v6583 - v6235)
   t64 = (v6591 - v6283)
   t65 = (v6607 + v6599)
   t66 = (v6252 + v3383)
   t67 = (v6617 + v6283)
   t68 = (v6760 * v6684)
   t69 = (v6753 - v6766)
   t70 = (v6762 + v6784)
   t71 = (v6684 - v6788)
   t72 = (v6815 ^ v3502)
   t73 = (v6823 - v6766)
   t74 = (v6836 - v6832)
   t75 = (v6844 - v6784)
   t76 = (v6784 + v6766)
   t77 = (v6796 - v6832)
   t78 = (v6860 + v6832)
   t79 = (v6888 - v6884)
   t80 = (v6876 + v6884)
   t81 = (v6931 & v6933)
   t82 = (v6935 + v6935)
   t83 = (v6929 + v6933)
   t84 = (v6950 - v6942)
   t85 = (v6964 >> 0x28)
   t86 = (v6973 >> 0x28)
   t87 = zext<?>(v6984)
   t88 = (v6933 & v7025)
   t89 = (v6954 & v7025)
   t90 = (v6975 >> 0x29)
   t91 = (v7027 >> 0x29)
   t92 = zext<?>(v7065)
   t93 = (v6956 & v7025)
   t94 = zext<?>(v7089)
   t95 = (v7090 << 0x29)
   t96 = (v7115 | v7074)
   t97 = -(v6994)
   t98 = (v7227 + v7129)
   t99 = (v7247 * v6994)
  t100 = -(v7243)
  t101 = (v7249 + v7253)
  t102 = (v7261 * v6710)
  t103 = (v7273 - v6994)
  t104 = (v7275 - v7269)
  t105 = (v7291 + v7283)
  t106 = (v7316 * v6994)
  t107 = (v7318 + v7253)
  t108 = (v7322 - v7269)
  t109 = (v7330 - v7301)
  t110 = (v7657 + v7283)
  t111 = (v7673 * v3409)
  t112 = (v7675 + v7253)
  t113 = (v7243 + v7006)
  t114 = (v7679 - v7269)
  t115 = (v7687 + v7269)
  t116 = (v7665 - v7711)
  t117 = (v7695 - v7711)
  t118 = (v7703 + v7711)
  t119 = (v7713 - v7346)
  t120 = (v7721 - v7346)
  t121 = (v7729 + v7346)
  t122 = (v7745 - v7763)
  t123 = (v7753 + v7763)
  t124 = (v7923 - v7916)
  t125 = (v7933 + v7925)
  t126 = (v7945 + v7953)
  t127 = (v7976 - v7978)
  t128 = (v7980 - v7967)
  t129 = (v7998 + v7996)
  t130 = concat(extract<63:8>(v7996), 0x74)
  t131 = (v8070 - v8077)
  t132 = (v8087 + v8079)
  t133 = (v8101 * v8077)
  t134 = (v8103 - v8097)
  t135 = (v8107 * v5523)
  t136 = (v8115 + v8097)
  t137 = (0x6e10f + (v8368 + v8370))
  t138 = concat(extract<63:8>(v8398), 0x0)
  t139 = (v8119 + v8492)
  t140 = -(v8119)
  t141 = (v8504 - v8492)
  t142 = (v8468 + v8506)
  t143 = (v8551 + v8506)
  t144 = (v8494 + v8568)
  t145 = (v8496 - v8568)
  t146 = (v8558 - v8568)
  t147 = (v8596 * v8492)
  t148 = (v8598 + v8580)
  t149 = (v8572 + v8612)
  t150 = (v8588 - v8612)
  t151 = (v8602 - v8612)
  t152 = (v8616 + v8640)
  t153 = (v8632 - v8640)
  t154 = (v8715 | v8717)
  t155 = (v9032 - v9034)
  t156 = (v9044 * v9036)
  t157 = (v9050 - v9034)
  t158 = (v9034 + v9046)
  t159 = (v9052 - v9046)
  t160 = (v9036 - v9046)
  t161 = (v9060 + v9084)
  t162 = (v9076 - v9084)
  t163 = (v9104 + v9088)
  t164 = (v9326 * v3409)
  t165 = (v9328 - v9332)
  t166 = (v9346 * v9332)
  t167 = (v9348 - v9342)
  t168 = (v9352 * v8713)
  t169 = (v9342 + v9332)
  t170 = (v9364 + v9360)
  t171 = (v9360 + v9342)
  t172 = (v9374 + v9332)
  t173 = (v9402 - v9400)
  t174 = (v9393 - v9400)
  t175 = (v9420 * v9332)
  t176 = (v9426 * v9332)
  t177 = (v9422 - v9374)
  t178 = (v9428 - v9374)
  t179 = (v9366 + v9450)
  t180 = (v9432 - v9450)
  t181 = (v9412 - v9450)
  t182 = (v9440 - v9450)
  t183 = (v9454 + v9488)
  t184 = (v9500 - v9488)
  t185 = (v9478 - v9488)
  t186 = (v9492 + v9520)
  t187 = (v9510 - v9520)
  t188 = (v9589 + v9581)
  t189 = (v9591 * v8713)
  t190 = (v9607 - v9605)
  t191 = (v9617 + v9609)
  t192 = (v9627 - v9605)
  t193 = (v9629 - v9637)
  t194 = (v9649 + v9641)
  t195 = (v9659 + v9601)
  t196 = (v9667 + v9637)
  t197 = (v9683 + v9675)
  t198 = (v9752 * v9599)
  t199 = (v9742 - v9754)
  t200 = (v9766 + v9758)
  t201 = (v9758 - v9776)
  t202 = (v9750 + v9780)
  t203 = (v9780 - v9796)
  t204 = (v9808 + v9800)
  t205 = (v9800 - v9818)
  t206 = (v9822 + v9830)
  t207 = (v9852 + v9754)
  t208 = (v9860 + v9776)
  t209 = (v9868 + v9796)
  t210 = (v9876 + v9818)
  t211 = (v9900 + v9892)
  t212 = (v9902 + v8372)
  t213 = (v10084 * v10082)
  t214 = (v10090 >> 0x20)
  t215 = (v10099 >> 0x3c)
  t216 = (v10092 >> (zext<64>(extract<7:0>(v10101)) & 0x3f))
  t217 = (v10108 ^ v10086)
  t218 = (v10117 * v10082)
  t219 = (v10124 ^ v10080)
  t220 = (v10078 << 0x24)
  t221 = (v10135 | v9974)
  t222 = (v10162 * v10128)
  t223 = (v10168 ^ v10080)
  t224 = (v10170 ^ v10164)
  t225 = (v10128 * v10115)
  t226 = (v10188 - v10184)
  t227 = extract<63:56>(v2048)
  t228 = extract<55:48>(v2048)
  t229 = extract<47:40>(v2048)
  t230 = extract<39:32>(v2048)
  t231 = extract<31:24>(v2048)
  t232 = extract<23:16>(v2048)
  t233 = extract<15:8>(v2048)
  t234 = extract<63:56>(v2050)
  t235 = extract<55:48>(v2050)
  t236 = extract<47:40>(v2050)
  t237 = extract<39:32>(v2050)
  t238 = extract<31:24>(v2050)
  t239 = extract<23:16>(v2050)
  t240 = extract<15:8>(v2050)
  t241 = extract<63:56>(v2054)
  t242 = extract<55:48>(v2054)
  t243 = extract<47:40>(v2054)
  t244 = extract<39:32>(v2054)
  t245 = extract<31:24>(v2054)
  t246 = extract<23:16>(v2054)
  t247 = extract<15:8>(v2054)
  t248 = extract<63:56>(v2058)
  t249 = extract<55:48>(v2058)
  t250 = extract<47:40>(v2058)
  t251 = extract<39:32>(v2058)
  t252 = extract<31:24>(v2058)
  t253 = extract<23:16>(v2058)
  t254 = extract<15:8>(v2058)
  t255 = extract<63:56>(v2056)
  t256 = extract<55:48>(v2056)
  t257 = extract<47:40>(v2056)
  t258 = extract<39:32>(v2056)
  t259 = extract<31:24>(v2056)
  t260 = extract<23:16>(v2056)
  t261 = extract<15:8>(v2056)
  t262 = extract<63:56>(v2051)
  t263 = extract<55:48>(v2051)
  t264 = extract<47:40>(v2051)
  t265 = extract<39:32>(v2051)
  t266 = extract<31:24>(v2051)
  t267 = extract<23:16>(v2051)
  t268 = extract<15:8>(v2051)
  t269 = extract<63:56>(v2053)
  t270 = extract<55:48>(v2053)
  t271 = extract<47:40>(v2053)
  t272 = extract<39:32>(v2053)
  t273 = extract<31:24>(v2053)
  t274 = extract<23:16>(v2053)
  t275 = extract<15:8>(v2053)
  t276 = extract<63:56>(v2055)
  t277 = extract<55:48>(v2055)
  t278 = extract<47:40>(v2055)
  t279 = extract<39:32>(v2055)
  t280 = extract<31:24>(v2055)
  t281 = extract<23:16>(v2055)
  t282 = extract<15:8>(v2055)
  t283 = extract<63:56>(v2057)
  t284 = extract<55:48>(v2057)
  t285 = extract<47:40>(v2057)
  t286 = extract<39:32>(v2057)
  t287 = extract<31:24>(v2057)
  t288 = extract<23:16>(v2057)
  t289 = extract<15:8>(v2057)
  t290 = extract<63:56>(v2403)
  t291 = extract<55:48>(v2403)
  t292 = extract<47:40>(v2403)
  t293 = extract<39:32>(v2403)
  t294 = extract<31:24>(v2403)
  t295 = extract<23:16>(v2403)
  t296 = extract<15:8>(v2403)
  t297 = extract<63:56>(v2059)
  t298 = extract<55:48>(v2059)
  t299 = extract<47:40>(v2059)
  t300 = extract<39:32>(v2059)
  t301 = extract<31:24>(v2059)
  t302 = extract<23:16>(v2059)
  t303 = extract<15:8>(v2059)
  t304 = extract<63:56>(v2049)
  t305 = extract<55:48>(v2049)
  t306 = extract<47:40>(v2049)
  t307 = extract<39:32>(v2049)
  t308 = extract<31:24>(v2049)
  t309 = extract<23:16>(v2049)
  t310 = extract<15:8>(v2049)
  t311 = extract<63:56>(v3396)
  t312 = extract<55:48>(v3396)
  t313 = extract<47:40>(v3396)
  t314 = extract<39:32>(v3396)
  t315 = extract<31:24>(v3396)
  t316 = extract<23:16>(v3396)
  t317 = extract<15:8>(v3396)
  t318 = extract<63:56>(v3409)
  t319 = extract<55:48>(v3409)
  t320 = extract<47:40>(v3409)
  t321 = extract<39:32>(v3409)
  t322 = extract<31:24>(v3409)
  t323 = extract<23:16>(v3409)
  t324 = extract<15:8>(v3409)
  t325 = extract<63:56>(v3435)
  t326 = extract<55:48>(v3435)
  t327 = extract<47:40>(v3435)
  t328 = extract<39:32>(v3435)
  t329 = extract<31:24>(v3435)
  t330 = extract<23:16>(v3435)
  t331 = extract<15:8>(v3435)
  t332 = extract<63:56>(v3448)
  t333 = extract<55:48>(v3448)
  t334 = extract<47:40>(v3448)
  t335 = extract<39:32>(v3448)
  t336 = extract<31:24>(v3448)
  t337 = extract<23:16>(v3448)
  t338 = extract<15:8>(v3448)
  t339 = extract<63:56>(v3463)
  t340 = extract<55:48>(v3463)
  t341 = extract<47:40>(v3463)
  t342 = extract<39:32>(v3463)
  t343 = extract<31:24>(v3463)
  t344 = extract<23:16>(v3463)
  t345 = extract<15:8>(v3463)
  t346 = extract<63:56>(v3476)
  t347 = extract<55:48>(v3476)
  t348 = extract<47:40>(v3476)
  t349 = extract<39:32>(v3476)
  t350 = extract<31:24>(v3476)
  t351 = extract<23:16>(v3476)
  t352 = extract<15:8>(v3476)
  t353 = extract<63:56>(v3502)
  t354 = extract<55:48>(v3502)
  t355 = extract<47:40>(v3502)
  t356 = extract<39:32>(v3502)
  t357 = extract<31:24>(v3502)
  t358 = extract<23:16>(v3502)
  t359 = extract<15:8>(v3502)
  t360 = extract<63:56>(v3515)
  t361 = extract<55:48>(v3515)
  t362 = extract<47:40>(v3515)
  t363 = extract<39:32>(v3515)
  t364 = extract<31:24>(v3515)
  t365 = extract<23:16>(v3515)
  t366 = extract<15:8>(v3515)
  t367 = extract<63:56>(v3554)
  t368 = extract<55:48>(v3554)
  t369 = extract<47:40>(v3554)
  t370 = extract<39:32>(v3554)
  t371 = extract<31:24>(v3554)
  t372 = extract<23:16>(v3554)
  t373 = extract<15:8>(v3554)
  t374 = extract<63:56>(v4346)
  t375 = extract<55:48>(v4346)
  t376 = extract<47:40>(v4346)
  t377 = extract<39:32>(v4346)
  t378 = extract<31:24>(v4346)
  t379 = extract<23:16>(v4346)
  t380 = extract<15:8>(v4346)
  t381 = (v5478 - v5485)
  t382 = (0x1 & ((v5383 == 1) ? 0x1 : 0x0))
  t383 = zext<?>(v5518)
  t384 = (extract<31:0>(v5516) & v5519)
  t385 = extract<63:56>(v5523)
  t386 = extract<55:48>(v5523)
  t387 = extract<47:40>(v5523)
  t388 = extract<39:32>(v5523)
  t389 = extract<31:24>(v5522)
  t390 = extract<23:16>(v5522)
  t391 = extract<15:8>(v5522)
  t392 = extract<63:56>(v5594)
  t393 = extract<55:48>(v5594)
  t394 = extract<47:40>(v5594)
  t395 = extract<39:32>(v5594)
  t396 = extract<31:24>(v5594)
  t397 = extract<23:16>(v5594)
  t398 = extract<15:8>(v5594)
  t399 = extract<63:56>(v6659)
  t400 = extract<55:48>(v6659)
  t401 = extract<47:40>(v6659)
  t402 = extract<39:32>(v6659)
  t403 = extract<31:24>(v6659)
  t404 = extract<23:16>(v6659)
  t405 = extract<15:8>(v6659)
  t406 = extract<63:56>(v6712)
  t407 = extract<55:48>(v6712)
  t408 = extract<47:40>(v6712)
  t409 = extract<39:32>(v6712)
  t410 = extract<63:56>(v6910)
  t411 = extract<55:48>(v6910)
  t412 = extract<47:40>(v6910)
  t413 = extract<39:32>(v6910)
  t414 = extract<31:24>(v6910)
  t415 = extract<23:16>(v6910)
  t416 = extract<15:8>(v6910)
  t417 = (extract<31:0>(v6977) & extract<31:0>(v6966))
  t418 = extract<63:56>(v7006)
  t419 = extract<55:48>(v7006)
  t420 = extract<47:40>(v7006)
  t421 = extract<39:32>(v7006)
  t422 = extract<31:24>(v7006)
  t423 = extract<23:16>(v7006)
  t424 = extract<15:8>(v7006)
  t425 = (v7036 - v7029)
  t426 = ((extract<31:0>(v7050) + extract<31:0>(v7043)) + zext<?>(v7059))
  t427 = (v7036 - v7074)
  t428 = (v7065 - (v6984 + zext<?>(v7083)))
  t429 = extract<63:56>(v7100)
  t430 = extract<55:48>(v7100)
  t431 = extract<47:40>(v7100)
  t432 = extract<39:32>(v7100)
  t433 = extract<31:24>(v7100)
  t434 = extract<23:16>(v7100)
  t435 = extract<15:8>(v7100)
  t436 = extract<63:56>(v7122)
  t437 = extract<55:48>(v7122)
  t438 = extract<47:40>(v7122)
  t439 = extract<39:32>(v7122)
  t440 = extract<31:24>(v7122)
  t441 = extract<23:16>(v7122)
  t442 = extract<15:8>(v7122)
  t443 = extract<63:56>(v7301)
  t444 = extract<55:48>(v7301)
  t445 = extract<47:40>(v7301)
  t446 = extract<39:32>(v7301)
  t447 = extract<31:24>(v7301)
  t448 = extract<23:16>(v7301)
  t449 = extract<15:8>(v7301)
  t450 = extract<63:56>(v8372)
  t451 = extract<55:48>(v8372)
  t452 = extract<47:40>(v8372)
  t453 = extract<39:32>(v8372)
  t454 = extract<31:24>(v8372)
  t455 = extract<23:16>(v8372)
  t456 = extract<15:8>(v8372)
  t457 = extract<63:56>(v8398)
  t458 = extract<55:48>(v8398)
  t459 = extract<47:40>(v8398)
  t460 = extract<39:32>(v8398)
  t461 = extract<31:24>(v8398)
  t462 = extract<23:16>(v8398)
  t463 = extract<15:8>(v8398)
  t464 = extract<63:56>(v7789)
  t465 = extract<55:48>(v7789)
  t466 = extract<47:40>(v7789)
  t467 = extract<39:32>(v7789)
  t468 = extract<31:24>(v7789)
  t469 = extract<23:16>(v7789)
  t470 = extract<15:8>(v7789)
  t471 = extract<63:56>(v7957)
  t472 = extract<55:48>(v7957)
  t473 = extract<47:40>(v7957)
  t474 = extract<39:32>(v7957)
  t475 = extract<31:24>(v7957)
  t476 = extract<23:16>(v7957)
  t477 = extract<15:8>(v7957)
  t478 = extract<63:56>(v8666)
  t479 = extract<55:48>(v8666)
  t480 = extract<47:40>(v8666)
  t481 = extract<39:32>(v8666)
  t482 = extract<31:24>(v8666)
  t483 = extract<23:16>(v8666)
  t484 = extract<15:8>(v8666)
  t485 = extract<63:56>(v8871)
  t486 = extract<55:48>(v8871)
  t487 = extract<47:40>(v8871)
  t488 = extract<39:32>(v8871)
  t489 = extract<31:24>(v8871)
  t490 = extract<23:16>(v8871)
  t491 = extract<15:8>(v8871)
  t492 = extract<63:56>(v9108)
  t493 = extract<55:48>(v9108)
  t494 = extract<47:40>(v9108)
  t495 = extract<39:32>(v9108)
  t496 = extract<31:24>(v9108)
  t497 = extract<23:16>(v9108)
  t498 = extract<15:8>(v9108)
  t499 = extract<63:56>(v9544)
  t500 = extract<55:48>(v9544)
  t501 = extract<47:40>(v9544)
  t502 = extract<39:32>(v9544)
  t503 = extract<31:24>(v9544)
  t504 = extract<23:16>(v9544)
  t505 = extract<15:8>(v9544)
  t506 = extract<63:56>(v9697)
  t507 = extract<55:48>(v9697)
  t508 = extract<47:40>(v9697)
  t509 = extract<39:32>(v9697)
  t510 = extract<31:24>(v9697)
  t511 = extract<23:16>(v9697)
  t512 = extract<15:8>(v9697)
  t513 = extract<63:56>(v9956)
  t514 = extract<55:48>(v9956)
  t515 = extract<47:40>(v9956)
  t516 = extract<39:32>(v9956)
  t517 = extract<31:24>(v9956)
  t518 = extract<23:16>(v9956)
  t519 = extract<15:8>(v9956)
  t520 = extract<63:56>(v9996)
  t521 = extract<55:48>(v9996)
  t522 = extract<47:40>(v9996)
  t523 = extract<39:32>(v9996)
  t524 = extract<31:24>(v9996)
  t525 = extract<23:16>(v9996)
  t526 = extract<15:8>(v9996)
  t527 = extract<63:56>(v9994)
  t528 = extract<55:48>(v9994)
  t529 = extract<47:40>(v9994)
  t530 = extract<39:32>(v9994)
  t531 = extract<31:24>(v9994)
  t532 = extract<23:16>(v9994)
  t533 = extract<15:8>(v9994)
  t534 = extract<63:56>(v9950)
  t535 = extract<55:48>(v9950)
  t536 = extract<47:40>(v9950)
  t537 = extract<39:32>(v9950)
  t538 = extract<31:24>(v9950)
  t539 = extract<23:16>(v9950)
  t540 = extract<15:8>(v9950)
  t541 = extract<7:0>(v10190)
  t542 = (0x2 * extract<7:0>(v10190))
  t543 = (0x3 * extract<7:0>(v10190))
  t544 = (0x4 * extract<7:0>(v10190))
  t545 = (0x5 * extract<7:0>(v10190))
  t546 = (0x6 * extract<7:0>(v10190))
  t547 = (0x7 * extract<7:0>(v10190))
  t548 = (0x8 * extract<7:0>(v10190))
  t549 = (0x9 * extract<7:0>(v10190))
  t550 = (0xa * extract<7:0>(v10190))
  t551 = (0xb * extract<7:0>(v10190))
  t552 = (0xc * extract<7:0>(v10190))
  t553 = (0xd * extract<7:0>(v10190))
  t554 = (0xe * extract<7:0>(v10190))
  t555 = (0xf * extract<7:0>(v10190))
  t556 = (0x10 * extract<7:0>(v10190))
  t557 = (0x11 * extract<7:0>(v10190))
  t558 = (0x12 * extract<7:0>(v10190))
  t559 = (0x13 * extract<7:0>(v10190))
  t560 = (0x14 * extract<7:0>(v10190))
  t561 = (0x15 * extract<7:0>(v10190))
  t562 = (0x16 * extract<7:0>(v10190))
  t563 = (0x17 * extract<7:0>(v10190))
  t564 = (0x18 * extract<7:0>(v10190))
  t565 = (0x19 * extract<7:0>(v10190))
  t566 = (0x1a * extract<7:0>(v10190))
  t567 = (0x1b * extract<7:0>(v10190))
  t568 = (0x1c * extract<7:0>(v10190))
  t569 = (0x1d * extract<7:0>(v10190))
  t570 = (0x1e * extract<7:0>(v10190))
  t571 = (0x1f * extract<7:0>(v10190))
  t572 = (0x20 * extract<7:0>(v10190))
  t573 = (0x21 * extract<7:0>(v10190))
  t574 = (0x22 * extract<7:0>(v10190))
  t575 = (0x23 * extract<7:0>(v10190))
  t576 = (0x24 * extract<7:0>(v10190))
  t577 = (0x25 * extract<7:0>(v10190))
  t578 = (0x26 * extract<7:0>(v10190))
  t579 = (0x27 * extract<7:0>(v10190))
  t580 = (0x28 * extract<7:0>(v10190))
  t581 = (0x29 * extract<7:0>(v10190))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141adf77e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140948006: mov rbp, rsp
    rbp = v2770;

    // 0x140948010: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x14094801c: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x140948024: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x14094804a: mov rdi, rcx
    rdi = v2805;

    // 0x14094804d: mov r11, rcx
    r11 = v2805;

    // 0x140948050: xor rdi, rdx
    rdi = v2820;

    // 0x140948057: mov rcx, rdi
    rcx = v2833;

    // 0x14094805e: mov r13, rdi
    r13 = v2833;

    // 0x140948068: mov rax, r8
    rax = v2818;

    // 0x14094806e: mov rsi, rax
    rsi = v2864;

    // 0x140948082: mov r10, r11
    r10 = v2824;

    // 0x140948085: mov rax, r11
    rax = v2824;

    // 0x140948088: xor r10, r9
    r10 = v2892;

    // 0x14094808f: mov rcx, r10
    rcx = v2905;

    // 0x140948096: mov r11, r10
    r11 = v2905;

    // 0x1409480d5: mov r10, rax
    r10 = v2896;

    // 0x1409480df: xor r10, r9
    r10 = v2978;

    // 0x1409480e6: mov rcx, r10
    rcx = v3000;

    // 0x1409480ed: mov r11, r10
    r11 = v3000;

    // 0x140948112: sete bl
    rbx = t1;

    // 0x140948115: and bl, dl
    rbx = t1;

    // 0x140948121: xor rax, rdx
    rax = v3077;

    // 0x140948128: mov rcx, rax
    rcx = v3086;

    // 0x14094812f: mov r10, rax
    r10 = v3086;

    // 0x140948171: imul r9, r13
    r9 = v3143;

    // 0x140948198: mov r10, rdx
    r10 = v3209;

    // 0x1409481ca: mov rsi, r14
    rsi = v2807;

    // 0x1409481e1: mov r14, qword ptr [rbp - 0x10]
    r14 = v2792;

    // 0x1409481eb: mov r11, rcx
    r11 = v3298;

    // 0x1409481f5: mov rax, rdx
    rax = v3273;

    // 0x1409481f8: or rax, r10
    rax = v3211;

    // 0x14094820b: imul rdi, rax
    rdi = v3346;

    // 0x140948220: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x14094822b: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x140948234: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x140948249: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x140948255: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x140948264: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x14094826c: mov r10, qword ptr [r12 + 0xe8]
    r10 = v2051;

    // 0x14094827b: mov r10, qword ptr [r12 + 0x100]
    r10 = v2055;

    // 0x140948299: mov r10, qword ptr [r12 + 0x150]
    r10 = v2403;

    // 0x1409482a5: mov r10, qword ptr [r12 + 0x158]
    r10 = v2059;

    // 0x1409482d2: mov r10, qword ptr [r12 + 0x170]
    r10 = v2049;

    // 0x1409482ff: mov r15, qword ptr [rbp - 0x38]
    r15 = v2864;

    // 0x140948307: imul r10, r13
    r10 = v3595;

    // 0x140948317: imul r9, rax
    r9 = v3609;

    // 0x14094836f: imul r10, r13
    r10 = v3718;

    // 0x14094837f: imul r9, rax
    r9 = v3732;

    // 0x1409483c0: imul r9, r13
    r9 = v3813;

    // 0x1409483d0: imul rdi, rax
    rdi = v3827;

    // 0x140948419: imul r10, r13
    r10 = v3920;

    // 0x140948429: imul r9, rax
    r9 = v3934;

    // 0x14094848b: imul rbx, r13
    rbx = v4075;

    // 0x1409484ac: imul r9, rax
    r9 = v4110;

    // 0x1409484d3: imul r8, r13
    r8 = v4165;

    // 0x1409484e7: imul r9, rax
    r9 = v4185;

    // 0x14094850f: imul rbx, r13
    rbx = v4251;

    // 0x140948513: mov r8, r13
    r8 = v3167;

    // 0x14094851d: imul r9, rax
    r9 = v4278;

    // 0x140948521: mov r13, qword ptr [rbp - 0x10]
    r13 = v2792;

    // 0x14094854c: xor rcx, qword ptr [rbp - 0x50]
    rcx = t2;

    // 0x140948577: mov r9, rax
    r9 = v4395;

    // 0x14094857e: mov rcx, r13
    rcx = v4290;

    // 0x1409485b5: mov rdi, r15
    rdi = v3593;

    // 0x1409485c8: imul r12, r9
    r12 = v4441;

    // 0x1409485cf: mov rdi, rax
    rdi = v4482;

    // 0x1409485e5: imul r13, r8
    r13 = v4470;

    // 0x1409485fc: mov rax, qword ptr [rbp - 0x90]
    rax = v3241;

    // 0x140948603: imul r15, rax
    r15 = v4522;

    // 0x140948621: mov r9, rcx
    r9 = v4582;

    // 0x14094864e: imul r15, rax
    r15 = v4620;

    // 0x140948685: mov r8, qword ptr [rbp - 0x88]
    r8 = v3209;

    // 0x14094868c: imul r12, r8
    r12 = v4659;

    // 0x1409486a4: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3422;

    // 0x1409486a8: mov r15, rdi
    r15 = v4720;

    // 0x1409486b2: mov rcx, r15
    rcx = v4731;

    // 0x1409486b9: mov rax, r15
    rax = v4731;

    // 0x1409486c6: mov rdx, rax
    rdx = v4760;

    // 0x1409486d3: mov r13, rdi
    r13 = v4720;

    // 0x1409486dd: mov rcx, r13
    rcx = v4780;

    // 0x1409486e4: mov r12, r13
    r12 = v4780;

    // 0x140948703: mov r13, rdi
    r13 = v4720;

    // 0x14094870d: mov rcx, r13
    rcx = v4835;

    // 0x140948714: mov r15, r13
    r15 = v4835;

    // 0x14094873f: mov rax, rdi
    rax = v4720;

    // 0x140948749: mov rcx, rax
    rcx = v4902;

    // 0x140948750: mov r15, rax
    r15 = v4902;

    // 0x140948771: imul r9, r8
    r9 = v4590;

    // 0x1409487a5: mov rax, rdi
    rax = v4720;

    // 0x1409487af: mov rcx, rax
    rcx = v5028;

    // 0x1409487b6: mov r13, rax
    r13 = v5028;

    // 0x1409487e7: mov r13, qword ptr [rbp - 0xe8]
    r13 = v3476;

    // 0x1409487ee: mov rdx, r13
    rdx = v5096;

    // 0x1409487f1: xor rdx, rax
    rdx = t3;

    // 0x1409487f4: imul rdx, rax
    rdx = t4;

    // 0x1409487f8: mov rcx, rdx
    rcx = v5107;

    // 0x1409487fb: shr rcx, 0x3c
    rcx = t5;

    // 0x1409487ff: mov r12, rdx
    r12 = v5107;

    // 0x140948802: shr r12, 0x20
    r12 = t6;

    // 0x140948806: shr r12, cl
    r12 = t7;

    // 0x140948813: mov r9, qword ptr [rbp - 0x100]
    r9 = v3882;

    // 0x140948827: xor r12, rdx
    r12 = t8;

    // 0x14094882a: imul r12, rax
    r12 = t9;

    // 0x140948838: mov rdx, r13
    rdx = v5096;

    // 0x14094883b: xor rdx, rax
    rdx = t10;

    // 0x14094883e: imul rdx, rax
    rdx = t11;

    // 0x140948842: mov rcx, rdx
    rcx = v5191;

    // 0x140948845: shr rcx, 0x3c
    rcx = t12;

    // 0x140948849: mov r11, rdx
    r11 = v5191;

    // 0x14094884c: shr r11, 0x20
    r11 = t13;

    // 0x140948850: shr r11, cl
    r11 = t14;

    // 0x140948853: xor r11, rdx
    r11 = t15;

    // 0x140948856: imul r11, rax
    r11 = t16;

    // 0x14094885a: xor r11, r12
    r11 = t17;

    // 0x140948867: mov rdx, r13
    rdx = v5096;

    // 0x14094886a: xor rdx, rax
    rdx = t18;

    // 0x14094886d: imul rdx, rax
    rdx = t19;

    // 0x140948871: mov rcx, rdx
    rcx = v5249;

    // 0x140948874: shr rcx, 0x3c
    rcx = t20;

    // 0x140948878: mov rbx, rdx
    rbx = v5249;

    // 0x14094887b: shr rbx, 0x20
    rbx = t21;

    // 0x14094887f: shr rbx, cl
    rbx = t22;

    // 0x14094888c: xor rcx, r11
    rcx = t23;

    // 0x14094888f: xor rbx, rdx
    rbx = t24;

    // 0x140948892: imul rbx, rax
    rbx = t25;

    // 0x140948896: xor rbx, r12
    rbx = t26;

    // 0x1409488a3: xor rax, rbx
    rax = t27;

    // 0x1409488b8: mov r8, qword ptr [rbp - 0x58]
    r8 = v4395;

    // 0x1409488cd: sub r11, r15
    r11 = v5364;

    // 0x1409488d0: imul r11, rdx
    r11 = v5366;

    // 0x1409488d4: or rax, rcx
    rax = t28;

    // 0x1409488ea: sete al
    rax = t29;

    // 0x1409488f7: mov rsi, r13
    rsi = v5096;

    // 0x1409488fa: mov rbx, r13
    rbx = v5096;

    // 0x1409488fd: xor rbx, rdx
    rbx = t30;

    // 0x140948900: imul rbx, rdx
    rbx = t31;

    // 0x140948904: mov rcx, rbx
    rcx = v5406;

    // 0x140948907: shr rcx, 0x3c
    rcx = t32;

    // 0x14094890b: mov r13, rbx
    r13 = v5406;

    // 0x14094890e: shr r13, 0x20
    r13 = t33;

    // 0x140948912: shr r13, cl
    r13 = t34;

    // 0x14094891f: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3962;

    // 0x140948927: xor r13, rbx
    r13 = t35;

    // 0x14094892a: imul r13, rdx
    r13 = t36;

    // 0x14094892e: mov rdx, r8
    rdx = v5344;

    // 0x140948931: and dl, al
    rdx = t37;

    // 0x140948933: xor r13, r12
    r13 = t38;

    // 0x14094896b: sete cl
    rcx = t39;

    // 0x14094896e: movzx eax, dl
    rax = t40;

    // 0x140948971: and ecx, eax
    rcx = t41;

    // 0x140948973: mov r8, rcx
    r8 = v5523;

    // 0x140948984: mov rdx, rsi
    rdx = v5395;

    // 0x140948987: xor rdx, rax
    rdx = t42;

    // 0x14094898a: imul rdx, rax
    rdx = t43;

    // 0x14094898e: mov rcx, rdx
    rcx = v5554;

    // 0x140948991: shr rcx, 0x3c
    rcx = t44;

    // 0x140948995: mov rsi, rdx
    rsi = v5554;

    // 0x140948998: shr rsi, 0x20
    rsi = t45;

    // 0x14094899c: shr rsi, cl
    rsi = t46;

    // 0x14094899f: xor rsi, rdx
    rsi = t47;

    // 0x1409489a2: imul rsi, rax
    rsi = t48;

    // 0x1409489a6: xor rsi, r12
    rsi = t49;

    // 0x1409489b0: add r11, r15
    r11 = v5374;

    // 0x1409489b3: mov rcx, rsi
    rcx = v5594;

    // 0x1409489b6: sub rcx, r11
    rcx = t50;

    // 0x1409489c3: add r12, rcx
    r12 = t51;

    // 0x1409489d0: mov rdx, rdi
    rdx = v5512;

    // 0x1409489da: mov rcx, rdx
    rcx = v5651;

    // 0x1409489e1: mov rbx, rdx
    rbx = v5651;

    // 0x1409489f8: mov rsi, rdi
    rsi = v5512;

    // 0x1409489fb: mov r9, rdi
    r9 = v5512;

    // 0x140948a05: mov rcx, rsi
    rcx = v5700;

    // 0x140948a0c: mov rdi, rsi
    rdi = v5700;

    // 0x140948a21: imul r12, r8
    r12 = t52;

    // 0x140948a43: mov rsi, r9
    rsi = v5691;

    // 0x140948a54: mov rcx, rsi
    rcx = v5790;

    // 0x140948a5b: mov r14, rsi
    r14 = v5790;

    // 0x140948a92: mov rsi, r9
    rsi = v5691;

    // 0x140948a9c: mov rcx, rsi
    rcx = v5877;

    // 0x140948aa3: mov r14, rsi
    r14 = v5877;

    // 0x140948ae2: mov r15, qword ptr [rbp - 0xc8]
    r15 = v2896;

    // 0x140948ae9: mov rsi, r15
    rsi = v5974;

    // 0x140948aec: xor rsi, rdx
    rsi = v5972;

    // 0x140948af3: mov rcx, rsi
    rcx = v5985;

    // 0x140948afa: mov r9, rsi
    r9 = v5985;

    // 0x140948b04: add r12, r11
    r12 = t53;

    // 0x140948b19: mov r8, qword ptr [rbp - 0x90]
    r8 = v3241;

    // 0x140948b34: sub rsi, r12
    rsi = t54;

    // 0x140948b37: imul rsi, rdi
    rsi = v6073;

    // 0x140948b3b: mov r11, r9
    r11 = v6033;

    // 0x140948b3e: sub r11, r12
    r11 = t55;

    // 0x140948b41: sub r11, rsi
    r11 = t56;

    // 0x140948b4e: mov rbx, r15
    rbx = v5974;

    // 0x140948b51: xor rbx, rdx
    rbx = v6103;

    // 0x140948b58: mov rcx, rbx
    rcx = v6114;

    // 0x140948b5f: mov r10, rbx
    r10 = v6114;

    // 0x140948b73: add rdi, r11
    rdi = t57;

    // 0x140948b87: mov r11, r15
    r11 = v5974;

    // 0x140948b8a: xor r11, rdx
    r11 = v6164;

    // 0x140948b91: mov rcx, r11
    rcx = v6175;

    // 0x140948b98: mov rbx, r11
    rbx = v6175;

    // 0x140948ba9: mov rax, qword ptr [rbp - 0x20]
    rax = v3167;

    // 0x140948bb4: imul rdi, rax
    rdi = v6145;

    // 0x140948bb8: mov r8, qword ptr [rbp - 0x88]
    r8 = v3209;

    // 0x140948bc5: lea r9, [rsi + rdi]
    r9 = t58;

    // 0x140948bc9: add r9, r12
    r9 = t59;

    // 0x140948bd6: sub r11, r9
    r11 = t60;

    // 0x140948be0: imul r11, rax
    r11 = v6262;

    // 0x140948bf9: mov r13, rdx
    r13 = v6311;

    // 0x140948c0d: mov rbx, r15
    rbx = v5974;

    // 0x140948c10: xor rbx, rdx
    rbx = v6326;

    // 0x140948c17: mov rcx, rbx
    rcx = v6337;

    // 0x140948c1e: mov r14, rbx
    r14 = v6337;

    // 0x140948c4f: mov rbx, r15
    rbx = v5974;

    // 0x140948c52: xor rbx, rdx
    rbx = v6400;

    // 0x140948c59: mov rcx, rbx
    rcx = v6411;

    // 0x140948c60: mov r14, rbx
    r14 = v6411;

    // 0x140948ca1: mov r8, r15
    r8 = v5974;

    // 0x140948ca4: mov r14, r15
    r14 = v5974;

    // 0x140948ca7: xor r14, rdx
    r14 = v6502;

    // 0x140948cae: mov rcx, r14
    rcx = v6515;

    // 0x140948cb5: mov r15, r14
    r15 = v6515;

    // 0x140948cd0: mov rcx, r15
    rcx = v6555;

    // 0x140948cd3: sub rcx, r12
    rcx = t61;

    // 0x140948cd6: sub rcx, rsi
    rcx = t62;

    // 0x140948cd9: sub rcx, rdi
    rcx = t63;

    // 0x140948cdc: sub rcx, r11
    rcx = t64;

    // 0x140948ce9: add rax, rcx
    rax = t65;

    // 0x140948cec: add r9, qword ptr [rbp - 0x120]
    r9 = t66;

    // 0x140948cf3: add r9, r11
    r9 = t67;

    // 0x140948d00: mov r10, rcx
    r10 = v6635;

    // 0x140948d0a: add r9, rax
    r9 = v6625;

    // 0x140948d1b: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3396;

    // 0x140948d1f: sub rsi, rax
    rsi = v6682;

    // 0x140948d2e: mov r13, qword ptr [rbp - 0x28]
    r13 = v5523;

    // 0x140948d32: or rcx, r13
    rcx = v6710;

    // 0x140948d35: mov rdx, rcx
    rdx = v6712;

    // 0x140948d3c: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3271;

    // 0x140948d48: mov r9, qword ptr [rbp - 0xd0]
    r9 = v5497;

    // 0x140948d52: mov rcx, rdx
    rcx = v6719;

    // 0x140948d55: imul rcx, rsi
    rcx = t68;

    // 0x140948d59: add rax, rcx
    rax = v6762;

    // 0x140948d5c: sub r9, rax
    r9 = t69;

    // 0x140948d5f: mov r12, qword ptr [rbp - 0xc0]
    r12 = v6053;

    // 0x140948d66: imul r9, r12
    r9 = v6774;

    // 0x140948d6a: add rcx, r9
    rcx = t70;

    // 0x140948d6d: sub rsi, rcx
    rsi = t71;

    // 0x140948d8a: xor rcx, qword ptr [rbp - 0x50]
    rcx = t72;

    // 0x140948d8e: mov rdx, rsi
    rdx = v6796;

    // 0x140948d91: imul rdx, qword ptr [rbp - 0x20]
    rdx = v6830;

    // 0x140948d96: sub rcx, rax
    rcx = t73;

    // 0x140948d99: sub rcx, rdx
    rcx = t74;

    // 0x140948d9c: sub rcx, r9
    rcx = t75;

    // 0x140948d9f: add r9, rax
    r9 = t76;

    // 0x140948da2: sub rsi, rdx
    rsi = t77;

    // 0x140948da5: add r9, rdx
    r9 = t78;

    // 0x140948da8: imul rcx, qword ptr [rbp - 0x18]
    rcx = v6852;

    // 0x140948dad: mov rax, rsi
    rax = v6868;

    // 0x140948db0: sub rax, rcx
    rax = t79;

    // 0x140948db3: add r9, rcx
    r9 = t80;

    // 0x140948dba: add r9, rax
    r9 = v6898;

    // 0x140948dc1: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3515;

    // 0x140948dc8: mov rdx, rcx
    rdx = v6929;

    // 0x140948dcb: mov r9, qword ptr [rbp - 0xe0]
    r9 = v3448;

    // 0x140948dd2: and rdx, r9
    rdx = t81;

    // 0x140948dd5: add rdx, rdx
    rdx = t82;

    // 0x140948dd8: lea rax, [rcx + r9]
    rax = t83;

    // 0x140948ddc: mov rdi, rcx
    rdi = v6929;

    // 0x140948ddf: mov rcx, rax
    rcx = v6950;

    // 0x140948de2: sub rax, rdx
    rax = t84;

    // 0x140948de5: mov rdx, r9
    rdx = v6933;

    // 0x140948de8: shr rdx, 0x28
    rdx = t85;

    // 0x140948dec: mov rsi, rdi
    rsi = v6952;

    // 0x140948def: mov r10, rdi
    r10 = v6952;

    // 0x140948df2: shr rsi, 0x28
    rsi = t86;

    // 0x140948df6: and esi, edx
    rsi = t87;

    // 0x140948df8: mov rdx, qword ptr [rbp - 0x98]
    rdx = v5151;

    // 0x140948dff: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v3409;

    // 0x140948e18: add rdi, rbx
    rdi = v6994;

    // 0x140948e2c: mov r11, r9
    r11 = v6933;

    // 0x140948e2f: and r9, rdi
    r9 = t88;

    // 0x140948e32: and rcx, rdi
    rcx = t89;

    // 0x140948e35: shr r10, 0x29
    r10 = t90;

    // 0x140948e39: shr r11, 0x29
    r11 = t91;

    // 0x140948e40: adc r11d, r10d
    r11 = t92;

    // 0x140948e43: and rax, rdi
    rax = t93;

    // 0x140948e49: sbb r11d, esi
    r11 = t94;

    // 0x140948e56: mov r15, qword ptr [rbp - 0x30]
    r15 = v4346;

    // 0x140948e5a: mov rsi, qword ptr [rbp - 0x70]
    rsi = v4308;

    // 0x140948e62: shl r11, 0x29
    r11 = t95;

    // 0x140948e66: or r11, rax
    r11 = t96;

    // 0x140948e69: mov r10, r11
    r10 = v7122;

    // 0x140948e7e: mov rsi, r8
    rsi = v6504;

    // 0x140948e8f: mov rax, r8
    rax = v7150;

    // 0x140948e95: mov r9, rax
    r9 = v7161;

    // 0x140948eab: mov rdx, rsi
    rdx = v7148;

    // 0x140948ec5: mov r8, rax
    r8 = v7210;

    // 0x140948eca: mov r11, r14
    r11 = v7144;

    // 0x140948ecd: sub r11, rbx
    r11 = t97;

    // 0x140948ed0: add r11, r10
    r11 = t98;

    // 0x140948ed3: imul r11, qword ptr [rbp - 0x38]
    r11 = v7235;

    // 0x140948ee2: imul rdi, rbx
    rdi = t99;

    // 0x140948ee6: sub r14, r11
    r14 = t100;

    // 0x140948ee9: add rdi, r14
    rdi = t101;

    // 0x140948eec: imul rdi, r13
    rdi = t102;

    // 0x140948ef0: mov r13, r14
    r13 = v7253;

    // 0x140948ef3: sub r13, rbx
    r13 = t103;

    // 0x140948ef6: sub r13, rdi
    r13 = t104;

    // 0x140948ef9: mov rsi, r15
    rsi = v7100;

    // 0x140948efc: add rsi, r13
    rsi = t105;

    // 0x140948eff: imul rsi, r12
    rsi = v7293;

    // 0x140948f11: imul r12, rbx
    r12 = t106;

    // 0x140948f15: add r12, r14
    r12 = t107;

    // 0x140948f18: sub r12, rdi
    r12 = t108;

    // 0x140948f1b: sub r12, rsi
    r12 = t109;

    // 0x140948f1e: imul r12, qword ptr [rbp - 0x20]
    r12 = v7338;

    // 0x140948f23: add r8, r9
    r8 = v7166;

    // 0x140948f55: mov rax, r8
    rax = v7350;

    // 0x140948f60: mov r15, r8
    r15 = v7350;

    // 0x140948f9b: mov rsi, r8
    rsi = v7350;

    // 0x140948fe9: add rax, r13
    rax = t110;

    // 0x140948ff6: imul rcx, qword ptr [rbp - 0xa0]
    rcx = t111;

    // 0x140948ffe: add rcx, r14
    rcx = t112;

    // 0x140949001: add r11, qword ptr [rbp - 0x128]
    r11 = t113;

    // 0x140949008: sub rcx, rdi
    rcx = t114;

    // 0x14094900b: add r11, rdi
    r11 = t115;

    // 0x14094900e: mov rdx, qword ptr [rbp - 0x30]
    rdx = v7301;

    // 0x140949012: sub rax, rdx
    rax = t116;

    // 0x140949015: sub rcx, rdx
    rcx = t117;

    // 0x140949018: add r11, rdx
    r11 = t118;

    // 0x14094901b: sub rax, r12
    rax = t119;

    // 0x14094901e: sub rcx, r12
    rcx = t120;

    // 0x140949021: add r11, r12
    r11 = t121;

    // 0x140949024: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6270;

    // 0x140949028: imul rax, rdx
    rax = v7737;

    // 0x14094902c: sub rcx, rax
    rcx = t122;

    // 0x14094902f: add r11, rax
    r11 = t123;

    // 0x140949032: mov r9, qword ptr [rbp - 0xb8]
    r9 = v6635;

    // 0x14094903d: add r11, rcx
    r11 = v7775;

    // 0x140949040: mov rax, qword ptr [rbp - 0x48]
    rax = v3422;

    // 0x140949064: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6217;

    // 0x140949068: or rcx, rdx
    rcx = v7835;

    // 0x14094906f: or rcx, r9
    rcx = v7837;

    // 0x140949076: or rcx, qword ptr [rbp - 0x118]
    rcx = v7855;

    // 0x14094907d: or rcx, rax
    rcx = v7873;

    // 0x140949080: imul rbx, rcx
    rbx = v7809;

    // 0x140949084: mov rdi, rcx
    rdi = v7880;

    // 0x14094909c: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3271;

    // 0x1409490a3: mov rdx, qword ptr [rbp - 0x188]
    rdx = v3435;

    // 0x1409490aa: sub rdx, rax
    rdx = t124;

    // 0x1409490b7: add rcx, rdx
    rcx = t125;

    // 0x1409490c7: imul rcx, rdi
    rcx = v7935;

    // 0x1409490cb: add r12, rcx
    r12 = t126;

    // 0x1409490db: mov rdi, rsi
    rdi = v7914;

    // 0x1409490de: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3448;

    // 0x1409490e5: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2792;

    // 0x1409490e9: sub rcx, rsi
    rcx = t127;

    // 0x1409490ec: sub rcx, rax
    rcx = t128;

    // 0x1409490ef: mov rdx, rcx
    rdx = v7988;

    // 0x1409490fc: add rcx, rdx
    rcx = t129;

    // 0x1409490ff: mov dl, byte ptr [rbp - 1]
    rdx = t130;

    // 0x140949102: or dl, byte ptr [rbp - 3]
    rdx = t130;

    // 0x14094910d: or r8, r9
    r8 = v7783;

    // 0x140949124: mov rsi, rcx
    rsi = v8047;

    // 0x140949138: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3463;

    // 0x14094913f: sub rax, rdx
    rax = t131;

    // 0x14094914c: add rcx, rax
    rcx = t132;

    // 0x14094914f: imul rcx, qword ptr [rbp - 0x38]
    rcx = v8089;

    // 0x14094915e: imul r9, rdx
    r9 = t133;

    // 0x140949162: sub r9, rcx
    r9 = t134;

    // 0x140949165: imul r9, qword ptr [rbp - 0x28]
    r9 = t135;

    // 0x14094916a: add r9, rcx
    r9 = t136;

    // 0x14094916d: add r8, rsi
    r8 = v8055;

    // 0x140949175: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v5497;

    // 0x140949180: mov rax, rcx
    rax = v8137;

    // 0x140949196: mov r10, rcx
    r10 = v8137;

    // 0x1409491ae: mov rsi, qword ptr [rbp - 0x168]
    rsi = v4553;

    // 0x1409491b5: mov r14, qword ptr [rbp - 0x150]
    r14 = v4699;

    // 0x1409491bc: mov r15, qword ptr [rbp - 0x148]
    r15 = v4958;

    // 0x140949220: mov rax, qword ptr [rbp - 0x130]
    rax = v6659;

    // 0x140949227: lea rax, [rdx + rax + 0x6e10f]
    rax = t137;

    // 0x140949233: mov rdx, qword ptr [rbp - 0x180]
    rdx = v2673;

    // 0x14094923d: mov rax, qword ptr [rbp - 0x68]
    rax = v6910;

    // 0x140949251: seta al
    rax = t138;

    // 0x14094925b: mov r12, rdx
    r12 = v8385;

    // 0x14094925e: or al, cl
    rax = t138;

    // 0x140949278: mov r8, qword ptr [rbp - 0xf8]
    r8 = v3463;

    // 0x14094927f: lea rax, [r9 + r8]
    rax = t139;

    // 0x140949283: neg r9
    r9 = t140;

    // 0x140949286: mov rsi, r9
    rsi = v8496;

    // 0x140949289: sub rsi, r8
    rsi = t141;

    // 0x14094928c: add rcx, rsi
    rcx = t142;

    // 0x14094928f: add rcx, rdx
    rcx = v8514;

    // 0x14094929c: mov r11, qword ptr [rbp - 0x60]
    r11 = v3271;

    // 0x1409492b4: add rdx, rsi
    rdx = t143;

    // 0x1409492b7: mov r14, qword ptr [rbp - 0xc0]
    r14 = v6053;

    // 0x1409492be: imul rcx, r14
    rcx = v8522;

    // 0x1409492c2: add rax, rcx
    rax = t144;

    // 0x1409492c5: sub r9, rcx
    r9 = t145;

    // 0x1409492c8: sub rdx, rcx
    rdx = t146;

    // 0x1409492d5: imul rcx, r8
    rcx = t147;

    // 0x1409492d9: add rcx, r9
    rcx = t148;

    // 0x1409492dc: mov r15, qword ptr [rbp - 0x20]
    r15 = v6217;

    // 0x1409492e0: imul r9, r15
    r9 = v8580;

    // 0x1409492e4: add rax, r9
    rax = t149;

    // 0x1409492e7: sub rdx, r9
    rdx = t150;

    // 0x1409492ea: sub rcx, r9
    rcx = t151;

    // 0x1409492ed: imul rdx, qword ptr [rbp - 0x18]
    rdx = v8624;

    // 0x1409492f2: add rax, rdx
    rax = t152;

    // 0x1409492f5: sub rcx, rdx
    rcx = t153;

    // 0x1409492f8: mov r13, qword ptr [rbp - 0xb8]
    r13 = v6635;

    // 0x140949303: add rcx, rax
    rcx = v8644;

    // 0x14094930e: mov rax, qword ptr [rbp - 0x98]
    rax = v5151;

    // 0x140949315: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v2896;

    // 0x14094933c: add rcx, rdi
    rcx = v8687;

    // 0x14094933f: mov r10, qword ptr [rbp - 0x28]
    r10 = v5523;

    // 0x140949343: mov rax, r10
    rax = v8713;

    // 0x140949346: mov r8, qword ptr [rbp - 0x38]
    r8 = v5346;

    // 0x14094934a: or rax, r8
    rax = t154;

    // 0x14094935b: add rsi, rdx
    rsi = v8701;

    // 0x140949362: add rcx, rsi
    rcx = v8740;

    // 0x140949365: sub rdx, rsi
    rdx = v8701;

    // 0x140949368: mov rsi, rdx
    rsi = v8752;

    // 0x14094936b: sub rsi, rdi
    rsi = v8760;

    // 0x14094936e: add rsi, qword ptr [rbp - 0x100]
    rsi = v3882;

    // 0x140949375: imul rsi, r14
    rsi = v8770;

    // 0x140949379: add rcx, rsi
    rcx = v8778;

    // 0x14094938d: add rsi, rdx
    rsi = v8790;

    // 0x140949390: mov rbx, qword ptr [rbp - 0x80]
    rbx = v7837;

    // 0x140949394: imul rdx, rbx
    rdx = v8790;

    // 0x1409493a2: add rsi, rcx
    rsi = v8818;

    // 0x1409493ad: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3476;

    // 0x1409493b4: sub rcx, rdi
    rcx = v8857;

    // 0x1409493b7: imul rcx, qword ptr [rbp - 0x70]
    rcx = v8859;

    // 0x1409493bc: add rcx, rdi
    rcx = v8867;

    // 0x1409493c7: mov rdi, qword ptr [rbp - 0x1a0]
    rdi = v3489;

    // 0x1409493fb: mov r9, r11
    r9 = v8532;

    // 0x1409493fe: sub rax, rdi
    rax = v8910;

    // 0x14094940e: add rcx, rdi
    rcx = v8890;

    // 0x140949411: add rsi, rdx
    rsi = v8929;

    // 0x140949414: imul rsi, r14
    rsi = v8945;

    // 0x140949418: add rcx, rsi
    rcx = v8953;

    // 0x14094942c: mov rsi, rbx
    rsi = v8812;

    // 0x14094942f: imul rsi, rdx
    rsi = v8965;

    // 0x140949433: add rax, rdx
    rax = v8965;

    // 0x140949440: add rax, rcx
    rax = v8993;

    // 0x14094944b: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3515;

    // 0x140949452: mov rax, qword ptr [rbp - 0x50]
    rax = v7122;

    // 0x140949456: sub rdx, rax
    rdx = t155;

    // 0x140949459: mov rsi, qword ptr [rbp - 0x78]
    rsi = v6712;

    // 0x14094945d: imul rsi, rdx
    rsi = t156;

    // 0x140949461: mov rcx, qword ptr [rbp - 0x1b0]
    rcx = v3298;

    // 0x140949468: sub rcx, rax
    rcx = t157;

    // 0x14094946b: add rax, rsi
    rax = t158;

    // 0x14094946e: sub rcx, rsi
    rcx = t159;

    // 0x140949471: sub rdx, rsi
    rdx = t160;

    // 0x140949474: imul rcx, r14
    rcx = v9068;

    // 0x140949478: add rax, rcx
    rax = t161;

    // 0x14094947b: sub rdx, rcx
    rdx = t162;

    // 0x14094947e: imul rdx, qword ptr [rbp - 0x48]
    rdx = v9096;

    // 0x140949483: add rdx, rax
    rdx = t163;

    // 0x14094948e: mov rdx, qword ptr [rbp - 0x1b8]
    rdx = v3541;

    // 0x1409494a6: mov rsi, qword ptr [rbp - 0x1c0]
    rsi = v3528;

    // 0x1409494c9: mov rax, qword ptr [rbp - 0x88]
    rax = v3209;

    // 0x1409494d7: or rax, qword ptr [rbp - 0x118]
    rax = v9187;

    // 0x1409494e7: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v5853;

    // 0x1409494f0: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3241;

    // 0x14094950d: mov rax, qword ptr [rbp - 0x138]
    rax = v6311;

    // 0x140949517: or rax, rdx
    rax = v9239;

    // 0x14094951a: or rax, rdi
    rax = v9257;

    // 0x140949521: mul rcx
    rax = v9151;

    // 0x140949524: add rdx, rsi
    rdx = v9271;

    // 0x14094954f: imul rcx, qword ptr [rbp - 0xa0]
    rcx = t164;

    // 0x140949557: mov rdi, qword ptr [rbp - 0x1c8]
    rdi = v3554;

    // 0x14094955e: sub rcx, rdi
    rcx = t165;

    // 0x140949561: imul rcx, r8
    rcx = v9334;

    // 0x14094956f: imul rdx, rdi
    rdx = t166;

    // 0x140949573: sub rdx, rcx
    rdx = t167;

    // 0x140949576: imul rdx, r10
    rdx = t168;

    // 0x14094957a: lea rax, [rcx + rdi]
    rax = t169;

    // 0x14094957e: add rax, rdx
    rax = t170;

    // 0x140949581: add rdx, rcx
    rdx = t171;

    // 0x14094958b: mov rbx, qword ptr [rbp - 0x10]
    rbx = v8047;

    // 0x140949592: lea rcx, [rdx + rdi]
    rcx = t172;

    // 0x140949596: mov r11, qword ptr [rbp - 0x160]
    r11 = v5691;

    // 0x14094959d: sub r11, rcx
    r11 = t173;

    // 0x1409495a0: sub rbx, rcx
    rbx = t174;

    // 0x1409495ad: imul rcx, rdi
    rcx = t175;

    // 0x1409495bb: imul rsi, rdi
    rsi = t176;

    // 0x1409495bf: sub rcx, rdx
    rcx = t177;

    // 0x1409495c2: sub rsi, rdx
    rsi = t178;

    // 0x1409495c5: mov rdx, r11
    rdx = v9404;

    // 0x1409495c8: imul rdx, r14
    rdx = v9448;

    // 0x1409495cc: add rax, rdx
    rax = t179;

    // 0x1409495cf: sub rcx, rdx
    rcx = t180;

    // 0x1409495d2: sub rbx, rdx
    rbx = t181;

    // 0x1409495d5: sub rsi, rdx
    rsi = t182;

    // 0x1409495d8: mov r11, r15
    r11 = v8610;

    // 0x1409495db: imul rcx, r15
    rcx = v9462;

    // 0x1409495df: add rax, rcx
    rax = t183;

    // 0x1409495e2: mov rdx, rbx
    rdx = v9470;

    // 0x1409495e5: sub rdx, rcx
    rdx = t184;

    // 0x1409495e8: sub rsi, rcx
    rsi = t185;

    // 0x1409495eb: mov r15, qword ptr [rbp - 0x18]
    r15 = v6270;

    // 0x1409495ef: imul rdx, r15
    rdx = v9502;

    // 0x1409495f3: add rax, rdx
    rax = t186;

    // 0x1409495f6: sub rsi, rdx
    rsi = t187;

    // 0x1409495fd: add rsi, rax
    rsi = v9524;

    // 0x140949619: mov rdi, qword ptr [rbp - 0x98]
    rdi = v5151;

    // 0x140949624: mov rdx, qword ptr [rbp - 0x170]
    rdx = v5594;

    // 0x14094962b: sub rdx, rax
    rdx = v9579;

    // 0x140949638: add rcx, rdx
    rcx = t188;

    // 0x14094963b: mov r9, r10
    r9 = v8713;

    // 0x14094963e: imul rcx, r10
    rcx = t189;

    // 0x140949642: lea rdx, [rax + rcx]
    rdx = v9601;

    // 0x140949646: mov r10, qword ptr [rbp - 0x158]
    r10 = v6033;

    // 0x14094964d: sub r10, rdx
    r10 = t190;

    // 0x14094965a: add rsi, r10
    rsi = t191;

    // 0x14094965d: mov rbx, qword ptr [rbp - 0x140]
    rbx = v6555;

    // 0x140949664: sub rbx, rdx
    rbx = t192;

    // 0x140949667: imul rsi, r11
    rsi = v9619;

    // 0x14094966b: sub rbx, rsi
    rbx = t193;

    // 0x140949678: add rdx, rbx
    rdx = t194;

    // 0x14094967b: add rax, qword ptr [rbp - 0x120]
    rax = v3383;

    // 0x140949682: add rax, rcx
    rax = t195;

    // 0x140949685: add rax, rsi
    rax = t196;

    // 0x140949692: add rcx, rax
    rcx = t197;

    // 0x140949699: add rcx, rdx
    rcx = v9685;

    // 0x1409496ca: add rdx, rcx
    rdx = v9728;

    // 0x1409496cd: imul rdx, r8
    rdx = v9730;

    // 0x1409496e2: imul rdi, r9
    rdi = t198;

    // 0x1409496e6: sub rcx, rdi
    rcx = t199;

    // 0x1409496f3: add r8, rcx
    r8 = t200;

    // 0x1409496f6: imul r8, r14
    r8 = v9768;

    // 0x1409496fa: sub rcx, r8
    rcx = t201;

    // 0x1409496fd: add rsi, rcx
    rsi = t202;

    // 0x140949700: imul rsi, r11
    rsi = v9788;

    // 0x140949704: sub rcx, rsi
    rcx = t203;

    // 0x140949711: add r9, rcx
    r9 = t204;

    // 0x140949714: imul r9, r15
    r9 = v9810;

    // 0x140949718: sub rcx, r9
    rcx = t205;

    // 0x140949725: add rcx, r10
    rcx = t206;

    // 0x14094972c: add rax, qword ptr [rbp - 0x1a8]
    rax = v3461;

    // 0x140949736: add rax, rdi
    rax = t207;

    // 0x140949739: add rax, r8
    rax = t208;

    // 0x14094973c: add rax, rsi
    rax = t209;

    // 0x14094973f: add rax, r9
    rax = t210;

    // 0x140949742: add rax, rcx
    rax = v9884;

    // 0x14094974f: add rcx, rax
    rcx = t211;

    // 0x140949752: add rcx, qword ptr [rbp - 0x30]
    rcx = t212;

    // 0x14094975d: pop rbp
    rbp = v2057;

    // 0x1404780f6: mov rsp, r12
    rsp = v8457;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8398;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7789;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7904;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7957;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8127;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8666;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8838;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8871;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v9013;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9108;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9544;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140023595: mov rsi, rdx
    rsi = v10000;

    // 0x140023598: mov rax, rcx
    rax = v9944;

    // 0x1400235a5: mov r10, rcx
    r10 = v9944;

    // 0x1400235a8: imul r10, rdx
    r10 = t213;

    // 0x1400235ac: mov rbx, r10
    rbx = v10086;

    // 0x1400235af: shr rbx, 0x20
    rbx = t214;

    // 0x1400235b3: mov rcx, r10
    rcx = v10086;

    // 0x1400235b6: shr rcx, 0x3c
    rcx = t215;

    // 0x1400235ba: shr rbx, cl
    rbx = t216;

    // 0x1400235c7: xor rbx, r10
    rbx = t217;

    // 0x1400235ca: imul rbx, rdx
    rbx = t218;

    // 0x1400235ce: xor rbx, rax
    rbx = t219;

    // 0x1400235d1: shl rsi, 0x24
    rsi = t220;

    // 0x1400235d5: or rsi, r9
    rsi = t221;

    // 0x1400235db: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x1400235ee: imul rdx, rbx
    rdx = t222;

    // 0x1400235fc: xor rdi, rax
    rdi = t223;

    // 0x1400235ff: xor rdi, rdx
    rdi = t224;

    // 0x140023602: imul rbx, rcx
    rbx = t225;

    // 0x14002360d: sub rax, rbx
    rax = t226;

    // 0x140023610: mov rcx, rdi
    rcx = v10177;

    // 0x140023613: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t227;
    *(uint8_t*)0x7fff001fee4e = t228;
    *(uint8_t*)0x7fff001fee4d = t229;
    *(uint8_t*)0x7fff001fee4c = t230;
    *(uint8_t*)0x7fff001fee4b = t231;
    *(uint8_t*)0x7fff001fee4a = t232;
    *(uint8_t*)0x7fff001fee49 = t233;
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
    *(uint8_t*)0x7fff001fee77 = t234;
    *(uint8_t*)0x7fff001fee76 = t235;
    *(uint8_t*)0x7fff001fee75 = t236;
    *(uint8_t*)0x7fff001fee74 = t237;
    *(uint8_t*)0x7fff001fee73 = t238;
    *(uint8_t*)0x7fff001fee72 = t239;
    *(uint8_t*)0x7fff001fee71 = t240;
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
    *(uint8_t*)0x7fff001fee97 = t241;
    *(uint8_t*)0x7fff001fee96 = t242;
    *(uint8_t*)0x7fff001fee95 = t243;
    *(uint8_t*)0x7fff001fee94 = t244;
    *(uint8_t*)0x7fff001fee93 = t245;
    *(uint8_t*)0x7fff001fee92 = t246;
    *(uint8_t*)0x7fff001fee91 = t247;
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
    *(uint8_t*)0x7fff001feecf = t248;
    *(uint8_t*)0x7fff001feece = t249;
    *(uint8_t*)0x7fff001feecd = t250;
    *(uint8_t*)0x7fff001feecc = t251;
    *(uint8_t*)0x7fff001feecb = t252;
    *(uint8_t*)0x7fff001feeca = t253;
    *(uint8_t*)0x7fff001feec9 = t254;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t255;
    *(uint8_t*)0x7fff001fee26 = t256;
    *(uint8_t*)0x7fff001fee25 = t257;
    *(uint8_t*)0x7fff001fee24 = t258;
    *(uint8_t*)0x7fff001fee23 = t259;
    *(uint8_t*)0x7fff001fee22 = t260;
    *(uint8_t*)0x7fff001fee21 = t261;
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
    *(uint8_t*)0x7fff001fef2f = t262;
    *(uint8_t*)0x7fff001fef2e = t263;
    *(uint8_t*)0x7fff001fef2d = t264;
    *(uint8_t*)0x7fff001fef2c = t265;
    *(uint8_t*)0x7fff001fef2b = t266;
    *(uint8_t*)0x7fff001fef2a = t267;
    *(uint8_t*)0x7fff001fef29 = t268;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t269;
    *(uint8_t*)0x7fff001fef3e = t270;
    *(uint8_t*)0x7fff001fef3d = t271;
    *(uint8_t*)0x7fff001fef3c = t272;
    *(uint8_t*)0x7fff001fef3b = t273;
    *(uint8_t*)0x7fff001fef3a = t274;
    *(uint8_t*)0x7fff001fef39 = t275;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t276;
    *(uint8_t*)0x7fff001fef46 = t277;
    *(uint8_t*)0x7fff001fef45 = t278;
    *(uint8_t*)0x7fff001fef44 = t279;
    *(uint8_t*)0x7fff001fef43 = t280;
    *(uint8_t*)0x7fff001fef42 = t281;
    *(uint8_t*)0x7fff001fef41 = t282;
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
    *(uint8_t*)0x7fff001fef67 = t283;
    *(uint8_t*)0x7fff001fef66 = t284;
    *(uint8_t*)0x7fff001fef65 = t285;
    *(uint8_t*)0x7fff001fef64 = t286;
    *(uint8_t*)0x7fff001fef63 = t287;
    *(uint8_t*)0x7fff001fef62 = t288;
    *(uint8_t*)0x7fff001fef61 = t289;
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
    *(uint8_t*)0x7fff001fef97 = t290;
    *(uint8_t*)0x7fff001fef96 = t291;
    *(uint8_t*)0x7fff001fef95 = t292;
    *(uint8_t*)0x7fff001fef94 = t293;
    *(uint8_t*)0x7fff001fef93 = t294;
    *(uint8_t*)0x7fff001fef92 = t295;
    *(uint8_t*)0x7fff001fef91 = t296;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t297;
    *(uint8_t*)0x7fff001fef9e = t298;
    *(uint8_t*)0x7fff001fef9d = t299;
    *(uint8_t*)0x7fff001fef9c = t300;
    *(uint8_t*)0x7fff001fef9b = t301;
    *(uint8_t*)0x7fff001fef9a = t302;
    *(uint8_t*)0x7fff001fef99 = t303;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t304;
    *(uint8_t*)0x7fff001fefb6 = t305;
    *(uint8_t*)0x7fff001fefb5 = t306;
    *(uint8_t*)0x7fff001fefb4 = t307;
    *(uint8_t*)0x7fff001fefb3 = t308;
    *(uint8_t*)0x7fff001fefb2 = t309;
    *(uint8_t*)0x7fff001fefb1 = t310;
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

    // 0x1403ff19e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141adf78f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141adf7a0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140948005: push rbp
    *(uint8_t*)0x7fff001fee37 = t283;
    *(uint8_t*)0x7fff001fee36 = t284;
    *(uint8_t*)0x7fff001fee35 = t285;
    *(uint8_t*)0x7fff001fee34 = t286;
    *(uint8_t*)0x7fff001fee33 = t287;
    *(uint8_t*)0x7fff001fee32 = t288;
    *(uint8_t*)0x7fff001fee31 = t289;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140948018: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2792;

    // 0x140948071: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v2864;

    // 0x1409480c5: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409480d8: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v2896;

    // 0x140948101: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v2944;

    // 0x14094810f: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14094814d: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140948157: mov dword ptr [rbp - 0xa8], edx
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint8_t*)0x7fff001fed88 = 0x1;
    *(uint32_t*)0x7fff001fed88 = 0x1;

    // 0x140948165: mov dword ptr [rbp - 0xac], ecx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint32_t*)0x7fff001fed84 = 0x1;

    // 0x14094817f: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x13af7619ab5ee283;

    // 0x140948182: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x140948192: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x13af7619ab5ee284;

    // 0x14094819b: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3209;

    // 0x1409481ae: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x4c58e2a061936eec;

    // 0x1409481b4: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3241;

    // 0x1409481c7: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x4c58e2a061936eeb;

    // 0x1409481d0: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3273;

    // 0x1409481ee: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = 0x46;
    *(uint8_t*)0x7fff001fec86 = 0xf6;
    *(uint8_t*)0x7fff001fec85 = 0xc1;
    *(uint8_t*)0x7fff001fec84 = 0xce;
    *(uint8_t*)0x7fff001fec83 = 0xe0;
    *(uint8_t*)0x7fff001fec82 = 0xd6;
    *(uint8_t*)0x7fff001fec81 = 0x6b;
    *(uint64_t*)0x7fff001fec80 = v3298;

    // 0x140948224: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0xf1;
    *(uint8_t*)0x7fff001fed16 = 0x86;
    *(uint8_t*)0x7fff001fed15 = 0x96;
    *(uint8_t*)0x7fff001fed14 = 0xc1;
    *(uint8_t*)0x7fff001fed13 = 0xd8;
    *(uint8_t*)0x7fff001fed12 = 0x3b;
    *(uint8_t*)0x7fff001fed11 = 0x7b;
    *(uint64_t*)0x7fff001fed10 = v3383;

    // 0x140948230: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t311;
    *(uint8_t*)0x7fff001fedbe = t312;
    *(uint8_t*)0x7fff001fedbd = t313;
    *(uint8_t*)0x7fff001fedbc = t314;
    *(uint8_t*)0x7fff001fedbb = t315;
    *(uint8_t*)0x7fff001fedba = t316;
    *(uint8_t*)0x7fff001fedb9 = t317;
    *(uint64_t*)0x7fff001fedb8 = v3396;

    // 0x140948239: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t318;
    *(uint8_t*)0x7fff001fed96 = t319;
    *(uint8_t*)0x7fff001fed95 = t320;
    *(uint8_t*)0x7fff001fed94 = t321;
    *(uint8_t*)0x7fff001fed93 = t322;
    *(uint8_t*)0x7fff001fed92 = t323;
    *(uint8_t*)0x7fff001fed91 = t324;
    *(uint64_t*)0x7fff001fed90 = v3409;

    // 0x140948245: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v3422;

    // 0x14094824e: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = t325;
    *(uint8_t*)0x7fff001fecae = t326;
    *(uint8_t*)0x7fff001fecad = t327;
    *(uint8_t*)0x7fff001fecac = t328;
    *(uint8_t*)0x7fff001fecab = t329;
    *(uint8_t*)0x7fff001fecaa = t330;
    *(uint8_t*)0x7fff001feca9 = t331;
    *(uint64_t*)0x7fff001feca8 = v3435;

    // 0x14094825d: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t332;
    *(uint8_t*)0x7fff001fed56 = t333;
    *(uint8_t*)0x7fff001fed55 = t334;
    *(uint8_t*)0x7fff001fed54 = t335;
    *(uint8_t*)0x7fff001fed53 = t336;
    *(uint8_t*)0x7fff001fed52 = t337;
    *(uint8_t*)0x7fff001fed51 = t338;
    *(uint64_t*)0x7fff001fed50 = v3448;

    // 0x140948274: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = t339;
    *(uint8_t*)0x7fff001fed3e = t340;
    *(uint8_t*)0x7fff001fed3d = t341;
    *(uint8_t*)0x7fff001fed3c = t342;
    *(uint8_t*)0x7fff001fed3b = t343;
    *(uint8_t*)0x7fff001fed3a = t344;
    *(uint8_t*)0x7fff001fed39 = t345;
    *(uint64_t*)0x7fff001fed38 = v3463;

    // 0x140948283: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = t346;
    *(uint8_t*)0x7fff001fed4e = t347;
    *(uint8_t*)0x7fff001fed4d = t348;
    *(uint8_t*)0x7fff001fed4c = t349;
    *(uint8_t*)0x7fff001fed4b = t350;
    *(uint8_t*)0x7fff001fed4a = t351;
    *(uint8_t*)0x7fff001fed49 = t352;
    *(uint64_t*)0x7fff001fed48 = v3476;

    // 0x140948292: mov qword ptr [rbp - 0x1a0], r10
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v3489;

    // 0x1409482a1: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = t353;
    *(uint8_t*)0x7fff001fede6 = t354;
    *(uint8_t*)0x7fff001fede5 = t355;
    *(uint8_t*)0x7fff001fede4 = t356;
    *(uint8_t*)0x7fff001fede3 = t357;
    *(uint8_t*)0x7fff001fede2 = t358;
    *(uint8_t*)0x7fff001fede1 = t359;
    *(uint64_t*)0x7fff001fede0 = v3502;

    // 0x1409482ad: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = t360;
    *(uint8_t*)0x7fff001fed5e = t361;
    *(uint8_t*)0x7fff001fed5d = t362;
    *(uint8_t*)0x7fff001fed5c = t363;
    *(uint8_t*)0x7fff001fed5b = t364;
    *(uint8_t*)0x7fff001fed5a = t365;
    *(uint8_t*)0x7fff001fed59 = t366;
    *(uint64_t*)0x7fff001fed58 = v3515;

    // 0x1409482bc: mov qword ptr [rbp - 0x1c0], r10
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v3528;

    // 0x1409482cb: mov qword ptr [rbp - 0x1b8], r10
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v3541;

    // 0x1409482da: mov qword ptr [rbp - 0x1c8], r10
    *(uint8_t*)0x7fff001fec6f = t367;
    *(uint8_t*)0x7fff001fec6e = t368;
    *(uint8_t*)0x7fff001fec6d = t369;
    *(uint8_t*)0x7fff001fec6c = t370;
    *(uint8_t*)0x7fff001fec6b = t371;
    *(uint8_t*)0x7fff001fec6a = t372;
    *(uint8_t*)0x7fff001fec69 = t373;
    *(uint64_t*)0x7fff001fec68 = v3554;

    // 0x14094832b: mov qword ptr [rbp - 0x80], r9
    *(uint64_t*)0x7fff001fedb0 = v3647;

    // 0x14094833c: mov qword ptr [rbp - 0x178], r10
    *(uint8_t*)0x7fff001fecbf = 0x3e;
    *(uint8_t*)0x7fff001fecbe = 0xf9;
    *(uint8_t*)0x7fff001fecbd = 0xc1;
    *(uint8_t*)0x7fff001fecbc = 0x6f;
    *(uint8_t*)0x7fff001fecbb = 0xe0;
    *(uint8_t*)0x7fff001fecba = 0xd9;
    *(uint8_t*)0x7fff001fecb9 = 0x73;
    *(uint64_t*)0x7fff001fecb8 = v3667;

    // 0x14094834d: mov qword ptr [r9 + rdi], r10
    *(uint64_t*)0x7fff001fec50 = v3667;

    // 0x14094839e: mov dword ptr [r9 + rdi], ebx
    *(uint32_t*)0x7fff001fec50 = 0x60587fac;

    // 0x1409483f4: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = 0xba;
    *(uint8_t*)0x7fff001fed36 = 0xf6;
    *(uint8_t*)0x7fff001fed35 = 0x45;
    *(uint8_t*)0x7fff001fed34 = 0x4e;
    *(uint8_t*)0x7fff001fed33 = 0x20;
    *(uint8_t*)0x7fff001fed32 = 0xd7;
    *(uint8_t*)0x7fff001fed31 = 0x7c;
    *(uint64_t*)0x7fff001fed30 = v3882;

    // 0x140948430: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v3962;

    // 0x140948441: mov qword ptr [rbp - 0x198], rbx
    *(uint8_t*)0x7fff001fec9f = 0x18;
    *(uint8_t*)0x7fff001fec9e = 0x70;
    *(uint8_t*)0x7fff001fec9d = 0xb1;
    *(uint8_t*)0x7fff001fec9c = 0x17;
    *(uint8_t*)0x7fff001fec9b = 0xd7;
    *(uint8_t*)0x7fff001fec9a = 0x7b;
    *(uint8_t*)0x7fff001fec99 = 0x5e;
    *(uint64_t*)0x7fff001fec98 = v3983;

    // 0x140948458: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = 0xb8;
    *(uint8_t*)0x7fff001fed26 = 0xf1;
    *(uint8_t*)0x7fff001fed25 = 0xb1;
    *(uint8_t*)0x7fff001fed24 = 0x30;
    *(uint8_t*)0x7fff001fed23 = 0x9f;
    *(uint8_t*)0x7fff001fed22 = 0xd8;
    *(uint8_t*)0x7fff001fed21 = 0x8a;
    *(uint64_t*)0x7fff001fed20 = v4010;

    // 0x140948463: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0xff;
    *(uint8_t*)0x7fff001fed2e = 0xff;
    *(uint8_t*)0x7fff001fed2d = 0xff;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0xff;
    *(uint8_t*)0x7fff001fed2a = 0xff;
    *(uint8_t*)0x7fff001fed29 = 0xff;
    *(uint64_t*)0x7fff001fed28 = v4029;

    // 0x14094848f: mov qword ptr [rbp - 0x180], r12
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x7f;
    *(uint8_t*)0x7fff001fecb4 = 0xff;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x1f;
    *(uint8_t*)0x7fff001fecb1 = 0xee;
    *(uint64_t*)0x7fff001fecb0 = v2673;

    // 0x1409484dd: mov qword ptr [rbp - 0x1a8], rdx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x1;
    *(uint8_t*)0x7fff001fec8b = 0x40;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x3d;
    *(uint64_t*)0x7fff001fec88 = v3461;

    // 0x140948516: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v3167;

    // 0x14094852e: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v4308;

    // 0x140948550: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t374;
    *(uint8_t*)0x7fff001fee06 = t375;
    *(uint8_t*)0x7fff001fee05 = t376;
    *(uint8_t*)0x7fff001fee04 = t377;
    *(uint8_t*)0x7fff001fee03 = t378;
    *(uint8_t*)0x7fff001fee02 = t379;
    *(uint8_t*)0x7fff001fee01 = t380;
    *(uint64_t*)0x7fff001fee00 = v4346;

    // 0x14094855e: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x980f6a72c7eb160f;

    // 0x140948571: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x980f6a72c7eb1610;

    // 0x14094857a: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4395;

    // 0x14094860a: mov qword ptr [rbp - 0x168], rdi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x7f;
    *(uint8_t*)0x7fff001feccc = 0xff;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x1f;
    *(uint8_t*)0x7fff001fecc9 = 0xec;
    *(uint64_t*)0x7fff001fecc8 = v4553;

    // 0x140948693: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x1;
    *(uint8_t*)0x7fff001fece3 = 0x40;
    *(uint8_t*)0x7fff001fece2 = 0x2;
    *(uint8_t*)0x7fff001fece1 = 0x35;
    *(uint64_t*)0x7fff001fece0 = v4699;

    // 0x140948775: mov qword ptr [rbp - 0x148], r9
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x3;
    *(uint64_t*)0x7fff001fece8 = v4958;

    // 0x14094877f: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = 0x74;
    *(uint8_t*)0x7fff001feca6 = 0xd;
    *(uint8_t*)0x7fff001feca5 = 0xb0;
    *(uint8_t*)0x7fff001feca4 = 0x91;
    *(uint8_t*)0x7fff001feca3 = 0xd3;
    *(uint8_t*)0x7fff001feca2 = 0x77;
    *(uint8_t*)0x7fff001feca1 = 0x22;
    *(uint64_t*)0x7fff001feca0 = v4973;

    // 0x1409487d6: cmp r13, rax
    *(bytes<0>*)<sym> = 0x2efe98b63692c8cb;

    // 0x14094881a: mov qword ptr [rcx + r11], r9
    *(uint64_t*)0x7fff001fec50 = v5138;

    // 0x140948820: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5151;

    // 0x1409488aa: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0xf4;
    *(uint8_t*)0x7fff001fedd6 = 0xa;
    *(uint8_t*)0x7fff001fedd5 = 0x1d;
    *(uint8_t*)0x7fff001fedd4 = 0xc0;
    *(uint8_t*)0x7fff001fedd3 = 0x70;
    *(uint8_t*)0x7fff001fedd2 = 0xdd;
    *(uint8_t*)0x7fff001fedd1 = 0x8a;
    *(uint64_t*)0x7fff001fedd0 = v3271;

    // 0x1409488b3: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x74;

    // 0x1409488bf: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5346;

    // 0x140948923: movups xmmword ptr [rcx + rdi], xmm0
    *(uint8_t*)0x7fff001fec5f = 0xff;
    *(uint8_t*)0x7fff001fec5e = 0xff;
    *(uint8_t*)0x7fff001fec5d = 0xff;
    *(uint8_t*)0x7fff001fec5c = 0xff;
    *(uint8_t*)0x7fff001fec5b = 0xff;
    *(uint8_t*)0x7fff001fec5a = 0xff;
    *(uint8_t*)0x7fff001fec59 = 0xff;
    *(uint8_t*)0x7fff001fec58 = 0xff;
    *(uint128_t*)0x7fff001fec50 = 0xffffffffffffffffb8f1b1309fd88a5c;

    // 0x140948940: cmp r13, rax
    *(bytes<0>*)<sym> = t381;

    // 0x140948951: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0xb8;
    *(uint8_t*)0x7fff001fed66 = 0xf1;
    *(uint8_t*)0x7fff001fed65 = 0xb1;
    *(uint8_t*)0x7fff001fed64 = 0x30;
    *(uint8_t*)0x7fff001fed63 = 0x9f;
    *(uint8_t*)0x7fff001fed62 = 0xd8;
    *(uint8_t*)0x7fff001fed61 = 0x8a;
    *(uint64_t*)0x7fff001fed60 = v5497;

    // 0x14094896e: movzx eax, dl
    *(bytes<0>*)<sym> = t382;
    *(bytes<0>*)<sym> = t383;

    // 0x140948971: and ecx, eax
    *(bytes<0>*)<sym> = t384;

    // 0x140948976: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t385;
    *(uint8_t*)0x7fff001fee0e = t386;
    *(uint8_t*)0x7fff001fee0d = t387;
    *(uint8_t*)0x7fff001fee0c = t388;
    *(uint8_t*)0x7fff001fee0b = t389;
    *(uint8_t*)0x7fff001fee0a = t390;
    *(uint8_t*)0x7fff001fee09 = t391;
    *(uint64_t*)0x7fff001fee08 = v5523;

    // 0x1409489a9: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = t392;
    *(uint8_t*)0x7fff001fecc6 = t393;
    *(uint8_t*)0x7fff001fecc5 = t394;
    *(uint8_t*)0x7fff001fecc4 = t395;
    *(uint8_t*)0x7fff001fecc3 = t396;
    *(uint8_t*)0x7fff001fecc2 = t397;
    *(uint8_t*)0x7fff001fecc1 = t398;
    *(uint64_t*)0x7fff001fecc0 = v5594;

    // 0x140948a46: mov qword ptr [rbp - 0x160], r9
    *(uint8_t*)0x7fff001fecd7 = 0xb8;
    *(uint8_t*)0x7fff001fecd6 = 0xf1;
    *(uint8_t*)0x7fff001fecd5 = 0xb1;
    *(uint8_t*)0x7fff001fecd4 = 0x30;
    *(uint8_t*)0x7fff001fecd3 = 0x9f;
    *(uint8_t*)0x7fff001fecd2 = 0xd8;
    *(uint8_t*)0x7fff001fecd1 = 0x8a;
    *(uint64_t*)0x7fff001fecd0 = v5691;

    // 0x140948a81: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5853;

    // 0x140948acc: mov dword ptr [rbp - 0x3c], edx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint32_t*)0x7fff001fedf4 = 0x0;

    // 0x140948b12: mov qword ptr [rbp - 0x158], r9
    *(uint8_t*)0x7fff001fecdf = 0xa0;
    *(uint8_t*)0x7fff001fecde = 0x92;
    *(uint8_t*)0x7fff001fecdd = 0x42;
    *(uint8_t*)0x7fff001fecdc = 0x1a;
    *(uint8_t*)0x7fff001fecdb = 0x32;
    *(uint8_t*)0x7fff001fecda = 0xfa;
    *(uint8_t*)0x7fff001fecd9 = 0xc3;
    *(uint64_t*)0x7fff001fecd8 = v6033;

    // 0x140948b23: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6053;

    // 0x140948bb0: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6217;

    // 0x140948bdc: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6270;

    // 0x140948bf3: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x5ccb7d7246665ef2;

    // 0x140948bfc: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v6311;

    // 0x140948c3c: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xc99713a9c8d03ed1;

    // 0x140948c42: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x140948c88: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x67885427482c485d;

    // 0x140948c91: mov dword ptr [rbp - 0xa4], eax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint32_t*)0x7fff001fed8c = 0x0;

    // 0x140948cc9: mov qword ptr [rbp - 0x140], r15
    *(uint8_t*)0x7fff001fecf7 = 0x9b;
    *(uint8_t*)0x7fff001fecf6 = 0x6a;
    *(uint8_t*)0x7fff001fecf5 = 0x63;
    *(uint8_t*)0x7fff001fecf4 = 0xfd;
    *(uint8_t*)0x7fff001fecf3 = 0x3d;
    *(uint8_t*)0x7fff001fecf2 = 0x2d;
    *(uint8_t*)0x7fff001fecf1 = 0x6b;
    *(uint64_t*)0x7fff001fecf0 = v6555;

    // 0x140948d03: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6635;

    // 0x140948d0d: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = t399;
    *(uint8_t*)0x7fff001fed06 = t400;
    *(uint8_t*)0x7fff001fed05 = t401;
    *(uint8_t*)0x7fff001fed04 = t402;
    *(uint8_t*)0x7fff001fed03 = t403;
    *(uint8_t*)0x7fff001fed02 = t404;
    *(uint8_t*)0x7fff001fed01 = t405;
    *(uint64_t*)0x7fff001fed00 = v6659;

    // 0x140948d38: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t406;
    *(uint8_t*)0x7fff001fedbe = t407;
    *(uint8_t*)0x7fff001fedbd = t408;
    *(uint8_t*)0x7fff001fedbc = t409;
    *(uint8_t*)0x7fff001fedbb = t389;
    *(uint8_t*)0x7fff001fedba = t390;
    *(uint8_t*)0x7fff001fedb9 = t391;
    *(uint64_t*)0x7fff001fedb8 = v6712;

    // 0x140948dbd: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = t410;
    *(uint8_t*)0x7fff001fedce = t411;
    *(uint8_t*)0x7fff001fedcd = t412;
    *(uint8_t*)0x7fff001fedcc = t413;
    *(uint8_t*)0x7fff001fedcb = t414;
    *(uint8_t*)0x7fff001fedca = t415;
    *(uint8_t*)0x7fff001fedc9 = t416;
    *(uint64_t*)0x7fff001fedc8 = v6910;

    // 0x140948df6: and esi, edx
    *(bytes<0>*)<sym> = t417;

    // 0x140948e1b: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = t418;
    *(uint8_t*)0x7fff001fed0e = t419;
    *(uint8_t*)0x7fff001fed0d = t420;
    *(uint8_t*)0x7fff001fed0c = t421;
    *(uint8_t*)0x7fff001fed0b = t422;
    *(uint8_t*)0x7fff001fed0a = t423;
    *(uint8_t*)0x7fff001fed09 = t424;
    *(uint64_t*)0x7fff001fed08 = v7006;

    // 0x140948e3d: cmp rcx, r9
    *(bytes<0>*)<sym> = t425;

    // 0x140948e40: adc r11d, r10d
    *(bytes<0>*)<sym> = t426;

    // 0x140948e46: cmp rcx, rax
    *(bytes<0>*)<sym> = t427;

    // 0x140948e49: sbb r11d, esi
    *(bytes<0>*)<sym> = t428;

    // 0x140948e5e: mov qword ptr [rcx + rsi], r15
    *(uint8_t*)0x7fff001fec57 = t429;
    *(uint8_t*)0x7fff001fec56 = t430;
    *(uint8_t*)0x7fff001fec55 = t431;
    *(uint8_t*)0x7fff001fec54 = t432;
    *(uint8_t*)0x7fff001fec53 = t433;
    *(uint8_t*)0x7fff001fec52 = t434;
    *(uint8_t*)0x7fff001fec51 = t435;
    *(uint64_t*)0x7fff001fec50 = v7100;

    // 0x140948e6c: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = t436;
    *(uint8_t*)0x7fff001fede6 = t437;
    *(uint8_t*)0x7fff001fede5 = t438;
    *(uint8_t*)0x7fff001fede4 = t439;
    *(uint8_t*)0x7fff001fede3 = t440;
    *(uint8_t*)0x7fff001fede2 = t441;
    *(uint8_t*)0x7fff001fede1 = t442;
    *(uint64_t*)0x7fff001fede0 = v7122;

    // 0x140948f03: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t443;
    *(uint8_t*)0x7fff001fee06 = t444;
    *(uint8_t*)0x7fff001fee05 = t445;
    *(uint8_t*)0x7fff001fee04 = t446;
    *(uint8_t*)0x7fff001fee03 = t447;
    *(uint8_t*)0x7fff001fee02 = t448;
    *(uint8_t*)0x7fff001fee01 = t449;
    *(uint64_t*)0x7fff001fee00 = v7301;

    // 0x140948f70: cmp esi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140948f76: cmp r10d, r9d
    *(bytes<0>*)<sym> = 0x7125d31a;

    // 0x140948fa2: cmp r10d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140948faf: test r15d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140948fc0: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x601f05cb;

    // 0x14094906b: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7837;

    // 0x140949072: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7855;

    // 0x140949087: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7880;

    // 0x140949127: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x7f;
    *(uint8_t*)0x7fff001fee24 = 0xff;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x1f;
    *(uint8_t*)0x7fff001fee21 = 0xf0;
    *(uint64_t*)0x7fff001fee20 = v8047;

    // 0x14094919f: cmp r14d, edx
    *(bytes<0>*)<sym> = 0xffd88a5c;

    // 0x1409491a8: cmp esi, r14d
    *(bytes<0>*)<sym> = 0x1;

    // 0x1409491c3: mov qword ptr [r15 + rsi], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x2;
    *(uint8_t*)0x7fff001ff009 = 0x35;
    *(uint64_t*)0x7fff001ff008 = v8215;

    // 0x1409491f0: cmp esi, r15d
    *(bytes<0>*)<sym> = 0x78d8985;

    // 0x1409491f7: test eax, 0x1fffffff
    *(bytes<0>*)<sym> = 0x78d8985;

    // 0x140949209: test edi, 0x1ff80001
    *(bytes<0>*)<sym> = 0x18700000;

    // 0x140949214: cmp edx, esi
    *(bytes<0>*)<sym> = 0xf8700000;

    // 0x14094922f: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t450;
    *(uint8_t*)0x7fff001fee06 = t451;
    *(uint8_t*)0x7fff001fee05 = t452;
    *(uint8_t*)0x7fff001fee04 = t453;
    *(uint8_t*)0x7fff001fee03 = t454;
    *(uint8_t*)0x7fff001fee02 = t455;
    *(uint8_t*)0x7fff001fee01 = t456;
    *(uint64_t*)0x7fff001fee00 = v8372;

    // 0x14094923a: mov qword ptr [rdx], rax
    *(uint8_t*)0x7fff001fee47 = t450;
    *(uint8_t*)0x7fff001fee46 = t451;
    *(uint8_t*)0x7fff001fee45 = t452;
    *(uint8_t*)0x7fff001fee44 = t453;
    *(uint8_t*)0x7fff001fee43 = t454;
    *(uint8_t*)0x7fff001fee42 = t455;
    *(uint8_t*)0x7fff001fee41 = t456;
    *(uint64_t*)0x7fff001fee40 = v8372;

    // 0x140949241: mov qword ptr [rdx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t457;
    *(uint8_t*)0x7fff001fee4e = t458;
    *(uint8_t*)0x7fff001fee4d = t459;
    *(uint8_t*)0x7fff001fee4c = t460;
    *(uint8_t*)0x7fff001fee4b = t461;
    *(uint8_t*)0x7fff001fee4a = t462;
    *(uint8_t*)0x7fff001fee49 = t463;
    *(uint64_t*)0x7fff001fee48 = v8398;

    // 0x140949245: mov qword ptr [rdx + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = t464;
    *(uint8_t*)0x7fff001fee76 = t465;
    *(uint8_t*)0x7fff001fee75 = t466;
    *(uint8_t*)0x7fff001fee74 = t467;
    *(uint8_t*)0x7fff001fee73 = t468;
    *(uint8_t*)0x7fff001fee72 = t469;
    *(uint8_t*)0x7fff001fee71 = t470;
    *(uint64_t*)0x7fff001fee70 = v7789;

    // 0x140949249: mov qword ptr [rdx + 0x48], rbx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7904;

    // 0x14094924d: mov qword ptr [rdx + 0x50], r12
    *(uint8_t*)0x7fff001fee97 = t471;
    *(uint8_t*)0x7fff001fee96 = t472;
    *(uint8_t*)0x7fff001fee95 = t473;
    *(uint8_t*)0x7fff001fee94 = t474;
    *(uint8_t*)0x7fff001fee93 = t475;
    *(uint8_t*)0x7fff001fee92 = t476;
    *(uint8_t*)0x7fff001fee91 = t477;
    *(uint64_t*)0x7fff001fee90 = v7957;

    // 0x140949254: mov qword ptr [rdx + 0x88], r8
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x7f;
    *(uint8_t*)0x7fff001feecc = 0xff;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x1f;
    *(uint8_t*)0x7fff001feec9 = 0xf0;
    *(uint64_t*)0x7fff001feec8 = v8127;

    // 0x140949306: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t478;
    *(uint8_t*)0x7fff001fef2e = t479;
    *(uint8_t*)0x7fff001fef2d = t480;
    *(uint8_t*)0x7fff001fef2c = t481;
    *(uint8_t*)0x7fff001fef2b = t482;
    *(uint8_t*)0x7fff001fef2a = t483;
    *(uint8_t*)0x7fff001fef29 = t484;
    *(uint64_t*)0x7fff001fef28 = v8666;

    // 0x1409493a5: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8838;

    // 0x1409493bf: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t485;
    *(uint8_t*)0x7fff001fef46 = t486;
    *(uint8_t*)0x7fff001fef45 = t487;
    *(uint8_t*)0x7fff001fef44 = t488;
    *(uint8_t*)0x7fff001fef43 = t489;
    *(uint8_t*)0x7fff001fef42 = t490;
    *(uint8_t*)0x7fff001fef41 = t491;
    *(uint64_t*)0x7fff001fef40 = v8871;

    // 0x140949443: mov qword ptr [r12 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v9013;

    // 0x140949486: mov qword ptr [r12 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t492;
    *(uint8_t*)0x7fff001fef9e = t493;
    *(uint8_t*)0x7fff001fef9d = t494;
    *(uint8_t*)0x7fff001fef9c = t495;
    *(uint8_t*)0x7fff001fef9b = t496;
    *(uint8_t*)0x7fff001fef9a = t497;
    *(uint8_t*)0x7fff001fef99 = t498;
    *(uint64_t*)0x7fff001fef98 = v9108;

    // 0x140949535: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v9288;

    // 0x14094953d: mov qword ptr [r12 + 0x168], rdx
    *(uint64_t*)0x7fff001fefa8 = v9296;

    // 0x140949600: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t499;
    *(uint8_t*)0x7fff001fefb6 = t500;
    *(uint8_t*)0x7fff001fefb5 = t501;
    *(uint8_t*)0x7fff001fefb4 = t502;
    *(uint8_t*)0x7fff001fefb3 = t503;
    *(uint8_t*)0x7fff001fefb2 = t504;
    *(uint8_t*)0x7fff001fefb1 = t505;
    *(uint64_t*)0x7fff001fefb0 = v9544;

    // 0x14094969c: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t506;
    *(uint8_t*)0x7fff001fefde = t507;
    *(uint8_t*)0x7fff001fefdd = t508;
    *(uint8_t*)0x7fff001fefdc = t509;
    *(uint8_t*)0x7fff001fefdb = t510;
    *(uint8_t*)0x7fff001fefda = t511;
    *(uint8_t*)0x7fff001fefd9 = t512;
    *(uint64_t*)0x7fff001fefd8 = v9697;

    // 0x1404780f9: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0x80;
    *(uint64_t*)0x7fff001fee38 = 0x1404780fe;

    // 0x140478106: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0x81;
    *(uint64_t*)0x7fff001feff8 = 0x14047810a;

    // 0x14002358c: push r14
    *(uint8_t*)0x7fff001feff7 = t513;
    *(uint8_t*)0x7fff001feff6 = t514;
    *(uint8_t*)0x7fff001feff5 = t515;
    *(uint8_t*)0x7fff001feff4 = t516;
    *(uint8_t*)0x7fff001feff3 = t517;
    *(uint8_t*)0x7fff001feff2 = t518;
    *(uint8_t*)0x7fff001feff1 = t519;
    *(uint64_t*)0x7fff001feff0 = v9956;

    // 0x14002358e: push rsi
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x7f;
    *(uint8_t*)0x7fff001fefec = 0xff;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x1f;
    *(uint8_t*)0x7fff001fefe9 = 0xf0;
    *(uint64_t*)0x7fff001fefe8 = v9964;

    // 0x14002358f: push rdi
    *(uint8_t*)0x7fff001fefe7 = t520;
    *(uint8_t*)0x7fff001fefe6 = t521;
    *(uint8_t*)0x7fff001fefe5 = t522;
    *(uint8_t*)0x7fff001fefe4 = t523;
    *(uint8_t*)0x7fff001fefe3 = t524;
    *(uint8_t*)0x7fff001fefe2 = t525;
    *(uint8_t*)0x7fff001fefe1 = t526;
    *(uint64_t*)0x7fff001fefe0 = v9996;

    // 0x140023590: push rbx
    *(uint8_t*)0x7fff001fefdf = t527;
    *(uint8_t*)0x7fff001fefde = t528;
    *(uint8_t*)0x7fff001fefdd = t529;
    *(uint8_t*)0x7fff001fefdc = t530;
    *(uint8_t*)0x7fff001fefdb = t531;
    *(uint8_t*)0x7fff001fefda = t532;
    *(uint8_t*)0x7fff001fefd9 = t533;
    *(uint64_t*)0x7fff001fefd8 = v9994;

    // 0x1400235d8: mov qword ptr [rsi], r8
    *(uint8_t*)0x7fff001ff0a7 = t534;
    *(uint8_t*)0x7fff001ff0a6 = t535;
    *(uint8_t*)0x7fff001ff0a5 = t536;
    *(uint8_t*)0x7fff001ff0a4 = t537;
    *(uint8_t*)0x7fff001ff0a3 = t538;
    *(uint8_t*)0x7fff001ff0a2 = t539;
    *(uint8_t*)0x7fff001ff0a1 = t540;
    *(uint64_t*)0x7fff001ff0a0 = v9950;

    // 0x140023613: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x2;
    *(uint8_t*)0x7fff001fefa9 = 0x36;
    *(uint64_t*)0x7fff001fefa8 = 0x140023615;

    // 0xba9d5c7a0ce254c5: add byte ptr [rax], al
    *(uint8_t*)0xba9d5c7a0ce254c5 = t541;
    *(uint8_t*)0xba9d5c7a0ce254c5 = t541;

    // 0xba9d5c7a0ce254c7: add byte ptr [rax], al
    *(uint8_t*)0xba9d5c7a0ce254c5 = t542;
    *(uint8_t*)0xba9d5c7a0ce254c5 = t542;

    // 0xba9d5c7a0ce254c9: add byte ptr [rax], al
    *(uint8_t*)0xba9d5c7a0ce254c5 = t543;
    *(uint8_t*)0xba9d5c7a0ce254c5 = t543;

    // 0xba9d5c7a0ce254cb: add byte ptr [rax], al
    *(uint8_t*)0xba9d5c7a0ce254c5 = t544;
    *(uint8_t*)0xba9d5c7a0ce254c5 = t544;

    // 0xba9d5c7a0ce254cd: add byte ptr [rax], al
    *(uint8_t*)0xba9d5c7a0ce254c5 = t545;
    *(uint8_t*)0xba9d5c7a0ce254c5 = t545;

    // 0xba9d5c7a0ce254cf: add byte ptr [rax], al
    *(uint8_t*)0xba9d5c7a0ce254c5 = t546;
    *(uint8_t*)0xba9d5c7a0ce254c5 = t546;

    // 0xba9d5c7a0ce254d1: add byte ptr [rax], al
    *(uint8_t*)0xba9d5c7a0ce254c5 = t547;
    *(uint8_t*)0xba9d5c7a0ce254c5 = t547;

    // 0xba9d5c7a0ce254d3: add byte ptr [rax], al
    *(uint8_t*)0xba9d5c7a0ce254c5 = t548;
    *(uint8_t*)0xba9d5c7a0ce254c5 = t548;

    // 0xba9d5c7a0ce254d5: add byte ptr [rax], al
    *(uint8_t*)0xba9d5c7a0ce254c5 = t549;
    *(uint8_t*)0xba9d5c7a0ce254c5 = t549;

    // 0xba9d5c7a0ce254d7: add byte ptr [rax], al
    *(uint8_t*)0xba9d5c7a0ce254c5 = t550;
    *(uint8_t*)0xba9d5c7a0ce254c5 = t550;

    // 0xba9d5c7a0ce254d9: add byte ptr [rax], al
    *(uint8_t*)0xba9d5c7a0ce254c5 = t551;
    *(uint8_t*)0xba9d5c7a0ce254c5 = t551;

    // 0xba9d5c7a0ce254db: add byte ptr [rax], al
    *(uint8_t*)0xba9d5c7a0ce254c5 = t552;
    *(uint8_t*)0xba9d5c7a0ce254c5 = t552;

    // 0xba9d5c7a0ce254dd: add byte ptr [rax], al
    *(uint8_t*)0xba9d5c7a0ce254c5 = t553;
    *(uint8_t*)0xba9d5c7a0ce254c5 = t553;

    // 0xba9d5c7a0ce254df: add byte ptr [rax], al
    *(uint8_t*)0xba9d5c7a0ce254c5 = t554;
    *(uint8_t*)0xba9d5c7a0ce254c5 = t554;

    // 0xba9d5c7a0ce254e1: add byte ptr [rax], al
    *(uint8_t*)0xba9d5c7a0ce254c5 = t555;
    *(uint8_t*)0xba9d5c7a0ce254c5 = t555;

    // 0xba9d5c7a0ce254e3: add byte ptr [rax], al
    *(uint8_t*)0xba9d5c7a0ce254c5 = t556;
    *(uint8_t*)0xba9d5c7a0ce254c5 = t556;

    // 0xba9d5c7a0ce254e5: add byte ptr [rax], al
    *(uint8_t*)0xba9d5c7a0ce254c5 = t557;
    *(uint8_t*)0xba9d5c7a0ce254c5 = t557;

    // 0xba9d5c7a0ce254e7: add byte ptr [rax], al
    *(uint8_t*)0xba9d5c7a0ce254c5 = t558;
    *(uint8_t*)0xba9d5c7a0ce254c5 = t558;

    // 0xba9d5c7a0ce254e9: add byte ptr [rax], al
    *(uint8_t*)0xba9d5c7a0ce254c5 = t559;
    *(uint8_t*)0xba9d5c7a0ce254c5 = t559;

    // 0xba9d5c7a0ce254eb: add byte ptr [rax], al
    *(uint8_t*)0xba9d5c7a0ce254c5 = t560;
    *(uint8_t*)0xba9d5c7a0ce254c5 = t560;

    // 0xba9d5c7a0ce254ed: add byte ptr [rax], al
    *(uint8_t*)0xba9d5c7a0ce254c5 = t561;
    *(uint8_t*)0xba9d5c7a0ce254c5 = t561;

    // 0xba9d5c7a0ce254ef: add byte ptr [rax], al
    *(uint8_t*)0xba9d5c7a0ce254c5 = t562;
    *(uint8_t*)0xba9d5c7a0ce254c5 = t562;

    // 0xba9d5c7a0ce254f1: add byte ptr [rax], al
    *(uint8_t*)0xba9d5c7a0ce254c5 = t563;
    *(uint8_t*)0xba9d5c7a0ce254c5 = t563;

    // 0xba9d5c7a0ce254f3: add byte ptr [rax], al
    *(uint8_t*)0xba9d5c7a0ce254c5 = t564;
    *(uint8_t*)0xba9d5c7a0ce254c5 = t564;

    // 0xba9d5c7a0ce254f5: add byte ptr [rax], al
    *(uint8_t*)0xba9d5c7a0ce254c5 = t565;
    *(uint8_t*)0xba9d5c7a0ce254c5 = t565;

    // 0xba9d5c7a0ce254f7: add byte ptr [rax], al
    *(uint8_t*)0xba9d5c7a0ce254c5 = t566;
    *(uint8_t*)0xba9d5c7a0ce254c5 = t566;

    // 0xba9d5c7a0ce254f9: add byte ptr [rax], al
    *(uint8_t*)0xba9d5c7a0ce254c5 = t567;
    *(uint8_t*)0xba9d5c7a0ce254c5 = t567;

    // 0xba9d5c7a0ce254fb: add byte ptr [rax], al
    *(uint8_t*)0xba9d5c7a0ce254c5 = t568;
    *(uint8_t*)0xba9d5c7a0ce254c5 = t568;

    // 0xba9d5c7a0ce254fd: add byte ptr [rax], al
    *(uint8_t*)0xba9d5c7a0ce254c5 = t569;
    *(uint8_t*)0xba9d5c7a0ce254c5 = t569;

    // 0xba9d5c7a0ce254ff: add byte ptr [rax], al
    *(uint8_t*)0xba9d5c7a0ce254c5 = t570;
    *(uint8_t*)0xba9d5c7a0ce254c5 = t570;

    // 0xba9d5c7a0ce25501: add byte ptr [rax], al
    *(uint8_t*)0xba9d5c7a0ce254c5 = t571;
    *(uint8_t*)0xba9d5c7a0ce254c5 = t571;

    // 0xba9d5c7a0ce25503: add byte ptr [rax], al
    *(uint8_t*)0xba9d5c7a0ce254c5 = t572;
    *(uint8_t*)0xba9d5c7a0ce254c5 = t572;

    // 0xba9d5c7a0ce25505: add byte ptr [rax], al
    *(uint8_t*)0xba9d5c7a0ce254c5 = t573;
    *(uint8_t*)0xba9d5c7a0ce254c5 = t573;

    // 0xba9d5c7a0ce25507: add byte ptr [rax], al
    *(uint8_t*)0xba9d5c7a0ce254c5 = t574;
    *(uint8_t*)0xba9d5c7a0ce254c5 = t574;

    // 0xba9d5c7a0ce25509: add byte ptr [rax], al
    *(uint8_t*)0xba9d5c7a0ce254c5 = t575;
    *(uint8_t*)0xba9d5c7a0ce254c5 = t575;

    // 0xba9d5c7a0ce2550b: add byte ptr [rax], al
    *(uint8_t*)0xba9d5c7a0ce254c5 = t576;
    *(uint8_t*)0xba9d5c7a0ce254c5 = t576;

    // 0xba9d5c7a0ce2550d: add byte ptr [rax], al
    *(uint8_t*)0xba9d5c7a0ce254c5 = t577;
    *(uint8_t*)0xba9d5c7a0ce254c5 = t577;

    // 0xba9d5c7a0ce2550f: add byte ptr [rax], al
    *(uint8_t*)0xba9d5c7a0ce254c5 = t578;
    *(uint8_t*)0xba9d5c7a0ce254c5 = t578;

    // 0xba9d5c7a0ce25511: add byte ptr [rax], al
    *(uint8_t*)0xba9d5c7a0ce254c5 = t579;
    *(uint8_t*)0xba9d5c7a0ce254c5 = t579;

    // 0xba9d5c7a0ce25513: add byte ptr [rax], al
    *(uint8_t*)0xba9d5c7a0ce254c5 = t580;
    *(uint8_t*)0xba9d5c7a0ce254c5 = t580;

    // 0xba9d5c7a0ce25515: add byte ptr [rax], al
    *(uint8_t*)0xba9d5c7a0ce254c5 = t581;
    *(uint8_t*)0xba9d5c7a0ce254c5 = t581;
```
