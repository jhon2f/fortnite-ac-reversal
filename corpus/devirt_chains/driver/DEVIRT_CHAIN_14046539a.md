# Devirtualized pseudocode — chain driver_14046539a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14046539a` |
| seed | `0xf9e9c031b3c41b00` |
| insns_emulated | `1974` |
| expected_insns | `742` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140097e22` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1488 |
| raw mem_writes | 4816 |
| stmts after lifting | 6304 |
| constant-only writes before fold | 4123 |
| constant-only writes after fold  | 4123 |
| byte-stores coalesced | 517 |
| stmts killed by DCE | 3241 |
| CSE duplicate RHS avoided | 33 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.14 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fed10
   rip = 0x140097e22
```

## CSE common sub-expressions

```
    t1 = (v3395 ^ v3393)
    t2 = (v3397 * v3393)
    t3 = (v3408 >> 0x3c)
    t4 = (v3417 >> 0x20)
    t5 = (v3419 >> (zext<64>(extract<7:0>(v3410)) & 0x3f))
    t6 = (v3435 ^ v3433)
    t7 = (v3437 * v3433)
    t8 = (v3448 >> 0x3c)
    t9 = (v3457 >> 0x20)
   t10 = (v3459 >> (zext<64>(extract<7:0>(v3450)) & 0x3f))
   t11 = (v3426 ^ v3404)
   t12 = (v3473 * v3393)
   t13 = (v3466 ^ v3444)
   t14 = (v3484 * v3433)
   t15 = (v3491 ^ v3480)
   t16 = (v3502 ^ v3495)
   t17 = (v3524 ^ v3511)
   t18 = (v3526 * v3511)
   t19 = (v3537 >> 0x3c)
   t20 = (v3546 >> 0x20)
   t21 = (v3548 >> (zext<64>(extract<7:0>(v3539)) & 0x3f))
   t22 = (v3555 ^ v3533)
   t23 = (v3562 * v3511)
   t24 = (v3569 ^ v3480)
   t25 = (v3591 ^ v3573)
   t26 = (v3593 | v3504)
   t27 = concat(extract<63:8>(v3504), ((v3616 == 1) ? 0x1 : 0x0))
   t28 = (v3391 ^ v3620)
   t29 = (v3622 * v3620)
   t30 = (v3633 >> 0x3c)
   t31 = (v3642 >> 0x20)
   t32 = (v3644 >> (zext<64>(extract<7:0>(v3635)) & 0x3f))
   t33 = (v3651 ^ v3629)
   t34 = (v3658 * v3620)
   t35 = concat(extract<63:8>(v3504), 0x0)
   t36 = (v3665 ^ v3480)
   t37 = concat(0x0, ((v3691 == 1) ? 0x1 : 0x0))
   t38 = concat(extract<63:8>(v3629), 0x0)
   t39 = zext<?>(v3993)
   t40 = (v4369 * v4292)
   t41 = (v4318 + v4376)
   t42 = (v5167 + v4376)
   t43 = (v5232 * v5226)
   t44 = (v5228 * v5238)
   t45 = (v5234 + v5251)
   t46 = (v4982 - v5300)
   t47 = (v5300 ^ v5350)
   t48 = (v5352 * v5350)
   t49 = (v5363 >> 0x3c)
   t50 = (v5372 >> 0x20)
   t51 = (v5374 >> (zext<64>(extract<7:0>(v5365)) & 0x3f))
   t52 = (v5381 ^ v5359)
   t53 = (v5396 * v5350)
   t54 = (v5403 ^ v3480)
   t55 = (v5461 - v5388)
   t56 = (v5517 + v5471)
   t57 = (v5668 - v5189)
   t58 = (v5684 * v5226)
   t59 = (v5189 + v5691)
   t60 = (v5755 - v5748)
   t61 = (v5765 + v5757)
   t62 = (v5777 + v5785)
   t63 = (v5407 - v5821)
   t64 = (v5831 + v5823)
   t65 = (v5919 * v5917)
   t66 = (v5917 * v5936)
   t67 = (v5942 * v5936)
   t68 = (v5938 + v5948)
   t69 = (v5944 + v5948)
   t70 = (v6206 + v5691)
   t71 = (v6281 - v6274)
   t72 = (v6291 + v6283)
   t73 = (v6307 + v6301)
   t74 = zext<?>(v7275)
   t75 = zext<?>(v7352)
   t76 = zext<?>(v7429)
   t77 = zext<?>(v7582)
   t78 = zext<?>(v7811)
   t79 = zext<?>(v7850)
   t80 = zext<?>(v7927)
   t81 = zext<?>(v8042)
   t82 = zext<?>(v8081)
   t83 = zext<?>(v8120)
   t84 = (v8401 ^ v8254)
   t85 = (v8410 & v8403)
   t86 = (v8403 >> 0x2a)
   t87 = zext<?>(v9273)
   t88 = zext<?>(v9350)
   t89 = zext<?>(v9427)
   t90 = zext<?>(v9580)
   t91 = zext<?>(v9809)
   t92 = zext<?>(v9848)
   t93 = zext<?>(v9925)
   t94 = zext<?>(v10040)
   t95 = zext<?>(v10079)
   t96 = zext<?>(v10118)
   t97 = (v10260 << 0x2a)
   t98 = (v10262 | v8493)
   t99 = (v10366 ^ v10269)
  t100 = zext<?>(v11328)
  t101 = zext<?>(v11405)
  t102 = zext<?>(v11824)
  t103 = zext<?>(v11901)
  t104 = zext<?>(v12016)
  t105 = (v12406 ^ v12240)
  t106 = (v12624 * v12622)
  t107 = (v12630 >> 0x20)
  t108 = (v12639 >> 0x3c)
  t109 = (v12632 >> (zext<64>(extract<7:0>(v12641)) & 0x3f))
  t110 = (v12648 ^ v12626)
  t111 = (v12655 * v12622)
  t112 = (v12662 ^ v12620)
  t113 = (v12673 * v12666)
  t114 = (v12679 ^ v12620)
  t115 = (v12681 ^ v12675)
  t116 = (v12695 * v12666)
  t117 = (v12701 ^ v12697)
  t118 = (v12710 * v12666)
  t119 = (v12716 - v12712)
  t120 = (v12821 * v12819)
  t121 = (v12827 >> 0x20)
  t122 = (v12836 >> 0x3c)
  t123 = (v12845 >> (zext<64>(extract<7:0>(v12838)) & 0x3f))
  t124 = (v12847 ^ v12823)
  t125 = (v12863 * v12819)
  t126 = (v12870 ^ v12817)
  t127 = (v12829 >> (zext<64>(extract<7:0>(v12838)) & 0x3f))
  t128 = (v12888 * v12874)
  t129 = (v12881 ^ v12823)
  t130 = (v12894 * v12819)
  t131 = (v12901 ^ v12817)
  t132 = (v12912 * v12905)
  t133 = (v12918 ^ v12817)
  t134 = (v12920 ^ v12914)
  t135 = (v12934 - v12890)
  t136 = (v13060 * v13058)
  t137 = (v13066 >> 0x20)
  t138 = (v13075 >> 0x3c)
  t139 = (v13068 >> (zext<64>(extract<7:0>(v13077)) & 0x3f))
  t140 = (v13084 ^ v13062)
  t141 = (v13091 * v13058)
  t142 = (v13098 ^ v13042)
  t143 = (v13048 * v13102)
  t144 = -(v13109)
  t145 = (v13050 * v13102)
  t146 = (v13174 ^ v13046)
  t147 = (v13044 * v13102)
  t148 = (v13191 ^ v13056)
  t149 = zext<?>(v13204)
  t150 = (v13052 * v13102)
  t151 = (v13214 ^ v13054)
  t152 = zext<?>(v13227)
  t153 = (v13271 * v13178)
  t154 = zext<?>(v13279)
  t155 = (v13277 >> (zext<64>(extract<7:0>(v13195)) & 0x3f))
  t156 = zext<?>(v13291)
  t157 = (v13289 >> (zext<64>(extract<7:0>(v13218)) & 0x3f))
  t158 = zext<?>(v13301)
  t159 = (v13282 >> (zext<64>(extract<7:0>(v13294)) & 0x3f))
  t160 = (v13304 ^ v13273)
  t161 = (v13311 * v13178)
  t162 = (v13318 ^ v13264)
  t163 = (v13102 * v13372)
  t164 = (v13378 ^ v13374)
  t165 = (v13391 + v13380)
  t166 = (v13417 ^ v13409)
  t167 = (v13426 * v13178)
  t168 = zext<?>(v13434)
  t169 = (v13432 >> (zext<64>(extract<7:0>(v13195)) & 0x3f))
  t170 = zext<?>(v13446)
  t171 = (v13444 >> (zext<64>(extract<7:0>(v13218)) & 0x3f))
  t172 = zext<?>(v13456)
  t173 = (v13437 >> (zext<64>(extract<7:0>(v13449)) & 0x3f))
  t174 = (v13459 ^ v13428)
  t175 = (v13466 * v13178)
  t176 = (v13473 ^ v13419)
  t177 = (v13514 * v13495)
  t178 = (v13529 * v13495)
  t179 = extract<127:64>((zext<?>(v13529) * zext<?>(v13495)))
  t180 = zext<?>(v13571)
  t181 = (v13574 * v13554)
  t182 = (v13580 - v13576)
  t183 = (v13592 * v13554)
  t184 = (v13598 ^ v13557)
  t185 = (v13600 ^ v13594)
  t186 = zext<?>(v13614)
  t187 = zext<?>(v13619)
  t188 = (v13627 * v13554)
  t189 = (v13633 - v13629)
  t190 = (v13749 * v13747)
  t191 = (v13755 >> 0x20)
  t192 = (v13764 >> 0x3c)
  t193 = (v13757 >> (zext<64>(extract<7:0>(v13766)) & 0x3f))
  t194 = (v13751 ^ v13773)
  t195 = (v13788 * v13747)
  t196 = (v13795 ^ v13607)
  t197 = (v13806 * v13799)
  t198 = (v13812 ^ v13808)
  t199 = concat(extract<63:8>(v13808), ((v13823 == 0) ? 0x1 : 0x0))
  t200 = concat(extract<63:8>(v13814), 0x0)
  t201 = concat(extract<63:8>(v13814), ((v13823 == 0) ? 0x1 : 0x0))
  t202 = (v13850 * v13799)
  t203 = (v13856 ^ v13852)
  t204 = (v13743 + v13858)
  t205 = (v13867 * v13799)
  t206 = -(v13869)
  t207 = (v13885 * v13799)
  t208 = -(v13887)
  t209 = (v13903 * v13799)
  t210 = (v13607 ^ v13909)
  t211 = (v13911 ^ v13905)
  t212 = (v13941 * v13799)
  t213 = (v13947 - v13943)
  t214 = (v14035 * v14033)
  t215 = (v14041 >> 0x20)
  t216 = (v14050 >> 0x3c)
  t217 = (v14043 >> (zext<64>(extract<7:0>(v14052)) & 0x3f))
  t218 = (v14059 ^ v14037)
  t219 = (v14068 * v14033)
  t220 = (v14075 ^ v14029)
  t221 = (v14100 * v14079)
  t222 = -(v14102)
  t223 = (v14118 * v14079)
  t224 = (v14124 ^ v14029)
  t225 = (v14126 ^ v14120)
  t226 = (v14140 * v14079)
  t227 = (v14146 - v14142)
  t228 = (v14212 * v14210)
  t229 = (v14218 >> 0x20)
  t230 = (v14227 >> 0x3c)
  t231 = (v14220 >> (zext<64>(extract<7:0>(v14229)) & 0x3f))
  t232 = (v14236 ^ v14214)
  t233 = (v14243 * v14210)
  t234 = (v14250 ^ v14208)
  t235 = (v14261 * v14254)
  t236 = (v14267 ^ v14263)
  t237 = (v14276 * v14254)
  t238 = (v14282 ^ v14278)
  t239 = (v14291 * v14254)
  t240 = (v14297 ^ v14293)
  t241 = extract<63:56>(v2048)
  t242 = extract<55:48>(v2048)
  t243 = extract<47:40>(v2048)
  t244 = extract<39:32>(v2048)
  t245 = extract<31:24>(v2048)
  t246 = extract<23:16>(v2048)
  t247 = extract<15:8>(v2048)
  t248 = extract<63:56>(v2050)
  t249 = extract<55:48>(v2050)
  t250 = extract<47:40>(v2050)
  t251 = extract<39:32>(v2050)
  t252 = extract<31:24>(v2050)
  t253 = extract<23:16>(v2050)
  t254 = extract<15:8>(v2050)
  t255 = extract<63:56>(v2054)
  t256 = extract<55:48>(v2054)
  t257 = extract<47:40>(v2054)
  t258 = extract<39:32>(v2054)
  t259 = extract<31:24>(v2054)
  t260 = extract<23:16>(v2054)
  t261 = extract<15:8>(v2054)
  t262 = extract<63:56>(v2058)
  t263 = extract<55:48>(v2058)
  t264 = extract<47:40>(v2058)
  t265 = extract<39:32>(v2058)
  t266 = extract<31:24>(v2058)
  t267 = extract<23:16>(v2058)
  t268 = extract<15:8>(v2058)
  t269 = extract<63:56>(v2056)
  t270 = extract<55:48>(v2056)
  t271 = extract<47:40>(v2056)
  t272 = extract<39:32>(v2056)
  t273 = extract<31:24>(v2056)
  t274 = extract<23:16>(v2056)
  t275 = extract<15:8>(v2056)
  t276 = extract<63:56>(v2051)
  t277 = extract<55:48>(v2051)
  t278 = extract<47:40>(v2051)
  t279 = extract<39:32>(v2051)
  t280 = extract<31:24>(v2051)
  t281 = extract<23:16>(v2051)
  t282 = extract<15:8>(v2051)
  t283 = extract<63:56>(v2053)
  t284 = extract<55:48>(v2053)
  t285 = extract<47:40>(v2053)
  t286 = extract<39:32>(v2053)
  t287 = extract<31:24>(v2053)
  t288 = extract<23:16>(v2053)
  t289 = extract<15:8>(v2053)
  t290 = extract<63:56>(v2055)
  t291 = extract<55:48>(v2055)
  t292 = extract<47:40>(v2055)
  t293 = extract<39:32>(v2055)
  t294 = extract<31:24>(v2055)
  t295 = extract<23:16>(v2055)
  t296 = extract<15:8>(v2055)
  t297 = extract<63:56>(v2057)
  t298 = extract<55:48>(v2057)
  t299 = extract<47:40>(v2057)
  t300 = extract<39:32>(v2057)
  t301 = extract<31:24>(v2057)
  t302 = extract<23:16>(v2057)
  t303 = extract<15:8>(v2057)
  t304 = extract<63:56>(v2403)
  t305 = extract<55:48>(v2403)
  t306 = extract<47:40>(v2403)
  t307 = extract<39:32>(v2403)
  t308 = extract<31:24>(v2403)
  t309 = extract<23:16>(v2403)
  t310 = extract<15:8>(v2403)
  t311 = extract<63:56>(v2059)
  t312 = extract<55:48>(v2059)
  t313 = extract<47:40>(v2059)
  t314 = extract<39:32>(v2059)
  t315 = extract<31:24>(v2059)
  t316 = extract<23:16>(v2059)
  t317 = extract<15:8>(v2059)
  t318 = extract<63:56>(v2049)
  t319 = extract<55:48>(v2049)
  t320 = extract<47:40>(v2049)
  t321 = extract<39:32>(v2049)
  t322 = extract<31:24>(v2049)
  t323 = extract<23:16>(v2049)
  t324 = extract<15:8>(v2049)
  t325 = extract<63:56>(v3391)
  t326 = extract<55:48>(v3391)
  t327 = extract<47:40>(v3391)
  t328 = extract<39:32>(v3391)
  t329 = extract<31:24>(v3391)
  t330 = extract<23:16>(v3391)
  t331 = extract<15:8>(v3391)
  t332 = extract<63:56>(v3480)
  t333 = extract<55:48>(v3480)
  t334 = extract<47:40>(v3480)
  t335 = extract<39:32>(v3480)
  t336 = extract<31:24>(v3480)
  t337 = extract<23:16>(v3480)
  t338 = extract<15:8>(v3480)
  t339 = (v3676 - v3683)
  t340 = extract<31:0>(v3917)
  t341 = extract<63:56>(v4176)
  t342 = extract<55:48>(v4176)
  t343 = extract<47:40>(v4176)
  t344 = extract<39:32>(v4176)
  t345 = extract<31:24>(v4176)
  t346 = extract<23:16>(v4176)
  t347 = extract<15:8>(v4176)
  t348 = extract<63:56>(v4238)
  t349 = extract<55:48>(v4238)
  t350 = extract<47:40>(v4238)
  t351 = extract<39:32>(v4238)
  t352 = extract<31:24>(v4238)
  t353 = extract<23:16>(v4238)
  t354 = extract<15:8>(v4238)
  t355 = extract<63:56>(v4266)
  t356 = extract<55:48>(v4266)
  t357 = extract<47:40>(v4266)
  t358 = extract<39:32>(v4266)
  t359 = extract<31:24>(v4266)
  t360 = extract<23:16>(v4266)
  t361 = extract<15:8>(v4266)
  t362 = extract<63:56>(v4292)
  t363 = extract<55:48>(v4292)
  t364 = extract<47:40>(v4292)
  t365 = extract<39:32>(v4292)
  t366 = extract<31:24>(v4292)
  t367 = extract<23:16>(v4292)
  t368 = extract<15:8>(v4292)
  t369 = extract<63:56>(v4305)
  t370 = extract<55:48>(v4305)
  t371 = extract<47:40>(v4305)
  t372 = extract<39:32>(v4305)
  t373 = extract<31:24>(v4305)
  t374 = extract<23:16>(v4305)
  t375 = extract<15:8>(v4305)
  t376 = extract<63:56>(v4376)
  t377 = extract<55:48>(v4376)
  t378 = extract<47:40>(v4376)
  t379 = extract<39:32>(v4376)
  t380 = extract<31:24>(v4376)
  t381 = extract<23:16>(v4376)
  t382 = extract<15:8>(v4376)
  t383 = extract<63:56>(v4391)
  t384 = extract<55:48>(v4391)
  t385 = extract<47:40>(v4391)
  t386 = extract<39:32>(v4391)
  t387 = extract<31:24>(v4391)
  t388 = extract<23:16>(v4391)
  t389 = extract<15:8>(v4391)
  t390 = extract<63:56>(v5228)
  t391 = extract<55:48>(v5228)
  t392 = extract<47:40>(v5228)
  t393 = extract<39:32>(v5228)
  t394 = extract<31:24>(v5228)
  t395 = extract<23:16>(v5228)
  t396 = extract<15:8>(v5228)
  t397 = extract<63:56>(v5312)
  t398 = extract<55:48>(v5312)
  t399 = extract<47:40>(v5312)
  t400 = extract<39:32>(v5312)
  t401 = extract<31:24>(v5312)
  t402 = extract<23:16>(v5312)
  t403 = extract<15:8>(v5312)
  t404 = extract<63:56>(v5331)
  t405 = extract<55:48>(v5331)
  t406 = extract<47:40>(v5331)
  t407 = extract<39:32>(v5331)
  t408 = extract<31:24>(v5331)
  t409 = extract<23:16>(v5331)
  t410 = extract<15:8>(v5331)
  t411 = extract<63:56>(v5691)
  t412 = extract<55:48>(v5691)
  t413 = extract<47:40>(v5691)
  t414 = extract<39:32>(v5691)
  t415 = extract<31:24>(v5691)
  t416 = extract<23:16>(v5691)
  t417 = extract<15:8>(v5691)
  t418 = extract<63:56>(v5714)
  t419 = extract<55:48>(v5714)
  t420 = extract<47:40>(v5714)
  t421 = extract<39:32>(v5714)
  t422 = extract<31:24>(v5714)
  t423 = extract<23:16>(v5714)
  t424 = extract<15:8>(v5714)
  t425 = extract<63:56>(v5789)
  t426 = extract<55:48>(v5789)
  t427 = extract<47:40>(v5789)
  t428 = extract<39:32>(v5789)
  t429 = extract<31:24>(v5789)
  t430 = extract<23:16>(v5789)
  t431 = extract<15:8>(v5789)
  t432 = extract<63:56>(v5808)
  t433 = extract<55:48>(v5808)
  t434 = extract<47:40>(v5808)
  t435 = extract<39:32>(v5808)
  t436 = extract<31:24>(v5808)
  t437 = extract<23:16>(v5808)
  t438 = extract<15:8>(v5808)
  t439 = extract<63:56>(v5921)
  t440 = extract<55:48>(v5921)
  t441 = extract<47:40>(v5921)
  t442 = extract<39:32>(v5921)
  t443 = extract<31:24>(v5921)
  t444 = extract<23:16>(v5921)
  t445 = extract<15:8>(v5921)
  t446 = extract<63:56>(v5956)
  t447 = extract<55:48>(v5956)
  t448 = extract<47:40>(v5956)
  t449 = extract<39:32>(v5956)
  t450 = extract<31:24>(v5956)
  t451 = extract<23:16>(v5956)
  t452 = extract<15:8>(v5956)
  t453 = extract<63:56>(v6172)
  t454 = extract<55:48>(v6172)
  t455 = extract<47:40>(v6172)
  t456 = extract<39:32>(v6172)
  t457 = extract<31:24>(v6172)
  t458 = extract<23:16>(v6172)
  t459 = extract<15:8>(v6172)
  t460 = extract<63:56>(v6240)
  t461 = extract<55:48>(v6240)
  t462 = extract<47:40>(v6240)
  t463 = extract<39:32>(v6240)
  t464 = extract<31:24>(v6240)
  t465 = extract<23:16>(v6240)
  t466 = extract<15:8>(v6240)
  t467 = extract<63:56>(v6259)
  t468 = extract<55:48>(v6259)
  t469 = extract<47:40>(v6259)
  t470 = extract<39:32>(v6259)
  t471 = extract<31:24>(v6259)
  t472 = extract<23:16>(v6259)
  t473 = extract<15:8>(v6259)
  t474 = extract<63:56>(v6315)
  t475 = extract<55:48>(v6315)
  t476 = extract<47:40>(v6315)
  t477 = extract<39:32>(v6315)
  t478 = extract<31:24>(v6315)
  t479 = extract<23:16>(v6315)
  t480 = extract<15:8>(v6315)
  t481 = extract<63:56>(v6495)
  t482 = extract<55:48>(v6495)
  t483 = extract<47:40>(v6495)
  t484 = extract<39:32>(v6495)
  t485 = extract<31:24>(v6495)
  t486 = extract<23:16>(v6495)
  t487 = extract<15:8>(v6495)
  t488 = extract<63:56>(v6501)
  t489 = extract<55:48>(v6501)
  t490 = extract<47:40>(v6501)
  t491 = extract<39:32>(v6501)
  t492 = extract<31:24>(v6501)
  t493 = extract<23:16>(v6501)
  t494 = extract<15:8>(v6501)
  t495 = extract<63:56>(v6507)
  t496 = extract<55:48>(v6507)
  t497 = extract<47:40>(v6507)
  t498 = extract<39:32>(v6507)
  t499 = extract<31:24>(v6507)
  t500 = extract<23:16>(v6507)
  t501 = extract<15:8>(v6507)
  t502 = extract<63:56>(v6515)
  t503 = extract<55:48>(v6515)
  t504 = extract<47:40>(v6515)
  t505 = extract<39:32>(v6515)
  t506 = extract<31:24>(v6515)
  t507 = extract<23:16>(v6515)
  t508 = extract<15:8>(v6515)
  t509 = extract<63:56>(v6545)
  t510 = extract<55:48>(v6545)
  t511 = extract<47:40>(v6545)
  t512 = extract<39:32>(v6545)
  t513 = extract<31:24>(v6545)
  t514 = extract<23:16>(v6545)
  t515 = extract<15:8>(v6545)
  t516 = extract<63:56>(v6525)
  t517 = extract<55:48>(v6525)
  t518 = extract<47:40>(v6525)
  t519 = extract<39:32>(v6525)
  t520 = extract<31:24>(v6525)
  t521 = extract<23:16>(v6525)
  t522 = extract<15:8>(v6525)
  t523 = extract<63:56>(v6529)
  t524 = extract<55:48>(v6529)
  t525 = extract<47:40>(v6529)
  t526 = extract<39:32>(v6529)
  t527 = extract<31:24>(v6529)
  t528 = extract<23:16>(v6529)
  t529 = extract<15:8>(v6529)
  t530 = extract<63:56>(v6531)
  t531 = extract<55:48>(v6531)
  t532 = extract<47:40>(v6531)
  t533 = extract<39:32>(v6531)
  t534 = extract<31:24>(v6531)
  t535 = extract<23:16>(v6531)
  t536 = extract<15:8>(v6531)
  t537 = extract<63:56>(v6537)
  t538 = extract<55:48>(v6537)
  t539 = extract<47:40>(v6537)
  t540 = extract<39:32>(v6537)
  t541 = extract<31:24>(v6537)
  t542 = extract<23:16>(v6537)
  t543 = extract<15:8>(v6537)
  t544 = extract<63:56>(v6917)
  t545 = extract<55:48>(v6917)
  t546 = extract<47:40>(v6917)
  t547 = extract<39:32>(v6917)
  t548 = extract<31:24>(v6917)
  t549 = extract<23:16>(v6917)
  t550 = extract<15:8>(v6917)
  t551 = extract<63:56>(v6547)
  t552 = extract<55:48>(v6547)
  t553 = extract<47:40>(v6547)
  t554 = extract<39:32>(v6547)
  t555 = extract<31:24>(v6547)
  t556 = extract<23:16>(v6547)
  t557 = extract<15:8>(v6547)
  t558 = extract<63:56>(v6551)
  t559 = extract<55:48>(v6551)
  t560 = extract<47:40>(v6551)
  t561 = extract<39:32>(v6551)
  t562 = extract<31:24>(v6551)
  t563 = extract<23:16>(v6551)
  t564 = extract<15:8>(v6551)
  t565 = concat(v6608, v6609, v6610, v6611, v6612, v6613, v6614, v6615, v6589, v6590, v6591, v6592, v6593, v6594, v6595, v6596)
  t566 = concat(v6638, v6639, v6640, v6641, v6642, v6643, v6644, v6645, v6619, v6620, v6621, v6622, v6623, v6624, v6625, v6626)
  t567 = concat(v6679, v6680, v6681, v6682, v6683, v6684, v6685, v6686, v6668, v6669, v6670, v6671, v6672, v6673, v6674, v6675)
  t568 = concat(v6785, v6786, v6787, v6788, v6789, v6790, v6791, v6792, v6747, v6748, v6749, v6750, v6751, v6752, v6753, v6754)
  t569 = concat(v6975, v6976, v6977, v6978, v6979, v6980, v6981, v6982, v6964, v6965, v6966, v6967, v6968, v6969, v6970, v6971)
  t570 = concat(v6997, v6998, v6999, v7000, v7001, v7002, v7003, v7004, v6986, v6987, v6988, v6989, v6990, v6991, v6992, v6993)
  t571 = concat(v7038, v7039, v7040, v7041, v7042, v7043, v7044, v7045, v7019, v7020, v7021, v7022, v7023, v7024, v7025, v7026)
  t572 = concat(v7098, v7099, v7100, v7101, v7102, v7103, v7104, v7105, v7079, v7080, v7081, v7082, v7083, v7084, v7085, v7086)
  t573 = concat(v7128, v7129, v7130, v7131, v7132, v7133, v7134, v7135, v7109, v7110, v7111, v7112, v7113, v7114, v7115, v7116)
  t574 = concat(v7139, v7140, v7141, v7142, v7143, v7144, v7145, v7146, v7120, v7121, v7122, v7123, v7124, v7125, v7126, v7127)
  t575 = extract<63:56>(v8268)
  t576 = extract<55:48>(v8268)
  t577 = extract<47:40>(v8268)
  t578 = extract<39:32>(v8268)
  t579 = extract<31:24>(v8268)
  t580 = extract<23:16>(v8268)
  t581 = extract<15:8>(v8268)
  t582 = extract<63:56>(v8258)
  t583 = extract<55:48>(v8258)
  t584 = extract<47:40>(v8258)
  t585 = extract<39:32>(v8258)
  t586 = extract<31:24>(v8258)
  t587 = extract<23:16>(v8258)
  t588 = extract<15:8>(v8258)
  t589 = extract<63:56>(v8266)
  t590 = extract<55:48>(v8266)
  t591 = extract<47:40>(v8266)
  t592 = extract<39:32>(v8266)
  t593 = extract<31:24>(v8266)
  t594 = extract<23:16>(v8266)
  t595 = extract<15:8>(v8266)
  t596 = extract<63:56>(v8260)
  t597 = extract<55:48>(v8260)
  t598 = extract<47:40>(v8260)
  t599 = extract<39:32>(v8260)
  t600 = extract<31:24>(v8260)
  t601 = extract<23:16>(v8260)
  t602 = extract<15:8>(v8260)
  t603 = extract<63:56>(v8274)
  t604 = extract<55:48>(v8274)
  t605 = extract<47:40>(v8274)
  t606 = extract<39:32>(v8274)
  t607 = extract<31:24>(v8274)
  t608 = extract<23:16>(v8274)
  t609 = extract<15:8>(v8274)
  t610 = extract<63:56>(v8270)
  t611 = extract<55:48>(v8270)
  t612 = extract<47:40>(v8270)
  t613 = extract<39:32>(v8270)
  t614 = extract<31:24>(v8270)
  t615 = extract<23:16>(v8270)
  t616 = extract<15:8>(v8270)
  t617 = extract<63:56>(v8272)
  t618 = extract<55:48>(v8272)
  t619 = extract<47:40>(v8272)
  t620 = extract<39:32>(v8272)
  t621 = extract<31:24>(v8272)
  t622 = extract<23:16>(v8272)
  t623 = extract<15:8>(v8272)
  t624 = extract<63:56>(v8412)
  t625 = extract<55:48>(v8412)
  t626 = extract<47:40>(v8412)
  t627 = extract<39:32>(v8412)
  t628 = extract<31:24>(v8412)
  t629 = extract<23:16>(v8412)
  t630 = extract<15:8>(v8412)
  t631 = extract<63:56>(v8254)
  t632 = extract<55:48>(v8254)
  t633 = extract<47:40>(v8254)
  t634 = extract<39:32>(v8254)
  t635 = extract<31:24>(v8254)
  t636 = extract<23:16>(v8254)
  t637 = extract<15:8>(v8254)
  t638 = extract<63:56>(v8452)
  t639 = extract<55:48>(v8452)
  t640 = extract<47:40>(v8452)
  t641 = extract<39:32>(v8452)
  t642 = extract<31:24>(v8452)
  t643 = extract<23:16>(v8452)
  t644 = extract<15:8>(v8452)
  t645 = extract<63:56>(v8493)
  t646 = extract<55:48>(v8493)
  t647 = extract<47:40>(v8493)
  t648 = extract<39:32>(v8493)
  t649 = extract<31:24>(v8493)
  t650 = extract<23:16>(v8493)
  t651 = extract<15:8>(v8493)
  t652 = extract<63:56>(v8499)
  t653 = extract<55:48>(v8499)
  t654 = extract<47:40>(v8499)
  t655 = extract<39:32>(v8499)
  t656 = extract<31:24>(v8499)
  t657 = extract<23:16>(v8499)
  t658 = extract<15:8>(v8499)
  t659 = extract<63:56>(v8505)
  t660 = extract<55:48>(v8505)
  t661 = extract<47:40>(v8505)
  t662 = extract<39:32>(v8505)
  t663 = extract<31:24>(v8505)
  t664 = extract<23:16>(v8505)
  t665 = extract<15:8>(v8505)
  t666 = extract<63:56>(v8513)
  t667 = extract<55:48>(v8513)
  t668 = extract<47:40>(v8513)
  t669 = extract<39:32>(v8513)
  t670 = extract<31:24>(v8513)
  t671 = extract<23:16>(v8513)
  t672 = extract<15:8>(v8513)
  t673 = extract<63:56>(v8543)
  t674 = extract<55:48>(v8543)
  t675 = extract<47:40>(v8543)
  t676 = extract<39:32>(v8543)
  t677 = extract<31:24>(v8543)
  t678 = extract<23:16>(v8543)
  t679 = extract<15:8>(v8543)
  t680 = extract<63:56>(v8523)
  t681 = extract<55:48>(v8523)
  t682 = extract<47:40>(v8523)
  t683 = extract<39:32>(v8523)
  t684 = extract<31:24>(v8523)
  t685 = extract<23:16>(v8523)
  t686 = extract<15:8>(v8523)
  t687 = extract<63:56>(v8527)
  t688 = extract<55:48>(v8527)
  t689 = extract<47:40>(v8527)
  t690 = extract<39:32>(v8527)
  t691 = extract<31:24>(v8527)
  t692 = extract<23:16>(v8527)
  t693 = extract<15:8>(v8527)
  t694 = extract<63:56>(v8529)
  t695 = extract<55:48>(v8529)
  t696 = extract<47:40>(v8529)
  t697 = extract<39:32>(v8529)
  t698 = extract<31:24>(v8529)
  t699 = extract<23:16>(v8529)
  t700 = extract<15:8>(v8529)
  t701 = extract<63:56>(v8535)
  t702 = extract<55:48>(v8535)
  t703 = extract<47:40>(v8535)
  t704 = extract<39:32>(v8535)
  t705 = extract<31:24>(v8535)
  t706 = extract<23:16>(v8535)
  t707 = extract<15:8>(v8535)
  t708 = extract<63:56>(v8915)
  t709 = extract<55:48>(v8915)
  t710 = extract<47:40>(v8915)
  t711 = extract<39:32>(v8915)
  t712 = extract<31:24>(v8915)
  t713 = extract<23:16>(v8915)
  t714 = extract<15:8>(v8915)
  t715 = extract<63:56>(v8545)
  t716 = extract<55:48>(v8545)
  t717 = extract<47:40>(v8545)
  t718 = extract<39:32>(v8545)
  t719 = extract<31:24>(v8545)
  t720 = extract<23:16>(v8545)
  t721 = extract<15:8>(v8545)
  t722 = extract<63:56>(v8549)
  t723 = extract<55:48>(v8549)
  t724 = extract<47:40>(v8549)
  t725 = extract<39:32>(v8549)
  t726 = extract<31:24>(v8549)
  t727 = extract<23:16>(v8549)
  t728 = extract<15:8>(v8549)
  t729 = concat(v8606, v8607, v8608, v8609, v8610, v8611, v8612, v8613, v8587, v8588, v8589, v8590, v8591, v8592, v8593, v8594)
  t730 = concat(v8636, v8637, v8638, v8639, v8640, v8641, v8642, v8643, v8617, v8618, v8619, v8620, v8621, v8622, v8623, v8624)
  t731 = concat(v8677, v8678, v8679, v8680, v8681, v8682, v8683, v8684, v8666, v8667, v8668, v8669, v8670, v8671, v8672, v8673)
  t732 = concat(v8783, v8784, v8785, v8786, v8787, v8788, v8789, v8790, v8745, v8746, v8747, v8748, v8749, v8750, v8751, v8752)
  t733 = concat(v8973, v8974, v8975, v8976, v8977, v8978, v8979, v8980, v8962, v8963, v8964, v8965, v8966, v8967, v8968, v8969)
  t734 = concat(v8995, v8996, v8997, v8998, v8999, v9000, v9001, v9002, v8984, v8985, v8986, v8987, v8988, v8989, v8990, v8991)
  t735 = concat(v9036, v9037, v9038, v9039, v9040, v9041, v9042, v9043, v9017, v9018, v9019, v9020, v9021, v9022, v9023, v9024)
  t736 = concat(v9096, v9097, v9098, v9099, v9100, v9101, v9102, v9103, v9077, v9078, v9079, v9080, v9081, v9082, v9083, v9084)
  t737 = concat(v9126, v9127, v9128, v9129, v9130, v9131, v9132, v9133, v9107, v9108, v9109, v9110, v9111, v9112, v9113, v9114)
  t738 = concat(v9137, v9138, v9139, v9140, v9141, v9142, v9143, v9144, v9118, v9119, v9120, v9121, v9122, v9123, v9124, v9125)
  t739 = extract<63:56>(v10252)
  t740 = extract<55:48>(v10252)
  t741 = extract<47:40>(v10252)
  t742 = extract<39:32>(v10252)
  t743 = extract<31:24>(v10252)
  t744 = extract<23:16>(v10252)
  t745 = extract<15:8>(v10252)
  t746 = extract<63:56>(v10258)
  t747 = extract<55:48>(v10258)
  t748 = extract<47:40>(v10258)
  t749 = extract<39:32>(v10258)
  t750 = extract<31:24>(v10258)
  t751 = extract<23:16>(v10258)
  t752 = extract<15:8>(v10258)
  t753 = extract<63:56>(v10368)
  t754 = extract<55:48>(v10368)
  t755 = extract<47:40>(v10368)
  t756 = extract<39:32>(v10368)
  t757 = extract<31:24>(v10368)
  t758 = extract<23:16>(v10368)
  t759 = extract<15:8>(v10368)
  t760 = extract<63:56>(v10478)
  t761 = extract<55:48>(v10478)
  t762 = extract<47:40>(v10478)
  t763 = extract<39:32>(v10478)
  t764 = extract<31:24>(v10478)
  t765 = extract<23:16>(v10478)
  t766 = extract<15:8>(v10478)
  t767 = extract<63:56>(v10484)
  t768 = extract<55:48>(v10484)
  t769 = extract<47:40>(v10484)
  t770 = extract<39:32>(v10484)
  t771 = extract<31:24>(v10484)
  t772 = extract<23:16>(v10484)
  t773 = extract<15:8>(v10484)
  t774 = extract<63:56>(v10522)
  t775 = extract<55:48>(v10522)
  t776 = extract<47:40>(v10522)
  t777 = extract<39:32>(v10522)
  t778 = extract<31:24>(v10522)
  t779 = extract<23:16>(v10522)
  t780 = extract<15:8>(v10522)
  t781 = extract<63:56>(v10506)
  t782 = extract<55:48>(v10506)
  t783 = extract<47:40>(v10506)
  t784 = extract<39:32>(v10506)
  t785 = extract<31:24>(v10506)
  t786 = extract<23:16>(v10506)
  t787 = extract<15:8>(v10506)
  t788 = extract<63:56>(v10508)
  t789 = extract<55:48>(v10508)
  t790 = extract<47:40>(v10508)
  t791 = extract<39:32>(v10508)
  t792 = extract<31:24>(v10508)
  t793 = extract<23:16>(v10508)
  t794 = extract<15:8>(v10508)
  t795 = extract<63:56>(v10514)
  t796 = extract<55:48>(v10514)
  t797 = extract<47:40>(v10514)
  t798 = extract<39:32>(v10514)
  t799 = extract<31:24>(v10514)
  t800 = extract<23:16>(v10514)
  t801 = extract<15:8>(v10514)
  t802 = extract<63:56>(v10894)
  t803 = extract<55:48>(v10894)
  t804 = extract<47:40>(v10894)
  t805 = extract<39:32>(v10894)
  t806 = extract<31:24>(v10894)
  t807 = extract<23:16>(v10894)
  t808 = extract<15:8>(v10894)
  t809 = concat(v10615, v10616, v10617, v10618, v10619, v10620, v10621, v10622, v10596, v10597, v10598, v10599, v10600, v10601, v10602, v10603)
  t810 = concat(v10656, v10657, v10658, v10659, v10660, v10661, v10662, v10663, v10645, v10646, v10647, v10648, v10649, v10650, v10651, v10652)
  t811 = concat(v10974, v10975, v10976, v10977, v10978, v10979, v10980, v10981, v10963, v10964, v10965, v10966, v10967, v10968, v10969, v10970)
  t812 = concat(v11015, v11016, v11017, v11018, v11019, v11020, v11021, v11022, v10996, v10997, v10998, v10999, v11000, v11001, v11002, v11003)
  t813 = concat(v11075, v11076, v11077, v11078, v11079, v11080, v11081, v11082, v11056, v11057, v11058, v11059, v11060, v11061, v11062, v11063)
  t814 = extract<63:56>(v12256)
  t815 = extract<55:48>(v12256)
  t816 = extract<47:40>(v12256)
  t817 = extract<39:32>(v12256)
  t818 = extract<31:24>(v12256)
  t819 = extract<23:16>(v12256)
  t820 = extract<15:8>(v12256)
  t821 = extract<63:56>(v12244)
  t822 = extract<55:48>(v12244)
  t823 = extract<47:40>(v12244)
  t824 = extract<39:32>(v12244)
  t825 = extract<31:24>(v12244)
  t826 = extract<23:16>(v12244)
  t827 = extract<15:8>(v12244)
  t828 = extract<63:56>(v12254)
  t829 = extract<55:48>(v12254)
  t830 = extract<47:40>(v12254)
  t831 = extract<39:32>(v12254)
  t832 = extract<31:24>(v12254)
  t833 = extract<23:16>(v12254)
  t834 = extract<15:8>(v12254)
  t835 = extract<63:56>(v12258)
  t836 = extract<55:48>(v12258)
  t837 = extract<47:40>(v12258)
  t838 = extract<39:32>(v12258)
  t839 = extract<31:24>(v12258)
  t840 = extract<23:16>(v12258)
  t841 = extract<15:8>(v12258)
  t842 = extract<63:56>(v12260)
  t843 = extract<55:48>(v12260)
  t844 = extract<47:40>(v12260)
  t845 = extract<39:32>(v12260)
  t846 = extract<31:24>(v12260)
  t847 = extract<23:16>(v12260)
  t848 = extract<15:8>(v12260)
  t849 = extract<63:56>(v12408)
  t850 = extract<55:48>(v12408)
  t851 = extract<47:40>(v12408)
  t852 = extract<39:32>(v12408)
  t853 = extract<31:24>(v12408)
  t854 = extract<23:16>(v12408)
  t855 = extract<15:8>(v12408)
  t856 = extract<63:56>(v12240)
  t857 = extract<55:48>(v12240)
  t858 = extract<47:40>(v12240)
  t859 = extract<39:32>(v12240)
  t860 = extract<31:24>(v12240)
  t861 = extract<23:16>(v12240)
  t862 = extract<15:8>(v12240)
  t863 = extract<63:56>(v12516)
  t864 = extract<55:48>(v12516)
  t865 = extract<47:40>(v12516)
  t866 = extract<39:32>(v12516)
  t867 = extract<31:24>(v12516)
  t868 = extract<23:16>(v12516)
  t869 = extract<15:8>(v12516)
  t870 = extract<63:56>(v12546)
  t871 = extract<55:48>(v12546)
  t872 = extract<47:40>(v12546)
  t873 = extract<39:32>(v12546)
  t874 = extract<31:24>(v12546)
  t875 = extract<23:16>(v12546)
  t876 = extract<15:8>(v12546)
  t877 = extract<63:56>(v12532)
  t878 = extract<55:48>(v12532)
  t879 = extract<47:40>(v12532)
  t880 = extract<39:32>(v12532)
  t881 = extract<31:24>(v12532)
  t882 = extract<23:16>(v12532)
  t883 = extract<15:8>(v12532)
  t884 = extract<63:56>(v12508)
  t885 = extract<55:48>(v12508)
  t886 = extract<47:40>(v12508)
  t887 = extract<39:32>(v12508)
  t888 = extract<31:24>(v12508)
  t889 = extract<23:16>(v12508)
  t890 = extract<15:8>(v12508)
  t891 = extract<63:56>(v12620)
  t892 = extract<55:48>(v12620)
  t893 = extract<47:40>(v12620)
  t894 = extract<39:32>(v12620)
  t895 = extract<31:24>(v12620)
  t896 = extract<23:16>(v12620)
  t897 = extract<15:8>(v12620)
  t898 = extract<63:56>(v12666)
  t899 = extract<55:48>(v12666)
  t900 = extract<47:40>(v12666)
  t901 = extract<39:32>(v12666)
  t902 = extract<31:24>(v12666)
  t903 = extract<23:16>(v12666)
  t904 = extract<15:8>(v12666)
  t905 = extract<63:56>(v12890)
  t906 = extract<55:48>(v12890)
  t907 = extract<47:40>(v12890)
  t908 = extract<39:32>(v12890)
  t909 = extract<31:24>(v12890)
  t910 = extract<23:16>(v12890)
  t911 = extract<15:8>(v12890)
  t912 = extract<63:56>(v12854)
  t913 = extract<55:48>(v12854)
  t914 = extract<47:40>(v12854)
  t915 = extract<39:32>(v12854)
  t916 = extract<31:24>(v12854)
  t917 = extract<23:16>(v12854)
  t918 = extract<15:8>(v12854)
  t919 = extract<63:56>(v12927)
  t920 = extract<55:48>(v12927)
  t921 = extract<47:40>(v12927)
  t922 = extract<39:32>(v12927)
  t923 = extract<31:24>(v12927)
  t924 = extract<23:16>(v12927)
  t925 = extract<15:8>(v12927)
  t926 = extract<63:56>(v12936)
  t927 = extract<55:48>(v12936)
  t928 = extract<47:40>(v12936)
  t929 = extract<39:32>(v12936)
  t930 = extract<31:24>(v12936)
  t931 = extract<23:16>(v12936)
  t932 = extract<15:8>(v12936)
  t933 = extract<31:0>(v13195)
  t934 = extract<31:0>(v13218)
  t935 = extract<31:0>(v13294)
  t936 = extract<63:56>(v13322)
  t937 = extract<55:48>(v13322)
  t938 = extract<47:40>(v13322)
  t939 = extract<39:32>(v13322)
  t940 = extract<31:24>(v13322)
  t941 = extract<23:16>(v13322)
  t942 = extract<15:8>(v13322)
  t943 = extract<63:56>((v13322 + v13389))
  t944 = extract<55:48>((v13322 + v13389))
  t945 = extract<47:40>((v13322 + v13389))
  t946 = extract<39:32>((v13322 + v13389))
  t947 = extract<31:24>((v13322 + v13389))
  t948 = extract<23:16>((v13322 + v13389))
  t949 = extract<15:8>((v13322 + v13389))
  t950 = (v13322 + v13389)
  t951 = extract<31:0>(v13449)
  t952 = (v13516 - v13495)
  t953 = extract<95:64>((zext<?>(v13529) * zext<?>(v13495)))
  t954 = (extract<31:0>(v13554) * 0xfed9bbf4)
  t955 = (v13614 ^ 0x15c88100)
  t956 = extract<63:56>(v13566)
  t957 = extract<55:48>(v13566)
  t958 = extract<47:40>(v13566)
  t959 = extract<39:32>(v13566)
  t960 = extract<31:24>(v13566)
  t961 = extract<23:16>(v13566)
  t962 = extract<15:8>(v13566)
  t963 = extract<63:56>(v13563)
  t964 = extract<55:48>(v13563)
  t965 = extract<47:40>(v13563)
  t966 = extract<39:32>(v13563)
  t967 = extract<31:24>(v13563)
  t968 = extract<23:16>(v13563)
  t969 = extract<15:8>(v13563)
  t970 = extract<63:56>(v13659)
  t971 = extract<55:48>(v13659)
  t972 = extract<47:40>(v13659)
  t973 = extract<39:32>(v13659)
  t974 = extract<31:24>(v13659)
  t975 = extract<23:16>(v13659)
  t976 = extract<15:8>(v13659)
  t977 = extract<63:56>(v13653)
  t978 = extract<55:48>(v13653)
  t979 = extract<47:40>(v13653)
  t980 = extract<39:32>(v13653)
  t981 = extract<31:24>(v13653)
  t982 = extract<23:16>(v13653)
  t983 = extract<15:8>(v13653)
  t984 = (v13743 - v13814)
  t985 = extract<63:56>(v13865)
  t986 = extract<55:48>(v13865)
  t987 = extract<47:40>(v13865)
  t988 = extract<39:32>(v13865)
  t989 = extract<31:24>(v13865)
  t990 = extract<23:16>(v13865)
  t991 = extract<15:8>(v13865)
  t992 = extract<63:56>(v13858)
  t993 = extract<55:48>(v13858)
  t994 = extract<47:40>(v13858)
  t995 = extract<39:32>(v13858)
  t996 = extract<31:24>(v13858)
  t997 = extract<23:16>(v13858)
  t998 = extract<15:8>(v13858)
  t999 = extract<63:56>(v14029)
  t1000 = extract<55:48>(v14029)
  t1001 = extract<47:40>(v14029)
  t1002 = extract<39:32>(v14029)
  t1003 = extract<31:24>(v14029)
  t1004 = extract<23:16>(v14029)
  t1005 = extract<15:8>(v14029)
  t1006 = extract<63:56>(v14079)
  t1007 = extract<55:48>(v14079)
  t1008 = extract<47:40>(v14079)
  t1009 = extract<39:32>(v14079)
  t1010 = extract<31:24>(v14079)
  t1011 = extract<23:16>(v14079)
  t1012 = extract<15:8>(v14079)
  t1013 = (v14284 & v14269)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142940983: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1415229b1: mov rbp, rsp
    rbp = v2770;

    // 0x1415229bb: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x1415229c7: mov rbx, qword ptr [r12 + 0xf0]
    rbx = v2406;

    // 0x1415229cf: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x141522a2d: imul rdx, r8
    rdx = v2898;

    // 0x141522a78: mov r9, rbx
    r9 = v2805;

    // 0x141522a7b: xor r9, rsi
    r9 = v2994;

    // 0x141522a82: mov rcx, r9
    rcx = v3005;

    // 0x141522a89: mov rax, r9
    rax = v3005;

    // 0x141522a9d: mov r11, rbx
    r11 = v2805;

    // 0x141522aa0: xor r11, r10
    r11 = v3034;

    // 0x141522aa7: mov rcx, r11
    rcx = v3045;

    // 0x141522aae: mov r14, r11
    r14 = v3045;

    // 0x141522afa: mov r10, rbx
    r10 = v2805;

    // 0x141522afd: xor r10, r9
    r10 = v3163;

    // 0x141522b04: mov rcx, r10
    rcx = v3174;

    // 0x141522b0b: mov r11, r10
    r11 = v3174;

    // 0x141522b4c: mov r10, rbx
    r10 = v2805;

    // 0x141522b4f: xor r10, r9
    r10 = v3270;

    // 0x141522b56: mov rcx, r10
    rcx = v3281;

    // 0x141522b5d: mov r11, r10
    r11 = v3281;

    // 0x141522b9e: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x141522bb0: mov r10, rax
    r10 = v3391;

    // 0x141522bb3: xor r10, r9
    r10 = t1;

    // 0x141522bb6: imul r10, r9
    r10 = t2;

    // 0x141522bba: mov rcx, r10
    rcx = v3404;

    // 0x141522bbd: shr rcx, 0x3c
    rcx = t3;

    // 0x141522bc1: mov rsi, r10
    rsi = v3404;

    // 0x141522bc4: shr rsi, 0x20
    rsi = t4;

    // 0x141522bc8: shr rsi, cl
    rsi = t5;

    // 0x141522bd5: mov r14, rax
    r14 = v3391;

    // 0x141522bd8: xor r14, r11
    r14 = t6;

    // 0x141522bdb: imul r14, r11
    r14 = t7;

    // 0x141522bdf: mov rcx, r14
    rcx = v3444;

    // 0x141522be2: shr rcx, 0x3c
    rcx = t8;

    // 0x141522be6: mov r15, r14
    r15 = v3444;

    // 0x141522be9: shr r15, 0x20
    r15 = t9;

    // 0x141522bed: shr r15, cl
    r15 = t10;

    // 0x141522bf0: xor rsi, r10
    rsi = t11;

    // 0x141522bf3: imul rsi, r9
    rsi = t12;

    // 0x141522bf7: xor r15, r14
    r15 = t13;

    // 0x141522bfa: imul r15, r11
    r15 = t14;

    // 0x141522bfe: xor r15, rsi
    r15 = t15;

    // 0x141522c0b: xor r10, r15
    r10 = t16;

    // 0x141522c1c: mov r11, rax
    r11 = v3391;

    // 0x141522c1f: xor r11, r9
    r11 = t17;

    // 0x141522c22: imul r11, r9
    r11 = t18;

    // 0x141522c26: mov rcx, r11
    rcx = v3533;

    // 0x141522c29: shr rcx, 0x3c
    rcx = t19;

    // 0x141522c2d: mov r14, r11
    r14 = v3533;

    // 0x141522c30: shr r14, 0x20
    r14 = t20;

    // 0x141522c34: shr r14, cl
    r14 = t21;

    // 0x141522c37: xor r14, r11
    r14 = t22;

    // 0x141522c3a: imul r14, r9
    r14 = t23;

    // 0x141522c3e: xor r14, rsi
    r14 = t24;

    // 0x141522c4f: xor rcx, r14
    rcx = t25;

    // 0x141522c55: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2967;

    // 0x141522c5c: or rcx, r10
    rcx = t26;

    // 0x141522c5f: sete r10b
    r10 = t27;

    // 0x141522c6d: xor rax, r11
    rax = t28;

    // 0x141522c70: imul rax, r11
    rax = t29;

    // 0x141522c74: mov rcx, rax
    rcx = v3629;

    // 0x141522c77: shr rcx, 0x3c
    rcx = t30;

    // 0x141522c7b: mov r15, rax
    r15 = v3629;

    // 0x141522c7e: shr r15, 0x20
    r15 = t31;

    // 0x141522c82: shr r15, cl
    r15 = t32;

    // 0x141522c85: xor r15, rax
    r15 = t33;

    // 0x141522c88: imul r15, r11
    r15 = t34;

    // 0x141522c8c: and r10b, dl
    r10 = t35;

    // 0x141522c8f: xor r15, rsi
    r15 = t36;

    // 0x141522ca4: sete sil
    rsi = t37;

    // 0x141522cbf: mov r11, rbx
    r11 = v2805;

    // 0x141522cc2: xor r11, r10
    r11 = v3717;

    // 0x141522cc9: mov rcx, r11
    rcx = v3728;

    // 0x141522cd0: mov rdx, r11
    rdx = v3728;

    // 0x141522ce4: mov r15, rbx
    r15 = v2805;

    // 0x141522ce7: xor r15, r14
    r15 = v3757;

    // 0x141522cee: mov rcx, r15
    rcx = v3768;

    // 0x141522cf5: mov r8, r12
    r8 = v2673;

    // 0x141522cf8: mov r12, r15
    r12 = v3768;

    // 0x141522d2a: mov r14, rbx
    r14 = v2805;

    // 0x141522d2d: xor r14, r10
    r14 = v3837;

    // 0x141522d34: mov rcx, r14
    rcx = v3848;

    // 0x141522d3b: mov r15, r14
    r15 = v3848;

    // 0x141522d63: mov al, byte ptr [rbp - 1]
    rax = t38;

    // 0x141522d7a: mov r15, rbx
    r15 = v2805;

    // 0x141522d7d: xor r15, r14
    r15 = v3935;

    // 0x141522d84: mov rcx, r15
    rcx = v3946;

    // 0x141522d8b: mov r12, r15
    r12 = v3946;

    // 0x141522d9f: mov r15d, eax
    r15 = t39;

    // 0x141522dc3: mov rcx, r14
    rcx = v4019;

    // 0x141522dd5: mov r14, rax
    r14 = v4041;

    // 0x141522dd8: mov r10, rax
    r10 = v4041;

    // 0x141522de2: or r14, r9
    r14 = v4039;

    // 0x141522de5: mov r11, r9
    r11 = v4039;

    // 0x141522de8: or rcx, rsi
    rcx = v3699;

    // 0x141522deb: or r14, qword ptr [rbp - 0x40]
    r14 = v3373;

    // 0x141522def: or r14, rcx
    r14 = v4067;

    // 0x141522df9: mov rax, r14
    rax = v4081;

    // 0x141522dfc: mov r14, qword ptr [rbp - 0xb0]
    r14 = v3109;

    // 0x141522e03: or rax, r14
    rax = v4101;

    // 0x141522e17: imul r9, rax
    r9 = v4121;

    // 0x141522e28: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2835;

    // 0x141522e2c: or rsi, r11
    rsi = v4065;

    // 0x141522e2f: mov rdx, r11
    rdx = v4065;

    // 0x141522e32: or rsi, r10
    rsi = v4045;

    // 0x141522e35: or rsi, qword ptr [rbp - 0x18]
    rsi = v3248;

    // 0x141522e3d: or rsi, qword ptr [rbp - 0x38]
    rsi = v4162;

    // 0x141522e41: imul rax, qword ptr [r8 + 0x50]
    rax = v2054;

    // 0x141522e4d: or rsi, rcx
    rsi = v4169;

    // 0x141522e5e: imul rcx, rsi
    rcx = v4209;

    // 0x141522e6f: mov rcx, r8
    rcx = v3781;

    // 0x141522e79: imul rax, qword ptr [r8 + 0x158]
    rax = v2059;

    // 0x141522e85: mov rax, qword ptr [r8]
    rax = v2710;

    // 0x141522e8c: mov rax, qword ptr [r8 + 0x30]
    rax = v2050;

    // 0x141522e97: mov r8, qword ptr [r8 + 0xc0]
    r8 = v2390;

    // 0x141522ea5: mov r10, qword ptr [rcx + 0x100]
    r10 = v2055;

    // 0x141522eb0: mov rax, qword ptr [rcx + 0x170]
    rax = v2049;

    // 0x141522ebe: mov r9, qword ptr [rcx + 8]
    r9 = v2048;

    // 0x141522f09: imul rcx, r10
    rcx = t40;

    // 0x141522f11: add r9, rcx
    r9 = t41;

    // 0x141522f1b: mov r12, qword ptr [rbp - 0x48]
    r12 = v2865;

    // 0x141522f1f: imul rsi, r12
    rsi = v4359;

    // 0x141522f33: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2869;

    // 0x141522f37: mov r9, rdi
    r9 = v4428;

    // 0x141522f52: mov r11, qword ptr [rbp - 0x58]
    r11 = v2792;

    // 0x141522f5c: add rax, r10
    rax = v4472;

    // 0x141522f89: imul r10, r12
    r10 = v4516;

    // 0x141522fd5: imul rsi, rcx
    rsi = v4597;

    // 0x141522fe9: mov r12, rbx
    r12 = v2805;

    // 0x141522fec: mov r8, rbx
    r8 = v2805;

    // 0x141522fef: xor r8, rdi
    r8 = v4634;

    // 0x141522ff6: mov rcx, r8
    rcx = v4647;

    // 0x141522ffd: mov rsi, r8
    rsi = v4647;

    // 0x141523014: mov r10, rbx
    r10 = v2805;

    // 0x141523017: xor r10, r9
    r10 = v4683;

    // 0x14152301e: mov rcx, r10
    rcx = v4694;

    // 0x141523025: mov r8, r10
    r8 = v4694;

    // 0x141523047: mov r10, rbx
    r10 = v2805;

    // 0x14152304a: xor r10, r9
    r10 = v4745;

    // 0x141523051: mov rcx, r10
    rcx = v4756;

    // 0x141523058: mov r11, r10
    r11 = v4756;

    // 0x141523090: mov r10, rbx
    r10 = v2805;

    // 0x141523093: xor r10, r8
    r10 = v4822;

    // 0x14152309a: mov rcx, r10
    rcx = v4833;

    // 0x1415230a1: mov r11, r10
    r11 = v4833;

    // 0x1415230d6: mov r10, rbx
    r10 = v2805;

    // 0x1415230d9: xor r10, r9
    r10 = v4905;

    // 0x1415230e0: mov rcx, r10
    rcx = v4916;

    // 0x1415230e7: mov r11, r10
    r11 = v4916;

    // 0x141523127: mov rsi, rbx
    rsi = v2805;

    // 0x14152312a: xor rsi, rax
    rsi = v4986;

    // 0x141523131: mov rcx, rsi
    rcx = v4997;

    // 0x141523138: mov rbx, rsi
    rbx = v4997;

    // 0x141523162: sub rax, rdi
    rax = v5066;

    // 0x141523165: imul rax, r14
    rax = v5068;

    // 0x141523169: mov r10, r14
    r10 = v4101;

    // 0x14152316c: add rax, rdi
    rax = v5076;

    // 0x14152317c: mov r15, rdx
    r15 = v4146;

    // 0x14152318a: add rcx, rbx
    rcx = v5044;

    // 0x141523191: mov rcx, rbx
    rcx = v5044;

    // 0x1415231be: add rsi, qword ptr [rbp - 0x10]
    rsi = t42;

    // 0x1415231c2: mov r13, qword ptr [rbp - 0x40]
    r13 = v3373;

    // 0x1415231ca: imul rsi, r14
    rsi = v5175;

    // 0x1415231e6: add rcx, rdi
    rcx = v5199;

    // 0x1415231e9: imul rcx, r14
    rcx = v5201;

    // 0x1415231ed: mov rdx, rcx
    rdx = v5209;

    // 0x1415231f4: mov r14, qword ptr [rbp - 0x18]
    r14 = v4292;

    // 0x1415231f8: imul r10, r14
    r10 = v5226;

    // 0x141523206: imul r8, r14
    r8 = t43;

    // 0x141523218: imul r10, rcx
    r10 = t44;

    // 0x14152321c: add r8, r10
    r8 = t45;

    // 0x14152323b: mov r9, qword ptr [rbp - 0x70]
    r9 = v3391;

    // 0x141523251: add rcx, r9
    rcx = v5300;

    // 0x141523258: sub r11, r9
    r11 = t46;

    // 0x141523269: xor r9, r11
    r9 = t47;

    // 0x14152326c: imul r9, r11
    r9 = t48;

    // 0x141523270: mov rcx, r9
    rcx = v5359;

    // 0x141523273: shr rcx, 0x3c
    rcx = t49;

    // 0x141523277: mov rdx, r9
    rdx = v5359;

    // 0x14152327a: shr rdx, 0x20
    rdx = t50;

    // 0x14152327e: shr rdx, cl
    rdx = t51;

    // 0x141523281: add rbx, rax
    rbx = v5082;

    // 0x141523284: xor rdx, r9
    rdx = t52;

    // 0x141523287: imul rdx, r11
    rdx = t53;

    // 0x14152328b: xor rdx, qword ptr [rbp - 0x78]
    rdx = t54;

    // 0x141523299: imul rax, qword ptr [rbp - 0x28]
    rax = v5414;

    // 0x1415232b3: mov r9, r12
    r9 = v4636;

    // 0x1415232c7: mov r15, rdx
    r15 = v5407;

    // 0x1415232ca: sub r15, rbx
    r15 = t55;

    // 0x1415232cd: sub r15, r11
    r15 = v5463;

    // 0x1415232da: xor r9, r12
    r9 = v5479;

    // 0x1415232e1: mov rcx, r9
    rcx = v5488;

    // 0x1415232e8: mov rax, r9
    rax = v5488;

    // 0x1415232fc: add rcx, r15
    rcx = t56;

    // 0x14152330a: mov r12, qword ptr [rbp - 0xc8]
    r12 = v3699;

    // 0x141523319: add r9, rbx
    r9 = v5388;

    // 0x14152331c: mov r15, rax
    r15 = v5538;

    // 0x141523322: sub r15, r11
    r15 = v5563;

    // 0x141523325: sub r15, rcx
    r15 = v5571;

    // 0x14152333d: sub r15, rcx
    r15 = v5579;

    // 0x141523351: add r9, rcx
    r9 = v5619;

    // 0x141523369: add rbx, r11
    rbx = v5637;

    // 0x141523370: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4391;

    // 0x141523377: sub rcx, rsi
    rcx = t57;

    // 0x14152338f: imul r9, r14
    r9 = t58;

    // 0x141523397: add rsi, r9
    rsi = t59;

    // 0x14152339a: add rcx, rsi
    rcx = v5706;

    // 0x14152339d: mov r11, qword ptr [rbp - 0x88]
    r11 = v3781;

    // 0x1415233b9: mov r9, qword ptr [rbp - 0xc0]
    r9 = v4266;

    // 0x1415233c0: sub r9, rcx
    r9 = t60;

    // 0x1415233cd: add rsi, r9
    rsi = t61;

    // 0x1415233dd: imul rsi, qword ptr [rbp - 0xa0]
    rsi = v5767;

    // 0x1415233e5: add r9, rsi
    r9 = t62;

    // 0x1415233ec: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4176;

    // 0x1415233f7: mov r14, qword ptr [rbp - 0x30]
    r14 = v5117;

    // 0x1415233fb: sub rdx, r14
    rdx = t63;

    // 0x141523408: add rbx, rdx
    rbx = t64;

    // 0x14152340b: mov rsi, r12
    rsi = v5545;

    // 0x141523412: sub rdi, qword ptr [rbp - 0x10]
    rdi = v5267;

    // 0x141523423: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4146;

    // 0x141523432: sub rdi, rdx
    rdi = v5847;

    // 0x141523446: or rsi, rcx
    rsi = v5865;

    // 0x141523461: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5228;

    // 0x141523465: imul rdx, r9
    rdx = t65;

    // 0x14152346d: mov r11, qword ptr [rbp - 0x18]
    r11 = v4292;

    // 0x141523471: imul r9, r11
    r9 = t66;

    // 0x14152347f: imul rdx, r11
    rdx = t67;

    // 0x141523483: sub r10, r8
    r10 = v5251;

    // 0x141523486: add r9, r10
    r9 = t68;

    // 0x14152348d: add rdx, r10
    rdx = t69;

    // 0x14152349d: sub r13, rbx
    r13 = v5985;

    // 0x1415234a0: mov r12, qword ptr [rbp - 0x90]
    r12 = v4041;

    // 0x1415234ae: sub rax, rbx
    rax = v6007;

    // 0x1415234b1: sub rax, r13
    rax = v6015;

    // 0x1415234c1: sub rdi, r15
    rdi = v5882;

    // 0x1415234d5: sub rdi, r10
    rdi = v6041;

    // 0x1415234e5: mov r9, qword ptr [rbp - 0x48]
    r9 = v5331;

    // 0x1415234e9: add r9, rcx
    r9 = v6081;

    // 0x1415234f0: mov rax, qword ptr [rbp - 0x18]
    rax = v5956;

    // 0x1415234f8: sub rdx, rsi
    rdx = v5975;

    // 0x1415234ff: sub rax, rsi
    rax = v6095;

    // 0x141523502: sub rax, rdx
    rax = v6113;

    // 0x141523505: mov rdi, qword ptr [rbp - 0x98]
    rdi = v4019;

    // 0x141523518: or rdi, r12
    rdi = v6001;

    // 0x14152351b: mov r12, qword ptr [rbp - 0x40]
    r12 = v5312;

    // 0x14152351f: add r12, r9
    r12 = v6150;

    // 0x141523522: sub rcx, r9
    rcx = v5913;

    // 0x141523529: add rcx, r12
    rcx = v6152;

    // 0x14152352c: mov r12, qword ptr [rbp - 0x88]
    r12 = v3781;

    // 0x14152353b: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5430;

    // 0x141523547: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5921;

    // 0x14152354b: add rcx, qword ptr [rbp - 0x60]
    rcx = t70;

    // 0x14152354f: add r8, rcx
    r8 = v6208;

    // 0x141523552: add r8, rsi
    r8 = v6216;

    // 0x141523555: add r8, rdx
    r8 = v6224;

    // 0x141523558: add r8, rax
    r8 = v6232;

    // 0x141523563: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4238;

    // 0x14152357d: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v4305;

    // 0x141523584: sub rsi, rcx
    rsi = t71;

    // 0x141523591: add rdx, rsi
    rdx = t72;

    // 0x141523594: imul rdx, qword ptr [rbp - 0xa0]
    rdx = v6293;

    // 0x1415235a9: add rsi, rdx
    rsi = t73;

    // 0x1415235b4: mov rax, qword ptr [rbp - 0x30]
    rax = v5117;

    // 0x1415235bc: add rax, rbx
    rax = v6336;

    // 0x1415235bf: add rax, r13
    rax = v6344;

    // 0x1415235cf: add rcx, r11
    rcx = v6362;

    // 0x1415235e9: add rcx, qword ptr [rbp - 0xe0]
    rcx = v4279;

    // 0x1415235f4: add rcx, qword ptr [rbp - 0x10]
    rcx = v6403;

    // 0x1415235f8: add rcx, qword ptr [rbp - 0x70]
    rcx = v6411;

    // 0x1415235fc: add rcx, r15
    rcx = v6419;

    // 0x1415235ff: add rcx, r10
    rcx = v6427;

    // 0x141523602: add rcx, r14
    rcx = v6435;

    // 0x14152361d: pop rbp
    rbp = v2057;

    // 0x14048ac07: mov rsp, r12
    rsp = v6180;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5714;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5789;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v5808;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6172;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6193;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6240;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6259;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6315;

    // 0x14038d2f8: pop rax
    rax = v6527;

    // 0x14038d313: pop rax
    rax = v6795;

    // 0x14038d3d5: pop rbx
    rbx = v6545;

    // 0x14038d3d6: pop rax
    rax = v6842;

    // 0x142b446a1: mov rax, qword ptr [r12 + 0xb8]
    rax = v6904;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v7220;

    // 0x14038efcd: mov rsp, r12
    rsp = v7187;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t74;
    zmm0 = t75;
    zmm0 = t76;
    zmm0 = t77;
    zmm0 = t78;
    zmm0 = t79;
    zmm0 = t80;
    zmm0 = t81;
    zmm0 = t82;
    zmm0 = t83;

    // 0x14038f004: mov r12, rsp
    r12 = v7260;

    // 0x142368e89: mov rcx, qword ptr [r12]
    rcx = v6495;

    // 0x142368e92: mov rsi, qword ptr [r12 + 0x48]
    rsi = v6507;

    // 0x142368e97: mov rdi, qword ptr [r12 + 0x80]
    rdi = v6515;

    // 0x142368eaf: mov r9, qword ptr [r12 + 0xf0]
    r9 = v6529;

    // 0x142368eb7: mov r10, qword ptr [r12 + 0xf8]
    r10 = v6531;

    // 0x142368ebf: mov r11, qword ptr [r12 + 0x118]
    r11 = v6537;

    // 0x142368ec7: mov rbx, qword ptr [r12 + 0x148]
    rbx = v6917;

    // 0x142368ecf: mov r14, qword ptr [r12 + 0x150]
    r14 = v6547;

    // 0x142368f22: xor rsi, rcx
    rsi = t84;

    // 0x142368f2f: and rdi, rsi
    rdi = t85;

    // 0x142368f43: shr rsi, 0x2a
    rsi = t86;

    // 0x1403a16e5: mov rsp, r12
    rsp = v8235;

    // 0x14038d3d8: mov rcx, qword ptr [rsp + 8]
    rcx = v8412;

    // 0x14038d3e8: mov r8, qword ptr [rsp + 0x30]
    r8 = v6501;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = v8254;

    // 0x14038d40d: mov rsi, qword ptr [rsp + 0x88]
    rsi = v6515;

    // 0x14038d437: mov r9, qword ptr [rsp + 0xe8]
    r9 = v6525;

    // 0x14038d43f: mov rax, qword ptr [rsp + 0xf0]
    rax = v8364;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = v6529;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v6531;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v6537;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v6917;

    // 0x14038d491: mov rdi, qword ptr [rsp + 0x158]
    rdi = v6547;

    // 0x14038d4a1: mov rdx, qword ptr [rsp + 0x170]
    rdx = v8452;

    // 0x14038d2f8: pop rax
    rax = v8525;

    // 0x14038d313: pop rax
    rax = v8793;

    // 0x14038d3d5: pop rbx
    rbx = v8543;

    // 0x14038d3d6: pop rax
    rax = v8840;

    // 0x141f44a01: mov rax, qword ptr [r12 + 0xb8]
    rax = v8902;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v9218;

    // 0x14038efcd: mov rsp, r12
    rsp = v9185;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t87;
    zmm0 = t88;
    zmm0 = t89;
    zmm0 = t90;
    zmm0 = t91;
    zmm0 = t92;
    zmm0 = t93;
    zmm0 = t94;
    zmm0 = t95;
    zmm0 = t96;

    // 0x14038f004: mov r12, rsp
    r12 = v9258;

    // 0x140063504: mov rcx, qword ptr [r12 + 0x80]
    rcx = v8513;

    // 0x14006351c: mov rsi, qword ptr [r12 + 0x150]
    rsi = v8545;

    // 0x140063524: mov rdi, qword ptr [r12 + 0x168]
    rdi = v8549;

    // 0x14006352c: shl rdi, 0x2a
    rdi = t97;

    // 0x140063530: or rdi, qword ptr [r12]
    rdi = t98;

    // 0x140063577: xor r9, rdi
    r9 = t99;

    // 0x140394d5d: mov rsp, r12
    rsp = v10233;

    // 0x14038d3e8: mov r8, qword ptr [rsp + 0x30]
    r8 = v10368;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = v8505;

    // 0x14038d40d: mov rsi, qword ptr [rsp + 0x88]
    rsi = v10322;

    // 0x14038d437: mov r9, qword ptr [rsp + 0xe8]
    r9 = v10324;

    // 0x14038d43f: mov rax, qword ptr [rsp + 0xf0]
    rax = v10408;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = v8527;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v8529;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v8535;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v8915;

    // 0x14038d491: mov rdi, qword ptr [rsp + 0x158]
    rdi = v10298;

    // 0x14038d4a1: mov rdx, qword ptr [rsp + 0x170]
    rdx = v10322;

    // 0x14038d2f8: pop rax
    rax = v10504;

    // 0x14038d313: pop rax
    rax = v10772;

    // 0x14038d3d5: pop rbx
    rbx = v10522;

    // 0x14038d3d6: pop rax
    rax = v10819;

    // 0x1400df799: mov rax, qword ptr [r12 + 0xb8]
    rax = v10881;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v11197;

    // 0x14038efcd: mov rsp, r12
    rsp = v11164;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t100;
    zmm0 = t101;
    zmm0 = t102;
    zmm0 = t103;
    zmm0 = t104;

    // 0x14038f004: mov r12, rsp
    r12 = v11237;

    // 0x1417c318e: mov rdx, qword ptr [r12 + 0x28]
    rdx = v10478;

    // 0x1417c3198: mov rdi, qword ptr [r12 + 0x48]
    rdi = v10484;

    // 0x1417c31bd: mov r10, qword ptr [r12 + 0xf0]
    r10 = v10506;

    // 0x1417c31c5: mov r11, qword ptr [r12 + 0xf8]
    r11 = v10508;

    // 0x1417c31cd: mov r14, qword ptr [r12 + 0x118]
    r14 = v10514;

    // 0x1417c31d5: mov r15, qword ptr [r12 + 0x148]
    r15 = v10894;

    // 0x1417c3243: xor rdi, rdx
    rdi = t105;

    // 0x1417c3275: pop rbp
    rbp = v10514;

    // 0x14044baf9: mov rsp, r12
    rsp = v12207;

    // 0x14038d3d8: mov rcx, qword ptr [rsp + 8]
    rcx = v12408;

    // 0x14038d3dd: movups xmm2, xmmword ptr [rsp + 0x10]
    zmm2 = 0x0;

    // 0x14038d3e2: movups xmm12, xmmword ptr [rsp + 0x20]
    zmm12 = 0x0;

    // 0x14038d3e8: mov r8, qword ptr [rsp + 0x30]
    r8 = v10478;

    // 0x14038d3ed: movups xmm9, xmmword ptr [rsp + 0x38]
    zmm9 = 0x0;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = v10484;

    // 0x14038d3fd: movups xmm3, xmmword ptr [rsp + 0x58]
    zmm3 = 0x0;

    // 0x14038d402: movups xmm8, xmmword ptr [rsp + 0x68]
    zmm8 = 0x0;

    // 0x14038d408: movups xmm5, xmmword ptr [rsp + 0x78]
    zmm5 = 0x0;

    // 0x14038d40d: mov rsi, qword ptr [rsp + 0x88]
    rsi = v12240;

    // 0x14038d415: movups xmm15, xmmword ptr [rsp + 0x98]
    zmm15 = 0x0;

    // 0x14038d41e: movups xmm7, xmmword ptr [rsp + 0xb0]
    zmm7 = 0x0;

    // 0x14038d426: movups xmm14, xmmword ptr [rsp + 0xc8]
    zmm14 = 0x0;

    // 0x14038d42f: movups xmm6, xmmword ptr [rsp + 0xd8]
    zmm6 = 0x0;

    // 0x14038d43f: mov rax, qword ptr [rsp + 0xf0]
    rax = v12369;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = v10506;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v10508;

    // 0x14038d45f: movups xmm11, xmmword ptr [rsp + 0x110]
    zmm11 = 0x0;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v12238;

    // 0x14038d478: movups xmm4, xmmword ptr [rsp + 0x130]
    zmm4 = 0x0;

    // 0x14038d480: movups xmm10, xmmword ptr [rsp + 0x140]
    zmm10 = 0x0;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v10894;

    // 0x14038d499: movups xmm0, xmmword ptr [rsp + 0x160]
    zmm0 = 0x0;

    // 0x14038d4a9: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x14038d4b1: movups xmm13, xmmword ptr [rsp + 0x188]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v12552;

    // 0x1401b0888: mov rdi, rcx
    rdi = v12496;

    // 0x1401b0895: mov rdx, rcx
    rdx = v12496;

    // 0x1401b0898: imul rdx, rax
    rdx = t106;

    // 0x1401b089c: mov rbx, rdx
    rbx = v12626;

    // 0x1401b089f: shr rbx, 0x20
    rbx = t107;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v12626;

    // 0x1401b08a6: shr rcx, 0x3c
    rcx = t108;

    // 0x1401b08aa: shr rbx, cl
    rbx = t109;

    // 0x1401b08ad: xor rbx, rdx
    rbx = t110;

    // 0x1401b08b0: imul rbx, rax
    rbx = t111;

    // 0x1401b08b4: xor rbx, rdi
    rbx = t112;

    // 0x1401b08c1: imul rax, rbx
    rax = t113;

    // 0x1401b08cf: xor rcx, rdi
    rcx = t114;

    // 0x1401b08d2: xor rcx, rax
    rcx = t115;

    // 0x1401b08df: imul rax, rbx
    rax = t116;

    // 0x1401b08ed: xor r8, rax
    r8 = t117;

    // 0x1401b08fa: imul rax, rbx
    rax = t118;

    // 0x1401b0905: sub r9, rax
    r9 = t119;

    // 0x1400ccdbd: mov rdi, r8
    rdi = v12703;

    // 0x1400ccdc0: mov rsi, rdx
    rsi = v12726;

    // 0x1400ccdc3: mov rax, rcx
    rax = v12688;

    // 0x1400ccdd0: mov r9, rcx
    r9 = v12688;

    // 0x1400ccdd3: imul r9, r8
    r9 = t120;

    // 0x1400ccdd7: mov rdx, r9
    rdx = v12823;

    // 0x1400ccdda: shr rdx, 0x20
    rdx = t121;

    // 0x1400ccdde: mov rcx, r9
    rcx = v12823;

    // 0x1400ccde1: shr rcx, 0x3c
    rcx = t122;

    // 0x1400ccde5: mov r10, rdx
    r10 = v12829;

    // 0x1400ccde8: shr r10, cl
    r10 = t123;

    // 0x1400ccdeb: sub rdi, rsi
    rdi = v12813;

    // 0x1400ccdf4: xor r10, r9
    r10 = t124;

    // 0x1400ccdf7: imul r10, r8
    r10 = t125;

    // 0x1400ccdfb: xor r10, rax
    r10 = t126;

    // 0x1400ccdfe: shr rdx, cl
    rdx = t127;

    // 0x1400cce0b: imul r15, r10
    r15 = t128;

    // 0x1400cce0f: xor rdx, r9
    rdx = t129;

    // 0x1400cce12: imul rdx, r8
    rdx = t130;

    // 0x1400cce16: xor rdx, rax
    rdx = t131;

    // 0x1400cce23: imul rcx, rdx
    rcx = t132;

    // 0x1400cce31: xor rbx, rax
    rbx = t133;

    // 0x1400cce34: xor rbx, rcx
    rbx = t134;

    // 0x1400cce3e: sub rax, r15
    rax = t135;

    // 0x1400cce41: mov rcx, rbx
    rcx = v12927;

    // 0x1400ccc09: mov rax, rcx
    rax = v12944;

    // 0x1400ccc5c: mov rbx, rcx
    rbx = v12944;

    // 0x1400ccc5f: imul rbx, rdx
    rbx = t136;

    // 0x1400ccc63: mov rsi, rbx
    rsi = v13062;

    // 0x1400ccc66: shr rsi, 0x20
    rsi = t137;

    // 0x1400ccc6a: mov rcx, rbx
    rcx = v13062;

    // 0x1400ccc6d: shr rcx, 0x3c
    rcx = t138;

    // 0x1400ccc71: shr rsi, cl
    rsi = t139;

    // 0x1400ccc74: xor rsi, rbx
    rsi = t140;

    // 0x1400ccc77: imul rsi, rdx
    rsi = t141;

    // 0x1400ccc7b: xor rsi, rax
    rsi = t142;

    // 0x1400ccc7e: imul r11, rsi
    r11 = t143;

    // 0x1400ccc89: neg r11
    r11 = t144;

    // 0x1400cccb5: or rdx, rax
    rdx = v13134;

    // 0x1400cccb8: mov rbx, rsp
    rbx = v13030;

    // 0x1400ccccb: xor r15, rdx
    r15 = v13165;

    // 0x1400cccce: imul r10, rsi
    r10 = t145;

    // 0x1400cccd2: xor r10, r12
    r10 = t146;

    // 0x1400cccd5: mov rdx, r15
    rdx = v13167;

    // 0x1400cccdc: imul r9, rsi
    r9 = t147;

    // 0x1400ccce0: xor r9, r14
    r9 = t148;

    // 0x1400ccce3: mov r14, rdx
    r14 = v13187;

    // 0x1400ccce6: mov ecx, r9d
    rcx = t149;

    // 0x1400cccec: imul r8, rsi
    r8 = t150;

    // 0x1400cccf0: xor r8, rdi
    r8 = t151;

    // 0x1400cccf3: mov rax, rdx
    rax = v13187;

    // 0x1400cccf6: mov ecx, r8d
    rcx = t152;

    // 0x1400ccd01: xor r14, rdx
    r14 = v13239;

    // 0x1400ccd08: xor r15, rbx
    r15 = v13150;

    // 0x1400ccd0b: xor r15, r14
    r15 = v13257;

    // 0x1400ccd0e: mov rdx, r15
    rdx = v13264;

    // 0x1400ccd11: imul rdx, r10
    rdx = t153;

    // 0x1400ccd15: mov rdi, rdx
    rdi = v13273;

    // 0x1400ccd18: mov ecx, r9d
    rcx = t154;

    // 0x1400ccd1b: shr rdi, cl
    rdi = t155;

    // 0x1400ccd1e: mov rax, rdx
    rax = v13273;

    // 0x1400ccd21: mov ecx, r8d
    rcx = t156;

    // 0x1400ccd24: shr rax, cl
    rax = t157;

    // 0x1400ccd27: mov ecx, eax
    rcx = t158;

    // 0x1400ccd29: shr rdi, cl
    rdi = t159;

    // 0x1400ccd2c: xor rdi, rdx
    rdi = t160;

    // 0x1400ccd2f: imul rdi, r10
    rdi = t161;

    // 0x1400ccd33: xor rdi, r15
    rdi = t162;

    // 0x1400ccd42: lock cmpxchg qword ptr [rcx + r11], rdi
    rax = v13342;

    // 0x1400ccd52: imul rsi, rax
    rsi = t163;

    // 0x1400ccd60: xor rax, rsi
    rax = t164;

    // 0x1400ccd6a: mov rdx, rax
    rdx = v13380;

    // 0x1400ccd6d: lock xadd qword ptr [rcx + r11], rdx
    rdx = v13322;

    // 0x1400ccd73: add rdx, rax
    rdx = t165;

    // 0x1400ccd76: mov r11, rsp
    r11 = v13030;

    // 0x1400ccd79: xor r11, rdx
    r11 = t166;

    // 0x1400ccd7c: mov rsi, r11
    rsi = v13419;

    // 0x1400ccd7f: imul rsi, r10
    rsi = t167;

    // 0x1400ccd83: mov rax, rsi
    rax = v13428;

    // 0x1400ccd86: mov ecx, r9d
    rcx = t168;

    // 0x1400ccd89: shr rax, cl
    rax = t169;

    // 0x1400ccd8c: mov rdx, rsi
    rdx = v13428;

    // 0x1400ccd8f: mov ecx, r8d
    rcx = t170;

    // 0x1400ccd92: shr rdx, cl
    rdx = t171;

    // 0x1400ccd95: mov ecx, edx
    rcx = t172;

    // 0x1400ccd97: shr rax, cl
    rax = t173;

    // 0x1400ccd9a: xor rax, rsi
    rax = t174;

    // 0x1400ccd9d: imul rax, r10
    rax = t175;

    // 0x1400ccda1: xor rax, r11
    rax = t176;

    // 0x1400ccda8: pop rbx
    rbx = v12927;

    // 0x1400ccda9: pop rdi
    rdi = v12854;

    // 0x1400ccdaa: pop rsi
    rsi = v12815;

    // 0x1400ccdab: pop r12
    r12 = v12506;

    // 0x1400ccdad: pop r14
    r14 = v12508;

    // 0x1400ccdaf: pop r15
    r15 = v12890;

    // 0x1400cce46: mov rcx, rax
    rcx = v13477;

    // 0x1400cce49: mov r8, rax
    r8 = v13477;

    // 0x1400cce4c: imul r8, rdi
    r8 = t177;

    // 0x1400cce83: mov rax, rcx
    rax = v13512;

    // 0x1400cce86: mul rdi
    rax = t178;
    rdx = t179;

    // 0x1400cce89: add rsi, rdx
    rsi = v13532;

    // 0x1400cce8c: mov rax, rsi
    rax = v13536;

    // 0x1400cce93: pop rbx
    rbx = v12666;

    // 0x1400cce94: pop rdi
    rdi = v12620;

    // 0x1400cce95: pop rsi
    rsi = v12618;

    // 0x1400cce96: pop r14
    r14 = v12508;

    // 0x1400cce98: pop r15
    r15 = v12532;

    // 0x1401b090d: mov eax, eax
    rax = t180;

    // 0x1401b0919: imul rcx, rbx
    rcx = t181;

    // 0x1401b0924: sub rdx, rcx
    rdx = t182;

    // 0x1401b0934: imul rax, rbx
    rax = t183;

    // 0x1401b0942: xor r9, rdi
    r9 = t184;

    // 0x1401b0945: xor r9, rax
    r9 = t185;

    // 0x1401b0948: imul r8d, ebx, 0xfed9bbf4
    r8 = t186;

    // 0x1401b094f: xor r8d, 0x15c88100
    r8 = t187;

    // 0x1401b0960: imul rax, rbx
    rax = t188;

    // 0x1401b096b: sub r10, rax
    r10 = t189;

    // 0x1401b096e: mov rdx, rsi
    rdx = v13560;

    // 0x1401b0975: pop rbx
    rbx = v12546;

    // 0x1401b0976: pop rdi
    rdi = v12548;

    // 0x1401b0977: pop rsi
    rsi = v12516;

    // 0x1401b0987: mov rsi, rdx
    rsi = v13643;

    // 0x1401b0996: mov r15, r9
    r15 = v13607;

    // 0x1401b0999: imul r15, rax
    r15 = t190;

    // 0x1401b099d: mov rdx, r15
    rdx = v13751;

    // 0x1401b09a0: shr rdx, 0x20
    rdx = t191;

    // 0x1401b09a4: mov rcx, r15
    rcx = v13751;

    // 0x1401b09a7: shr rcx, 0x3c
    rcx = t192;

    // 0x1401b09ab: shr rdx, cl
    rdx = t193;

    // 0x1401b09b7: xor r15, rdx
    r15 = t194;

    // 0x1401b09ba: imul r15, rax
    r15 = t195;

    // 0x1401b09be: xor r15, r9
    r15 = t196;

    // 0x1401b09cb: imul rax, r15
    rax = t197;

    // 0x1401b09d9: xor rcx, rax
    rcx = t198;

    // 0x1401b09df: setae al
    rax = t199;

    // 0x1401b09e4: sete cl
    rcx = t200;

    // 0x1401b09e7: or cl, al
    rcx = t201;

    // 0x1401b09ef: mov ebp, r8d
    rbp = t187;

    // 0x1401b09fc: imul rax, r15
    rax = t202;

    // 0x1401b0a0a: xor rdi, rax
    rdi = t203;

    // 0x1401b0a0d: lea r14, [rsi + rdi]
    r14 = t204;

    // 0x1401b0a1b: imul rax, r15
    rax = t205;

    // 0x1401b0a26: neg rax
    rax = t206;

    // 0x1401b0a37: imul rax, r15
    rax = t207;

    // 0x1401b0a42: neg rax
    rax = t208;

    // 0x1401b0a53: imul rax, r15
    rax = t209;

    // 0x1401b0a61: xor r9, r8
    r9 = t210;

    // 0x1401b0a64: xor r9, rax
    r9 = t211;

    // 0x1401b0a82: imul r8, r15
    r8 = t212;

    // 0x1401b0a8d: sub r10, r8
    r10 = t213;

    // 0x1401b0a90: mov r8, r9
    r8 = v13918;

    // 0x1401b0a93: mov r9, rax
    r9 = v13927;

    // 0x14014ff78: mov rsi, r8
    rsi = v13957;

    // 0x14014ff7b: mov rax, rcx
    rax = v13934;

    // 0x14014ff88: mov r10, rsi
    r10 = v14029;

    // 0x14014ff8b: imul r10, r8
    r10 = t214;

    // 0x14014ff8f: mov rbx, r10
    rbx = v14037;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t215;

    // 0x14014ff96: mov rcx, r10
    rcx = v14037;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t216;

    // 0x14014ff9d: shr rbx, cl
    rbx = t217;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v13901;

    // 0x14014ffa3: xor rbx, r10
    rbx = t218;

    // 0x14014ffa6: imul rbx, r8
    rbx = t219;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t220;

    // 0x14014ffb1: or rax, r9
    rax = v13959;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t221;

    // 0x14014ffc9: neg rcx
    rcx = t222;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t223;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t224;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t225;

    // 0x14014fff8: imul rdx, rbx
    rdx = t226;

    // 0x140150003: sub r9, rdx
    r9 = t227;

    // 0x140150006: mov rdx, rax
    rdx = v14093;

    // 0x140097d90: push rbx
    rsp = 0x7fff001fed10;

    // 0x140097d91: mov r9, rdx
    r9 = v14156;

    // 0x140097d94: mov rax, rcx
    rax = v14133;

    // 0x140097da1: mov r10, rcx
    r10 = v14133;

    // 0x140097da4: imul r10, rdx
    r10 = t228;

    // 0x140097da8: mov rsi, r10
    rsi = v14214;

    // 0x140097dab: shr rsi, 0x20
    rsi = t229;

    // 0x140097daf: mov rcx, r10
    rcx = v14214;

    // 0x140097db2: shr rcx, 0x3c
    rcx = t230;

    // 0x140097db6: shr rsi, cl
    rsi = t231;

    // 0x140097db9: xor rsi, r10
    rsi = t232;

    // 0x140097dbc: imul rsi, rdx
    rsi = t233;

    // 0x140097dc0: xor rsi, rax
    rsi = t234;

    // 0x140097dcd: imul rax, rsi
    rax = t235;

    // 0x140097ddb: xor rcx, rax
    rcx = t236;

    // 0x140097de8: imul rax, rsi
    rax = t237;

    // 0x140097df6: xor r11, rax
    r11 = t238;

    // 0x140097e03: imul rax, rsi
    rax = t239;

    // 0x140097e11: xor rsi, rax
    rsi = t240;

    // 0x140097e14: mov r10, rcx
    r10 = v14269;

    // 0x140097e1c: mov rax, r10
    rax = v14306;

    // 0x140097e22: div r8
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t241;
    *(uint8_t*)0x7fff001fee4e = t242;
    *(uint8_t*)0x7fff001fee4d = t243;
    *(uint8_t*)0x7fff001fee4c = t244;
    *(uint8_t*)0x7fff001fee4b = t245;
    *(uint8_t*)0x7fff001fee4a = t246;
    *(uint8_t*)0x7fff001fee49 = t247;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t248;
    *(uint8_t*)0x7fff001fee76 = t249;
    *(uint8_t*)0x7fff001fee75 = t250;
    *(uint8_t*)0x7fff001fee74 = t251;
    *(uint8_t*)0x7fff001fee73 = t252;
    *(uint8_t*)0x7fff001fee72 = t253;
    *(uint8_t*)0x7fff001fee71 = t254;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t255;
    *(uint8_t*)0x7fff001fee96 = t256;
    *(uint8_t*)0x7fff001fee95 = t257;
    *(uint8_t*)0x7fff001fee94 = t258;
    *(uint8_t*)0x7fff001fee93 = t259;
    *(uint8_t*)0x7fff001fee92 = t260;
    *(uint8_t*)0x7fff001fee91 = t261;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t262;
    *(uint8_t*)0x7fff001feece = t263;
    *(uint8_t*)0x7fff001feecd = t264;
    *(uint8_t*)0x7fff001feecc = t265;
    *(uint8_t*)0x7fff001feecb = t266;
    *(uint8_t*)0x7fff001feeca = t267;
    *(uint8_t*)0x7fff001feec9 = t268;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t269;
    *(uint8_t*)0x7fff001fee26 = t270;
    *(uint8_t*)0x7fff001fee25 = t271;
    *(uint8_t*)0x7fff001fee24 = t272;
    *(uint8_t*)0x7fff001fee23 = t273;
    *(uint8_t*)0x7fff001fee22 = t274;
    *(uint8_t*)0x7fff001fee21 = t275;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t276;
    *(uint8_t*)0x7fff001fef2e = t277;
    *(uint8_t*)0x7fff001fef2d = t278;
    *(uint8_t*)0x7fff001fef2c = t279;
    *(uint8_t*)0x7fff001fef2b = t280;
    *(uint8_t*)0x7fff001fef2a = t281;
    *(uint8_t*)0x7fff001fef29 = t282;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t283;
    *(uint8_t*)0x7fff001fef3e = t284;
    *(uint8_t*)0x7fff001fef3d = t285;
    *(uint8_t*)0x7fff001fef3c = t286;
    *(uint8_t*)0x7fff001fef3b = t287;
    *(uint8_t*)0x7fff001fef3a = t288;
    *(uint8_t*)0x7fff001fef39 = t289;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t290;
    *(uint8_t*)0x7fff001fef46 = t291;
    *(uint8_t*)0x7fff001fef45 = t292;
    *(uint8_t*)0x7fff001fef44 = t293;
    *(uint8_t*)0x7fff001fef43 = t294;
    *(uint8_t*)0x7fff001fef42 = t295;
    *(uint8_t*)0x7fff001fef41 = t296;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t297;
    *(uint8_t*)0x7fff001fef66 = t298;
    *(uint8_t*)0x7fff001fef65 = t299;
    *(uint8_t*)0x7fff001fef64 = t300;
    *(uint8_t*)0x7fff001fef63 = t301;
    *(uint8_t*)0x7fff001fef62 = t302;
    *(uint8_t*)0x7fff001fef61 = t303;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t304;
    *(uint8_t*)0x7fff001fef96 = t305;
    *(uint8_t*)0x7fff001fef95 = t306;
    *(uint8_t*)0x7fff001fef94 = t307;
    *(uint8_t*)0x7fff001fef93 = t308;
    *(uint8_t*)0x7fff001fef92 = t309;
    *(uint8_t*)0x7fff001fef91 = t310;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t311;
    *(uint8_t*)0x7fff001fef9e = t312;
    *(uint8_t*)0x7fff001fef9d = t313;
    *(uint8_t*)0x7fff001fef9c = t314;
    *(uint8_t*)0x7fff001fef9b = t315;
    *(uint8_t*)0x7fff001fef9a = t316;
    *(uint8_t*)0x7fff001fef99 = t317;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t318;
    *(uint8_t*)0x7fff001fefb6 = t319;
    *(uint8_t*)0x7fff001fefb5 = t320;
    *(uint8_t*)0x7fff001fefb4 = t321;
    *(uint8_t*)0x7fff001fefb3 = t322;
    *(uint8_t*)0x7fff001fefb2 = t323;
    *(uint8_t*)0x7fff001fefb1 = t324;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1404653b1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142940994: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1429409a5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1415229b0: push rbp
    *(uint8_t*)0x7fff001fee37 = t297;
    *(uint8_t*)0x7fff001fee36 = t298;
    *(uint8_t*)0x7fff001fee35 = t299;
    *(uint8_t*)0x7fff001fee34 = t300;
    *(uint8_t*)0x7fff001fee33 = t301;
    *(uint8_t*)0x7fff001fee32 = t302;
    *(uint8_t*)0x7fff001fee31 = t303;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1415229c3: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v2792;

    // 0x1415229f0: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x314c527595256fb;

    // 0x1415229f7: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v2835;

    // 0x141522a08: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x314c527595256fc;

    // 0x141522a19: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v2869;

    // 0x141522a44: mov dword ptr [rbp - 0x10], eax
    *(uint32_t*)0x7fff001fee20 = 0x619d3b98;

    // 0x141522a53: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xc1101656479d5e1a;

    // 0x141522a59: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2967;

    // 0x141522a67: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x932a5273d578099a;

    // 0x141522ac9: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v2865;

    // 0x141522ad0: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v3109;

    // 0x141522aec: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3150;

    // 0x141522b1c: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3081;

    // 0x141522b37: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v3248;

    // 0x141522b83: cmp r11, r9
    *(bytes<0>*)<sym> = 0xa4f40bbb1fdff570;

    // 0x141522b89: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3354;

    // 0x141522b9a: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3373;

    // 0x141522c18: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t325;
    *(uint8_t*)0x7fff001fedc6 = t326;
    *(uint8_t*)0x7fff001fedc5 = t327;
    *(uint8_t*)0x7fff001fedc4 = t328;
    *(uint8_t*)0x7fff001fedc3 = t329;
    *(uint8_t*)0x7fff001fedc2 = t330;
    *(uint8_t*)0x7fff001fedc1 = t331;
    *(uint64_t*)0x7fff001fedc0 = v3391;

    // 0x141522c41: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t332;
    *(uint8_t*)0x7fff001fedbe = t333;
    *(uint8_t*)0x7fff001fedbd = t334;
    *(uint8_t*)0x7fff001fedbc = t335;
    *(uint8_t*)0x7fff001fedbb = t336;
    *(uint8_t*)0x7fff001fedba = t337;
    *(uint8_t*)0x7fff001fedb9 = t338;
    *(uint64_t*)0x7fff001fedb8 = v3480;

    // 0x141522c9c: cmp r15, rcx
    *(bytes<0>*)<sym> = t339;

    // 0x141522cae: mov qword ptr [rbp - 0xc8], rsi
    *(uint64_t*)0x7fff001fed68 = v3699;

    // 0x141522d4f: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v3806;

    // 0x141522d9f: mov r15d, eax
    *(bytes<0>*)<sym> = t340;

    // 0x141522daf: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xde977bb337095e20;

    // 0x141522dc6: mov qword ptr [rbp - 0x98], r14
    *(uint64_t*)0x7fff001fed98 = v4019;

    // 0x141522ddb: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v4041;

    // 0x141522df2: mov qword ptr [rbp - 0xd8], r14
    *(uint64_t*)0x7fff001fed58 = v4081;

    // 0x141522e06: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v4103;

    // 0x141522e46: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t341;
    *(uint8_t*)0x7fff001fed66 = t342;
    *(uint8_t*)0x7fff001fed65 = t343;
    *(uint8_t*)0x7fff001fed64 = t344;
    *(uint8_t*)0x7fff001fed63 = t345;
    *(uint8_t*)0x7fff001fed62 = t346;
    *(uint8_t*)0x7fff001fed61 = t347;
    *(uint64_t*)0x7fff001fed60 = v4176;

    // 0x141522e50: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v4191;

    // 0x141522e72: mov qword ptr [rbp - 0x88], r8
    *(uint64_t*)0x7fff001feda8 = v3781;

    // 0x141522e81: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t348;
    *(uint8_t*)0x7fff001fedce = t349;
    *(uint8_t*)0x7fff001fedcd = t350;
    *(uint8_t*)0x7fff001fedcc = t351;
    *(uint8_t*)0x7fff001fedcb = t352;
    *(uint8_t*)0x7fff001fedca = t353;
    *(uint8_t*)0x7fff001fedc9 = t354;
    *(uint64_t*)0x7fff001fedc8 = v4238;

    // 0x141522e88: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v4253;

    // 0x141522e90: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t355;
    *(uint8_t*)0x7fff001fed76 = t356;
    *(uint8_t*)0x7fff001fed75 = t357;
    *(uint8_t*)0x7fff001fed74 = t358;
    *(uint8_t*)0x7fff001fed73 = t359;
    *(uint8_t*)0x7fff001fed72 = t360;
    *(uint8_t*)0x7fff001fed71 = t361;
    *(uint64_t*)0x7fff001fed70 = v4266;

    // 0x141522e9e: mov qword ptr [rbp - 0xe0], r8
    *(uint64_t*)0x7fff001fed50 = v4279;

    // 0x141522eac: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = t362;
    *(uint8_t*)0x7fff001fee1e = t363;
    *(uint8_t*)0x7fff001fee1d = t364;
    *(uint8_t*)0x7fff001fee1c = t365;
    *(uint8_t*)0x7fff001fee1b = t366;
    *(uint8_t*)0x7fff001fee1a = t367;
    *(uint8_t*)0x7fff001fee19 = t368;
    *(uint64_t*)0x7fff001fee18 = v4292;

    // 0x141522eb7: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t369;
    *(uint8_t*)0x7fff001fed4e = t370;
    *(uint8_t*)0x7fff001fed4d = t371;
    *(uint8_t*)0x7fff001fed4c = t372;
    *(uint8_t*)0x7fff001fed4b = t373;
    *(uint8_t*)0x7fff001fed4a = t374;
    *(uint8_t*)0x7fff001fed49 = t375;
    *(uint64_t*)0x7fff001fed48 = v4305;

    // 0x141522ecf: mov dword ptr [rcx + rdi], eax
    *(uint32_t*)0x7fff001fed40 = 0x619d3b98;

    // 0x141522f0d: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t376;
    *(uint8_t*)0x7fff001fee26 = t377;
    *(uint8_t*)0x7fff001fee25 = t378;
    *(uint8_t*)0x7fff001fee24 = t379;
    *(uint8_t*)0x7fff001fee23 = t380;
    *(uint8_t*)0x7fff001fee22 = t381;
    *(uint8_t*)0x7fff001fee21 = t382;
    *(uint64_t*)0x7fff001fee20 = v4376;

    // 0x141522f14: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = t383;
    *(uint8_t*)0x7fff001fed7e = t384;
    *(uint8_t*)0x7fff001fed7d = t385;
    *(uint8_t*)0x7fff001fed7c = t386;
    *(uint8_t*)0x7fff001fed7b = t387;
    *(uint8_t*)0x7fff001fed7a = t388;
    *(uint8_t*)0x7fff001fed79 = t389;
    *(uint64_t*)0x7fff001fed78 = v4391;

    // 0x141522f2d: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xc1101656479d5e19;

    // 0x141522faa: mov qword ptr [rsi + rax], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0xe1;
    *(uint64_t*)0x7fff001ff008 = v4546;

    // 0x141522fbb: mov qword ptr [rbp - 0x80], r13
    *(uint64_t*)0x7fff001fedb0 = v2807;

    // 0x141523108: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x4060fb29ba29cc80;

    // 0x141523154: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v5026;

    // 0x14152317f: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v4146;

    // 0x14152318d: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v5117;

    // 0x1415231f0: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v5209;

    // 0x141523214: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = t390;
    *(uint8_t*)0x7fff001fee16 = t391;
    *(uint8_t*)0x7fff001fee15 = t392;
    *(uint8_t*)0x7fff001fee14 = t393;
    *(uint8_t*)0x7fff001fee13 = t394;
    *(uint8_t*)0x7fff001fee12 = t395;
    *(uint8_t*)0x7fff001fee11 = t396;
    *(uint64_t*)0x7fff001fee10 = v5228;

    // 0x141523237: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5285;

    // 0x141523254: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t397;
    *(uint8_t*)0x7fff001fedf6 = t398;
    *(uint8_t*)0x7fff001fedf5 = t399;
    *(uint8_t*)0x7fff001fedf4 = t400;
    *(uint8_t*)0x7fff001fedf3 = t401;
    *(uint8_t*)0x7fff001fedf2 = t402;
    *(uint8_t*)0x7fff001fedf1 = t403;
    *(uint64_t*)0x7fff001fedf0 = v5312;

    // 0x14152325b: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = t404;
    *(uint8_t*)0x7fff001fedee = t405;
    *(uint8_t*)0x7fff001feded = t406;
    *(uint8_t*)0x7fff001fedec = t407;
    *(uint8_t*)0x7fff001fedeb = t408;
    *(uint8_t*)0x7fff001fedea = t409;
    *(uint8_t*)0x7fff001fede9 = t410;
    *(uint64_t*)0x7fff001fede8 = v5331;

    // 0x1415232af: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v5430;

    // 0x14152336c: mov qword ptr [rbp - 0x78], rbx
    *(uint64_t*)0x7fff001fedb8 = v5649;

    // 0x141523393: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = t411;
    *(uint8_t*)0x7fff001fedd6 = t412;
    *(uint8_t*)0x7fff001fedd5 = t413;
    *(uint8_t*)0x7fff001fedd4 = t414;
    *(uint8_t*)0x7fff001fedd3 = t415;
    *(uint8_t*)0x7fff001fedd2 = t416;
    *(uint8_t*)0x7fff001fedd1 = t417;
    *(uint64_t*)0x7fff001fedd0 = v5691;

    // 0x1415233a4: mov qword ptr [r11], rbx
    *(uint64_t*)0x7fff001fee40 = v5649;

    // 0x1415233a7: mov qword ptr [r11 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t418;
    *(uint8_t*)0x7fff001fee4e = t419;
    *(uint8_t*)0x7fff001fee4d = t420;
    *(uint8_t*)0x7fff001fee4c = t421;
    *(uint8_t*)0x7fff001fee4b = t422;
    *(uint8_t*)0x7fff001fee4a = t423;
    *(uint8_t*)0x7fff001fee49 = t424;
    *(uint64_t*)0x7fff001fee48 = v5714;

    // 0x1415233e8: mov qword ptr [r11 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t425;
    *(uint8_t*)0x7fff001fee76 = t426;
    *(uint8_t*)0x7fff001fee75 = t427;
    *(uint8_t*)0x7fff001fee74 = t428;
    *(uint8_t*)0x7fff001fee73 = t429;
    *(uint8_t*)0x7fff001fee72 = t430;
    *(uint8_t*)0x7fff001fee71 = t431;
    *(uint64_t*)0x7fff001fee70 = v5789;

    // 0x1415233f3: mov qword ptr [r11 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t432;
    *(uint8_t*)0x7fff001fee96 = t433;
    *(uint8_t*)0x7fff001fee95 = t434;
    *(uint8_t*)0x7fff001fee94 = t435;
    *(uint8_t*)0x7fff001fee93 = t436;
    *(uint8_t*)0x7fff001fee92 = t437;
    *(uint8_t*)0x7fff001fee91 = t438;
    *(uint64_t*)0x7fff001fee90 = v5808;

    // 0x14152342e: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v5867;

    // 0x141523469: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t439;
    *(uint8_t*)0x7fff001fee16 = t440;
    *(uint8_t*)0x7fff001fee15 = t441;
    *(uint8_t*)0x7fff001fee14 = t442;
    *(uint8_t*)0x7fff001fee13 = t443;
    *(uint8_t*)0x7fff001fee12 = t444;
    *(uint8_t*)0x7fff001fee11 = t445;
    *(uint64_t*)0x7fff001fee10 = v5921;

    // 0x141523489: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t446;
    *(uint8_t*)0x7fff001fee1e = t447;
    *(uint8_t*)0x7fff001fee1d = t448;
    *(uint8_t*)0x7fff001fee1c = t449;
    *(uint8_t*)0x7fff001fee1b = t450;
    *(uint8_t*)0x7fff001fee1a = t451;
    *(uint8_t*)0x7fff001fee19 = t452;
    *(uint64_t*)0x7fff001fee18 = v5956;

    // 0x141523533: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t453;
    *(uint8_t*)0x7fff001feece = t454;
    *(uint8_t*)0x7fff001feecd = t455;
    *(uint8_t*)0x7fff001feecc = t456;
    *(uint8_t*)0x7fff001feecb = t457;
    *(uint8_t*)0x7fff001feeca = t458;
    *(uint8_t*)0x7fff001feec9 = t459;
    *(uint64_t*)0x7fff001feec8 = v6172;

    // 0x14152353f: mov qword ptr [r12 + 0xf0], rcx
    *(uint64_t*)0x7fff001fef30 = v6193;

    // 0x14152355b: mov qword ptr [r12 + 0x100], r8
    *(uint8_t*)0x7fff001fef47 = t460;
    *(uint8_t*)0x7fff001fef46 = t461;
    *(uint8_t*)0x7fff001fef45 = t462;
    *(uint8_t*)0x7fff001fef44 = t463;
    *(uint8_t*)0x7fff001fef43 = t464;
    *(uint8_t*)0x7fff001fef42 = t465;
    *(uint8_t*)0x7fff001fef41 = t466;
    *(uint64_t*)0x7fff001fef40 = v6240;

    // 0x141523567: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t467;
    *(uint8_t*)0x7fff001fef9e = t468;
    *(uint8_t*)0x7fff001fef9d = t469;
    *(uint8_t*)0x7fff001fef9c = t470;
    *(uint8_t*)0x7fff001fef9b = t471;
    *(uint8_t*)0x7fff001fef9a = t472;
    *(uint8_t*)0x7fff001fef99 = t473;
    *(uint64_t*)0x7fff001fef98 = v6259;

    // 0x1415235ac: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t474;
    *(uint8_t*)0x7fff001fefb6 = t475;
    *(uint8_t*)0x7fff001fefb5 = t476;
    *(uint8_t*)0x7fff001fefb4 = t477;
    *(uint8_t*)0x7fff001fefb3 = t478;
    *(uint8_t*)0x7fff001fefb2 = t479;
    *(uint8_t*)0x7fff001fefb1 = t480;
    *(uint64_t*)0x7fff001fefb0 = v6315;

    // 0x1415235d2: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v6370;

    // 0x14048ac17: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0xac;
    *(uint64_t*)0x7fff001feff8 = 0x14048ac1b;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint8_t*)0x7fff001fee3f = t481;
    *(uint8_t*)0x7fff001fee3e = t482;
    *(uint8_t*)0x7fff001fee3d = t483;
    *(uint8_t*)0x7fff001fee3c = t484;
    *(uint8_t*)0x7fff001fee3b = t485;
    *(uint8_t*)0x7fff001fee3a = t486;
    *(uint8_t*)0x7fff001fee39 = t487;
    *(uint64_t*)0x7fff001fee38 = v6495;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fee67 = t488;
    *(uint8_t*)0x7fff001fee66 = t489;
    *(uint8_t*)0x7fff001fee65 = t490;
    *(uint8_t*)0x7fff001fee64 = t491;
    *(uint8_t*)0x7fff001fee63 = t492;
    *(uint8_t*)0x7fff001fee62 = t493;
    *(uint8_t*)0x7fff001fee61 = t494;
    *(uint64_t*)0x7fff001fee60 = v6501;

    // 0x14038d2c5: movups xmmword ptr [rsp + 0x38], xmm9
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint64_t*)0x7fff001fee78 = v6505;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fee87 = t495;
    *(uint8_t*)0x7fff001fee86 = t496;
    *(uint8_t*)0x7fff001fee85 = t497;
    *(uint8_t*)0x7fff001fee84 = t498;
    *(uint8_t*)0x7fff001fee83 = t499;
    *(uint8_t*)0x7fff001fee82 = t500;
    *(uint8_t*)0x7fff001fee81 = t501;
    *(uint64_t*)0x7fff001fee80 = v6507;

    // 0x14038d2d5: movups xmmword ptr [rsp + 0x58], xmm3
    *(uint128_t*)0x7fff001fee88 = 0x0;

    // 0x14038d2da: movups xmmword ptr [rsp + 0x68], xmm8
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d2e0: movups xmmword ptr [rsp + 0x78], xmm5
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001feebf = t502;
    *(uint8_t*)0x7fff001feebe = t503;
    *(uint8_t*)0x7fff001feebd = t504;
    *(uint8_t*)0x7fff001feebc = t505;
    *(uint8_t*)0x7fff001feebb = t506;
    *(uint8_t*)0x7fff001feeba = t507;
    *(uint8_t*)0x7fff001feeb9 = t508;
    *(uint64_t*)0x7fff001feeb8 = v6515;

    // 0x14038d2ed: push rax
    *(uint64_t*)0x7fff001fee28 = v6527;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001feec0 = v6781;

    // 0x14038d302: push rax
    *(uint64_t*)0x7fff001fee28 = v6795;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001feed8 = v6829;

    // 0x14038d314: movups xmmword ptr [rsp + 0xb0], xmm7
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee0 = 0x0;

    // 0x14038d3bb: push rax
    *(uint64_t*)0x7fff001fee20 = v6842;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fee1f = t509;
    *(uint8_t*)0x7fff001fee1e = t510;
    *(uint8_t*)0x7fff001fee1d = t511;
    *(uint8_t*)0x7fff001fee1c = t512;
    *(uint8_t*)0x7fff001fee1b = t513;
    *(uint8_t*)0x7fff001fee1a = t514;
    *(uint8_t*)0x7fff001fee19 = t515;
    *(uint64_t*)0x7fff001fee18 = v6545;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001feef0 = v6904;

    // 0x14038d321: movups xmmword ptr [rsp + 0xc8], xmm14
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x14038d32a: movups xmmword ptr [rsp + 0xd8], xmm6
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint8_t*)0x7fff001fef10 = 0x0;
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001fef1f = t516;
    *(uint8_t*)0x7fff001fef1e = t517;
    *(uint8_t*)0x7fff001fef1d = t518;
    *(uint8_t*)0x7fff001fef1c = t519;
    *(uint8_t*)0x7fff001fef1b = t520;
    *(uint8_t*)0x7fff001fef1a = t521;
    *(uint8_t*)0x7fff001fef19 = t522;
    *(uint64_t*)0x7fff001fef18 = v6525;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v6920;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fef2f = t523;
    *(uint8_t*)0x7fff001fef2e = t524;
    *(uint8_t*)0x7fff001fef2d = t525;
    *(uint8_t*)0x7fff001fef2c = t526;
    *(uint8_t*)0x7fff001fef2b = t527;
    *(uint8_t*)0x7fff001fef2a = t528;
    *(uint8_t*)0x7fff001fef29 = t529;
    *(uint64_t*)0x7fff001fef28 = v6529;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001fef37 = t530;
    *(uint8_t*)0x7fff001fef36 = t531;
    *(uint8_t*)0x7fff001fef35 = t532;
    *(uint8_t*)0x7fff001fef34 = t533;
    *(uint8_t*)0x7fff001fef33 = t534;
    *(uint8_t*)0x7fff001fef32 = t535;
    *(uint8_t*)0x7fff001fef31 = t536;
    *(uint64_t*)0x7fff001fef30 = v6531;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v6533;

    // 0x14038d35a: movups xmmword ptr [rsp + 0x110], xmm11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001fef57 = t537;
    *(uint8_t*)0x7fff001fef56 = t538;
    *(uint8_t*)0x7fff001fef55 = t539;
    *(uint8_t*)0x7fff001fef54 = t540;
    *(uint8_t*)0x7fff001fef53 = t541;
    *(uint8_t*)0x7fff001fef52 = t542;
    *(uint8_t*)0x7fff001fef51 = t543;
    *(uint64_t*)0x7fff001fef50 = v6537;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint64_t*)0x7fff001fef58 = v6539;

    // 0x14038d373: movups xmmword ptr [rsp + 0x130], xmm4
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x14038d37b: movups xmmword ptr [rsp + 0x140], xmm10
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

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001fef87 = t544;
    *(uint8_t*)0x7fff001fef86 = t545;
    *(uint8_t*)0x7fff001fef85 = t546;
    *(uint8_t*)0x7fff001fef84 = t547;
    *(uint8_t*)0x7fff001fef83 = t548;
    *(uint8_t*)0x7fff001fef82 = t549;
    *(uint8_t*)0x7fff001fef81 = t550;
    *(uint64_t*)0x7fff001fef80 = v6917;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint8_t*)0x7fff001fef8f = t551;
    *(uint8_t*)0x7fff001fef8e = t552;
    *(uint8_t*)0x7fff001fef8d = t553;
    *(uint8_t*)0x7fff001fef8c = t554;
    *(uint8_t*)0x7fff001fef8b = t555;
    *(uint8_t*)0x7fff001fef8a = t556;
    *(uint8_t*)0x7fff001fef89 = t557;
    *(uint64_t*)0x7fff001fef88 = v6547;

    // 0x14038d394: movups xmmword ptr [rsp + 0x160], xmm0
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001fefa7 = t558;
    *(uint8_t*)0x7fff001fefa6 = t559;
    *(uint8_t*)0x7fff001fefa5 = t560;
    *(uint8_t*)0x7fff001fefa4 = t561;
    *(uint8_t*)0x7fff001fefa3 = t562;
    *(uint8_t*)0x7fff001fefa2 = t563;
    *(uint8_t*)0x7fff001fefa1 = t564;
    *(uint64_t*)0x7fff001fefa0 = v6551;

    // 0x14038d3a4: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint128_t*)0x7fff001fefa8 = 0x0;

    // 0x14038d3ac: movups xmmword ptr [rsp + 0x188], xmm13
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x142b446bc: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd0 = v7220;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v7242;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t565;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed5f = v6608;
    *(uint8_t*)0x7fff001fed5e = v6609;
    *(uint8_t*)0x7fff001fed5d = v6610;
    *(uint8_t*)0x7fff001fed5c = v6611;
    *(uint8_t*)0x7fff001fed5b = v6612;
    *(uint8_t*)0x7fff001fed5a = v6613;
    *(uint8_t*)0x7fff001fed59 = v6614;
    *(uint8_t*)0x7fff001fed57 = v6589;
    *(uint8_t*)0x7fff001fed56 = v6590;
    *(uint8_t*)0x7fff001fed55 = v6591;
    *(uint8_t*)0x7fff001fed54 = v6592;
    *(uint8_t*)0x7fff001fed53 = v6593;
    *(uint8_t*)0x7fff001fed52 = v6594;
    *(uint8_t*)0x7fff001fed51 = v6595;
    *(uint128_t*)0x7fff001fed50 = v7275;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t566;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed7f = v6638;
    *(uint8_t*)0x7fff001fed7e = v6639;
    *(uint8_t*)0x7fff001fed7d = v6640;
    *(uint8_t*)0x7fff001fed7c = v6641;
    *(uint8_t*)0x7fff001fed7b = v6642;
    *(uint8_t*)0x7fff001fed7a = v6643;
    *(uint8_t*)0x7fff001fed79 = v6644;
    *(uint8_t*)0x7fff001fed77 = v6619;
    *(uint8_t*)0x7fff001fed76 = v6620;
    *(uint8_t*)0x7fff001fed75 = v6621;
    *(uint8_t*)0x7fff001fed74 = v6622;
    *(uint8_t*)0x7fff001fed73 = v6623;
    *(uint8_t*)0x7fff001fed72 = v6624;
    *(uint8_t*)0x7fff001fed71 = v6625;
    *(uint128_t*)0x7fff001fed70 = v7352;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t567;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed9f = v6679;
    *(uint8_t*)0x7fff001fed9e = v6680;
    *(uint8_t*)0x7fff001fed9d = v6681;
    *(uint8_t*)0x7fff001fed9c = v6682;
    *(uint8_t*)0x7fff001fed9b = v6683;
    *(uint8_t*)0x7fff001fed9a = v6684;
    *(uint8_t*)0x7fff001fed99 = v6685;
    *(uint8_t*)0x7fff001fed97 = v6668;
    *(uint8_t*)0x7fff001fed96 = v6669;
    *(uint8_t*)0x7fff001fed95 = v6670;
    *(uint8_t*)0x7fff001fed94 = v6671;
    *(uint8_t*)0x7fff001fed93 = v6672;
    *(uint8_t*)0x7fff001fed92 = v6673;
    *(uint8_t*)0x7fff001fed91 = v6674;
    *(uint128_t*)0x7fff001fed90 = v7429;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t568;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feddf = v6785;
    *(uint8_t*)0x7fff001fedde = v6786;
    *(uint8_t*)0x7fff001feddd = v6787;
    *(uint8_t*)0x7fff001feddc = v6788;
    *(uint8_t*)0x7fff001feddb = v6789;
    *(uint8_t*)0x7fff001fedda = v6790;
    *(uint8_t*)0x7fff001fedd9 = v6791;
    *(uint8_t*)0x7fff001fedd7 = v6747;
    *(uint8_t*)0x7fff001fedd6 = v6748;
    *(uint8_t*)0x7fff001fedd5 = v6749;
    *(uint8_t*)0x7fff001fedd4 = v6750;
    *(uint8_t*)0x7fff001fedd3 = v6751;
    *(uint8_t*)0x7fff001fedd2 = v6752;
    *(uint8_t*)0x7fff001fedd1 = v6753;
    *(uint128_t*)0x7fff001fedd0 = v7582;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;
    *(bytes<0>*)<sym> = 0xffffffffffffff10;
    *(bytes<0>*)<sym> = 0xffffffffffffff20;
    *(bytes<0>*)<sym> = 0xffffffffffffff30;
    *(bytes<0>*)<sym> = 0xffffffffffffff40;
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t569;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee3f = v6975;
    *(uint8_t*)0x7fff001fee3e = v6976;
    *(uint8_t*)0x7fff001fee3d = v6977;
    *(uint8_t*)0x7fff001fee3c = v6978;
    *(uint8_t*)0x7fff001fee3b = v6979;
    *(uint8_t*)0x7fff001fee3a = v6980;
    *(uint8_t*)0x7fff001fee39 = v6981;
    *(uint8_t*)0x7fff001fee37 = v6964;
    *(uint8_t*)0x7fff001fee36 = v6965;
    *(uint8_t*)0x7fff001fee35 = v6966;
    *(uint8_t*)0x7fff001fee34 = v6967;
    *(uint8_t*)0x7fff001fee33 = v6968;
    *(uint8_t*)0x7fff001fee32 = v6969;
    *(uint8_t*)0x7fff001fee31 = v6970;
    *(uint128_t*)0x7fff001fee30 = v7811;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t570;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee4f = v6997;
    *(uint8_t*)0x7fff001fee4e = v6998;
    *(uint8_t*)0x7fff001fee4d = v6999;
    *(uint8_t*)0x7fff001fee4c = v7000;
    *(uint8_t*)0x7fff001fee4b = v7001;
    *(uint8_t*)0x7fff001fee4a = v7002;
    *(uint8_t*)0x7fff001fee49 = v7003;
    *(uint8_t*)0x7fff001fee47 = v6986;
    *(uint8_t*)0x7fff001fee46 = v6987;
    *(uint8_t*)0x7fff001fee45 = v6988;
    *(uint8_t*)0x7fff001fee44 = v6989;
    *(uint8_t*)0x7fff001fee43 = v6990;
    *(uint8_t*)0x7fff001fee42 = v6991;
    *(uint8_t*)0x7fff001fee41 = v6992;
    *(uint128_t*)0x7fff001fee40 = v7850;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t571;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee6f = v7038;
    *(uint8_t*)0x7fff001fee6e = v7039;
    *(uint8_t*)0x7fff001fee6d = v7040;
    *(uint8_t*)0x7fff001fee6c = v7041;
    *(uint8_t*)0x7fff001fee6b = v7042;
    *(uint8_t*)0x7fff001fee6a = v7043;
    *(uint8_t*)0x7fff001fee69 = v7044;
    *(uint8_t*)0x7fff001fee67 = v7019;
    *(uint8_t*)0x7fff001fee66 = v7020;
    *(uint8_t*)0x7fff001fee65 = v7021;
    *(uint8_t*)0x7fff001fee64 = v7022;
    *(uint8_t*)0x7fff001fee63 = v7023;
    *(uint8_t*)0x7fff001fee62 = v7024;
    *(uint8_t*)0x7fff001fee61 = v7025;
    *(uint128_t*)0x7fff001fee60 = v7927;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t572;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee9f = v7098;
    *(uint8_t*)0x7fff001fee9e = v7099;
    *(uint8_t*)0x7fff001fee9d = v7100;
    *(uint8_t*)0x7fff001fee9c = v7101;
    *(uint8_t*)0x7fff001fee9b = v7102;
    *(uint8_t*)0x7fff001fee9a = v7103;
    *(uint8_t*)0x7fff001fee99 = v7104;
    *(uint8_t*)0x7fff001fee97 = v7079;
    *(uint8_t*)0x7fff001fee96 = v7080;
    *(uint8_t*)0x7fff001fee95 = v7081;
    *(uint8_t*)0x7fff001fee94 = v7082;
    *(uint8_t*)0x7fff001fee93 = v7083;
    *(uint8_t*)0x7fff001fee92 = v7084;
    *(uint8_t*)0x7fff001fee91 = v7085;
    *(uint128_t*)0x7fff001fee90 = v8042;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t573;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeaf = v7128;
    *(uint8_t*)0x7fff001feeae = v7129;
    *(uint8_t*)0x7fff001feead = v7130;
    *(uint8_t*)0x7fff001feeac = v7131;
    *(uint8_t*)0x7fff001feeab = v7132;
    *(uint8_t*)0x7fff001feeaa = v7133;
    *(uint8_t*)0x7fff001feea9 = v7134;
    *(uint8_t*)0x7fff001feea7 = v7109;
    *(uint8_t*)0x7fff001feea6 = v7110;
    *(uint8_t*)0x7fff001feea5 = v7111;
    *(uint8_t*)0x7fff001feea4 = v7112;
    *(uint8_t*)0x7fff001feea3 = v7113;
    *(uint8_t*)0x7fff001feea2 = v7114;
    *(uint8_t*)0x7fff001feea1 = v7115;
    *(uint128_t*)0x7fff001feea0 = v8081;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t574;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feebf = v7139;
    *(uint8_t*)0x7fff001feebe = v7140;
    *(uint8_t*)0x7fff001feebd = v7141;
    *(uint8_t*)0x7fff001feebc = v7142;
    *(uint8_t*)0x7fff001feebb = v7143;
    *(uint8_t*)0x7fff001feeba = v7144;
    *(uint8_t*)0x7fff001feeb9 = v7145;
    *(uint8_t*)0x7fff001feeb7 = v7120;
    *(uint8_t*)0x7fff001feeb6 = v7121;
    *(uint8_t*)0x7fff001feeb5 = v7122;
    *(uint8_t*)0x7fff001feeb4 = v7123;
    *(uint8_t*)0x7fff001feeb3 = v7124;
    *(uint8_t*)0x7fff001feeb2 = v7125;
    *(uint8_t*)0x7fff001feeb1 = v7126;
    *(uint128_t*)0x7fff001feeb0 = v8120;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001feec0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142368ed7: mov qword ptr [r8 - 8], r10
    *(uint8_t*)0x7fff001feff7 = t575;
    *(uint8_t*)0x7fff001feff6 = t576;
    *(uint8_t*)0x7fff001feff5 = t577;
    *(uint8_t*)0x7fff001feff4 = t578;
    *(uint8_t*)0x7fff001feff3 = t579;
    *(uint8_t*)0x7fff001feff2 = t580;
    *(uint8_t*)0x7fff001feff1 = t581;
    *(uint64_t*)0x7fff001feff0 = v8268;

    // 0x142368edb: mov qword ptr [r8 - 0x10], rsi
    *(uint8_t*)0x7fff001fefef = t582;
    *(uint8_t*)0x7fff001fefee = t583;
    *(uint8_t*)0x7fff001fefed = t584;
    *(uint8_t*)0x7fff001fefec = t585;
    *(uint8_t*)0x7fff001fefeb = t586;
    *(uint8_t*)0x7fff001fefea = t587;
    *(uint8_t*)0x7fff001fefe9 = t588;
    *(uint64_t*)0x7fff001fefe8 = v8258;

    // 0x142368edf: mov qword ptr [r8 - 0x18], r9
    *(uint8_t*)0x7fff001fefe7 = t589;
    *(uint8_t*)0x7fff001fefe6 = t590;
    *(uint8_t*)0x7fff001fefe5 = t591;
    *(uint8_t*)0x7fff001fefe4 = t592;
    *(uint8_t*)0x7fff001fefe3 = t593;
    *(uint8_t*)0x7fff001fefe2 = t594;
    *(uint8_t*)0x7fff001fefe1 = t595;
    *(uint64_t*)0x7fff001fefe0 = v8266;

    // 0x142368ee3: mov qword ptr [r8 - 0x20], rdx
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v8256;

    // 0x142368ee7: mov qword ptr [r8 - 0x28], rdi
    *(uint8_t*)0x7fff001fefd7 = t596;
    *(uint8_t*)0x7fff001fefd6 = t597;
    *(uint8_t*)0x7fff001fefd5 = t598;
    *(uint8_t*)0x7fff001fefd4 = t599;
    *(uint8_t*)0x7fff001fefd3 = t600;
    *(uint8_t*)0x7fff001fefd2 = t601;
    *(uint8_t*)0x7fff001fefd1 = t602;
    *(uint64_t*)0x7fff001fefd0 = v8260;

    // 0x142368eeb: mov qword ptr [r8 - 0x30], r14
    *(uint8_t*)0x7fff001fefcf = t603;
    *(uint8_t*)0x7fff001fefce = t604;
    *(uint8_t*)0x7fff001fefcd = t605;
    *(uint8_t*)0x7fff001fefcc = t606;
    *(uint8_t*)0x7fff001fefcb = t607;
    *(uint8_t*)0x7fff001fefca = t608;
    *(uint8_t*)0x7fff001fefc9 = t609;
    *(uint64_t*)0x7fff001fefc8 = v8274;

    // 0x142368eef: mov qword ptr [r8 - 0x38], r11
    *(uint8_t*)0x7fff001fefc7 = t610;
    *(uint8_t*)0x7fff001fefc6 = t611;
    *(uint8_t*)0x7fff001fefc5 = t612;
    *(uint8_t*)0x7fff001fefc4 = t613;
    *(uint8_t*)0x7fff001fefc3 = t614;
    *(uint8_t*)0x7fff001fefc2 = t615;
    *(uint8_t*)0x7fff001fefc1 = t616;
    *(uint64_t*)0x7fff001fefc0 = v8270;

    // 0x142368ef3: mov qword ptr [r8 - 0x40], rbx
    *(uint8_t*)0x7fff001fefbf = t617;
    *(uint8_t*)0x7fff001fefbe = t618;
    *(uint8_t*)0x7fff001fefbd = t619;
    *(uint8_t*)0x7fff001fefbc = t620;
    *(uint8_t*)0x7fff001fefbb = t621;
    *(uint8_t*)0x7fff001fefba = t622;
    *(uint8_t*)0x7fff001fefb9 = t623;
    *(uint64_t*)0x7fff001fefb8 = v8272;

    // 0x142368efb: mov qword ptr [r8 - 0x48], 0xeac7a30
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0xe;
    *(uint8_t*)0x7fff001fefb2 = 0xac;
    *(uint8_t*)0x7fff001fefb1 = 0x7a;
    *(uint64_t*)0x7fff001fefb0 = 0xeac7a30;

    // 0x142368f03: mov qword ptr [rax + 0x373f55], rdx
    *(uint64_t*)0x140377d18 = v8364;

    // 0x142368f11: mov qword ptr [r8 - 0xe0], rsi
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x1;
    *(uint8_t*)0x7fff001fef1b = 0x40;
    *(uint8_t*)0x7fff001fef1a = 0xd;
    *(uint8_t*)0x7fff001fef19 = 0x21;
    *(uint64_t*)0x7fff001fef18 = v8388;

    // 0x142368f32: mov qword ptr [r12], rdi
    *(uint8_t*)0x7fff001fed57 = t624;
    *(uint8_t*)0x7fff001fed56 = t625;
    *(uint8_t*)0x7fff001fed55 = t626;
    *(uint8_t*)0x7fff001fed54 = t627;
    *(uint8_t*)0x7fff001fed53 = t628;
    *(uint8_t*)0x7fff001fed52 = t629;
    *(uint8_t*)0x7fff001fed51 = t630;
    *(uint64_t*)0x7fff001fed50 = v8412;

    // 0x142368f36: mov qword ptr [r12 + 0x48], rcx
    *(uint8_t*)0x7fff001fed9f = t631;
    *(uint8_t*)0x7fff001fed9e = t632;
    *(uint8_t*)0x7fff001fed9d = t633;
    *(uint8_t*)0x7fff001fed9c = t634;
    *(uint8_t*)0x7fff001fed9b = t635;
    *(uint8_t*)0x7fff001fed9a = t636;
    *(uint8_t*)0x7fff001fed99 = t637;
    *(uint64_t*)0x7fff001fed98 = v8254;

    // 0x142368f3b: mov qword ptr [r12 + 0xe8], rdx
    *(uint64_t*)0x7fff001fee38 = v8364;

    // 0x142368f47: mov qword ptr [r12 + 0x168], rsi
    *(uint8_t*)0x7fff001feebf = t638;
    *(uint8_t*)0x7fff001feebe = t639;
    *(uint8_t*)0x7fff001feebd = t640;
    *(uint8_t*)0x7fff001feebc = t641;
    *(uint8_t*)0x7fff001feebb = t642;
    *(uint8_t*)0x7fff001feeba = t643;
    *(uint8_t*)0x7fff001feeb9 = t644;
    *(uint64_t*)0x7fff001feeb8 = v8452;

    // 0x1403a16f5: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x1;
    *(uint8_t*)0x7fff001fef0b = 0x40;
    *(uint8_t*)0x7fff001fef0a = 0x3a;
    *(uint8_t*)0x7fff001fef09 = 0x16;
    *(uint64_t*)0x7fff001fef08 = 0x1403a16f9;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint8_t*)0x7fff001fed4f = t645;
    *(uint8_t*)0x7fff001fed4e = t646;
    *(uint8_t*)0x7fff001fed4d = t647;
    *(uint8_t*)0x7fff001fed4c = t648;
    *(uint8_t*)0x7fff001fed4b = t649;
    *(uint8_t*)0x7fff001fed4a = t650;
    *(uint8_t*)0x7fff001fed49 = t651;
    *(uint64_t*)0x7fff001fed48 = v8493;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fed77 = t652;
    *(uint8_t*)0x7fff001fed76 = t653;
    *(uint8_t*)0x7fff001fed75 = t654;
    *(uint8_t*)0x7fff001fed74 = t655;
    *(uint8_t*)0x7fff001fed73 = t656;
    *(uint8_t*)0x7fff001fed72 = t657;
    *(uint8_t*)0x7fff001fed71 = t658;
    *(uint64_t*)0x7fff001fed70 = v8499;

    // 0x14038d2c5: movups xmmword ptr [rsp + 0x38], xmm9
    *(uint128_t*)0x7fff001fed78 = 0x0;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint64_t*)0x7fff001fed88 = v8503;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fed97 = t659;
    *(uint8_t*)0x7fff001fed96 = t660;
    *(uint8_t*)0x7fff001fed95 = t661;
    *(uint8_t*)0x7fff001fed94 = t662;
    *(uint8_t*)0x7fff001fed93 = t663;
    *(uint8_t*)0x7fff001fed92 = t664;
    *(uint8_t*)0x7fff001fed91 = t665;
    *(uint64_t*)0x7fff001fed90 = v8505;

    // 0x14038d2e0: movups xmmword ptr [rsp + 0x78], xmm5
    *(uint128_t*)0x7fff001fedb8 = 0x0;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001fedcf = t666;
    *(uint8_t*)0x7fff001fedce = t667;
    *(uint8_t*)0x7fff001fedcd = t668;
    *(uint8_t*)0x7fff001fedcc = t669;
    *(uint8_t*)0x7fff001fedcb = t670;
    *(uint8_t*)0x7fff001fedca = t671;
    *(uint8_t*)0x7fff001fedc9 = t672;
    *(uint64_t*)0x7fff001fedc8 = v8513;

    // 0x14038d2ed: push rax
    *(uint64_t*)0x7fff001fed38 = v8525;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001fedd0 = v8779;

    // 0x14038d2f9: movups xmmword ptr [rsp + 0x98], xmm15
    *(uint128_t*)0x7fff001fedd8 = 0x0;

    // 0x14038d302: push rax
    *(uint64_t*)0x7fff001fed38 = v8793;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001fede8 = v8827;

    // 0x14038d3bb: push rax
    *(uint64_t*)0x7fff001fed30 = v8840;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fed2f = t673;
    *(uint8_t*)0x7fff001fed2e = t674;
    *(uint8_t*)0x7fff001fed2d = t675;
    *(uint8_t*)0x7fff001fed2c = t676;
    *(uint8_t*)0x7fff001fed2b = t677;
    *(uint8_t*)0x7fff001fed2a = t678;
    *(uint8_t*)0x7fff001fed29 = t679;
    *(uint64_t*)0x7fff001fed28 = v8543;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001fee00 = v8902;

    // 0x14038d321: movups xmmword ptr [rsp + 0xc8], xmm14
    *(uint128_t*)0x7fff001fee08 = 0x0;

    // 0x14038d32a: movups xmmword ptr [rsp + 0xd8], xmm6
    *(uint128_t*)0x7fff001fee18 = 0x0;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001fee2f = t680;
    *(uint8_t*)0x7fff001fee2e = t681;
    *(uint8_t*)0x7fff001fee2d = t682;
    *(uint8_t*)0x7fff001fee2c = t683;
    *(uint8_t*)0x7fff001fee2b = t684;
    *(uint8_t*)0x7fff001fee2a = t685;
    *(uint8_t*)0x7fff001fee29 = t686;
    *(uint64_t*)0x7fff001fee28 = v8523;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint64_t*)0x7fff001fee30 = v8918;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fee3f = t687;
    *(uint8_t*)0x7fff001fee3e = t688;
    *(uint8_t*)0x7fff001fee3d = t689;
    *(uint8_t*)0x7fff001fee3c = t690;
    *(uint8_t*)0x7fff001fee3b = t691;
    *(uint8_t*)0x7fff001fee3a = t692;
    *(uint8_t*)0x7fff001fee39 = t693;
    *(uint64_t*)0x7fff001fee38 = v8527;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001fee47 = t694;
    *(uint8_t*)0x7fff001fee46 = t695;
    *(uint8_t*)0x7fff001fee45 = t696;
    *(uint8_t*)0x7fff001fee44 = t697;
    *(uint8_t*)0x7fff001fee43 = t698;
    *(uint8_t*)0x7fff001fee42 = t699;
    *(uint8_t*)0x7fff001fee41 = t700;
    *(uint64_t*)0x7fff001fee40 = v8529;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint64_t*)0x7fff001fee48 = v8531;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001fee67 = t701;
    *(uint8_t*)0x7fff001fee66 = t702;
    *(uint8_t*)0x7fff001fee65 = t703;
    *(uint8_t*)0x7fff001fee64 = t704;
    *(uint8_t*)0x7fff001fee63 = t705;
    *(uint8_t*)0x7fff001fee62 = t706;
    *(uint8_t*)0x7fff001fee61 = t707;
    *(uint64_t*)0x7fff001fee60 = v8535;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint64_t*)0x7fff001fee68 = v8537;

    // 0x14038d373: movups xmmword ptr [rsp + 0x130], xmm4
    *(uint128_t*)0x7fff001fee70 = 0x0;

    // 0x14038d37b: movups xmmword ptr [rsp + 0x140], xmm10
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001fee97 = t708;
    *(uint8_t*)0x7fff001fee96 = t709;
    *(uint8_t*)0x7fff001fee95 = t710;
    *(uint8_t*)0x7fff001fee94 = t711;
    *(uint8_t*)0x7fff001fee93 = t712;
    *(uint8_t*)0x7fff001fee92 = t713;
    *(uint8_t*)0x7fff001fee91 = t714;
    *(uint64_t*)0x7fff001fee90 = v8915;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint8_t*)0x7fff001fee9f = t715;
    *(uint8_t*)0x7fff001fee9e = t716;
    *(uint8_t*)0x7fff001fee9d = t717;
    *(uint8_t*)0x7fff001fee9c = t718;
    *(uint8_t*)0x7fff001fee9b = t719;
    *(uint8_t*)0x7fff001fee9a = t720;
    *(uint8_t*)0x7fff001fee99 = t721;
    *(uint64_t*)0x7fff001fee98 = v8545;

    // 0x14038d394: movups xmmword ptr [rsp + 0x160], xmm0
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint128_t*)0x7fff001feea0 = 0x0;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001feeb7 = t722;
    *(uint8_t*)0x7fff001feeb6 = t723;
    *(uint8_t*)0x7fff001feeb5 = t724;
    *(uint8_t*)0x7fff001feeb4 = t725;
    *(uint8_t*)0x7fff001feeb3 = t726;
    *(uint8_t*)0x7fff001feeb2 = t727;
    *(uint8_t*)0x7fff001feeb1 = t728;
    *(uint64_t*)0x7fff001feeb0 = v8549;

    // 0x14038d3a4: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d3ac: movups xmmword ptr [rsp + 0x188], xmm13
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feec8 = 0x0;

    // 0x141f44a09: mov qword ptr [r12 + 0x190], 0xffffffffffffff98
    *(uint8_t*)0x7fff001feedf = 0xff;
    *(uint8_t*)0x7fff001feede = 0xff;
    *(uint8_t*)0x7fff001feedd = 0xff;
    *(uint8_t*)0x7fff001feedc = 0xff;
    *(uint8_t*)0x7fff001feedb = 0xff;
    *(uint8_t*)0x7fff001feeda = 0xff;
    *(uint8_t*)0x7fff001feed9 = 0xff;
    *(uint64_t*)0x7fff001feed8 = 0xffffffffffffff98;

    // 0x141f44a1c: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x1;
    *(uint8_t*)0x7fff001feee3 = 0x40;
    *(uint8_t*)0x7fff001feee2 = 0x39;
    *(uint8_t*)0x7fff001feee1 = 0x89;
    *(uint64_t*)0x7fff001feee0 = v9218;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v9240;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t729;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecef = v8606;
    *(uint8_t*)0x7fff001fecee = v8607;
    *(uint8_t*)0x7fff001feced = v8608;
    *(uint8_t*)0x7fff001fecec = v8609;
    *(uint8_t*)0x7fff001feceb = v8610;
    *(uint8_t*)0x7fff001fecea = v8611;
    *(uint8_t*)0x7fff001fece9 = v8612;
    *(uint8_t*)0x7fff001fece8 = v8613;
    *(uint8_t*)0x7fff001fece7 = v8587;
    *(uint8_t*)0x7fff001fece6 = v8588;
    *(uint8_t*)0x7fff001fece5 = v8589;
    *(uint8_t*)0x7fff001fece4 = v8590;
    *(uint8_t*)0x7fff001fece3 = v8591;
    *(uint8_t*)0x7fff001fece2 = v8592;
    *(uint8_t*)0x7fff001fece1 = v8593;
    *(uint128_t*)0x7fff001fece0 = v9273;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t730;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed0f = v8636;
    *(uint8_t*)0x7fff001fed0e = v8637;
    *(uint8_t*)0x7fff001fed0d = v8638;
    *(uint8_t*)0x7fff001fed0c = v8639;
    *(uint8_t*)0x7fff001fed0b = v8640;
    *(uint8_t*)0x7fff001fed0a = v8641;
    *(uint8_t*)0x7fff001fed09 = v8642;
    *(uint8_t*)0x7fff001fed07 = v8617;
    *(uint8_t*)0x7fff001fed06 = v8618;
    *(uint8_t*)0x7fff001fed05 = v8619;
    *(uint8_t*)0x7fff001fed04 = v8620;
    *(uint8_t*)0x7fff001fed03 = v8621;
    *(uint8_t*)0x7fff001fed02 = v8622;
    *(uint8_t*)0x7fff001fed01 = v8623;
    *(uint128_t*)0x7fff001fed00 = v9350;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t731;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed2f = v8677;
    *(uint8_t*)0x7fff001fed2e = v8678;
    *(uint8_t*)0x7fff001fed2d = v8679;
    *(uint8_t*)0x7fff001fed2c = v8680;
    *(uint8_t*)0x7fff001fed2b = v8681;
    *(uint8_t*)0x7fff001fed2a = v8682;
    *(uint8_t*)0x7fff001fed29 = v8683;
    *(uint8_t*)0x7fff001fed27 = v8666;
    *(uint8_t*)0x7fff001fed26 = v8667;
    *(uint8_t*)0x7fff001fed25 = v8668;
    *(uint8_t*)0x7fff001fed24 = v8669;
    *(uint8_t*)0x7fff001fed23 = v8670;
    *(uint8_t*)0x7fff001fed22 = v8671;
    *(uint8_t*)0x7fff001fed21 = v8672;
    *(uint128_t*)0x7fff001fed20 = v9427;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t732;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed6f = v8783;
    *(uint8_t*)0x7fff001fed6e = v8784;
    *(uint8_t*)0x7fff001fed6d = v8785;
    *(uint8_t*)0x7fff001fed6c = v8786;
    *(uint8_t*)0x7fff001fed6b = v8787;
    *(uint8_t*)0x7fff001fed6a = v8788;
    *(uint8_t*)0x7fff001fed69 = v8789;
    *(uint8_t*)0x7fff001fed67 = v8745;
    *(uint8_t*)0x7fff001fed66 = v8746;
    *(uint8_t*)0x7fff001fed65 = v8747;
    *(uint8_t*)0x7fff001fed64 = v8748;
    *(uint8_t*)0x7fff001fed63 = v8749;
    *(uint8_t*)0x7fff001fed62 = v8750;
    *(uint8_t*)0x7fff001fed61 = v8751;
    *(uint128_t*)0x7fff001fed60 = v9580;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;
    *(bytes<0>*)<sym> = 0xffffffffffffff10;
    *(bytes<0>*)<sym> = 0xffffffffffffff20;
    *(bytes<0>*)<sym> = 0xffffffffffffff30;
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fedb0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t733;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedcf = v8973;
    *(uint8_t*)0x7fff001fedce = v8974;
    *(uint8_t*)0x7fff001fedcd = v8975;
    *(uint8_t*)0x7fff001fedcc = v8976;
    *(uint8_t*)0x7fff001fedcb = v8977;
    *(uint8_t*)0x7fff001fedca = v8978;
    *(uint8_t*)0x7fff001fedc9 = v8979;
    *(uint8_t*)0x7fff001fedc7 = v8962;
    *(uint8_t*)0x7fff001fedc6 = v8963;
    *(uint8_t*)0x7fff001fedc5 = v8964;
    *(uint8_t*)0x7fff001fedc4 = v8965;
    *(uint8_t*)0x7fff001fedc3 = v8966;
    *(uint8_t*)0x7fff001fedc2 = v8967;
    *(uint8_t*)0x7fff001fedc1 = v8968;
    *(uint128_t*)0x7fff001fedc0 = v9809;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t734;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feddf = v8995;
    *(uint8_t*)0x7fff001fedde = v8996;
    *(uint8_t*)0x7fff001feddd = v8997;
    *(uint8_t*)0x7fff001feddc = v8998;
    *(uint8_t*)0x7fff001feddb = v8999;
    *(uint8_t*)0x7fff001fedda = v9000;
    *(uint8_t*)0x7fff001fedd9 = v9001;
    *(uint8_t*)0x7fff001fedd7 = v8984;
    *(uint8_t*)0x7fff001fedd6 = v8985;
    *(uint8_t*)0x7fff001fedd5 = v8986;
    *(uint8_t*)0x7fff001fedd4 = v8987;
    *(uint8_t*)0x7fff001fedd3 = v8988;
    *(uint8_t*)0x7fff001fedd2 = v8989;
    *(uint8_t*)0x7fff001fedd1 = v8990;
    *(uint128_t*)0x7fff001fedd0 = v9848;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t735;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedff = v9036;
    *(uint8_t*)0x7fff001fedfe = v9037;
    *(uint8_t*)0x7fff001fedfd = v9038;
    *(uint8_t*)0x7fff001fedfc = v9039;
    *(uint8_t*)0x7fff001fedfb = v9040;
    *(uint8_t*)0x7fff001fedfa = v9041;
    *(uint8_t*)0x7fff001fedf9 = v9042;
    *(uint8_t*)0x7fff001fedf7 = v9017;
    *(uint8_t*)0x7fff001fedf6 = v9018;
    *(uint8_t*)0x7fff001fedf5 = v9019;
    *(uint8_t*)0x7fff001fedf4 = v9020;
    *(uint8_t*)0x7fff001fedf3 = v9021;
    *(uint8_t*)0x7fff001fedf2 = v9022;
    *(uint8_t*)0x7fff001fedf1 = v9023;
    *(uint128_t*)0x7fff001fedf0 = v9925;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t736;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee2f = v9096;
    *(uint8_t*)0x7fff001fee2e = v9097;
    *(uint8_t*)0x7fff001fee2d = v9098;
    *(uint8_t*)0x7fff001fee2c = v9099;
    *(uint8_t*)0x7fff001fee2b = v9100;
    *(uint8_t*)0x7fff001fee2a = v9101;
    *(uint8_t*)0x7fff001fee29 = v9102;
    *(uint8_t*)0x7fff001fee27 = v9077;
    *(uint8_t*)0x7fff001fee26 = v9078;
    *(uint8_t*)0x7fff001fee25 = v9079;
    *(uint8_t*)0x7fff001fee24 = v9080;
    *(uint8_t*)0x7fff001fee23 = v9081;
    *(uint8_t*)0x7fff001fee22 = v9082;
    *(uint8_t*)0x7fff001fee21 = v9083;
    *(uint128_t*)0x7fff001fee20 = v10040;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t737;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee3f = v9126;
    *(uint8_t*)0x7fff001fee3e = v9127;
    *(uint8_t*)0x7fff001fee3d = v9128;
    *(uint8_t*)0x7fff001fee3c = v9129;
    *(uint8_t*)0x7fff001fee3b = v9130;
    *(uint8_t*)0x7fff001fee3a = v9131;
    *(uint8_t*)0x7fff001fee39 = v9132;
    *(uint8_t*)0x7fff001fee37 = v9107;
    *(uint8_t*)0x7fff001fee36 = v9108;
    *(uint8_t*)0x7fff001fee35 = v9109;
    *(uint8_t*)0x7fff001fee34 = v9110;
    *(uint8_t*)0x7fff001fee33 = v9111;
    *(uint8_t*)0x7fff001fee32 = v9112;
    *(uint8_t*)0x7fff001fee31 = v9113;
    *(uint128_t*)0x7fff001fee30 = v10079;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t738;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee4f = v9137;
    *(uint8_t*)0x7fff001fee4e = v9138;
    *(uint8_t*)0x7fff001fee4d = v9139;
    *(uint8_t*)0x7fff001fee4c = v9140;
    *(uint8_t*)0x7fff001fee4b = v9141;
    *(uint8_t*)0x7fff001fee4a = v9142;
    *(uint8_t*)0x7fff001fee49 = v9143;
    *(uint8_t*)0x7fff001fee47 = v9118;
    *(uint8_t*)0x7fff001fee46 = v9119;
    *(uint8_t*)0x7fff001fee45 = v9120;
    *(uint8_t*)0x7fff001fee44 = v9121;
    *(uint8_t*)0x7fff001fee43 = v9122;
    *(uint8_t*)0x7fff001fee42 = v9123;
    *(uint8_t*)0x7fff001fee41 = v9124;
    *(uint128_t*)0x7fff001fee40 = v10118;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140063534: mov qword ptr [rdx - 8], rcx
    *(uint8_t*)0x7fff001fef07 = t739;
    *(uint8_t*)0x7fff001fef06 = t740;
    *(uint8_t*)0x7fff001fef05 = t741;
    *(uint8_t*)0x7fff001fef04 = t742;
    *(uint8_t*)0x7fff001fef03 = t743;
    *(uint8_t*)0x7fff001fef02 = t744;
    *(uint8_t*)0x7fff001fef01 = t745;
    *(uint64_t*)0x7fff001fef00 = v10252;

    // 0x140063538: mov qword ptr [rdx - 0x10], rsi
    *(uint8_t*)0x7fff001feeff = t746;
    *(uint8_t*)0x7fff001feefe = t747;
    *(uint8_t*)0x7fff001feefd = t748;
    *(uint8_t*)0x7fff001feefc = t749;
    *(uint8_t*)0x7fff001feefb = t750;
    *(uint8_t*)0x7fff001feefa = t751;
    *(uint8_t*)0x7fff001feef9 = t752;
    *(uint64_t*)0x7fff001feef8 = v10258;

    // 0x140063540: mov qword ptr [rdx - 0x18], 0xeacd857
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0xe;
    *(uint8_t*)0x7fff001feef2 = 0xac;
    *(uint8_t*)0x7fff001feef1 = 0xd8;
    *(uint64_t*)0x7fff001feef0 = 0xeacd857;

    // 0x140063548: mov qword ptr [rax + 0x373f55], rcx
    *(uint64_t*)0x140377d18 = v10298;

    // 0x140063556: mov qword ptr [rdx - 0x40], r8
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v10324;

    // 0x140063561: mov qword ptr [rdx - 0x60], r9
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x1;
    *(uint8_t*)0x7fff001feeab = 0x40;
    *(uint8_t*)0x7fff001feeaa = 0xd;
    *(uint8_t*)0x7fff001feea9 = 0x1f;
    *(uint64_t*)0x7fff001feea8 = v10342;

    // 0x140063565: mov qword ptr [r12], 1
    *(uint64_t*)0x7fff001fece0 = 0x1;

    // 0x14006357a: mov qword ptr [r12 + 0x28], r9
    *(uint8_t*)0x7fff001fed0f = t753;
    *(uint8_t*)0x7fff001fed0e = t754;
    *(uint8_t*)0x7fff001fed0d = t755;
    *(uint8_t*)0x7fff001fed0c = t756;
    *(uint8_t*)0x7fff001fed0b = t757;
    *(uint8_t*)0x7fff001fed0a = t758;
    *(uint8_t*)0x7fff001fed09 = t759;
    *(uint64_t*)0x7fff001fed08 = v10368;

    // 0x14006357f: mov qword ptr [r12 + 0x80], rsi
    *(uint64_t*)0x7fff001fed60 = v10322;

    // 0x140063587: mov qword ptr [r12 + 0xe0], r8
    *(uint64_t*)0x7fff001fedc0 = v10324;

    // 0x140063593: mov qword ptr [r12 + 0xe8], rdx
    *(uint64_t*)0x7fff001fedc8 = v10408;

    // 0x14006359b: mov qword ptr [r12 + 0x150], rcx
    *(uint64_t*)0x7fff001fee30 = v10298;

    // 0x1400635a3: mov qword ptr [r12 + 0x168], rsi
    *(uint64_t*)0x7fff001fee48 = v10322;

    // 0x140394d6d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x1;
    *(uint8_t*)0x7fff001fee9b = 0x40;
    *(uint8_t*)0x7fff001fee9a = 0x39;
    *(uint8_t*)0x7fff001fee99 = 0x4d;
    *(uint64_t*)0x7fff001fee98 = 0x140394d71;

    // 0x1403b050f: call 0x14038d2b0
    *(uint64_t*)0x7fff001fecd0 = 0x1403b0514;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint64_t*)0x7fff001fecd8 = v10472;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fed07 = t760;
    *(uint8_t*)0x7fff001fed06 = t761;
    *(uint8_t*)0x7fff001fed05 = t762;
    *(uint8_t*)0x7fff001fed04 = t763;
    *(uint8_t*)0x7fff001fed03 = t764;
    *(uint8_t*)0x7fff001fed02 = t765;
    *(uint8_t*)0x7fff001fed01 = t766;
    *(uint64_t*)0x7fff001fed00 = v10478;

    // 0x14038d2c5: movups xmmword ptr [rsp + 0x38], xmm9
    *(uint128_t*)0x7fff001fed08 = 0x0;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint64_t*)0x7fff001fed18 = v10482;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fed27 = t767;
    *(uint8_t*)0x7fff001fed26 = t768;
    *(uint8_t*)0x7fff001fed25 = t769;
    *(uint8_t*)0x7fff001fed24 = t770;
    *(uint8_t*)0x7fff001fed23 = t771;
    *(uint8_t*)0x7fff001fed22 = t772;
    *(uint8_t*)0x7fff001fed21 = t773;
    *(uint64_t*)0x7fff001fed20 = v10484;

    // 0x14038d2d5: movups xmmword ptr [rsp + 0x58], xmm3
    *(uint128_t*)0x7fff001fed28 = 0x0;

    // 0x14038d2da: movups xmmword ptr [rsp + 0x68], xmm8
    *(uint128_t*)0x7fff001fed38 = 0x0;

    // 0x14038d2e0: movups xmmword ptr [rsp + 0x78], xmm5
    *(uint128_t*)0x7fff001fed48 = 0x0;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint64_t*)0x7fff001fed58 = v10492;

    // 0x14038d2ed: push rax
    *(uint64_t*)0x7fff001fecc8 = v10504;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001fed60 = v10758;

    // 0x14038d2f9: movups xmmword ptr [rsp + 0x98], xmm15
    *(uint128_t*)0x7fff001fed68 = 0x0;

    // 0x14038d302: push rax
    *(uint64_t*)0x7fff001fecc8 = v10772;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001fed78 = v10806;

    // 0x14038d31c: call 0x14038d3bb
    *(uint64_t*)0x7fff001fecc8 = 0x14038d321;

    // 0x14038d3bb: push rax
    *(uint64_t*)0x7fff001fecc0 = v10819;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fecbf = t774;
    *(uint8_t*)0x7fff001fecbe = t775;
    *(uint8_t*)0x7fff001fecbd = t776;
    *(uint8_t*)0x7fff001fecbc = t777;
    *(uint8_t*)0x7fff001fecbb = t778;
    *(uint8_t*)0x7fff001fecba = t779;
    *(uint8_t*)0x7fff001fecb9 = t780;
    *(uint64_t*)0x7fff001fecb8 = v10522;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001fed90 = v10881;

    // 0x14038d321: movups xmmword ptr [rsp + 0xc8], xmm14
    *(uint128_t*)0x7fff001fed98 = 0x0;

    // 0x14038d32a: movups xmmword ptr [rsp + 0xd8], xmm6
    *(uint128_t*)0x7fff001feda8 = 0x0;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint64_t*)0x7fff001fedb8 = v10502;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint64_t*)0x7fff001fedc0 = v10897;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fedcf = t781;
    *(uint8_t*)0x7fff001fedce = t782;
    *(uint8_t*)0x7fff001fedcd = t783;
    *(uint8_t*)0x7fff001fedcc = t784;
    *(uint8_t*)0x7fff001fedcb = t785;
    *(uint8_t*)0x7fff001fedca = t786;
    *(uint8_t*)0x7fff001fedc9 = t787;
    *(uint64_t*)0x7fff001fedc8 = v10506;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001fedd7 = t788;
    *(uint8_t*)0x7fff001fedd6 = t789;
    *(uint8_t*)0x7fff001fedd5 = t790;
    *(uint8_t*)0x7fff001fedd4 = t791;
    *(uint8_t*)0x7fff001fedd3 = t792;
    *(uint8_t*)0x7fff001fedd2 = t793;
    *(uint8_t*)0x7fff001fedd1 = t794;
    *(uint64_t*)0x7fff001fedd0 = v10508;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint64_t*)0x7fff001fedd8 = v10510;

    // 0x14038d35a: movups xmmword ptr [rsp + 0x110], xmm11
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint128_t*)0x7fff001fede0 = 0x0;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001fedf7 = t795;
    *(uint8_t*)0x7fff001fedf6 = t796;
    *(uint8_t*)0x7fff001fedf5 = t797;
    *(uint8_t*)0x7fff001fedf4 = t798;
    *(uint8_t*)0x7fff001fedf3 = t799;
    *(uint8_t*)0x7fff001fedf2 = t800;
    *(uint8_t*)0x7fff001fedf1 = t801;
    *(uint64_t*)0x7fff001fedf0 = v10514;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v10516;

    // 0x14038d373: movups xmmword ptr [rsp + 0x130], xmm4
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint128_t*)0x7fff001fee00 = 0x0;

    // 0x14038d37b: movups xmmword ptr [rsp + 0x140], xmm10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint128_t*)0x7fff001fee10 = 0x0;

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001fee27 = t802;
    *(uint8_t*)0x7fff001fee26 = t803;
    *(uint8_t*)0x7fff001fee25 = t804;
    *(uint8_t*)0x7fff001fee24 = t805;
    *(uint8_t*)0x7fff001fee23 = t806;
    *(uint8_t*)0x7fff001fee22 = t807;
    *(uint8_t*)0x7fff001fee21 = t808;
    *(uint64_t*)0x7fff001fee20 = v10894;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint64_t*)0x7fff001fee28 = v10524;

    // 0x14038d394: movups xmmword ptr [rsp + 0x160], xmm0
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x0;
    *(uint8_t*)0x7fff001fee3b = 0x0;
    *(uint8_t*)0x7fff001fee3a = 0x0;
    *(uint8_t*)0x7fff001fee39 = 0x0;
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x0;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x0;
    *(uint128_t*)0x7fff001fee30 = 0x0;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x7f;
    *(uint8_t*)0x7fff001fee44 = 0xff;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x1f;
    *(uint8_t*)0x7fff001fee41 = 0xee;
    *(uint64_t*)0x7fff001fee40 = v10528;

    // 0x14038d3a4: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint128_t*)0x7fff001fee48 = 0x0;

    // 0x14038d3ac: movups xmmword ptr [rsp + 0x188], xmm13
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x1400df7b4: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fee70 = v11197;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v11219;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint8_t*)0x7fff001fec28 = 0x0;
    *(uint128_t*)0x7fff001fec20 = 0x1;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint8_t*)0x7fff001fec38 = 0x0;
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint128_t*)0x7fff001fec30 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t809;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fec4f = v10615;
    *(uint8_t*)0x7fff001fec4e = v10616;
    *(uint8_t*)0x7fff001fec4d = v10617;
    *(uint8_t*)0x7fff001fec4c = v10618;
    *(uint8_t*)0x7fff001fec4b = v10619;
    *(uint8_t*)0x7fff001fec4a = v10620;
    *(uint8_t*)0x7fff001fec49 = v10621;
    *(uint8_t*)0x7fff001fec48 = v10622;
    *(uint8_t*)0x7fff001fec47 = v10596;
    *(uint8_t*)0x7fff001fec46 = v10597;
    *(uint8_t*)0x7fff001fec45 = v10598;
    *(uint8_t*)0x7fff001fec44 = v10599;
    *(uint8_t*)0x7fff001fec43 = v10600;
    *(uint8_t*)0x7fff001fec42 = v10601;
    *(uint8_t*)0x7fff001fec41 = v10602;
    *(uint128_t*)0x7fff001fec40 = v11328;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint8_t*)0x7fff001fec58 = 0x0;
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint128_t*)0x7fff001fec50 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t810;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fec6f = v10656;
    *(uint8_t*)0x7fff001fec6e = v10657;
    *(uint8_t*)0x7fff001fec6d = v10658;
    *(uint8_t*)0x7fff001fec6c = v10659;
    *(uint8_t*)0x7fff001fec6b = v10660;
    *(uint8_t*)0x7fff001fec6a = v10661;
    *(uint8_t*)0x7fff001fec69 = v10662;
    *(uint8_t*)0x7fff001fec68 = v10663;
    *(uint8_t*)0x7fff001fec67 = v10645;
    *(uint8_t*)0x7fff001fec66 = v10646;
    *(uint8_t*)0x7fff001fec65 = v10647;
    *(uint8_t*)0x7fff001fec64 = v10648;
    *(uint8_t*)0x7fff001fec63 = v10649;
    *(uint8_t*)0x7fff001fec62 = v10650;
    *(uint8_t*)0x7fff001fec61 = v10651;
    *(uint128_t*)0x7fff001fec60 = v11405;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint8_t*)0x7fff001fec78 = 0x0;
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint128_t*)0x7fff001fec70 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint8_t*)0x7fff001fec88 = 0x0;
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint128_t*)0x7fff001fec80 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint8_t*)0x7fff001fec98 = 0x0;
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint128_t*)0x7fff001fec90 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint8_t*)0x7fff001feca8 = 0x2;
    *(uint128_t*)0x7fff001feca0 = 0x200007fff001feec8;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint128_t*)0x7fff001fecb0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff10;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x7f;
    *(uint8_t*)0x7fff001fecc4 = 0xff;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x1f;
    *(uint8_t*)0x7fff001fecc1 = 0xee;
    *(uint128_t*)0x7fff001fecc0 = 0x7fff001fee98;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff20;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x1;
    *(uint8_t*)0x7fff001fecdb = 0x40;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x3d;
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint128_t*)0x7fff001fecd0 = 0x140003dc30000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint8_t*)0x7fff001fece8 = 0x0;
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint128_t*)0x7fff001fece0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint8_t*)0x7fff001fecf8 = 0x0;
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint128_t*)0x7fff001fecf0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint128_t*)0x7fff001fed00 = 0x7fff001feed00000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t811;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed1f = v10974;
    *(uint8_t*)0x7fff001fed1e = v10975;
    *(uint8_t*)0x7fff001fed1d = v10976;
    *(uint8_t*)0x7fff001fed1c = v10977;
    *(uint8_t*)0x7fff001fed1b = v10978;
    *(uint8_t*)0x7fff001fed1a = v10979;
    *(uint8_t*)0x7fff001fed19 = v10980;
    *(uint8_t*)0x7fff001fed17 = v10963;
    *(uint8_t*)0x7fff001fed16 = v10964;
    *(uint8_t*)0x7fff001fed15 = v10965;
    *(uint8_t*)0x7fff001fed14 = v10966;
    *(uint8_t*)0x7fff001fed13 = v10967;
    *(uint8_t*)0x7fff001fed12 = v10968;
    *(uint8_t*)0x7fff001fed11 = v10969;
    *(uint128_t*)0x7fff001fed10 = v11824;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fed20 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t812;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed3f = v11015;
    *(uint8_t*)0x7fff001fed3e = v11016;
    *(uint8_t*)0x7fff001fed3d = v11017;
    *(uint8_t*)0x7fff001fed3c = v11018;
    *(uint8_t*)0x7fff001fed3b = v11019;
    *(uint8_t*)0x7fff001fed3a = v11020;
    *(uint8_t*)0x7fff001fed39 = v11021;
    *(uint8_t*)0x7fff001fed37 = v10996;
    *(uint8_t*)0x7fff001fed36 = v10997;
    *(uint8_t*)0x7fff001fed35 = v10998;
    *(uint8_t*)0x7fff001fed34 = v10999;
    *(uint8_t*)0x7fff001fed33 = v11000;
    *(uint8_t*)0x7fff001fed32 = v11001;
    *(uint8_t*)0x7fff001fed31 = v11002;
    *(uint128_t*)0x7fff001fed30 = v11901;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fed40 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint128_t*)0x7fff001fed50 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t813;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed6f = v11075;
    *(uint8_t*)0x7fff001fed6e = v11076;
    *(uint8_t*)0x7fff001fed6d = v11077;
    *(uint8_t*)0x7fff001fed6c = v11078;
    *(uint8_t*)0x7fff001fed6b = v11079;
    *(uint8_t*)0x7fff001fed6a = v11080;
    *(uint8_t*)0x7fff001fed69 = v11081;
    *(uint8_t*)0x7fff001fed67 = v11056;
    *(uint8_t*)0x7fff001fed66 = v11057;
    *(uint8_t*)0x7fff001fed65 = v11058;
    *(uint8_t*)0x7fff001fed64 = v11059;
    *(uint8_t*)0x7fff001fed63 = v11060;
    *(uint8_t*)0x7fff001fed62 = v11061;
    *(uint8_t*)0x7fff001fed61 = v11062;
    *(uint128_t*)0x7fff001fed60 = v12016;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fed70 = 0x7fff001feef0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fed80 = 0x7fff001feec80000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fed90 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint128_t*)0x7fff001feda0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417c3189: push rbp
    *(uint8_t*)0x7fff001fec17 = t795;
    *(uint8_t*)0x7fff001fec16 = t796;
    *(uint8_t*)0x7fff001fec15 = t797;
    *(uint8_t*)0x7fff001fec14 = t798;
    *(uint8_t*)0x7fff001fec13 = t799;
    *(uint8_t*)0x7fff001fec12 = t800;
    *(uint8_t*)0x7fff001fec11 = t801;
    *(uint64_t*)0x7fff001fec10 = v10514;

    // 0x1417c31ed: mov qword ptr [r9 - 8], r11
    *(uint8_t*)0x7fff001fee97 = t814;
    *(uint8_t*)0x7fff001fee96 = t815;
    *(uint8_t*)0x7fff001fee95 = t816;
    *(uint8_t*)0x7fff001fee94 = t817;
    *(uint8_t*)0x7fff001fee93 = t818;
    *(uint8_t*)0x7fff001fee92 = t819;
    *(uint8_t*)0x7fff001fee91 = t820;
    *(uint64_t*)0x7fff001fee90 = v12256;

    // 0x1417c31f1: mov qword ptr [r9 - 0x10], rdi
    *(uint8_t*)0x7fff001fee8f = t821;
    *(uint8_t*)0x7fff001fee8e = t822;
    *(uint8_t*)0x7fff001fee8d = t823;
    *(uint8_t*)0x7fff001fee8c = t824;
    *(uint8_t*)0x7fff001fee8b = t825;
    *(uint8_t*)0x7fff001fee8a = t826;
    *(uint8_t*)0x7fff001fee89 = t827;
    *(uint64_t*)0x7fff001fee88 = v12244;

    // 0x1417c31f5: mov qword ptr [r9 - 0x18], r10
    *(uint8_t*)0x7fff001fee87 = t828;
    *(uint8_t*)0x7fff001fee86 = t829;
    *(uint8_t*)0x7fff001fee85 = t830;
    *(uint8_t*)0x7fff001fee84 = t831;
    *(uint8_t*)0x7fff001fee83 = t832;
    *(uint8_t*)0x7fff001fee82 = t833;
    *(uint8_t*)0x7fff001fee81 = t834;
    *(uint64_t*)0x7fff001fee80 = v12254;

    // 0x1417c31f9: mov qword ptr [r9 - 0x20], rsi
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x60;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x4;
    *(uint64_t*)0x7fff001fee78 = v12242;

    // 0x1417c31fd: mov qword ptr [r9 - 0x28], r8
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x7f;
    *(uint8_t*)0x7fff001fee74 = 0xff;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x1f;
    *(uint8_t*)0x7fff001fee71 = 0xee;
    *(uint64_t*)0x7fff001fee70 = v12246;

    // 0x1417c3201: mov qword ptr [r9 - 0x30], r13
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x7f;
    *(uint8_t*)0x7fff001fee6c = 0xff;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x1f;
    *(uint8_t*)0x7fff001fee69 = 0xee;
    *(uint64_t*)0x7fff001fee68 = v12262;

    // 0x1417c3205: mov qword ptr [r9 - 0x38], r14
    *(uint8_t*)0x7fff001fee67 = t835;
    *(uint8_t*)0x7fff001fee66 = t836;
    *(uint8_t*)0x7fff001fee65 = t837;
    *(uint8_t*)0x7fff001fee64 = t838;
    *(uint8_t*)0x7fff001fee63 = t839;
    *(uint8_t*)0x7fff001fee62 = t840;
    *(uint8_t*)0x7fff001fee61 = t841;
    *(uint64_t*)0x7fff001fee60 = v12258;

    // 0x1417c3209: mov qword ptr [r9 - 0x40], r15
    *(uint8_t*)0x7fff001fee5f = t842;
    *(uint8_t*)0x7fff001fee5e = t843;
    *(uint8_t*)0x7fff001fee5d = t844;
    *(uint8_t*)0x7fff001fee5c = t845;
    *(uint8_t*)0x7fff001fee5b = t846;
    *(uint8_t*)0x7fff001fee5a = t847;
    *(uint8_t*)0x7fff001fee59 = t848;
    *(uint64_t*)0x7fff001fee58 = v12260;

    // 0x1417c320d: mov byte ptr [r9 - 0x81], bl
    *(uint8_t*)0x7fff001fee17 = 0x0;

    // 0x1417c3214: mov qword ptr [r9 - 0x70], rbp
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x7f;
    *(uint8_t*)0x7fff001fee2c = 0xff;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x1f;
    *(uint8_t*)0x7fff001fee29 = 0xee;
    *(uint64_t*)0x7fff001fee28 = v12264;

    // 0x1417c321c: mov qword ptr [r9 - 0x48], 0xeacc8e7
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0xe;
    *(uint8_t*)0x7fff001fee52 = 0xac;
    *(uint8_t*)0x7fff001fee51 = 0xc8;
    *(uint64_t*)0x7fff001fee50 = 0xeacc8e7;

    // 0x1417c3224: mov qword ptr [rcx + 0x373f55], rsi
    *(uint8_t*)0x140377d1f = 0x0;
    *(uint8_t*)0x140377d1e = 0x0;
    *(uint8_t*)0x140377d1d = 0x7f;
    *(uint8_t*)0x140377d1c = 0xff;
    *(uint8_t*)0x140377d1b = 0x0;
    *(uint8_t*)0x140377d1a = 0x1f;
    *(uint8_t*)0x140377d19 = 0xee;
    *(uint64_t*)0x140377d18 = v12369;

    // 0x1417c3232: mov qword ptr [r9 - 0xb0], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x1;
    *(uint8_t*)0x7fff001fedeb = 0x40;
    *(uint8_t*)0x7fff001fedea = 0x1b;
    *(uint8_t*)0x7fff001fede9 = 0x8;
    *(uint64_t*)0x7fff001fede8 = v12393;

    // 0x1417c3246: mov qword ptr [r12], rdi
    *(uint8_t*)0x7fff001fec27 = t849;
    *(uint8_t*)0x7fff001fec26 = t850;
    *(uint8_t*)0x7fff001fec25 = t851;
    *(uint8_t*)0x7fff001fec24 = t852;
    *(uint8_t*)0x7fff001fec23 = t853;
    *(uint8_t*)0x7fff001fec22 = t854;
    *(uint8_t*)0x7fff001fec21 = t855;
    *(uint64_t*)0x7fff001fec20 = v12408;

    // 0x1417c324a: mov qword ptr [r12 + 0x80], rdx
    *(uint8_t*)0x7fff001feca7 = t856;
    *(uint8_t*)0x7fff001feca6 = t857;
    *(uint8_t*)0x7fff001feca5 = t858;
    *(uint8_t*)0x7fff001feca4 = t859;
    *(uint8_t*)0x7fff001feca3 = t860;
    *(uint8_t*)0x7fff001feca2 = t861;
    *(uint8_t*)0x7fff001feca1 = t862;
    *(uint64_t*)0x7fff001feca0 = v12240;

    // 0x1417c3252: mov qword ptr [r12 + 0xe8], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xee;
    *(uint64_t*)0x7fff001fed08 = v12369;

    // 0x1417c325a: mov qword ptr [r12 + 0x118], rax
    *(uint64_t*)0x7fff001fed38 = v12238;

    // 0x14044bafc: call 0x14038d3d8
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x1;
    *(uint8_t*)0x7fff001fec1b = 0x40;
    *(uint8_t*)0x7fff001fec1a = 0x44;
    *(uint8_t*)0x7fff001fec19 = 0xbb;
    *(uint64_t*)0x7fff001fec18 = 0x14044bb01;

    // 0x14044bb09: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x1;
    *(uint8_t*)0x7fff001feddb = 0x40;
    *(uint8_t*)0x7fff001fedda = 0x44;
    *(uint8_t*)0x7fff001fedd9 = 0xbb;
    *(uint64_t*)0x7fff001fedd8 = 0x14044bb0d;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001fedd7 = t863;
    *(uint8_t*)0x7fff001fedd6 = t864;
    *(uint8_t*)0x7fff001fedd5 = t865;
    *(uint8_t*)0x7fff001fedd4 = t866;
    *(uint8_t*)0x7fff001fedd3 = t867;
    *(uint8_t*)0x7fff001fedd2 = t868;
    *(uint8_t*)0x7fff001fedd1 = t869;
    *(uint64_t*)0x7fff001fedd0 = v12516;

    // 0x1401b087f: push rdi
    *(uint64_t*)0x7fff001fedc8 = v12548;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fedc7 = t870;
    *(uint8_t*)0x7fff001fedc6 = t871;
    *(uint8_t*)0x7fff001fedc5 = t872;
    *(uint8_t*)0x7fff001fedc4 = t873;
    *(uint8_t*)0x7fff001fedc3 = t874;
    *(uint8_t*)0x7fff001fedc2 = t875;
    *(uint8_t*)0x7fff001fedc1 = t876;
    *(uint64_t*)0x7fff001fedc0 = v12546;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x1b;
    *(uint8_t*)0x7fff001fed99 = 0x9;
    *(uint64_t*)0x7fff001fed98 = 0x1401b090d;

    // 0x1400ccdb2: push r15
    *(uint8_t*)0x7fff001fed97 = t877;
    *(uint8_t*)0x7fff001fed96 = t878;
    *(uint8_t*)0x7fff001fed95 = t879;
    *(uint8_t*)0x7fff001fed94 = t880;
    *(uint8_t*)0x7fff001fed93 = t881;
    *(uint8_t*)0x7fff001fed92 = t882;
    *(uint8_t*)0x7fff001fed91 = t883;
    *(uint64_t*)0x7fff001fed90 = v12532;

    // 0x1400ccdb4: push r14
    *(uint8_t*)0x7fff001fed8f = t884;
    *(uint8_t*)0x7fff001fed8e = t885;
    *(uint8_t*)0x7fff001fed8d = t886;
    *(uint8_t*)0x7fff001fed8c = t887;
    *(uint8_t*)0x7fff001fed8b = t888;
    *(uint8_t*)0x7fff001fed8a = t889;
    *(uint8_t*)0x7fff001fed89 = t890;
    *(uint64_t*)0x7fff001fed88 = v12508;

    // 0x1400ccdb6: push rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1;
    *(uint8_t*)0x7fff001fed81 = 0x38;
    *(uint64_t*)0x7fff001fed80 = v12618;

    // 0x1400ccdb7: push rdi
    *(uint8_t*)0x7fff001fed7f = t891;
    *(uint8_t*)0x7fff001fed7e = t892;
    *(uint8_t*)0x7fff001fed7d = t893;
    *(uint8_t*)0x7fff001fed7c = t894;
    *(uint8_t*)0x7fff001fed7b = t895;
    *(uint8_t*)0x7fff001fed7a = t896;
    *(uint8_t*)0x7fff001fed79 = t897;
    *(uint64_t*)0x7fff001fed78 = v12620;

    // 0x1400ccdb8: push rbx
    *(uint8_t*)0x7fff001fed77 = t898;
    *(uint8_t*)0x7fff001fed76 = t899;
    *(uint8_t*)0x7fff001fed75 = t900;
    *(uint8_t*)0x7fff001fed74 = t901;
    *(uint8_t*)0x7fff001fed73 = t902;
    *(uint8_t*)0x7fff001fed72 = t903;
    *(uint8_t*)0x7fff001fed71 = t904;
    *(uint64_t*)0x7fff001fed70 = v12666;

    // 0x1400cce44: call rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0xc;
    *(uint8_t*)0x7fff001fed49 = 0xce;
    *(uint64_t*)0x7fff001fed48 = 0x1400cce46;

    // 0x1400ccbff: push r15
    *(uint8_t*)0x7fff001fed47 = t905;
    *(uint8_t*)0x7fff001fed46 = t906;
    *(uint8_t*)0x7fff001fed45 = t907;
    *(uint8_t*)0x7fff001fed44 = t908;
    *(uint8_t*)0x7fff001fed43 = t909;
    *(uint8_t*)0x7fff001fed42 = t910;
    *(uint8_t*)0x7fff001fed41 = t911;
    *(uint64_t*)0x7fff001fed40 = v12890;

    // 0x1400ccc01: push r14
    *(uint8_t*)0x7fff001fed3f = t884;
    *(uint8_t*)0x7fff001fed3e = t885;
    *(uint8_t*)0x7fff001fed3d = t886;
    *(uint8_t*)0x7fff001fed3c = t887;
    *(uint8_t*)0x7fff001fed3b = t888;
    *(uint8_t*)0x7fff001fed3a = t889;
    *(uint8_t*)0x7fff001fed39 = t890;
    *(uint64_t*)0x7fff001fed38 = v12508;

    // 0x1400ccc03: push r12
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x60;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x4;
    *(uint64_t*)0x7fff001fed30 = v12506;

    // 0x1400ccc05: push rsi
    *(uint64_t*)0x7fff001fed28 = v12815;

    // 0x1400ccc06: push rdi
    *(uint8_t*)0x7fff001fed27 = t912;
    *(uint8_t*)0x7fff001fed26 = t913;
    *(uint8_t*)0x7fff001fed25 = t914;
    *(uint8_t*)0x7fff001fed24 = t915;
    *(uint8_t*)0x7fff001fed23 = t916;
    *(uint8_t*)0x7fff001fed22 = t917;
    *(uint8_t*)0x7fff001fed21 = t918;
    *(uint64_t*)0x7fff001fed20 = v12854;

    // 0x1400ccc07: push rbx
    *(uint8_t*)0x7fff001fed1f = t919;
    *(uint8_t*)0x7fff001fed1e = t920;
    *(uint8_t*)0x7fff001fed1d = t921;
    *(uint8_t*)0x7fff001fed1c = t922;
    *(uint8_t*)0x7fff001fed1b = t923;
    *(uint8_t*)0x7fff001fed1a = t924;
    *(uint8_t*)0x7fff001fed19 = t925;
    *(uint64_t*)0x7fff001fed18 = v12927;

    // 0x1400ccc08: push rax
    *(uint8_t*)0x7fff001fed17 = t926;
    *(uint8_t*)0x7fff001fed16 = t927;
    *(uint8_t*)0x7fff001fed15 = t928;
    *(uint8_t*)0x7fff001fed14 = t929;
    *(uint8_t*)0x7fff001fed13 = t930;
    *(uint8_t*)0x7fff001fed12 = t931;
    *(uint8_t*)0x7fff001fed11 = t932;
    *(uint64_t*)0x7fff001fed10 = v12936;

    // 0x1400ccc90: test rax, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400cccbb: mov qword ptr [rbx], rdx
    *(uint64_t*)0x7fff001fed10 = v13143;

    // 0x1400ccce6: mov ecx, r9d
    *(bytes<0>*)<sym> = t933;

    // 0x1400cccf6: mov ecx, r8d
    *(bytes<0>*)<sym> = t934;

    // 0x1400ccd18: mov ecx, r9d
    *(bytes<0>*)<sym> = t933;

    // 0x1400ccd21: mov ecx, r8d
    *(bytes<0>*)<sym> = t934;

    // 0x1400ccd27: mov ecx, eax
    *(bytes<0>*)<sym> = t935;

    // 0x1400ccd36: mov qword ptr [rbx], rdi
    *(uint8_t*)0x7fff001fed17 = t936;
    *(uint8_t*)0x7fff001fed16 = t937;
    *(uint8_t*)0x7fff001fed15 = t938;
    *(uint8_t*)0x7fff001fed14 = t939;
    *(uint8_t*)0x7fff001fed13 = t940;
    *(uint8_t*)0x7fff001fed12 = t941;
    *(uint8_t*)0x7fff001fed11 = t942;
    *(uint64_t*)0x7fff001fed10 = v13322;

    // 0x1400ccd42: lock cmpxchg qword ptr [rcx + r11], rdi
    *(bytes<0>*)<sym> = v13342;
    *(bytes<0>*)<sym> = v13322;
    *(bytes<0>*)<sym> = v13342;
    *(bytes<0>*)<sym> = v13342;
    *(bytes<0>*)<sym> = v13342;
    *(uint8_t*)0x14032bd9f = t936;
    *(uint8_t*)0x14032bd9e = t937;
    *(uint8_t*)0x14032bd9d = t938;
    *(uint8_t*)0x14032bd9c = t939;
    *(uint8_t*)0x14032bd9b = t940;
    *(uint8_t*)0x14032bd9a = t941;
    *(uint8_t*)0x14032bd99 = t942;
    *(uint64_t*)0x14032bd98 = v13322;

    // 0x1400ccd6d: lock xadd qword ptr [rcx + r11], rdx
    *(uint8_t*)0x14032bd9f = t943;
    *(uint8_t*)0x14032bd9e = t944;
    *(uint8_t*)0x14032bd9d = t945;
    *(uint8_t*)0x14032bd9c = t946;
    *(uint8_t*)0x14032bd9b = t947;
    *(uint8_t*)0x14032bd9a = t948;
    *(uint8_t*)0x14032bd99 = t949;
    *(uint64_t*)0x14032bd98 = t950;

    // 0x1400ccd86: mov ecx, r9d
    *(bytes<0>*)<sym> = t933;

    // 0x1400ccd8f: mov ecx, r8d
    *(bytes<0>*)<sym> = t934;

    // 0x1400ccd95: mov ecx, edx
    *(bytes<0>*)<sym> = t951;

    // 0x1400cce50: cmp r8, rdi
    *(bytes<0>*)<sym> = t952;

    // 0x1401b090d: mov eax, eax
    *(bytes<0>*)<sym> = t953;

    // 0x1401b0948: imul r8d, ebx, 0xfed9bbf4
    *(bytes<0>*)<sym> = t954;

    // 0x1401b094f: xor r8d, 0x15c88100
    *(bytes<0>*)<sym> = t955;

    // 0x1401b097b: push r15
    *(uint8_t*)0x7fff001fedd7 = t956;
    *(uint8_t*)0x7fff001fedd6 = t957;
    *(uint8_t*)0x7fff001fedd5 = t958;
    *(uint8_t*)0x7fff001fedd4 = t959;
    *(uint8_t*)0x7fff001fedd3 = t960;
    *(uint8_t*)0x7fff001fedd2 = t961;
    *(uint8_t*)0x7fff001fedd1 = t962;
    *(uint64_t*)0x7fff001fedd0 = v13566;

    // 0x1401b097d: push r14
    *(uint8_t*)0x7fff001fedcf = t963;
    *(uint8_t*)0x7fff001fedce = t964;
    *(uint8_t*)0x7fff001fedcd = t965;
    *(uint8_t*)0x7fff001fedcc = t966;
    *(uint8_t*)0x7fff001fedcb = t967;
    *(uint8_t*)0x7fff001fedca = t968;
    *(uint8_t*)0x7fff001fedc9 = t969;
    *(uint64_t*)0x7fff001fedc8 = v13563;

    // 0x1401b097f: push rsi
    *(uint8_t*)0x7fff001fedc7 = t970;
    *(uint8_t*)0x7fff001fedc6 = t971;
    *(uint8_t*)0x7fff001fedc5 = t972;
    *(uint8_t*)0x7fff001fedc4 = t973;
    *(uint8_t*)0x7fff001fedc3 = t974;
    *(uint8_t*)0x7fff001fedc2 = t975;
    *(uint8_t*)0x7fff001fedc1 = t976;
    *(uint64_t*)0x7fff001fedc0 = v13659;

    // 0x1401b0980: push rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v13656;

    // 0x1401b0981: push rbp
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v12538;

    // 0x1401b0982: push rbx
    *(uint8_t*)0x7fff001fedaf = t977;
    *(uint8_t*)0x7fff001fedae = t978;
    *(uint8_t*)0x7fff001fedad = t979;
    *(uint8_t*)0x7fff001fedac = t980;
    *(uint8_t*)0x7fff001fedab = t981;
    *(uint8_t*)0x7fff001fedaa = t982;
    *(uint8_t*)0x7fff001feda9 = t983;
    *(uint64_t*)0x7fff001feda8 = v13653;

    // 0x1401b09ae: test rsi, rsi
    *(bytes<0>*)<sym> = v13743;

    // 0x1401b09dc: cmp rsi, rcx
    *(bytes<0>*)<sym> = t984;

    // 0x1401b09e2: test ebx, ebx
    *(bytes<0>*)<sym> = 0x73666c43;

    // 0x1401b0a96: call r10
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x40;
    *(uint8_t*)0x7fff001fed7a = 0x1b;
    *(uint8_t*)0x7fff001fed79 = 0xa;
    *(uint64_t*)0x7fff001fed78 = 0x1401b0a99;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001fed77 = t985;
    *(uint8_t*)0x7fff001fed76 = t986;
    *(uint8_t*)0x7fff001fed75 = t987;
    *(uint8_t*)0x7fff001fed74 = t988;
    *(uint8_t*)0x7fff001fed73 = t989;
    *(uint8_t*)0x7fff001fed72 = t990;
    *(uint8_t*)0x7fff001fed71 = t991;
    *(uint64_t*)0x7fff001fed70 = v13865;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1;
    *(uint8_t*)0x7fff001fed69 = 0x38;
    *(uint64_t*)0x7fff001fed68 = v13743;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fed67 = t992;
    *(uint8_t*)0x7fff001fed66 = t993;
    *(uint8_t*)0x7fff001fed65 = t994;
    *(uint8_t*)0x7fff001fed64 = t995;
    *(uint8_t*)0x7fff001fed63 = t996;
    *(uint8_t*)0x7fff001fed62 = t997;
    *(uint8_t*)0x7fff001fed61 = t998;
    *(uint64_t*)0x7fff001fed60 = v13858;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x73;
    *(uint8_t*)0x7fff001fed5a = 0x66;
    *(uint8_t*)0x7fff001fed59 = 0x6c;
    *(uint64_t*)0x7fff001fed58 = v13745;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x40;
    *(uint8_t*)0x7fff001fed2a = 0x15;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = 0x14015000c;

    // 0x140097d8e: push rsi
    *(uint8_t*)0x7fff001fed27 = t999;
    *(uint8_t*)0x7fff001fed26 = t1000;
    *(uint8_t*)0x7fff001fed25 = t1001;
    *(uint8_t*)0x7fff001fed24 = t1002;
    *(uint8_t*)0x7fff001fed23 = t1003;
    *(uint8_t*)0x7fff001fed22 = t1004;
    *(uint8_t*)0x7fff001fed21 = t1005;
    *(uint64_t*)0x7fff001fed20 = v14029;

    // 0x140097d8f: push rdi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v14066;

    // 0x140097d90: push rbx
    *(uint8_t*)0x7fff001fed17 = t1006;
    *(uint8_t*)0x7fff001fed16 = t1007;
    *(uint8_t*)0x7fff001fed15 = t1008;
    *(uint8_t*)0x7fff001fed14 = t1009;
    *(uint8_t*)0x7fff001fed13 = t1010;
    *(uint8_t*)0x7fff001fed12 = t1011;
    *(uint8_t*)0x7fff001fed11 = t1012;
    *(uint64_t*)0x7fff001fed10 = v14079;

    // 0x140097e17: test r11, rcx
    *(bytes<0>*)<sym> = t1013;
```
