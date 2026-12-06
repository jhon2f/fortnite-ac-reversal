# Devirtualized pseudocode — chain driver_1403f67f1

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403f67f1` |
| seed | `0x53095a53fa44da6a` |
| insns_emulated | `3581` |
| expected_insns | `941` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd259ec` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 925 |
| raw mem_writes | 6315 |
| stmts after lifting | 2242 |
| constant-only writes before fold | 1194 |
| constant-only writes after fold  | 1194 |
| byte-stores coalesced | 121 |
| stmts killed by DCE | 595 |
| CSE duplicate RHS avoided | 59 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.71 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd259ee
```

## CSE common sub-expressions

```
    t1 = (v2837 * v2805)
    t2 = (v2945 * v2805)
    t3 = (v2947 + v2782)
    t4 = (v2951 + 0xffffffffffffff38)
    t5 = (v2959 - v2874)
    t6 = (v2975 + v2967)
    t7 = (v2874 + v2848)
    t8 = (v3002 + v2998)
    t9 = (v3087 + v3134)
   t10 = zext<?>(v3183)
   t11 = zext<?>(v3186)
   t12 = (v3227 * v3187)
   t13 = (v3279 - v3235)
   t14 = (v3295 + v3235)
   t15 = (v3385 * v3187)
   t16 = (v3399 - v3387)
   t17 = (v3419 + v3387)
   t18 = (v3861 * v3187)
   t19 = (v3881 + v3902)
   t20 = (v3906 - v3914)
   t21 = (v3926 + v3918)
   t22 = (v3958 + v3962)
   t23 = (v3950 - v3962)
   t24 = (v4043 * v3889)
   t25 = (v4051 + v4059)
   t26 = (v4063 - v4071)
   t27 = (v4094 + v4086)
   t28 = (v4104 + v4122)
   t29 = (v4112 - v4122)
   t30 = concat(extract<63:8>(v4995), (extract<7:0>(v3186) & 0x1))
   t31 = zext<?>(v5007)
   t32 = (v5025 * v5008)
   t33 = (v5222 - v5033)
   t34 = (v5238 + v5230)
   t35 = (v5254 + v5256)
   t36 = (v5021 + v5256)
   t37 = (v5274 - v5266)
   t38 = (v5288 ^ v5284)
   t39 = (v5290 * v5284)
   t40 = (v5301 >> 0x3c)
   t41 = (v5310 >> 0x20)
   t42 = (v5312 >> (zext<64>(extract<7:0>(v5303)) & 0x3f))
   t43 = (v5328 ^ v5326)
   t44 = (v5330 * v5326)
   t45 = (v5341 >> 0x3c)
   t46 = (v5350 >> 0x20)
   t47 = (v5352 >> (zext<64>(extract<7:0>(v5343)) & 0x3f))
   t48 = (v5319 ^ v5297)
   t49 = (v5366 * v5284)
   t50 = (v5359 ^ v5337)
   t51 = (v5377 * v5326)
   t52 = (v5373 ^ v5384)
   t53 = (v5395 ^ v5388)
   t54 = (v5406 ^ v5404)
   t55 = (v5408 * v5404)
   t56 = (v5419 >> 0x3c)
   t57 = (v5428 >> 0x20)
   t58 = (v5430 >> (zext<64>(extract<7:0>(v5421)) & 0x3f))
   t59 = (v5437 ^ v5415)
   t60 = (v5444 * v5404)
   t61 = (v5451 ^ v5384)
   t62 = (v5462 ^ v5455)
   t63 = (v5473 ^ v5471)
   t64 = (v5475 * v5471)
   t65 = (v5486 >> 0x3c)
   t66 = (v5495 >> 0x20)
   t67 = (v5497 >> (zext<64>(extract<7:0>(v5488)) & 0x3f))
   t68 = (v5464 | v5397)
   t69 = (v5504 ^ v5482)
   t70 = (v5518 * v5471)
   t71 = (v5525 ^ v5384)
   t72 = (v5536 ^ v5529)
   t73 = (v5538 | v5511)
   t74 = concat(0x0, ((v5588 == 1) ? 0x1 : 0x0))
   t75 = (v5286 ^ v5637)
   t76 = (v5639 * v5637)
   t77 = (v5650 >> 0x3c)
   t78 = (v5659 >> 0x20)
   t79 = (v5661 >> (zext<64>(extract<7:0>(v5652)) & 0x3f))
   t80 = (v5668 ^ v5646)
   t81 = (v5675 * v5637)
   t82 = (v5682 ^ v5384)
   t83 = (v5686 - v4804)
   t84 = (v5693 - v4991)
   t85 = (v5701 - v5033)
   t86 = (v5733 + v5725)
   t87 = (v5790 * v3022)
   t88 = (v5798 + v2844)
   t89 = (v5940 & v5938)
   t90 = (v5930 + v5844)
   t91 = (v5949 & v5938)
   t92 = (v5844 >> 0x24)
   t93 = zext<?>(v5999)
   t94 = (v6000 << 0x24)
   t95 = (v6008 | v5951)
   t96 = (v6015 >>a 0x25)
   t97 = (v6022 - v6035)
   t98 = (v6037 + v6045)
   t99 = (v6045 - v6085)
  t100 = (v6097 - v6035)
  t101 = (v6115 * v6035)
  t102 = (v6085 + v6035)
  t103 = (v6117 + v6089)
  t104 = (v6151 - v6169)
  t105 = (v6159 + v6169)
  t106 = (v6189 + v6181)
  t107 = (v6173 * v6230)
  t108 = (v6191 + v6237)
  t109 = (v6358 - v6374)
  t110 = (v6386 * v6241)
  t111 = (v6394 + v6378)
  t112 = (v6417 | v6167)
  t113 = (v6474 + v3134)
  t114 = (v6467 * v6476)
  t115 = zext<?>(v6519)
  t116 = zext<?>(v6527)
  t117 = (v6488 + v6500)
  t118 = zext<?>(v6570)
  t119 = (v6605 >> 0x17)
  t120 = zext<?>(v6614)
  t121 = zext<?>(v6617)
  t122 = concat(0x0, (((~(v6634) & ~(v6638)) == 1) ? 0x1 : 0x0))
  t123 = concat(0x0, (((~(v6651) & ~(v6655)) == 1) ? 0x1 : 0x0))
  t124 = zext<?>(v6659)
  t125 = zext<?>(v6670)
  t126 = zext<?>(v6678)
  t127 = zext<?>(v6687)
  t128 = zext<?>(v6696)
  t129 = (v6688 << 0x17)
  t130 = (v6517 >> 0x2e)
  t131 = zext<?>(v6745)
  t132 = concat(0x0, (((~(v6762) & ~(v6766)) == 1) ? 0x1 : 0x0))
  t133 = zext<?>(v6787)
  t134 = concat(0x0, ((v6808 == 1) ? 0x1 : 0x0))
  t135 = zext<?>(v6812)
  t136 = zext<?>(v6820)
  t137 = concat(0x0, (((~(v6837) & ~(v6841)) == 1) ? 0x1 : 0x0))
  t138 = zext<?>(v6845)
  t139 = zext<?>(v6854)
  t140 = concat(0x0, ((v6875 == 1) ? 0x1 : 0x0))
  t141 = zext<?>(v6879)
  t142 = zext<?>(v6887)
  t143 = zext<?>(v6895)
  t144 = zext<?>(v6906)
  t145 = zext<?>(v6915)
  t146 = zext<?>(v6924)
  t147 = (v6933 & v6711)
  t148 = (v6925 << 0x2e)
  t149 = (v6935 | v6942)
  t150 = concat(extract<63:8>(v6942), 0xf1)
  t151 = concat(extract<63:8>(v6942), 0xe)
  t152 = (v7001 - v6949)
  t153 = (v7003 * v6994)
  t154 = (v7011 + v6949)
  t155 = (v7120 * v7113)
  t156 = (v7126 + v7122)
  t157 = (v7155 * v6994)
  t158 = (v7216 - v7212)
  t159 = (v7224 * v6230)
  t160 = (v7289 * v6976)
  t161 = (v7309 - v7301)
  t162 = (v7301 + v2792)
  t163 = (v7327 + v7319)
  t164 = (v7420 * v6976)
  t165 = (v7410 - v7428)
  t166 = (v7440 + v7432)
  t167 = (v7462 + v7454)
  t168 = (v7484 + v7476)
  t169 = (v7514 + v7428)
  t170 = (v7554 + v7546)
  t171 = (v7556 + v7041)
  t172 = (v7738 * v7736)
  t173 = (v7744 >> 0x20)
  t174 = (v7753 >> 0x3c)
  t175 = (v7746 >> (zext<64>(extract<7:0>(v7755)) & 0x3f))
  t176 = (v7762 ^ v7740)
  t177 = (v7771 * v7736)
  t178 = (v7778 ^ v7732)
  t179 = (v7734 << 0x30)
  t180 = (v7789 | v7628)
  t181 = (v7803 * v7782)
  t182 = -(v7805)
  t183 = (v7821 * v7782)
  t184 = (v7827 ^ v7732)
  t185 = (v7829 ^ v7823)
  t186 = (v7843 * v7782)
  t187 = (v7849 - v7845)
  t188 = extract<63:56>(v2048)
  t189 = extract<55:48>(v2048)
  t190 = extract<47:40>(v2048)
  t191 = extract<39:32>(v2048)
  t192 = extract<31:24>(v2048)
  t193 = extract<23:16>(v2048)
  t194 = extract<15:8>(v2048)
  t195 = extract<63:56>(v2050)
  t196 = extract<55:48>(v2050)
  t197 = extract<47:40>(v2050)
  t198 = extract<39:32>(v2050)
  t199 = extract<31:24>(v2050)
  t200 = extract<23:16>(v2050)
  t201 = extract<15:8>(v2050)
  t202 = extract<63:56>(v2054)
  t203 = extract<55:48>(v2054)
  t204 = extract<47:40>(v2054)
  t205 = extract<39:32>(v2054)
  t206 = extract<31:24>(v2054)
  t207 = extract<23:16>(v2054)
  t208 = extract<15:8>(v2054)
  t209 = extract<63:56>(v2058)
  t210 = extract<55:48>(v2058)
  t211 = extract<47:40>(v2058)
  t212 = extract<39:32>(v2058)
  t213 = extract<31:24>(v2058)
  t214 = extract<23:16>(v2058)
  t215 = extract<15:8>(v2058)
  t216 = extract<63:56>(v2056)
  t217 = extract<55:48>(v2056)
  t218 = extract<47:40>(v2056)
  t219 = extract<39:32>(v2056)
  t220 = extract<31:24>(v2056)
  t221 = extract<23:16>(v2056)
  t222 = extract<15:8>(v2056)
  t223 = extract<63:56>(v2051)
  t224 = extract<55:48>(v2051)
  t225 = extract<47:40>(v2051)
  t226 = extract<39:32>(v2051)
  t227 = extract<31:24>(v2051)
  t228 = extract<23:16>(v2051)
  t229 = extract<15:8>(v2051)
  t230 = extract<63:56>(v2053)
  t231 = extract<55:48>(v2053)
  t232 = extract<47:40>(v2053)
  t233 = extract<39:32>(v2053)
  t234 = extract<31:24>(v2053)
  t235 = extract<23:16>(v2053)
  t236 = extract<15:8>(v2053)
  t237 = extract<63:56>(v2055)
  t238 = extract<55:48>(v2055)
  t239 = extract<47:40>(v2055)
  t240 = extract<39:32>(v2055)
  t241 = extract<31:24>(v2055)
  t242 = extract<23:16>(v2055)
  t243 = extract<15:8>(v2055)
  t244 = extract<63:56>(v2057)
  t245 = extract<55:48>(v2057)
  t246 = extract<47:40>(v2057)
  t247 = extract<39:32>(v2057)
  t248 = extract<31:24>(v2057)
  t249 = extract<23:16>(v2057)
  t250 = extract<15:8>(v2057)
  t251 = extract<63:56>(v2403)
  t252 = extract<55:48>(v2403)
  t253 = extract<47:40>(v2403)
  t254 = extract<39:32>(v2403)
  t255 = extract<31:24>(v2403)
  t256 = extract<23:16>(v2403)
  t257 = extract<15:8>(v2403)
  t258 = extract<63:56>(v2059)
  t259 = extract<55:48>(v2059)
  t260 = extract<47:40>(v2059)
  t261 = extract<39:32>(v2059)
  t262 = extract<31:24>(v2059)
  t263 = extract<23:16>(v2059)
  t264 = extract<15:8>(v2059)
  t265 = extract<63:56>(v2049)
  t266 = extract<55:48>(v2049)
  t267 = extract<47:40>(v2049)
  t268 = extract<39:32>(v2049)
  t269 = extract<31:24>(v2049)
  t270 = extract<23:16>(v2049)
  t271 = extract<15:8>(v2049)
  t272 = extract<63:56>(v2807)
  t273 = extract<55:48>(v2807)
  t274 = extract<47:40>(v2807)
  t275 = extract<39:32>(v2807)
  t276 = extract<31:24>(v2807)
  t277 = extract<23:16>(v2807)
  t278 = extract<15:8>(v2807)
  t279 = extract<63:56>(v2844)
  t280 = extract<55:48>(v2844)
  t281 = extract<47:40>(v2844)
  t282 = extract<39:32>(v2844)
  t283 = extract<31:24>(v2844)
  t284 = extract<23:16>(v2844)
  t285 = extract<15:8>(v2844)
  t286 = extract<63:56>(v2805)
  t287 = extract<55:48>(v2805)
  t288 = extract<47:40>(v2805)
  t289 = extract<39:32>(v2805)
  t290 = extract<31:24>(v2805)
  t291 = extract<23:16>(v2805)
  t292 = extract<15:8>(v2805)
  t293 = extract<63:56>(v2985)
  t294 = extract<55:48>(v2985)
  t295 = extract<47:40>(v2985)
  t296 = extract<39:32>(v2985)
  t297 = extract<31:24>(v2985)
  t298 = extract<23:16>(v2985)
  t299 = extract<15:8>(v2985)
  t300 = extract<63:56>(v3022)
  t301 = extract<55:48>(v3022)
  t302 = extract<47:40>(v3022)
  t303 = extract<39:32>(v3022)
  t304 = extract<31:24>(v3022)
  t305 = extract<23:16>(v3022)
  t306 = extract<15:8>(v3022)
  t307 = extract<63:56>(v3048)
  t308 = extract<55:48>(v3048)
  t309 = extract<47:40>(v3048)
  t310 = extract<39:32>(v3048)
  t311 = extract<31:24>(v3048)
  t312 = extract<23:16>(v3048)
  t313 = extract<15:8>(v3048)
  t314 = extract<63:56>(v3061)
  t315 = extract<55:48>(v3061)
  t316 = extract<47:40>(v3061)
  t317 = extract<39:32>(v3061)
  t318 = extract<31:24>(v3061)
  t319 = extract<23:16>(v3061)
  t320 = extract<15:8>(v3061)
  t321 = extract<63:56>(v3074)
  t322 = extract<55:48>(v3074)
  t323 = extract<47:40>(v3074)
  t324 = extract<39:32>(v3074)
  t325 = extract<31:24>(v3074)
  t326 = extract<23:16>(v3074)
  t327 = extract<15:8>(v3074)
  t328 = extract<63:56>(v3153)
  t329 = extract<55:48>(v3153)
  t330 = extract<47:40>(v3153)
  t331 = extract<39:32>(v3153)
  t332 = extract<31:24>(v3153)
  t333 = extract<23:16>(v3153)
  t334 = extract<15:8>(v3153)
  t335 = extract<31:0>(v3061)
  t336 = (v3183 >> 0x1f)
  t337 = extract<63:56>(v3324)
  t338 = extract<55:48>(v3324)
  t339 = extract<47:40>(v3324)
  t340 = extract<39:32>(v3324)
  t341 = extract<31:24>(v3324)
  t342 = extract<23:16>(v3324)
  t343 = extract<15:8>(v3324)
  t344 = extract<63:56>(v3435)
  t345 = extract<55:48>(v3435)
  t346 = extract<47:40>(v3435)
  t347 = extract<39:32>(v3435)
  t348 = extract<31:24>(v3435)
  t349 = extract<23:16>(v3435)
  t350 = extract<15:8>(v3435)
  t351 = extract<63:56>(v3187)
  t352 = extract<55:48>(v3187)
  t353 = extract<47:40>(v3187)
  t354 = extract<39:32>(v3187)
  t355 = extract<31:24>(v3186)
  t356 = extract<23:16>(v3186)
  t357 = extract<15:8>(v3186)
  t358 = extract<63:56>(v3966)
  t359 = extract<55:48>(v3966)
  t360 = extract<47:40>(v3966)
  t361 = extract<39:32>(v3966)
  t362 = extract<31:24>(v3966)
  t363 = extract<23:16>(v3966)
  t364 = extract<15:8>(v3966)
  t365 = extract<63:56>(v4126)
  t366 = extract<55:48>(v4126)
  t367 = extract<47:40>(v4126)
  t368 = extract<39:32>(v4126)
  t369 = extract<31:24>(v4126)
  t370 = extract<23:16>(v4126)
  t371 = extract<15:8>(v4126)
  t372 = (extract<7:0>(v3186) & 0x1)
  t373 = zext<?>(v5006)
  t374 = extract<63:56>(v5008)
  t375 = extract<55:48>(v5008)
  t376 = extract<47:40>(v5008)
  t377 = extract<39:32>(v5008)
  t378 = extract<31:24>(v5007)
  t379 = extract<23:16>(v5007)
  t380 = extract<15:8>(v5007)
  t381 = extract<63:56>(v5760)
  t382 = extract<55:48>(v5760)
  t383 = extract<47:40>(v5760)
  t384 = extract<39:32>(v5760)
  t385 = extract<31:24>(v5760)
  t386 = extract<23:16>(v5760)
  t387 = extract<15:8>(v5760)
  t388 = (v5951 - v5942)
  t389 = (extract<31:0>(v5977) + zext<?>(v5993))
  t390 = extract<63:56>(v6230)
  t391 = extract<55:48>(v6230)
  t392 = extract<47:40>(v6230)
  t393 = extract<39:32>(v6230)
  t394 = extract<63:56>(v6254)
  t395 = extract<55:48>(v6254)
  t396 = extract<47:40>(v6254)
  t397 = extract<39:32>(v6254)
  t398 = extract<31:24>(v6254)
  t399 = extract<23:16>(v6254)
  t400 = extract<15:8>(v6254)
  t401 = extract<63:56>(v6398)
  t402 = extract<55:48>(v6398)
  t403 = extract<47:40>(v6398)
  t404 = extract<39:32>(v6398)
  t405 = extract<31:24>(v6398)
  t406 = extract<23:16>(v6398)
  t407 = extract<15:8>(v6398)
  t408 = extract<63:56>(v6426)
  t409 = extract<55:48>(v6426)
  t410 = extract<47:40>(v6426)
  t411 = extract<39:32>(v6426)
  t412 = extract<31:24>(v6426)
  t413 = extract<23:16>(v6426)
  t414 = extract<15:8>(v6426)
  t415 = extract<31:0>(v6517)
  t416 = extract<63:56>(v6540)
  t417 = extract<55:48>(v6540)
  t418 = extract<47:40>(v6540)
  t419 = extract<39:32>(v6540)
  t420 = extract<31:24>(v6540)
  t421 = extract<23:16>(v6540)
  t422 = extract<15:8>(v6540)
  t423 = (v6527 & 0x7fffff)
  t424 = extract<31:0>(v6607)
  t425 = -(v6570)
  t426 = (v6614 + extract<31:0>(v6640))
  t427 = (v6659 & 0x7fffff)
  t428 = (v6659 - v6617)
  t429 = (v6678 - extract<31:0>(v6657))
  t430 = (0x7fffff & v6687)
  t431 = extract<31:0>(v6736)
  t432 = -(v6670)
  t433 = (extract<31:0>(v6607) + extract<31:0>(v6640))
  t434 = (v6787 & 0x7fffff)
  t435 = (extract<31:0>(v6810) & extract<31:0>(v6640))
  t436 = (v6812 | extract<31:0>(v6768))
  t437 = (v6696 - v6670)
  t438 = (v6617 + extract<31:0>(v6657))
  t439 = -(v6845)
  t440 = (v6854 & 0x7fffff)
  t441 = (extract<31:0>(v6877) & extract<31:0>(v6657))
  t442 = (v6879 | extract<31:0>(v6843))
  t443 = (v6887 + v6745)
  t444 = (v6906 + v6820)
  t445 = (v6915 - v6895)
  t446 = extract<63:56>(v7041)
  t447 = extract<55:48>(v7041)
  t448 = extract<47:40>(v7041)
  t449 = extract<39:32>(v7041)
  t450 = extract<31:24>(v7041)
  t451 = extract<23:16>(v7041)
  t452 = extract<15:8>(v7041)
  t453 = extract<63:56>(v7054)
  t454 = extract<55:48>(v7054)
  t455 = extract<47:40>(v7054)
  t456 = extract<39:32>(v7054)
  t457 = extract<31:24>(v7054)
  t458 = extract<23:16>(v7054)
  t459 = extract<15:8>(v7054)
  t460 = extract<63:56>(v7067)
  t461 = extract<55:48>(v7067)
  t462 = extract<47:40>(v7067)
  t463 = extract<39:32>(v7067)
  t464 = extract<31:24>(v7067)
  t465 = extract<23:16>(v7067)
  t466 = extract<15:8>(v7067)
  t467 = extract<63:56>(v7080)
  t468 = extract<55:48>(v7080)
  t469 = extract<47:40>(v7080)
  t470 = extract<39:32>(v7080)
  t471 = extract<31:24>(v7080)
  t472 = extract<23:16>(v7080)
  t473 = extract<15:8>(v7080)
  t474 = extract<63:56>(v7015)
  t475 = extract<55:48>(v7015)
  t476 = extract<47:40>(v7015)
  t477 = extract<39:32>(v7015)
  t478 = extract<31:24>(v7015)
  t479 = extract<23:16>(v7015)
  t480 = extract<15:8>(v7015)
  t481 = extract<63:56>(v7167)
  t482 = extract<55:48>(v7167)
  t483 = extract<47:40>(v7167)
  t484 = extract<39:32>(v7167)
  t485 = extract<31:24>(v7167)
  t486 = extract<23:16>(v7167)
  t487 = extract<15:8>(v7167)
  t488 = extract<63:56>(v7252)
  t489 = extract<55:48>(v7252)
  t490 = extract<47:40>(v7252)
  t491 = extract<39:32>(v7252)
  t492 = extract<31:24>(v7252)
  t493 = extract<23:16>(v7252)
  t494 = extract<15:8>(v7252)
  t495 = extract<63:56>(v7341)
  t496 = extract<55:48>(v7341)
  t497 = extract<47:40>(v7341)
  t498 = extract<39:32>(v7341)
  t499 = extract<31:24>(v7341)
  t500 = extract<23:16>(v7341)
  t501 = extract<15:8>(v7341)
  t502 = extract<63:56>(v7610)
  t503 = extract<55:48>(v7610)
  t504 = extract<47:40>(v7610)
  t505 = extract<39:32>(v7610)
  t506 = extract<31:24>(v7610)
  t507 = extract<23:16>(v7610)
  t508 = extract<15:8>(v7610)
  t509 = extract<63:56>(v7618)
  t510 = extract<55:48>(v7618)
  t511 = extract<47:40>(v7618)
  t512 = extract<39:32>(v7618)
  t513 = extract<31:24>(v7618)
  t514 = extract<23:16>(v7618)
  t515 = extract<15:8>(v7618)
  t516 = extract<63:56>(v7650)
  t517 = extract<55:48>(v7650)
  t518 = extract<47:40>(v7650)
  t519 = extract<39:32>(v7650)
  t520 = extract<31:24>(v7650)
  t521 = extract<23:16>(v7650)
  t522 = extract<15:8>(v7650)
  t523 = extract<63:56>(v7648)
  t524 = extract<55:48>(v7648)
  t525 = extract<47:40>(v7648)
  t526 = extract<39:32>(v7648)
  t527 = extract<31:24>(v7648)
  t528 = extract<23:16>(v7648)
  t529 = extract<15:8>(v7648)
  t530 = extract<7:0>(v7796)
  t531 = (0x2 * extract<7:0>(v7796))
  t532 = (0x3 * extract<7:0>(v7796))
  t533 = (0x4 * extract<7:0>(v7796))
  t534 = (0x5 * extract<7:0>(v7796))
  t535 = (0x6 * extract<7:0>(v7796))
  t536 = (0x7 * extract<7:0>(v7796))
  t537 = (0x8 * extract<7:0>(v7796))
  t538 = (0x9 * extract<7:0>(v7796))
  t539 = (0xa * extract<7:0>(v7796))
  t540 = (0xb * extract<7:0>(v7796))
  t541 = (0xc * extract<7:0>(v7796))
  t542 = (0xd * extract<7:0>(v7796))
  t543 = (0xe * extract<7:0>(v7796))
  t544 = (0xf * extract<7:0>(v7796))
  t545 = (0x10 * extract<7:0>(v7796))
  t546 = (0x11 * extract<7:0>(v7796))
  t547 = (0x12 * extract<7:0>(v7796))
  t548 = (0x13 * extract<7:0>(v7796))
  t549 = (0x14 * extract<7:0>(v7796))
  t550 = (0x15 * extract<7:0>(v7796))
  t551 = (0x16 * extract<7:0>(v7796))
  t552 = (0x17 * extract<7:0>(v7796))
  t553 = (0x18 * extract<7:0>(v7796))
  t554 = (0x19 * extract<7:0>(v7796))
  t555 = (0x1a * extract<7:0>(v7796))
  t556 = (0x1b * extract<7:0>(v7796))
  t557 = (0x1c * extract<7:0>(v7796))
  t558 = (0x1d * extract<7:0>(v7796))
  t559 = (0x1e * extract<7:0>(v7796))
  t560 = (0x1f * extract<7:0>(v7796))
  t561 = (0x20 * extract<7:0>(v7796))
  t562 = (0x21 * extract<7:0>(v7796))
  t563 = (0x22 * extract<7:0>(v7796))
  t564 = (0x23 * extract<7:0>(v7796))
  t565 = (0x24 * extract<7:0>(v7796))
  t566 = (0x25 * extract<7:0>(v7796))
  t567 = (0x26 * extract<7:0>(v7796))
  t568 = (0x27 * extract<7:0>(v7796))
  t569 = (0x28 * extract<7:0>(v7796))
  t570 = (0x29 * extract<7:0>(v7796))
  t571 = (0x2a * extract<7:0>(v7796))
  t572 = (0x2b * extract<7:0>(v7796))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142a1c146: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1427e1400: mov rbp, rsp
    rbp = v2770;

    // 0x1427e140a: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1427e1415: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x1427e141a: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1427e142f: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x1427e1444: imul rax, rsi
    rax = t1;

    // 0x1427e1448: mov r8, rax
    r8 = v2844;

    // 0x1427e1472: mov r10, rdx
    r10 = v2898;

    // 0x1427e148e: mov rdi, rdx
    rdi = v2930;

    // 0x1427e149f: imul rcx, rsi
    rcx = t2;

    // 0x1427e14a3: add rcx, rbp
    rcx = t3;

    // 0x1427e14a6: add rcx, -0xc8
    rcx = t4;

    // 0x1427e14ad: sub rcx, rax
    rcx = t5;

    // 0x1427e14ba: add rdx, rcx
    rdx = t6;

    // 0x1427e14bd: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x1427e14c6: imul rdx, rdi
    rdx = v2977;

    // 0x1427e14ca: add rax, r8
    rax = t7;

    // 0x1427e14cd: add rax, rdx
    rax = t8;

    // 0x1427e14d0: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x1427e14d8: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x1427e14e0: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x1427e14ef: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x1427e14fe: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x1427e150d: mov r9, qword ptr [r12 + 0x100]
    r9 = v2055;

    // 0x1427e151c: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x1427e1528: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x1427e156d: add rdx, rax
    rdx = t9;

    // 0x1427e1584: mov r11, rax
    r11 = v3174;

    // 0x1427e1587: mov edi, r9d
    rdi = t10;

    // 0x1427e158a: shr edi, 0x1f
    rdi = t11;

    // 0x1427e1594: mov rcx, r15
    rcx = v3194;

    // 0x1427e15ae: imul rcx, rdi
    rcx = t12;

    // 0x1427e15d6: sub rax, rcx
    rax = t13;

    // 0x1427e15dc: add r11, rcx
    r11 = t14;

    // 0x1427e15df: mov rcx, r10
    rcx = v2900;

    // 0x1427e15e2: or rcx, rsi
    rcx = v3256;

    // 0x1427e15e9: add r11, rax
    r11 = v3303;

    // 0x1427e15fd: mov rdx, r15
    rdx = v3194;

    // 0x1427e1600: mov r10, r8
    r10 = v3020;

    // 0x1427e161e: imul r8, rdi
    r8 = t15;

    // 0x1427e1628: sub rax, r8
    rax = t16;

    // 0x1427e1632: add r9, r8
    r9 = t17;

    // 0x1427e1635: add r9, rax
    r9 = v3427;

    // 0x1427e1666: mov rax, qword ptr [rbp - 0x10]
    rax = v3091;

    // 0x1427e166a: mov r11, rax
    r11 = v3491;

    // 0x1427e166d: xor r11, r10
    r11 = v3489;

    // 0x1427e1674: mov rcx, r11
    rcx = v3502;

    // 0x1427e167b: mov r9, r11
    r9 = v3502;

    // 0x1427e1699: mov r12, rax
    r12 = v3491;

    // 0x1427e169c: xor r12, r11
    r12 = v3538;

    // 0x1427e16a3: mov rcx, r12
    rcx = v3560;

    // 0x1427e16aa: mov r13, r12
    r13 = v3560;

    // 0x1427e16e5: mov r12, rax
    r12 = v3491;

    // 0x1427e16e8: xor r12, r10
    r12 = v3640;

    // 0x1427e16ef: mov rcx, r12
    rcx = v3651;

    // 0x1427e16f6: mov r13, r12
    r13 = v3651;

    // 0x1427e1728: or rcx, r11
    rcx = v3620;

    // 0x1427e1739: xor rax, r11
    rax = v3743;

    // 0x1427e1740: mov rcx, rax
    rcx = v3752;

    // 0x1427e1747: mov r13, rax
    r13 = v3752;

    // 0x1427e177e: mov r12, rcx
    r12 = v3833;

    // 0x1427e179e: mov r11, qword ptr [rbp - 0xa8]
    r11 = v3020;

    // 0x1427e17a5: mov rdx, r11
    rdx = v3869;

    // 0x1427e17ae: mov rsi, rdi
    rsi = v3187;

    // 0x1427e17b5: imul r10, rdi
    r10 = t18;

    // 0x1427e17b9: add rdx, r10
    rdx = t19;

    // 0x1427e17bc: imul r8, r12
    r8 = v3481;

    // 0x1427e17c0: sub rdx, r8
    rdx = t20;

    // 0x1427e17cd: add rcx, rdx
    rcx = t21;

    // 0x1427e17da: mov rax, rdx
    rax = v3938;

    // 0x1427e17dd: mov r10, rdx
    r10 = v3938;

    // 0x1427e17e7: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2930;

    // 0x1427e17eb: imul rcx, rdi
    rcx = v3928;

    // 0x1427e17ef: add rdx, rcx
    rdx = t22;

    // 0x1427e17f6: sub rax, rcx
    rax = t23;

    // 0x1427e17f9: mov r13, rax
    r13 = v3985;

    // 0x1427e1826: mov rax, qword ptr [rbp - 0x30]
    rax = v3198;

    // 0x1427e183d: imul r8, rsi
    r8 = t24;

    // 0x1427e1841: add rdx, r8
    rdx = t25;

    // 0x1427e1844: imul rcx, r12
    rcx = v4014;

    // 0x1427e184f: sub rdx, rcx
    rdx = t26;

    // 0x1427e185c: add rsi, rdx
    rsi = t27;

    // 0x1427e1865: mov rax, rdi
    rax = v3960;

    // 0x1427e1868: imul rsi, rdi
    rsi = v4096;

    // 0x1427e186c: add r15, rsi
    r15 = t28;

    // 0x1427e1876: sub r10, rsi
    r10 = t29;

    // 0x1427e1879: mov r14, r10
    r14 = v4145;

    // 0x1427e1886: mov r15, rbx
    r15 = v2833;

    // 0x1427e18bd: mov rdi, rdx
    rdi = v4214;

    // 0x1427e18c0: imul r8, rax
    r8 = v4196;

    // 0x1427e18c4: mov rbx, rax
    rbx = v4120;

    // 0x1427e18d1: mov r10, qword ptr [rbp - 0x10]
    r10 = v3091;

    // 0x1427e18d5: xor r10, rdx
    r10 = v4230;

    // 0x1427e18dc: mov rcx, r10
    rcx = v4241;

    // 0x1427e18e3: mov rsi, r10
    rsi = v4241;

    // 0x1427e190b: mov r9, qword ptr [rbp - 0x38]
    r9 = v2820;

    // 0x1427e190f: mov r10, r9
    r10 = v4309;

    // 0x1427e1919: mov rcx, r10
    rcx = v4320;

    // 0x1427e1920: mov rdx, r10
    rdx = v4320;

    // 0x1427e1948: mov r10, r9
    r10 = v4309;

    // 0x1427e1952: mov rcx, r10
    rcx = v4381;

    // 0x1427e1959: mov rsi, r10
    rsi = v4381;

    // 0x1427e1977: mov r10, r9
    r10 = v4309;

    // 0x1427e1981: mov rcx, r10
    rcx = v4439;

    // 0x1427e1988: mov r11, r10
    r11 = v4439;

    // 0x1427e198f: shr r11, cl
    r11 = v4454;

    // 0x1427e19b6: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3256;

    // 0x1427e19cd: imul rax, r12
    rax = v4351;

    // 0x1427e19eb: mov r10, r9
    r10 = v4309;

    // 0x1427e19f5: mov rcx, r10
    rcx = v4578;

    // 0x1427e19fc: mov r11, r10
    r11 = v4578;

    // 0x1427e1a2e: mov r10, rcx
    r10 = v4649;

    // 0x1427e1a3f: mov r8, r9
    r8 = v4309;

    // 0x1427e1a49: mov rcx, r8
    rcx = v4680;

    // 0x1427e1a50: mov rdi, r8
    rdi = v4680;

    // 0x1427e1a6b: mov rcx, rdi
    rcx = v4720;

    // 0x1427e1a8c: mov r10, qword ptr [rbp - 0x98]
    r10 = v3035;

    // 0x1427e1a93: mov r8, r10
    r8 = v4764;

    // 0x1427e1a96: xor r8, rdx
    r8 = v4762;

    // 0x1427e1a9d: mov rcx, r8
    rcx = v4775;

    // 0x1427e1aa4: mov rsi, r8
    rsi = v4775;

    // 0x1427e1aae: add rdi, rax
    rdi = v4536;

    // 0x1427e1ac2: mov r8, r10
    r8 = v4764;

    // 0x1427e1ac5: xor r8, rdx
    r8 = v4823;

    // 0x1427e1acc: mov rcx, r8
    rcx = v4834;

    // 0x1427e1ad3: mov rax, r8
    rax = v4834;

    // 0x1427e1afe: mov r8, r10
    r8 = v4764;

    // 0x1427e1b01: mov r14, r10
    r14 = v4764;

    // 0x1427e1b04: xor r8, rsi
    r8 = v4890;

    // 0x1427e1b0b: mov rcx, r8
    rcx = v4903;

    // 0x1427e1b12: mov r10, r8
    r10 = v4903;

    // 0x1427e1b33: mov r8, rbx
    r8 = v4228;

    // 0x1427e1b50: imul r10, rsi
    r10 = v4970;

    // 0x1427e1b54: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3187;

    // 0x1427e1b58: and sil, r8b
    rsi = t30;

    // 0x1427e1b5b: mov r11, r8
    r11 = v4959;

    // 0x1427e1b5e: movzx r8d, sil
    r8 = t31;

    // 0x1427e1b77: imul rsi, r8
    rsi = t32;

    // 0x1427e1b8e: mov r11, r14
    r11 = v4894;

    // 0x1427e1b91: mov r15, r14
    r15 = v4894;

    // 0x1427e1b94: xor r11, r8
    r11 = v5053;

    // 0x1427e1b9b: mov rcx, r11
    rcx = v5066;

    // 0x1427e1ba2: mov rbx, r11
    rbx = v5066;

    // 0x1427e1bca: mov r14, r8
    r14 = v5130;

    // 0x1427e1bd7: mov r11, r15
    r11 = v5057;

    // 0x1427e1bda: xor r11, r8
    r11 = v5134;

    // 0x1427e1be1: mov rcx, r11
    rcx = v5145;

    // 0x1427e1be8: mov rbx, r11
    rbx = v5145;

    // 0x1427e1bf8: mov rcx, r14
    rcx = v5176;

    // 0x1427e1c0f: sub rbx, rsi
    rbx = t33;

    // 0x1427e1c1c: add r14, rbx
    r14 = t34;

    // 0x1427e1c23: mov rax, qword ptr [rbp - 0xc0]
    rax = v2792;

    // 0x1427e1c2e: lea rax, [rsi + r14]
    rax = v5033;

    // 0x1427e1c32: add r8, rax
    r8 = t35;

    // 0x1427e1c35: add r9, rax
    r9 = t36;

    // 0x1427e1c42: sub rax, r9
    rax = t37;

    // 0x1427e1c4f: mov r15, qword ptr [rbp - 0x40]
    r15 = v2985;

    // 0x1427e1c53: mov rbx, r15
    rbx = v5286;

    // 0x1427e1c56: xor rbx, rdx
    rbx = t38;

    // 0x1427e1c59: imul rbx, rdx
    rbx = t39;

    // 0x1427e1c5d: mov rcx, rbx
    rcx = v5297;

    // 0x1427e1c60: shr rcx, 0x3c
    rcx = t40;

    // 0x1427e1c64: mov r11, rbx
    r11 = v5297;

    // 0x1427e1c67: shr r11, 0x20
    r11 = t41;

    // 0x1427e1c6b: shr r11, cl
    r11 = t42;

    // 0x1427e1c78: mov r13, r15
    r13 = v5286;

    // 0x1427e1c7b: xor r13, r12
    r13 = t43;

    // 0x1427e1c7e: imul r13, r12
    r13 = t44;

    // 0x1427e1c82: mov rcx, r13
    rcx = v5337;

    // 0x1427e1c85: shr rcx, 0x3c
    rcx = t45;

    // 0x1427e1c89: mov r9, r13
    r9 = v5337;

    // 0x1427e1c8c: shr r9, 0x20
    r9 = t46;

    // 0x1427e1c90: shr r9, cl
    r9 = t47;

    // 0x1427e1c93: xor r11, rbx
    r11 = t48;

    // 0x1427e1c96: imul r11, rdx
    r11 = t49;

    // 0x1427e1c9a: xor r9, r13
    r9 = t50;

    // 0x1427e1c9d: imul r9, r12
    r9 = t51;

    // 0x1427e1ca1: xor r11, r9
    r11 = t52;

    // 0x1427e1cae: xor rdx, r11
    rdx = t53;

    // 0x1427e1cbb: mov rbx, r15
    rbx = v5286;

    // 0x1427e1cbe: xor rbx, r11
    rbx = t54;

    // 0x1427e1cc1: imul rbx, r11
    rbx = t55;

    // 0x1427e1cc5: mov rcx, rbx
    rcx = v5415;

    // 0x1427e1cc8: shr rcx, 0x3c
    rcx = t56;

    // 0x1427e1ccc: mov r12, rbx
    r12 = v5415;

    // 0x1427e1ccf: shr r12, 0x20
    r12 = t57;

    // 0x1427e1cd3: shr r12, cl
    r12 = t58;

    // 0x1427e1cd6: xor r12, rbx
    r12 = t59;

    // 0x1427e1cd9: imul r12, r11
    r12 = t60;

    // 0x1427e1cdd: xor r12, r9
    r12 = t61;

    // 0x1427e1cea: xor r11, r12
    r11 = t62;

    // 0x1427e1cf7: mov r12, r15
    r12 = v5286;

    // 0x1427e1cfa: xor r12, rbx
    r12 = t63;

    // 0x1427e1cfd: imul r12, rbx
    r12 = t64;

    // 0x1427e1d01: mov rcx, r12
    rcx = v5482;

    // 0x1427e1d04: shr rcx, 0x3c
    rcx = t65;

    // 0x1427e1d08: mov r13, r12
    r13 = v5482;

    // 0x1427e1d0b: shr r13, 0x20
    r13 = t66;

    // 0x1427e1d0f: shr r13, cl
    r13 = t67;

    // 0x1427e1d12: or r11, rdx
    r11 = t68;

    // 0x1427e1d15: xor r13, r12
    r13 = t69;

    // 0x1427e1d18: imul r13, rbx
    r13 = t70;

    // 0x1427e1d1c: xor r13, r9
    r13 = t71;

    // 0x1427e1d29: xor rcx, r13
    rcx = t72;

    // 0x1427e1d2c: mov rbx, qword ptr [rbp - 0x20]
    rbx = v3256;

    // 0x1427e1d32: mov r13, qword ptr [rbp - 0x48]
    r13 = v2833;

    // 0x1427e1d44: add r8, rax
    r8 = v5258;

    // 0x1427e1d47: or rcx, r11
    rcx = t73;

    // 0x1427e1d54: mov rdx, qword ptr [rbp - 8]
    rdx = v3324;

    // 0x1427e1d6d: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3435;

    // 0x1427e1d7e: sete cl
    rcx = t74;

    // 0x1427e1d83: mov r11, rcx
    r11 = v5628;

    // 0x1427e1d90: xor r15, rdx
    r15 = t75;

    // 0x1427e1d93: imul r15, rdx
    r15 = t76;

    // 0x1427e1d97: mov rcx, r15
    rcx = v5646;

    // 0x1427e1d9a: shr rcx, 0x3c
    rcx = t77;

    // 0x1427e1d9e: mov r12, r15
    r12 = v5646;

    // 0x1427e1da1: shr r12, 0x20
    r12 = t78;

    // 0x1427e1da5: shr r12, cl
    r12 = t79;

    // 0x1427e1da8: xor r12, r15
    r12 = t80;

    // 0x1427e1dab: imul r12, rdx
    r12 = t81;

    // 0x1427e1daf: xor r12, r9
    r12 = t82;

    // 0x1427e1db2: sub r12, rdi
    r12 = t83;

    // 0x1427e1db5: sub r12, r10
    r12 = t84;

    // 0x1427e1db8: sub r12, rsi
    r12 = t85;

    // 0x1427e1dbb: sub r12, r14
    r12 = v5709;

    // 0x1427e1dbe: sub r12, rax
    r12 = v5717;

    // 0x1427e1dcb: add rax, r12
    rax = t86;

    // 0x1427e1dd2: mov rbx, r11
    rbx = v5635;

    // 0x1427e1dd9: add rax, r8
    rax = v5575;

    // 0x1427e1dfa: imul rsi, qword ptr [rbp - 0xb0]
    rsi = t87;

    // 0x1427e1e0c: mov r10, qword ptr [rbp - 0x10]
    r10 = v3091;

    // 0x1427e1e10: mov rdi, r10
    rdi = v5804;

    // 0x1427e1e13: xor rdi, rax
    rdi = v5802;

    // 0x1427e1e1a: mov rcx, rdi
    rcx = v5815;

    // 0x1427e1e21: mov rdx, rdi
    rdx = v5815;

    // 0x1427e1e2b: add rsi, qword ptr [rbp - 0x68]
    rsi = t88;

    // 0x1427e1e39: xor r10, r8
    r10 = v5852;

    // 0x1427e1e40: mov rcx, r10
    rcx = v5861;

    // 0x1427e1e47: mov r9, r10
    r9 = v5861;

    // 0x1427e1e86: mov rdx, rsi
    rdx = v5844;

    // 0x1427e1e89: and rdx, rcx
    rdx = t89;

    // 0x1427e1e8c: lea rdi, [rax + rsi]
    rdi = t90;

    // 0x1427e1e90: and rdi, rcx
    rdi = t91;

    // 0x1427e1e93: mov r8, r13
    r8 = v5549;

    // 0x1427e1e9f: shr rsi, 0x24
    rsi = t92;

    // 0x1427e1eaa: adc eax, esi
    rax = t93;

    // 0x1427e1eac: shl rax, 0x24
    rax = t94;

    // 0x1427e1eb0: or rax, rdi
    rax = t95;

    // 0x1427e1eb3: sar rax, cl
    rax = t96;

    // 0x1427e1eb6: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3966;

    // 0x1427e1eba: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4506;

    // 0x1427e1ec2: mov rsi, qword ptr [rbp - 0x70]
    rsi = v2805;

    // 0x1427e1ec6: sub rax, rsi
    rax = t97;

    // 0x1427e1ed3: add rax, rdi
    rax = t98;

    // 0x1427e1ed6: mov rcx, r13
    rcx = v5549;

    // 0x1427e1ee2: mov rdx, qword ptr [rbp - 8]
    rdx = v5611;

    // 0x1427e1ee9: imul rax, qword ptr [rbp - 0xa0]
    rax = v6047;

    // 0x1427e1ef1: sub rdi, rax
    rdi = t99;

    // 0x1427e1ef4: mov rcx, rdi
    rcx = v6089;

    // 0x1427e1ef7: sub rcx, rsi
    rcx = t100;

    // 0x1427e1efa: add rcx, rdx
    rcx = v6099;

    // 0x1427e1f07: imul rdx, rsi
    rdx = t101;

    // 0x1427e1f0b: add rax, rsi
    rax = t102;

    // 0x1427e1f0e: add rdx, rdi
    rdx = t103;

    // 0x1427e1f11: mov r8, qword ptr [rbp - 0x30]
    r8 = v4649;

    // 0x1427e1f19: sub rcx, rdx
    rcx = v6107;

    // 0x1427e1f1c: sub rdi, rdx
    rdi = v6089;

    // 0x1427e1f1f: add rax, rdx
    rax = v6121;

    // 0x1427e1f22: mov r10, qword ptr [rbp - 0x90]
    r10 = v4978;

    // 0x1427e1f29: imul rcx, r10
    rcx = v6143;

    // 0x1427e1f2d: sub rdi, rcx
    rdi = t104;

    // 0x1427e1f30: add rax, rcx
    rax = t105;

    // 0x1427e1f3d: add rcx, rax
    rcx = t106;

    // 0x1427e1f40: mov r15, qword ptr [rbp - 0x28]
    r15 = v5176;

    // 0x1427e1f44: or r15, rbx
    r15 = v5747;

    // 0x1427e1f47: mov r13, qword ptr [rbp - 0x38]
    r13 = v5008;

    // 0x1427e1f4b: or r13, qword ptr [rbp - 0x18]
    r13 = v6208;

    // 0x1427e1f4f: mov rax, r15
    rax = v6201;

    // 0x1427e1f56: or rax, r13
    rax = v6210;

    // 0x1427e1f59: imul rdi, rax
    rdi = t107;

    // 0x1427e1f5d: mov r12, rax
    r12 = v6230;

    // 0x1427e1f64: add rcx, rdi
    rcx = t108;

    // 0x1427e1f6b: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2807;

    // 0x1427e1f76: sub rcx, r11
    rcx = v6273;

    // 0x1427e1f79: mov r9, qword ptr [rbp - 0x80]
    r9 = v3816;

    // 0x1427e1f7d: mov r14, r9
    r14 = v6294;

    // 0x1427e1f80: mov rdi, qword ptr [rbp - 0x100]
    rdi = v3714;

    // 0x1427e1f87: or r14, rdi
    r14 = v6298;

    // 0x1427e1f8a: mov rsi, qword ptr [rbp - 0x110]
    rsi = v3627;

    // 0x1427e1f91: or r14, rsi
    r14 = v6307;

    // 0x1427e1f98: or r14, r8
    r14 = v6137;

    // 0x1427e1f9b: mov rax, r14
    rax = v6327;

    // 0x1427e1fa2: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3074;

    // 0x1427e1fa6: sub rdx, r11
    rdx = v6340;

    // 0x1427e1fa9: sub rdx, rax
    rdx = v6342;

    // 0x1427e1fac: sub rcx, rax
    rcx = v6286;

    // 0x1427e1faf: add rax, r11
    rax = v6033;

    // 0x1427e1fb2: imul rdx, r10
    rdx = v6350;

    // 0x1427e1fb6: add rax, rdx
    rax = v6374;

    // 0x1427e1fb9: sub rcx, rdx
    rcx = t109;

    // 0x1427e1fbc: imul rcx, r12
    rcx = t110;

    // 0x1427e1fc0: add rcx, rax
    rcx = t111;

    // 0x1427e1fca: mov rax, r13
    rax = v6210;

    // 0x1427e1fcd: or rax, r10
    rax = t112;

    // 0x1427e1fd0: or rax, r15
    rax = v6419;

    // 0x1427e1fd7: or rax, r8
    rax = v6426;

    // 0x1427e1fda: or rax, rdi
    rax = v6444;

    // 0x1427e1fdd: mov rcx, r9
    rcx = v6294;

    // 0x1427e1fe0: or rcx, rsi
    rcx = v6307;

    // 0x1427e1fe3: or rcx, rax
    rcx = v6451;

    // 0x1427e1fe6: mov rax, qword ptr [rbp - 0x40]
    rax = v2985;

    // 0x1427e1fea: add rax, qword ptr [rbp - 0xb8]
    rax = t113;

    // 0x1427e1ff1: imul rcx, rax
    rcx = t114;

    // 0x1427e1ff5: mov rsi, rcx
    rsi = v6484;

    // 0x1427e2009: mov rdx, rax
    rdx = v6492;

    // 0x1427e2010: mov r8, qword ptr [rbp - 8]
    r8 = v5611;

    // 0x1427e2017: mov r11, qword ptr [rbp - 0x120]
    r11 = v3048;

    // 0x1427e201e: or eax, r11d
    rax = t115;

    // 0x1427e2021: lea edi, [r8 + r11]
    rdi = t116;

    // 0x1427e2025: mov ecx, edi
    rcx = t116;

    // 0x1427e2029: add rsi, rdx
    rsi = t117;

    // 0x1427e203a: and ecx, edx
    rcx = t118;

    // 0x1427e203e: mov r10, r8
    r10 = v6513;

    // 0x1427e2041: mov r15, r8
    r15 = v6513;

    // 0x1427e204e: mov rax, r11
    rax = v6517;

    // 0x1427e2051: shr rax, 0x17
    rax = t119;

    // 0x1427e2055: lea ebx, [r10 + rax]
    rbx = t120;

    // 0x1427e2059: or r10d, eax
    r10 = t121;

    // 0x1427e2061: seta r13b
    r13 = t122;

    // 0x1427e206a: seta r9b
    r9 = t123;

    // 0x1427e206e: add ebx, r13d
    rbx = t124;

    // 0x1427e2071: mov esi, ebx
    rsi = t124;

    // 0x1427e2073: and esi, edx
    rsi = t125;

    // 0x1427e2075: sub ebx, r10d
    rbx = t126;

    // 0x1427e2078: sub ebx, r9d
    rbx = t127;

    // 0x1427e207b: and edx, ebx
    rdx = t128;

    // 0x1427e207d: shl rbx, 0x17
    rbx = t129;

    // 0x1427e2081: or rdi, rbx
    rdi = v6704;

    // 0x1427e208c: shr r11, 0x2e
    r11 = t130;

    // 0x1427e2093: or ebx, r11d
    rbx = t131;

    // 0x1427e209b: seta cl
    rcx = t132;

    // 0x1427e209e: mov r8, qword ptr [rbp - 0x108]
    r8 = v4126;

    // 0x1427e20a5: mov r12, qword ptr [rbp - 0xf8]
    r12 = v4270;

    // 0x1427e20ac: mov r15, qword ptr [rbp - 0xd8]
    r15 = v4521;

    // 0x1427e20b7: add eax, r13d
    rax = t133;

    // 0x1427e20c2: sete r8b
    r8 = t134;

    // 0x1427e20c6: and r8d, r13d
    r8 = t135;

    // 0x1427e20c9: or r8d, ecx
    r8 = t136;

    // 0x1427e20d0: seta al
    rax = t137;

    // 0x1427e20d3: add r10d, r9d
    r10 = t138;

    // 0x1427e20d6: neg r10d
    r10 = t139;

    // 0x1427e20e2: sete cl
    rcx = t140;

    // 0x1427e20e5: and ecx, r9d
    rcx = t141;

    // 0x1427e20e8: or ecx, eax
    rcx = t142;

    // 0x1427e20ea: add ecx, ebx
    rcx = t143;

    // 0x1427e20ec: mov rax, qword ptr [rbp - 8]
    rax = v6718;

    // 0x1427e20f0: add eax, r11d
    rax = t144;

    // 0x1427e20f3: add eax, r8d
    rax = t145;

    // 0x1427e20f6: sub eax, ecx
    rax = t146;

    // 0x1427e2102: and rcx, rdi
    rcx = t147;

    // 0x1427e2105: shl rax, 0x2e
    rax = t148;

    // 0x1427e2109: or rcx, rax
    rcx = t149;

    // 0x1427e210c: mov al, byte ptr [rbp - 0x10]
    rax = t150;

    // 0x1427e210f: not al
    rax = t151;

    // 0x1427e2117: or rax, qword ptr [rbp - 0x130]
    rax = v2898;

    // 0x1427e211e: mov r8, qword ptr [rbp - 0x38]
    r8 = v5008;

    // 0x1427e2122: or rax, r8
    rax = v6976;

    // 0x1427e2125: mov r10, qword ptr [rbp - 0x18]
    r10 = v5558;

    // 0x1427e2129: or rax, r10
    rax = v6978;

    // 0x1427e212c: or rax, qword ptr [rbp - 0x48]
    rax = v6987;

    // 0x1427e2130: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3022;

    // 0x1427e2137: sub rdx, rcx
    rdx = t152;

    // 0x1427e213a: imul rdx, rax
    rdx = t153;

    // 0x1427e213e: add rdx, rcx
    rdx = t154;

    // 0x1427e2143: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v4627;

    // 0x1427e2151: mov r12, qword ptr [rbp - 0x128]
    r12 = v2673;

    // 0x1427e2158: mov rbx, qword ptr [rbp - 0x20]
    rbx = v5760;

    // 0x1427e2160: mov rsi, qword ptr [rbp - 0x58]
    rsi = v6254;

    // 0x1427e2169: mov rsi, qword ptr [rbp - 0x88]
    rsi = v6398;

    // 0x1427e2175: mov rsi, qword ptr [rbp - 0x80]
    rsi = v6540;

    // 0x1427e218c: or rcx, qword ptr [rbp - 0x78]
    rcx = v6426;

    // 0x1427e219a: imul rdx, rcx
    rdx = t155;

    // 0x1427e21a8: add rcx, rdx
    rcx = t156;

    // 0x1427e21bb: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3061;

    // 0x1427e21c2: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v5594;

    // 0x1427e21c9: sub rcx, rdx
    rcx = v7151;

    // 0x1427e21cc: imul rcx, rax
    rcx = t157;

    // 0x1427e21d0: add rcx, rdx
    rcx = v7163;

    // 0x1427e21db: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3134;

    // 0x1427e21e2: add rcx, qword ptr [rbp - 0x68]
    rcx = v7186;

    // 0x1427e21e6: mov rax, qword ptr [rbp - 0x140]
    rax = v3153;

    // 0x1427e21f1: sub rcx, r14
    rcx = v7188;

    // 0x1427e21f4: mov rdi, qword ptr [rbp - 0x90]
    rdi = v4978;

    // 0x1427e21fb: imul rcx, rdi
    rcx = v7202;

    // 0x1427e21ff: sub rax, r14
    rax = v7196;

    // 0x1427e2202: sub rax, rcx
    rax = t158;

    // 0x1427e2205: imul rax, qword ptr [rbp - 0x70]
    rax = t159;

    // 0x1427e220a: add r14, qword ptr [rbp - 0x40]
    r14 = v6492;

    // 0x1427e2211: add r14, rax
    r14 = v7232;

    // 0x1427e222d: mov rsi, qword ptr [rbp - 0x30]
    rsi = v4649;

    // 0x1427e223f: sub rcx, rax
    rcx = v7287;

    // 0x1427e2242: imul rcx, r8
    rcx = t160;

    // 0x1427e2246: add rcx, rax
    rcx = v7297;

    // 0x1427e2253: sub rax, rcx
    rax = t161;

    // 0x1427e2256: add rcx, qword ptr [rbp - 0xc0]
    rcx = t162;

    // 0x1427e2267: add rdx, rcx
    rdx = t163;

    // 0x1427e226e: add rdx, rax
    rdx = v7329;

    // 0x1427e2283: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3840;

    // 0x1427e228a: imul rax, rcx
    rax = v7360;

    // 0x1427e2298: imul rdx, rcx
    rdx = v7368;

    // 0x1427e22ad: sub rdx, rcx
    rdx = v7370;

    // 0x1427e22bd: imul rsi, rdi
    rsi = v7398;

    // 0x1427e22d1: imul rdi, r8
    rdi = t164;

    // 0x1427e22d5: sub rdx, rdi
    rdx = t165;

    // 0x1427e22e2: add r8, rdx
    r8 = t166;

    // 0x1427e22ea: sub rdx, r8
    rdx = v7432;

    // 0x1427e22f7: add r9, rdx
    r9 = t167;

    // 0x1427e22fe: sub rdx, r9
    rdx = v7454;

    // 0x1427e230b: add r10, rdx
    r10 = t168;

    // 0x1427e231a: add rax, rcx
    rax = v7498;

    // 0x1427e2320: add rax, rdi
    rax = t169;

    // 0x1427e2323: add rax, r8
    rax = v7522;

    // 0x1427e2326: add rax, r9
    rax = v7530;

    // 0x1427e2329: add rax, r10
    rax = v7538;

    // 0x1427e2336: add rcx, rax
    rcx = t170;

    // 0x1427e2339: add rcx, rbx
    rcx = t171;

    // 0x1427e2343: pop rbp
    rbp = v2057;

    // 0x1403fc570: mov rsp, r12
    rsp = v7039;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7054;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7067;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7080;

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
    r9 = v7015;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7136;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7167;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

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
    rdx = v7252;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v7604;

    // 0x14014ff7b: mov rax, rcx
    rax = v7598;

    // 0x14014ff88: mov r10, rsi
    r10 = v7732;

    // 0x14014ff8b: imul r10, r8
    r10 = t172;

    // 0x14014ff8f: mov rbx, r10
    rbx = v7740;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t173;

    // 0x14014ff96: mov rcx, r10
    rcx = v7740;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t174;

    // 0x14014ff9d: shr rbx, cl
    rbx = t175;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v7654;

    // 0x14014ffa3: xor rbx, r10
    rbx = t176;

    // 0x14014ffa6: imul rbx, r8
    rbx = t177;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t178;

    // 0x14014ffad: shl rax, 0x30
    rax = t179;

    // 0x14014ffb1: or rax, r9
    rax = t180;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t181;

    // 0x14014ffc9: neg rcx
    rcx = t182;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t183;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t184;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t185;

    // 0x14014fff8: imul rdx, rbx
    rdx = t186;

    // 0x140150003: sub r9, rdx
    r9 = t187;

    // 0x140150006: mov rdx, rax
    rdx = v7796;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t188;
    *(uint8_t*)0x7fff001fee4e = t189;
    *(uint8_t*)0x7fff001fee4d = t190;
    *(uint8_t*)0x7fff001fee4c = t191;
    *(uint8_t*)0x7fff001fee4b = t192;
    *(uint8_t*)0x7fff001fee4a = t193;
    *(uint8_t*)0x7fff001fee49 = t194;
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
    *(uint8_t*)0x7fff001fee77 = t195;
    *(uint8_t*)0x7fff001fee76 = t196;
    *(uint8_t*)0x7fff001fee75 = t197;
    *(uint8_t*)0x7fff001fee74 = t198;
    *(uint8_t*)0x7fff001fee73 = t199;
    *(uint8_t*)0x7fff001fee72 = t200;
    *(uint8_t*)0x7fff001fee71 = t201;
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
    *(uint8_t*)0x7fff001fee97 = t202;
    *(uint8_t*)0x7fff001fee96 = t203;
    *(uint8_t*)0x7fff001fee95 = t204;
    *(uint8_t*)0x7fff001fee94 = t205;
    *(uint8_t*)0x7fff001fee93 = t206;
    *(uint8_t*)0x7fff001fee92 = t207;
    *(uint8_t*)0x7fff001fee91 = t208;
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
    *(uint8_t*)0x7fff001feecf = t209;
    *(uint8_t*)0x7fff001feece = t210;
    *(uint8_t*)0x7fff001feecd = t211;
    *(uint8_t*)0x7fff001feecc = t212;
    *(uint8_t*)0x7fff001feecb = t213;
    *(uint8_t*)0x7fff001feeca = t214;
    *(uint8_t*)0x7fff001feec9 = t215;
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
    *(uint8_t*)0x7fff001fee27 = t216;
    *(uint8_t*)0x7fff001fee26 = t217;
    *(uint8_t*)0x7fff001fee25 = t218;
    *(uint8_t*)0x7fff001fee24 = t219;
    *(uint8_t*)0x7fff001fee23 = t220;
    *(uint8_t*)0x7fff001fee22 = t221;
    *(uint8_t*)0x7fff001fee21 = t222;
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
    *(uint8_t*)0x7fff001fef2f = t223;
    *(uint8_t*)0x7fff001fef2e = t224;
    *(uint8_t*)0x7fff001fef2d = t225;
    *(uint8_t*)0x7fff001fef2c = t226;
    *(uint8_t*)0x7fff001fef2b = t227;
    *(uint8_t*)0x7fff001fef2a = t228;
    *(uint8_t*)0x7fff001fef29 = t229;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t230;
    *(uint8_t*)0x7fff001fef3e = t231;
    *(uint8_t*)0x7fff001fef3d = t232;
    *(uint8_t*)0x7fff001fef3c = t233;
    *(uint8_t*)0x7fff001fef3b = t234;
    *(uint8_t*)0x7fff001fef3a = t235;
    *(uint8_t*)0x7fff001fef39 = t236;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t237;
    *(uint8_t*)0x7fff001fef46 = t238;
    *(uint8_t*)0x7fff001fef45 = t239;
    *(uint8_t*)0x7fff001fef44 = t240;
    *(uint8_t*)0x7fff001fef43 = t241;
    *(uint8_t*)0x7fff001fef42 = t242;
    *(uint8_t*)0x7fff001fef41 = t243;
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
    *(uint8_t*)0x7fff001fef67 = t244;
    *(uint8_t*)0x7fff001fef66 = t245;
    *(uint8_t*)0x7fff001fef65 = t246;
    *(uint8_t*)0x7fff001fef64 = t247;
    *(uint8_t*)0x7fff001fef63 = t248;
    *(uint8_t*)0x7fff001fef62 = t249;
    *(uint8_t*)0x7fff001fef61 = t250;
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
    *(uint8_t*)0x7fff001fef97 = t251;
    *(uint8_t*)0x7fff001fef96 = t252;
    *(uint8_t*)0x7fff001fef95 = t253;
    *(uint8_t*)0x7fff001fef94 = t254;
    *(uint8_t*)0x7fff001fef93 = t255;
    *(uint8_t*)0x7fff001fef92 = t256;
    *(uint8_t*)0x7fff001fef91 = t257;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t258;
    *(uint8_t*)0x7fff001fef9e = t259;
    *(uint8_t*)0x7fff001fef9d = t260;
    *(uint8_t*)0x7fff001fef9c = t261;
    *(uint8_t*)0x7fff001fef9b = t262;
    *(uint8_t*)0x7fff001fef9a = t263;
    *(uint8_t*)0x7fff001fef99 = t264;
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
    *(uint8_t*)0x7fff001fefb7 = t265;
    *(uint8_t*)0x7fff001fefb6 = t266;
    *(uint8_t*)0x7fff001fefb5 = t267;
    *(uint8_t*)0x7fff001fefb4 = t268;
    *(uint8_t*)0x7fff001fefb3 = t269;
    *(uint8_t*)0x7fff001fefb2 = t270;
    *(uint8_t*)0x7fff001fefb1 = t271;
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

    // 0x1403f6808: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142a1c157: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142a1c168: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1427e13ff: push rbp
    *(uint8_t*)0x7fff001fee37 = t244;
    *(uint8_t*)0x7fff001fee36 = t245;
    *(uint8_t*)0x7fff001fee35 = t246;
    *(uint8_t*)0x7fff001fee34 = t247;
    *(uint8_t*)0x7fff001fee33 = t248;
    *(uint8_t*)0x7fff001fee32 = t249;
    *(uint8_t*)0x7fff001fee31 = t250;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1427e140e: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0xf1;
    *(uint8_t*)0x7fff001fed76 = 0xef;
    *(uint8_t*)0x7fff001fed75 = 0x9b;
    *(uint8_t*)0x7fff001fed74 = 0x6c;
    *(uint8_t*)0x7fff001fed73 = 0x88;
    *(uint8_t*)0x7fff001fed72 = 0x6a;
    *(uint8_t*)0x7fff001fed71 = 0x49;
    *(uint64_t*)0x7fff001fed70 = v2792;

    // 0x1427e141f: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t272;
    *(uint8_t*)0x7fff001fedae = t273;
    *(uint8_t*)0x7fff001fedad = t274;
    *(uint8_t*)0x7fff001fedac = t275;
    *(uint8_t*)0x7fff001fedab = t276;
    *(uint8_t*)0x7fff001fedaa = t277;
    *(uint8_t*)0x7fff001feda9 = t278;
    *(uint64_t*)0x7fff001feda8 = v2807;

    // 0x1427e142b: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v2820;

    // 0x1427e144b: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t279;
    *(uint8_t*)0x7fff001fedce = t280;
    *(uint8_t*)0x7fff001fedcd = t281;
    *(uint8_t*)0x7fff001fedcc = t282;
    *(uint8_t*)0x7fff001fedcb = t283;
    *(uint8_t*)0x7fff001fedca = t284;
    *(uint8_t*)0x7fff001fedc9 = t285;
    *(uint64_t*)0x7fff001fedc8 = v2844;

    // 0x1427e144f: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t286;
    *(uint8_t*)0x7fff001fedc6 = t287;
    *(uint8_t*)0x7fff001fedc5 = t288;
    *(uint8_t*)0x7fff001fedc4 = t289;
    *(uint8_t*)0x7fff001fedc3 = t290;
    *(uint8_t*)0x7fff001fedc2 = t291;
    *(uint8_t*)0x7fff001fedc1 = t292;
    *(uint64_t*)0x7fff001fedc0 = v2805;

    // 0x1427e146c: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x422f56e22337e44f;

    // 0x1427e1475: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v2898;

    // 0x1427e1488: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x422f56e22337e450;

    // 0x1427e1491: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2930;

    // 0x1427e14c2: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t293;
    *(uint8_t*)0x7fff001fedf6 = t294;
    *(uint8_t*)0x7fff001fedf5 = t295;
    *(uint8_t*)0x7fff001fedf4 = t296;
    *(uint8_t*)0x7fff001fedf3 = t297;
    *(uint8_t*)0x7fff001fedf2 = t298;
    *(uint8_t*)0x7fff001fedf1 = t299;
    *(uint64_t*)0x7fff001fedf0 = v2985;

    // 0x1427e14e8: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t300;
    *(uint8_t*)0x7fff001fed86 = t301;
    *(uint8_t*)0x7fff001fed85 = t302;
    *(uint8_t*)0x7fff001fed84 = t303;
    *(uint8_t*)0x7fff001fed83 = t304;
    *(uint8_t*)0x7fff001fed82 = t305;
    *(uint8_t*)0x7fff001fed81 = t306;
    *(uint64_t*)0x7fff001fed80 = v3022;

    // 0x1427e14f7: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3035;

    // 0x1427e1506: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t307;
    *(uint8_t*)0x7fff001fed16 = t308;
    *(uint8_t*)0x7fff001fed15 = t309;
    *(uint8_t*)0x7fff001fed14 = t310;
    *(uint8_t*)0x7fff001fed13 = t311;
    *(uint8_t*)0x7fff001fed12 = t312;
    *(uint8_t*)0x7fff001fed11 = t313;
    *(uint64_t*)0x7fff001fed10 = v3048;

    // 0x1427e1515: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = t314;
    *(uint8_t*)0x7fff001fecfe = t315;
    *(uint8_t*)0x7fff001fecfd = t316;
    *(uint8_t*)0x7fff001fecfc = t317;
    *(uint8_t*)0x7fff001fecfb = t318;
    *(uint8_t*)0x7fff001fecfa = t319;
    *(uint8_t*)0x7fff001fecf9 = t320;
    *(uint64_t*)0x7fff001fecf8 = v3061;

    // 0x1427e1524: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t321;
    *(uint8_t*)0x7fff001fedbe = t322;
    *(uint8_t*)0x7fff001fedbd = t323;
    *(uint8_t*)0x7fff001fedbc = t324;
    *(uint8_t*)0x7fff001fedbb = t325;
    *(uint8_t*)0x7fff001fedba = t326;
    *(uint8_t*)0x7fff001fedb9 = t327;
    *(uint64_t*)0x7fff001fedb8 = v3074;

    // 0x1427e153e: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v3091;

    // 0x1427e1552: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x4;
    *(uint8_t*)0x7fff001fed1e = 0xcb;
    *(uint8_t*)0x7fff001fed1d = 0xd5;
    *(uint8_t*)0x7fff001fed1c = 0xf3;
    *(uint8_t*)0x7fff001fed1b = 0x7f;
    *(uint8_t*)0x7fff001fed1a = 0xcd;
    *(uint8_t*)0x7fff001fed19 = 0x15;
    *(uint64_t*)0x7fff001fed18 = v3113;

    // 0x1427e1566: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0xf8;
    *(uint8_t*)0x7fff001fed7e = 0xef;
    *(uint8_t*)0x7fff001fed7d = 0x73;
    *(uint8_t*)0x7fff001fed7c = 0xd4;
    *(uint8_t*)0x7fff001fed7b = 0x84;
    *(uint8_t*)0x7fff001fed7a = 0xbc;
    *(uint8_t*)0x7fff001fed79 = 0xa3;
    *(uint64_t*)0x7fff001fed78 = v3134;

    // 0x1427e1570: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = t328;
    *(uint8_t*)0x7fff001fecf6 = t329;
    *(uint8_t*)0x7fff001fecf5 = t330;
    *(uint8_t*)0x7fff001fecf4 = t331;
    *(uint8_t*)0x7fff001fecf3 = t332;
    *(uint8_t*)0x7fff001fecf2 = t333;
    *(uint8_t*)0x7fff001fecf1 = t334;
    *(uint64_t*)0x7fff001fecf0 = v3153;

    // 0x1427e1587: mov edi, r9d
    *(bytes<0>*)<sym> = t335;

    // 0x1427e158a: shr edi, 0x1f
    *(bytes<0>*)<sym> = t336;

    // 0x1427e159a: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3198;

    // 0x1427e15be: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0xf319618161d8a372;

    // 0x1427e15c5: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3256;

    // 0x1427e15ec: mov qword ptr [rbp - 8], r11
    *(uint8_t*)0x7fff001fee2f = t337;
    *(uint8_t*)0x7fff001fee2e = t338;
    *(uint8_t*)0x7fff001fee2d = t339;
    *(uint8_t*)0x7fff001fee2c = t340;
    *(uint8_t*)0x7fff001fee2b = t341;
    *(uint8_t*)0x7fff001fee2a = t342;
    *(uint8_t*)0x7fff001fee29 = t343;
    *(uint64_t*)0x7fff001fee28 = v3324;

    // 0x1427e1603: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v3020;

    // 0x1427e1638: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = t344;
    *(uint8_t*)0x7fff001fedd6 = t345;
    *(uint8_t*)0x7fff001fedd5 = t346;
    *(uint8_t*)0x7fff001fedd4 = t347;
    *(uint8_t*)0x7fff001fedd3 = t348;
    *(uint8_t*)0x7fff001fedd2 = t349;
    *(uint8_t*)0x7fff001fedd1 = t350;
    *(uint64_t*)0x7fff001fedd0 = v3435;

    // 0x1427e1692: mov qword ptr [rbp - 0x128], r12
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xee;
    *(uint64_t*)0x7fff001fed08 = v2673;

    // 0x1427e16d4: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3627;

    // 0x1427e171e: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3714;

    // 0x1427e1768: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427e176f: mov qword ptr [rbp - 0x80], r11
    *(uint64_t*)0x7fff001fedb0 = v3816;

    // 0x1427e17b1: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t351;
    *(uint8_t*)0x7fff001fee0e = t352;
    *(uint8_t*)0x7fff001fee0d = t353;
    *(uint8_t*)0x7fff001fee0c = t354;
    *(uint8_t*)0x7fff001fee0b = t355;
    *(uint8_t*)0x7fff001fee0a = t356;
    *(uint8_t*)0x7fff001fee09 = t357;
    *(uint64_t*)0x7fff001fee08 = v3187;

    // 0x1427e17f2: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t358;
    *(uint8_t*)0x7fff001fedde = t359;
    *(uint8_t*)0x7fff001feddd = t360;
    *(uint8_t*)0x7fff001feddc = t361;
    *(uint8_t*)0x7fff001feddb = t362;
    *(uint8_t*)0x7fff001fedda = t363;
    *(uint8_t*)0x7fff001fedd9 = t364;
    *(uint64_t*)0x7fff001fedd8 = v3966;

    // 0x1427e1848: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3840;

    // 0x1427e186f: mov qword ptr [rbp - 0x108], r15
    *(uint8_t*)0x7fff001fed2f = t365;
    *(uint8_t*)0x7fff001fed2e = t366;
    *(uint8_t*)0x7fff001fed2d = t367;
    *(uint8_t*)0x7fff001fed2c = t368;
    *(uint8_t*)0x7fff001fed2b = t369;
    *(uint8_t*)0x7fff001fed2a = t370;
    *(uint8_t*)0x7fff001fed29 = t371;
    *(uint64_t*)0x7fff001fed28 = v4126;

    // 0x1427e1899: mov qword ptr [rbp - 0x48], rbx
    *(uint64_t*)0x7fff001fede8 = v2833;

    // 0x1427e18f0: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0x14;
    *(uint8_t*)0x7fff001fed39 = 0xff;
    *(uint64_t*)0x7fff001fed38 = v4270;

    // 0x1427e19be: mov qword ptr [rbp - 0x50], r13
    *(uint64_t*)0x7fff001fede0 = v4506;

    // 0x1427e19c6: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4521;

    // 0x1427e19d6: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0xb4;
    *(uint8_t*)0x7fff001fed4e = 0xbf;
    *(uint8_t*)0x7fff001fed4d = 0x45;
    *(uint8_t*)0x7fff001fed4c = 0xce;
    *(uint8_t*)0x7fff001fed4b = 0xfe;
    *(uint8_t*)0x7fff001fed4a = 0x1d;
    *(uint8_t*)0x7fff001fed49 = 0xeb;
    *(uint64_t*)0x7fff001fed48 = v4547;

    // 0x1427e1a1d: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0xb1;
    *(uint8_t*)0x7fff001fed56 = 0xe5;
    *(uint8_t*)0x7fff001fed55 = 0x5a;
    *(uint8_t*)0x7fff001fed54 = 0x5e;
    *(uint8_t*)0x7fff001fed53 = 0xd0;
    *(uint8_t*)0x7fff001fed52 = 0xad;
    *(uint8_t*)0x7fff001fed51 = 0x39;
    *(uint64_t*)0x7fff001fed50 = v4627;

    // 0x1427e1a31: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4649;

    // 0x1427e1a64: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x4f;
    *(uint8_t*)0x7fff001fed46 = 0xb4;
    *(uint8_t*)0x7fff001fed45 = 0x7e;
    *(uint8_t*)0x7fff001fed44 = 0x19;
    *(uint8_t*)0x7fff001fed43 = 0xb;
    *(uint8_t*)0x7fff001fed42 = 0xba;
    *(uint8_t*)0x7fff001fed41 = 0xd1;
    *(uint64_t*)0x7fff001fed40 = v4720;

    // 0x1427e1b49: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4978;

    // 0x1427e1b5e: movzx r8d, sil
    *(bytes<0>*)<sym> = t372;
    *(bytes<0>*)<sym> = t373;

    // 0x1427e1b62: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t374;
    *(uint8_t*)0x7fff001fedfe = t375;
    *(uint8_t*)0x7fff001fedfd = t376;
    *(uint8_t*)0x7fff001fedfc = t377;
    *(uint8_t*)0x7fff001fedfb = t378;
    *(uint8_t*)0x7fff001fedfa = t379;
    *(uint8_t*)0x7fff001fedf9 = t380;
    *(uint64_t*)0x7fff001fedf8 = v5008;

    // 0x1427e1bc3: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x5067b44826009e57;

    // 0x1427e1bfb: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5176;

    // 0x1427e1d3c: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5558;

    // 0x1427e1d5c: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5594;

    // 0x1427e1d75: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v5611;

    // 0x1427e1dd5: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5635;

    // 0x1427e1ddc: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t381;
    *(uint8_t*)0x7fff001fee16 = t382;
    *(uint8_t*)0x7fff001fee15 = t383;
    *(uint8_t*)0x7fff001fee14 = t384;
    *(uint8_t*)0x7fff001fee13 = t385;
    *(uint8_t*)0x7fff001fee12 = t386;
    *(uint8_t*)0x7fff001fee11 = t387;
    *(uint64_t*)0x7fff001fee10 = v5760;

    // 0x1427e1ea7: cmp rdi, rdx
    *(bytes<0>*)<sym> = t388;

    // 0x1427e1eaa: adc eax, esi
    *(bytes<0>*)<sym> = t389;

    // 0x1427e1f52: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6201;

    // 0x1427e1f60: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t390;
    *(uint8_t*)0x7fff001fedc6 = t391;
    *(uint8_t*)0x7fff001fedc5 = t392;
    *(uint8_t*)0x7fff001fedc4 = t393;
    *(uint8_t*)0x7fff001fedc3 = t378;
    *(uint8_t*)0x7fff001fedc2 = t379;
    *(uint8_t*)0x7fff001fedc1 = t380;
    *(uint64_t*)0x7fff001fedc0 = v6230;

    // 0x1427e1f67: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t394;
    *(uint8_t*)0x7fff001fedde = t395;
    *(uint8_t*)0x7fff001feddd = t396;
    *(uint8_t*)0x7fff001feddc = t397;
    *(uint8_t*)0x7fff001feddb = t398;
    *(uint8_t*)0x7fff001fedda = t399;
    *(uint8_t*)0x7fff001fedd9 = t400;
    *(uint64_t*)0x7fff001fedd8 = v6254;

    // 0x1427e1f72: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6033;

    // 0x1427e1f94: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6309;

    // 0x1427e1fc3: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t401;
    *(uint8_t*)0x7fff001fedae = t402;
    *(uint8_t*)0x7fff001fedad = t403;
    *(uint8_t*)0x7fff001fedac = t404;
    *(uint8_t*)0x7fff001fedab = t405;
    *(uint8_t*)0x7fff001fedaa = t406;
    *(uint8_t*)0x7fff001feda9 = t407;
    *(uint64_t*)0x7fff001feda8 = v6398;

    // 0x1427e1fd3: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t408;
    *(uint8_t*)0x7fff001fedbe = t409;
    *(uint8_t*)0x7fff001fedbd = t410;
    *(uint8_t*)0x7fff001fedbc = t411;
    *(uint8_t*)0x7fff001fedbb = t412;
    *(uint8_t*)0x7fff001fedba = t413;
    *(uint8_t*)0x7fff001fedb9 = t414;
    *(uint64_t*)0x7fff001fedb8 = v6426;

    // 0x1427e200c: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x7;
    *(uint8_t*)0x7fff001fedf6 = 0x10;
    *(uint8_t*)0x7fff001fedf5 = 0x8c;
    *(uint8_t*)0x7fff001fedf4 = 0x2b;
    *(uint8_t*)0x7fff001fedf3 = 0x7b;
    *(uint8_t*)0x7fff001fedf2 = 0x43;
    *(uint8_t*)0x7fff001fedf1 = 0x5c;
    *(uint64_t*)0x7fff001fedf0 = v6492;

    // 0x1427e201e: or eax, r11d
    *(bytes<0>*)<sym> = t415;

    // 0x1427e2021: lea edi, [r8 + r11]
    *(bytes<0>*)<sym> = t415;

    // 0x1427e202c: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t416;
    *(uint8_t*)0x7fff001fedb6 = t417;
    *(uint8_t*)0x7fff001fedb5 = t418;
    *(uint8_t*)0x7fff001fedb4 = t419;
    *(uint8_t*)0x7fff001fedb3 = t420;
    *(uint8_t*)0x7fff001fedb2 = t421;
    *(uint8_t*)0x7fff001fedb1 = t422;
    *(uint64_t*)0x7fff001fedb0 = v6540;

    // 0x1427e203a: and ecx, edx
    *(bytes<0>*)<sym> = t423;

    // 0x1427e2055: lea ebx, [r10 + rax]
    *(bytes<0>*)<sym> = t424;

    // 0x1427e2059: or r10d, eax
    *(bytes<0>*)<sym> = t424;

    // 0x1427e205f: cmp esi, ecx
    *(bytes<0>*)<sym> = t425;

    // 0x1427e2068: cmp edi, ecx
    *(bytes<0>*)<sym> = t425;

    // 0x1427e206e: add ebx, r13d
    *(bytes<0>*)<sym> = t426;

    // 0x1427e2073: and esi, edx
    *(bytes<0>*)<sym> = t427;

    // 0x1427e2075: sub ebx, r10d
    *(bytes<0>*)<sym> = t428;

    // 0x1427e2078: sub ebx, r9d
    *(bytes<0>*)<sym> = t429;

    // 0x1427e207b: and edx, ebx
    *(bytes<0>*)<sym> = t430;

    // 0x1427e2088: mov qword ptr [rbp - 8], r15
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6718;

    // 0x1427e2093: or ebx, r11d
    *(bytes<0>*)<sym> = t431;

    // 0x1427e2098: cmp r8d, esi
    *(bytes<0>*)<sym> = t432;

    // 0x1427e20b3: mov qword ptr [r15 + r8], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v6772;

    // 0x1427e20b7: add eax, r13d
    *(bytes<0>*)<sym> = t433;

    // 0x1427e20bd: test eax, 0x7fffff
    *(bytes<0>*)<sym> = t434;

    // 0x1427e20c6: and r8d, r13d
    *(bytes<0>*)<sym> = t435;

    // 0x1427e20c9: or r8d, ecx
    *(bytes<0>*)<sym> = t436;

    // 0x1427e20ce: cmp edx, esi
    *(bytes<0>*)<sym> = t437;

    // 0x1427e20d3: add r10d, r9d
    *(bytes<0>*)<sym> = t438;

    // 0x1427e20d6: neg r10d
    *(bytes<0>*)<sym> = t439;

    // 0x1427e20db: test r10d, 0x7fffff
    *(bytes<0>*)<sym> = t440;

    // 0x1427e20e5: and ecx, r9d
    *(bytes<0>*)<sym> = t441;

    // 0x1427e20e8: or ecx, eax
    *(bytes<0>*)<sym> = t442;

    // 0x1427e20ea: add ecx, ebx
    *(bytes<0>*)<sym> = t443;

    // 0x1427e20f0: add eax, r11d
    *(bytes<0>*)<sym> = t431;

    // 0x1427e20f3: add eax, r8d
    *(bytes<0>*)<sym> = t444;

    // 0x1427e20f6: sub eax, ecx
    *(bytes<0>*)<sym> = t445;

    // 0x1427e215c: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = t446;
    *(uint8_t*)0x7fff001fee46 = t447;
    *(uint8_t*)0x7fff001fee45 = t448;
    *(uint8_t*)0x7fff001fee44 = t449;
    *(uint8_t*)0x7fff001fee43 = t450;
    *(uint8_t*)0x7fff001fee42 = t451;
    *(uint8_t*)0x7fff001fee41 = t452;
    *(uint64_t*)0x7fff001fee40 = v7041;

    // 0x1427e2164: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t453;
    *(uint8_t*)0x7fff001fee4e = t454;
    *(uint8_t*)0x7fff001fee4d = t455;
    *(uint8_t*)0x7fff001fee4c = t456;
    *(uint8_t*)0x7fff001fee4b = t457;
    *(uint8_t*)0x7fff001fee4a = t458;
    *(uint8_t*)0x7fff001fee49 = t459;
    *(uint64_t*)0x7fff001fee48 = v7054;

    // 0x1427e2170: mov qword ptr [r12 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t460;
    *(uint8_t*)0x7fff001fee76 = t461;
    *(uint8_t*)0x7fff001fee75 = t462;
    *(uint8_t*)0x7fff001fee74 = t463;
    *(uint8_t*)0x7fff001fee73 = t464;
    *(uint8_t*)0x7fff001fee72 = t465;
    *(uint8_t*)0x7fff001fee71 = t466;
    *(uint64_t*)0x7fff001fee70 = v7067;

    // 0x1427e2179: mov qword ptr [r12 + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t467;
    *(uint8_t*)0x7fff001fee96 = t468;
    *(uint8_t*)0x7fff001fee95 = t469;
    *(uint8_t*)0x7fff001fee94 = t470;
    *(uint8_t*)0x7fff001fee93 = t471;
    *(uint8_t*)0x7fff001fee92 = t472;
    *(uint8_t*)0x7fff001fee91 = t473;
    *(uint64_t*)0x7fff001fee90 = v7080;

    // 0x1427e217e: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t474;
    *(uint8_t*)0x7fff001fef2e = t475;
    *(uint8_t*)0x7fff001fef2d = t476;
    *(uint8_t*)0x7fff001fef2c = t477;
    *(uint8_t*)0x7fff001fef2b = t478;
    *(uint8_t*)0x7fff001fef2a = t479;
    *(uint8_t*)0x7fff001fef29 = t480;
    *(uint64_t*)0x7fff001fef28 = v7015;

    // 0x1427e21b3: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7136;

    // 0x1427e21d3: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t481;
    *(uint8_t*)0x7fff001fef46 = t482;
    *(uint8_t*)0x7fff001fef45 = t483;
    *(uint8_t*)0x7fff001fef44 = t484;
    *(uint8_t*)0x7fff001fef43 = t485;
    *(uint8_t*)0x7fff001fef42 = t486;
    *(uint8_t*)0x7fff001fef41 = t487;
    *(uint64_t*)0x7fff001fef40 = v7167;

    // 0x1427e2214: mov qword ptr [r12 + 0x170], r14
    *(uint8_t*)0x7fff001fefb7 = t488;
    *(uint8_t*)0x7fff001fefb6 = t489;
    *(uint8_t*)0x7fff001fefb5 = t490;
    *(uint8_t*)0x7fff001fefb4 = t491;
    *(uint8_t*)0x7fff001fefb3 = t492;
    *(uint8_t*)0x7fff001fefb2 = t493;
    *(uint8_t*)0x7fff001fefb1 = t494;
    *(uint64_t*)0x7fff001fefb0 = v7252;

    // 0x1427e2271: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t495;
    *(uint8_t*)0x7fff001fefde = t496;
    *(uint8_t*)0x7fff001fefdd = t497;
    *(uint8_t*)0x7fff001fefdc = t498;
    *(uint8_t*)0x7fff001fefdb = t499;
    *(uint8_t*)0x7fff001fefda = t500;
    *(uint8_t*)0x7fff001fefd9 = t501;
    *(uint64_t*)0x7fff001fefd8 = v7341;

    // 0x1403fc573: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xc5;
    *(uint64_t*)0x7fff001fee38 = 0x1403fc578;

    // 0x1403fc580: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0xc5;
    *(uint64_t*)0x7fff001feff8 = 0x1403fc584;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t502;
    *(uint8_t*)0x7fff001feff6 = t503;
    *(uint8_t*)0x7fff001feff5 = t504;
    *(uint8_t*)0x7fff001feff4 = t505;
    *(uint8_t*)0x7fff001feff3 = t506;
    *(uint8_t*)0x7fff001feff2 = t507;
    *(uint8_t*)0x7fff001feff1 = t508;
    *(uint64_t*)0x7fff001feff0 = v7610;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t509;
    *(uint8_t*)0x7fff001fefee = t510;
    *(uint8_t*)0x7fff001fefed = t511;
    *(uint8_t*)0x7fff001fefec = t512;
    *(uint8_t*)0x7fff001fefeb = t513;
    *(uint8_t*)0x7fff001fefea = t514;
    *(uint8_t*)0x7fff001fefe9 = t515;
    *(uint64_t*)0x7fff001fefe8 = v7618;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t516;
    *(uint8_t*)0x7fff001fefe6 = t517;
    *(uint8_t*)0x7fff001fefe5 = t518;
    *(uint8_t*)0x7fff001fefe4 = t519;
    *(uint8_t*)0x7fff001fefe3 = t520;
    *(uint8_t*)0x7fff001fefe2 = t521;
    *(uint8_t*)0x7fff001fefe1 = t522;
    *(uint64_t*)0x7fff001fefe0 = v7650;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t523;
    *(uint8_t*)0x7fff001fefde = t524;
    *(uint8_t*)0x7fff001fefdd = t525;
    *(uint8_t*)0x7fff001fefdc = t526;
    *(uint8_t*)0x7fff001fefdb = t527;
    *(uint8_t*)0x7fff001fefda = t528;
    *(uint8_t*)0x7fff001fefd9 = t529;
    *(uint64_t*)0x7fff001fefd8 = v7648;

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
    *(uint8_t*)0x0 = t530;
    *(uint8_t*)0x0 = t530;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t531;
    *(uint8_t*)0x0 = t531;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t532;
    *(uint8_t*)0x0 = t532;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t533;
    *(uint8_t*)0x0 = t533;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t534;
    *(uint8_t*)0x0 = t534;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t535;
    *(uint8_t*)0x0 = t535;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t536;
    *(uint8_t*)0x0 = t536;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t537;
    *(uint8_t*)0x0 = t537;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t538;
    *(uint8_t*)0x0 = t538;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t539;
    *(uint8_t*)0x0 = t539;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t540;
    *(uint8_t*)0x0 = t540;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t541;
    *(uint8_t*)0x0 = t541;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t542;
    *(uint8_t*)0x0 = t542;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t543;
    *(uint8_t*)0x0 = t543;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t544;
    *(uint8_t*)0x0 = t544;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t545;
    *(uint8_t*)0x0 = t545;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t546;
    *(uint8_t*)0x0 = t546;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t547;
    *(uint8_t*)0x0 = t547;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t548;
    *(uint8_t*)0x0 = t548;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t549;
    *(uint8_t*)0x0 = t549;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t550;
    *(uint8_t*)0x0 = t550;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t551;
    *(uint8_t*)0x0 = t551;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t552;
    *(uint8_t*)0x0 = t552;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t553;
    *(uint8_t*)0x0 = t553;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t554;
    *(uint8_t*)0x0 = t554;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t555;
    *(uint8_t*)0x0 = t555;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t556;
    *(uint8_t*)0x0 = t556;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t557;
    *(uint8_t*)0x0 = t557;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t558;
    *(uint8_t*)0x0 = t558;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t559;
    *(uint8_t*)0x0 = t559;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t560;
    *(uint8_t*)0x0 = t560;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t561;
    *(uint8_t*)0x0 = t561;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t562;
    *(uint8_t*)0x0 = t562;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t563;
    *(uint8_t*)0x0 = t563;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t564;
    *(uint8_t*)0x0 = t564;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t565;
    *(uint8_t*)0x0 = t565;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t566;
    *(uint8_t*)0x0 = t566;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t567;
    *(uint8_t*)0x0 = t567;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t568;
    *(uint8_t*)0x0 = t568;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t569;
    *(uint8_t*)0x0 = t569;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t570;
    *(uint8_t*)0x0 = t570;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t571;
    *(uint8_t*)0x0 = t571;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t572;
    *(uint8_t*)0x0 = t572;
```
