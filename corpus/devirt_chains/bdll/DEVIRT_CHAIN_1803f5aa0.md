# Devirtualized pseudocode — chain bdll_1803f5aa0

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f5aa0` |
| seed | `0xc64540f15a06806f` |
| insns_emulated | `4000` |
| expected_insns | `774` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xa7a9e26ed394858c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1686 |
| raw mem_writes | 6513 |
| stmts after lifting | 4073 |
| constant-only writes before fold | 2426 |
| constant-only writes after fold  | 2426 |
| byte-stores coalesced | 229 |
| stmts killed by DCE | 1862 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.83 |

## Final register state (meta.final_regs)

```
   rax = 0xa7a9e26ed394751e
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef68
   rip = 0xa7a9e26ed394858e
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2247), 0x0)
    t2 = (v2848 + v2831)
    t3 = (v2939 - v2929)
    t4 = (v2949 + v2941)
    t5 = (v3062 * v3256)
    t6 = (v3075 + v3258)
    t7 = (v3023 * v3292)
    t8 = (v3088 + v3294)
    t9 = (v3328 * v2995)
   t10 = zext<?>(v3334)
   t11 = zext<?>(v3337)
   t12 = (v3345 >> 0x1d)
   t13 = concat(0x0, ((v3374 == 1) ? 0x1 : 0x0))
   t14 = zext<?>(v3382)
   t15 = (v3391 << 0x1d)
   t16 = (v3338 | v3393)
   t17 = (v3407 >> 0x3a)
   t18 = concat(extract<63:8>(v3273), ((v3421 == 1) ? 0x1 : 0x0))
   t19 = concat(0x0, (((v3374 == 1) ? 0x1 : 0x0) & ((v3421 == 1) ? 0x1 : 0x0)))
   t20 = concat(0x0, ((((v3374 == 1) ? 0x1 : 0x0) & ((v3421 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3409)))
   t21 = (v3440 & v3400)
   t22 = zext<?>(v3450)
   t23 = (v3451 << 0x3a)
   t24 = (v3442 | v3453)
   t25 = (v3478 - v3460)
   t26 = (v3494 + v3486)
   t27 = (v2937 - v3460)
   t28 = (v3506 + v3460)
   t29 = (v3510 - v3506)
   t30 = (v5463 - v5415)
   t31 = (v5465 - v5459)
   t32 = (v5483 + v5481)
   t33 = (v5511 + v2831)
   t34 = (v5612 - v5550)
   t35 = (v5696 * v3062)
   t36 = (v5550 + v5698)
   t37 = (v5839 * v2995)
   t38 = (v5854 + v3330)
   t39 = (v5908 * v5910)
   t40 = (v5924 + v5778)
   t41 = (v5916 - v5778)
   t42 = (v5973 * v5910)
   t43 = (v5984 + v5912)
   t44 = (v6170 * v3062)
   t45 = (v6181 + v5698)
   t46 = (v6783 * v6781)
   t47 = (v6789 >> 0x20)
   t48 = (v6798 >> 0x3c)
   t49 = (v6791 >> (zext<64>(extract<7:0>(v6800)) & 0x3f))
   t50 = (v7591 ^ v7589)
   t51 = (v7593 * v7589)
   t52 = (v7604 >> 0x3c)
   t53 = (v7613 >> 0x20)
   t54 = (v7615 >> (zext<64>(extract<7:0>(v7606)) & 0x3f))
   t55 = (v7622 ^ v7600)
   t56 = (v7631 * v7589)
   t57 = (v7644 ^ v7642)
   t58 = (v7646 * v7642)
   t59 = (v7657 >> 0x3c)
   t60 = (v7666 >> 0x20)
   t61 = (v7668 >> (zext<64>(extract<7:0>(v7659)) & 0x3f))
   t62 = (v7675 ^ v7653)
   t63 = (v7682 * v7642)
   t64 = (v7689 ^ v7638)
   t65 = (v7700 + v7693)
   t66 = (v7712 ^ v7710)
   t67 = (v7714 * v7710)
   t68 = (v7725 >> 0x3c)
   t69 = (v7734 >> 0x20)
   t70 = (v7736 >> (zext<64>(extract<7:0>(v7727)) & 0x3f))
   t71 = (v7743 ^ v7721)
   t72 = (v7750 * v7710)
   t73 = (v7757 ^ v7638)
   t74 = (v7772 ^ v7770)
   t75 = (v7774 * v7770)
   t76 = (v7785 >> 0x3c)
   t77 = (v7794 >> 0x20)
   t78 = (v7796 >> (zext<64>(extract<7:0>(v7787)) & 0x3f))
   t79 = (v7768 ^ v7761)
   t80 = (v7803 ^ v7781)
   t81 = (v7817 * v7770)
   t82 = (v7824 ^ v7638)
   t83 = (v7835 ^ v7828)
   t84 = (v7837 | v7810)
   t85 = concat(0x0, ((v7856 == 1) ? 0x1 : 0x0))
   t86 = (v7587 ^ v7860)
   t87 = (v7862 * v7860)
   t88 = (v7873 >> 0x3c)
   t89 = (v7882 >> 0x20)
   t90 = (v7884 >> (zext<64>(extract<7:0>(v7875)) & 0x3f))
   t91 = (v7891 ^ v7869)
   t92 = (v7900 * v7860)
   t93 = (v7907 ^ v7638)
   t94 = concat(0x0, ((v7926 == 1) ? 0x1 : 0x0))
   t95 = zext<?>(v7932)
   t96 = (v7702 * v7933)
   t97 = (v8009 ^ v8007)
   t98 = (v8011 * v8007)
   t99 = (v8022 >> 0x3c)
  t100 = (v8031 >> 0x20)
  t101 = (v8033 >> (zext<64>(extract<7:0>(v8024)) & 0x3f))
  t102 = (v8005 - v7951)
  t103 = (v8040 ^ v8018)
  t104 = (v8059 * v8007)
  t105 = (v8072 ^ v8070)
  t106 = (v8074 * v8070)
  t107 = (v8085 >> 0x3c)
  t108 = (v8094 >> 0x20)
  t109 = (v8096 >> (zext<64>(extract<7:0>(v8087)) & 0x3f))
  t110 = (v8103 ^ v8081)
  t111 = (v8110 * v8070)
  t112 = (v8066 ^ v8117)
  t113 = (v8130 ^ v8128)
  t114 = (v8132 * v8128)
  t115 = (v8143 >> 0x3c)
  t116 = (v8152 >> 0x20)
  t117 = (v8154 >> (zext<64>(extract<7:0>(v8145)) & 0x3f))
  t118 = (v8161 ^ v8121)
  t119 = (v8163 ^ v8139)
  t120 = (v8177 * v8128)
  t121 = (v8184 ^ v8117)
  t122 = (v8195 ^ v8188)
  t123 = (v8197 | v8170)
  t124 = concat(extract<63:8>(v8121), ((v8209 == 1) ? 0x1 : 0x0))
  t125 = (v8215 ^ v8213)
  t126 = (v8228 * v8213)
  t127 = (v8239 >> 0x3c)
  t128 = (v8248 >> 0x20)
  t129 = (v8250 >> (zext<64>(extract<7:0>(v8241)) & 0x3f))
  t130 = (v8257 ^ v8235)
  t131 = (v8273 * v8213)
  t132 = (v8280 ^ v8117)
  t133 = concat(0x0, ((v8299 == 1) ? 0x1 : 0x0))
  t134 = (v8329 ^ v8327)
  t135 = (v8331 * v8327)
  t136 = (v8342 >> 0x3c)
  t137 = (v8351 >> 0x20)
  t138 = (v8353 >> (zext<64>(extract<7:0>(v8344)) & 0x3f))
  t139 = (v8360 ^ v8338)
  t140 = (v8367 * v8327)
  t141 = (v8374 ^ v8117)
  t142 = (v8404 - v8396)
  t143 = (v8414 + v8406)
  t144 = (v8464 ^ v8462)
  t145 = (v8466 * v8462)
  t146 = (v8477 >> 0x3c)
  t147 = (v8486 >> 0x20)
  t148 = (v8488 >> (zext<64>(extract<7:0>(v8479)) & 0x3f))
  t149 = (v8504 ^ v8502)
  t150 = (v8506 * v8502)
  t151 = (v8517 >> 0x3c)
  t152 = (v8526 >> 0x20)
  t153 = (v8528 >> (zext<64>(extract<7:0>(v8519)) & 0x3f))
  t154 = (v8495 ^ v8473)
  t155 = (v8542 * v8462)
  t156 = (v8535 ^ v8513)
  t157 = (v8553 * v8502)
  t158 = (v8549 ^ v8560)
  t159 = (v8571 ^ v8564)
  t160 = (v8582 ^ v8580)
  t161 = (v8584 * v8580)
  t162 = (v8595 >> 0x3c)
  t163 = (v8604 >> 0x20)
  t164 = (v8606 >> (zext<64>(extract<7:0>(v8597)) & 0x3f))
  t165 = (v8613 ^ v8591)
  t166 = (v8620 * v8580)
  t167 = (v8627 ^ v8560)
  t168 = (v8638 ^ v8631)
  t169 = (v8640 | v8573)
  t170 = (v8264 ^ v8654)
  t171 = (v8656 * v8654)
  t172 = (v8667 >> 0x3c)
  t173 = (v8676 >> 0x20)
  t174 = (v8678 >> (zext<64>(extract<7:0>(v8669)) & 0x3f))
  t175 = (v8685 ^ v8663)
  t176 = (v8692 * v8654)
  t177 = (v8732 ^ v8560)
  t178 = (v8756 ^ v8749)
  t179 = (v8765 - v8454)
  t180 = (v8814 - v8801)
  t181 = (v8758 | v8647)
  t182 = concat(extract<63:8>(v8816), ((v8840 == 0) ? 0x1 : 0x0))
  t183 = concat(extract<63:8>(v8816), 0x0)
  t184 = concat(extract<63:8>(v7629), 0x0)
  t185 = (v10184 - v10176)
  t186 = (v10565 - v10672)
  t187 = (v10710 + v10702)
  t188 = (v10672 + v10585)
  t189 = (v10752 + v10744)
  t190 = (v10976 * v7933)
  t191 = (v10982 + v10978)
  t192 = (v11015 + v11007)
  t193 = (v11042 + v11050)
  t194 = (v11079 + v11071)
  t195 = (v11104 + v11050)
  t196 = (v11120 - v11122)
  t197 = (v11165 - v11171)
  t198 = (v11193 - v11185)
  t199 = (v11167 - v11185)
  t200 = concat(extract<63:8>(v11504), 0x68)
  t201 = concat(extract<63:8>(v11504), 0x69)
  t202 = concat(0x0, ((v8840 == 1) ? 0x1 : 0x0))
  t203 = concat(0x0, (((v8840 == 1) ? 0x1 : 0x0) | 0x1))
  t204 = concat(0x0, (0xfe | (((v8840 == 1) ? 0x1 : 0x0) | 0x1)))
  t205 = concat(0x0, (0x69 & (0xfe | (((v8840 == 1) ? 0x1 : 0x0) | 0x1))))
  t206 = zext<?>(v11618)
  t207 = zext<?>(v11621)
  t208 = (v11636 * v11629)
  t209 = (v11642 + v11638)
  t210 = (v11644 * v7629)
  t211 = (v11667 * v11629)
  t212 = (v11673 + v11669)
  t213 = (v11675 * v7044)
  t214 = (v11698 * v11629)
  t215 = (v11704 + v11700)
  t216 = (v11706 * v11417)
  t217 = (v11910 + v8378)
  t218 = (v11987 * v7933)
  t219 = (v11989 + v11940)
  t220 = (v12033 + v11404)
  t221 = (v12049 + v12041)
  t222 = (v12285 * v12283)
  t223 = (v12291 >> 0x20)
  t224 = (v12300 >> 0x3c)
  t225 = (v12293 >> (zext<64>(extract<7:0>(v12302)) & 0x3f))
  t226 = (v12309 ^ v12287)
  t227 = (v12320 * v12283)
  t228 = (v12329 ^ v12267)
  t229 = (v12327 * v12333)
  t230 = (v12318 ^ v12267)
  t231 = (v12363 ^ v12359)
  t232 = (v12316 * v12333)
  t233 = (v12275 ^ v12267)
  t234 = (v12381 ^ v12377)
  t235 = (v12273 * v12333)
  t236 = (v12395 ^ v12271)
  t237 = (v12281 * v12333)
  t238 = -(v12406)
  t239 = (v12422 * v12333)
  t240 = -(v12424)
  t241 = (v12440 * v12333)
  t242 = -(v12442)
  t243 = (v12279 * v12333)
  t244 = -(v12458)
  t245 = (v12277 * v12333)
  t246 = (v12478 - v12474)
  t247 = extract<63:56>(v2059)
  t248 = extract<55:48>(v2059)
  t249 = extract<47:40>(v2059)
  t250 = extract<39:32>(v2059)
  t251 = extract<31:24>(v2059)
  t252 = extract<23:16>(v2059)
  t253 = extract<15:8>(v2059)
  t254 = extract<63:56>(v2050)
  t255 = extract<55:48>(v2050)
  t256 = extract<47:40>(v2050)
  t257 = extract<39:32>(v2050)
  t258 = extract<31:24>(v2050)
  t259 = extract<23:16>(v2050)
  t260 = extract<15:8>(v2050)
  t261 = extract<63:56>(v2056)
  t262 = extract<55:48>(v2056)
  t263 = extract<47:40>(v2056)
  t264 = extract<39:32>(v2056)
  t265 = extract<31:24>(v2056)
  t266 = extract<23:16>(v2056)
  t267 = extract<15:8>(v2056)
  t268 = extract<63:56>(v2048)
  t269 = extract<55:48>(v2048)
  t270 = extract<47:40>(v2048)
  t271 = extract<39:32>(v2048)
  t272 = extract<31:24>(v2048)
  t273 = extract<23:16>(v2048)
  t274 = extract<15:8>(v2048)
  t275 = extract<63:56>(v2049)
  t276 = extract<55:48>(v2049)
  t277 = extract<47:40>(v2049)
  t278 = extract<39:32>(v2049)
  t279 = extract<31:24>(v2049)
  t280 = extract<23:16>(v2049)
  t281 = extract<15:8>(v2049)
  t282 = extract<63:56>(v2055)
  t283 = extract<55:48>(v2055)
  t284 = extract<47:40>(v2055)
  t285 = extract<39:32>(v2055)
  t286 = extract<31:24>(v2055)
  t287 = extract<23:16>(v2055)
  t288 = extract<15:8>(v2055)
  t289 = extract<63:56>(v2054)
  t290 = extract<55:48>(v2054)
  t291 = extract<47:40>(v2054)
  t292 = extract<39:32>(v2054)
  t293 = extract<31:24>(v2054)
  t294 = extract<23:16>(v2054)
  t295 = extract<15:8>(v2054)
  t296 = extract<63:56>(v2051)
  t297 = extract<55:48>(v2051)
  t298 = extract<47:40>(v2051)
  t299 = extract<39:32>(v2051)
  t300 = extract<31:24>(v2051)
  t301 = extract<23:16>(v2051)
  t302 = extract<15:8>(v2051)
  t303 = extract<63:56>(v2247)
  t304 = extract<55:48>(v2247)
  t305 = extract<47:40>(v2247)
  t306 = extract<39:32>(v2247)
  t307 = extract<31:24>(v2247)
  t308 = extract<23:16>(v2247)
  t309 = extract<15:8>(v2247)
  t310 = extract<63:56>(v2058)
  t311 = extract<55:48>(v2058)
  t312 = extract<47:40>(v2058)
  t313 = extract<39:32>(v2058)
  t314 = extract<31:24>(v2058)
  t315 = extract<23:16>(v2058)
  t316 = extract<15:8>(v2058)
  t317 = extract<63:56>(v2053)
  t318 = extract<55:48>(v2053)
  t319 = extract<47:40>(v2053)
  t320 = extract<39:32>(v2053)
  t321 = extract<31:24>(v2053)
  t322 = extract<23:16>(v2053)
  t323 = extract<15:8>(v2053)
  t324 = extract<63:56>(v2057)
  t325 = extract<55:48>(v2057)
  t326 = extract<47:40>(v2057)
  t327 = extract<39:32>(v2057)
  t328 = extract<31:24>(v2057)
  t329 = extract<23:16>(v2057)
  t330 = extract<15:8>(v2057)
  t331 = extract<63:56>(v2805)
  t332 = extract<55:48>(v2805)
  t333 = extract<47:40>(v2805)
  t334 = extract<39:32>(v2805)
  t335 = extract<31:24>(v2805)
  t336 = extract<23:16>(v2805)
  t337 = extract<15:8>(v2805)
  t338 = extract<63:56>(v2831)
  t339 = extract<55:48>(v2831)
  t340 = extract<47:40>(v2831)
  t341 = extract<39:32>(v2831)
  t342 = extract<31:24>(v2831)
  t343 = extract<23:16>(v2831)
  t344 = extract<15:8>(v2831)
  t345 = extract<63:56>(v2959)
  t346 = extract<55:48>(v2959)
  t347 = extract<47:40>(v2959)
  t348 = extract<39:32>(v2959)
  t349 = extract<31:24>(v2959)
  t350 = extract<23:16>(v2959)
  t351 = extract<15:8>(v2959)
  t352 = extract<63:56>(v2995)
  t353 = extract<55:48>(v2995)
  t354 = extract<47:40>(v2995)
  t355 = extract<39:32>(v2995)
  t356 = extract<31:24>(v2995)
  t357 = extract<23:16>(v2995)
  t358 = extract<15:8>(v2995)
  t359 = extract<63:56>(v3008)
  t360 = extract<55:48>(v3008)
  t361 = extract<47:40>(v3008)
  t362 = extract<39:32>(v3008)
  t363 = extract<31:24>(v3008)
  t364 = extract<23:16>(v3008)
  t365 = extract<15:8>(v3008)
  t366 = extract<63:56>(v3023)
  t367 = extract<55:48>(v3023)
  t368 = extract<47:40>(v3023)
  t369 = extract<39:32>(v3023)
  t370 = extract<31:24>(v3023)
  t371 = extract<23:16>(v3023)
  t372 = extract<15:8>(v3023)
  t373 = extract<63:56>(v3036)
  t374 = extract<55:48>(v3036)
  t375 = extract<47:40>(v3036)
  t376 = extract<39:32>(v3036)
  t377 = extract<31:24>(v3036)
  t378 = extract<23:16>(v3036)
  t379 = extract<15:8>(v3036)
  t380 = extract<63:56>(v3062)
  t381 = extract<55:48>(v3062)
  t382 = extract<47:40>(v3062)
  t383 = extract<39:32>(v3062)
  t384 = extract<31:24>(v3062)
  t385 = extract<23:16>(v3062)
  t386 = extract<15:8>(v3062)
  t387 = extract<63:56>(v3258)
  t388 = extract<55:48>(v3258)
  t389 = extract<47:40>(v3258)
  t390 = extract<39:32>(v3258)
  t391 = extract<31:24>(v3258)
  t392 = extract<23:16>(v3258)
  t393 = extract<15:8>(v3258)
  t394 = extract<63:56>(v3273)
  t395 = extract<55:48>(v3273)
  t396 = extract<47:40>(v3273)
  t397 = extract<39:32>(v3273)
  t398 = extract<31:24>(v3273)
  t399 = extract<23:16>(v3273)
  t400 = extract<15:8>(v3273)
  t401 = extract<63:56>(v3294)
  t402 = extract<55:48>(v3294)
  t403 = extract<47:40>(v3294)
  t404 = extract<39:32>(v3294)
  t405 = extract<31:24>(v3294)
  t406 = extract<23:16>(v3294)
  t407 = extract<15:8>(v3294)
  t408 = extract<63:56>(v3309)
  t409 = extract<55:48>(v3309)
  t410 = extract<47:40>(v3309)
  t411 = extract<39:32>(v3309)
  t412 = extract<31:24>(v3309)
  t413 = extract<23:16>(v3309)
  t414 = extract<15:8>(v3309)
  t415 = extract<31:0>((0x8 + v3330))
  t416 = (v3334 & 0x1fffffff)
  t417 = extract<63:56>(v3330)
  t418 = extract<55:48>(v3330)
  t419 = extract<47:40>(v3330)
  t420 = extract<39:32>(v3330)
  t421 = extract<31:24>(v3330)
  t422 = extract<23:16>(v3330)
  t423 = extract<15:8>(v3330)
  t424 = (v3337 - 0x8)
  t425 = (extract<31:0>(v3358) + extract<31:0>(v3380))
  t426 = (v3382 & 0x1fffffff)
  t427 = ((((v3374 == 1) ? 0x1 : 0x0) & ((v3421 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3409))
  t428 = zext<?>(v3449)
  t429 = extract<63:56>(v5698)
  t430 = extract<55:48>(v5698)
  t431 = extract<47:40>(v5698)
  t432 = extract<39:32>(v5698)
  t433 = extract<31:24>(v5698)
  t434 = extract<23:16>(v5698)
  t435 = extract<15:8>(v5698)
  t436 = extract<63:56>(v5721)
  t437 = extract<55:48>(v5721)
  t438 = extract<47:40>(v5721)
  t439 = extract<39:32>(v5721)
  t440 = extract<31:24>(v5721)
  t441 = extract<23:16>(v5721)
  t442 = extract<15:8>(v5721)
  t443 = extract<63:56>(v5858)
  t444 = extract<55:48>(v5858)
  t445 = extract<47:40>(v5858)
  t446 = extract<39:32>(v5858)
  t447 = extract<31:24>(v5858)
  t448 = extract<23:16>(v5858)
  t449 = extract<15:8>(v5858)
  t450 = extract<63:56>(v5893)
  t451 = extract<55:48>(v5893)
  t452 = extract<47:40>(v5893)
  t453 = extract<39:32>(v5893)
  t454 = extract<31:24>(v5893)
  t455 = extract<23:16>(v5893)
  t456 = extract<15:8>(v5893)
  t457 = extract<63:56>(v5952)
  t458 = extract<55:48>(v5952)
  t459 = extract<47:40>(v5952)
  t460 = extract<39:32>(v5952)
  t461 = extract<31:24>(v5952)
  t462 = extract<23:16>(v5952)
  t463 = extract<15:8>(v5952)
  t464 = extract<63:56>(v5988)
  t465 = extract<55:48>(v5988)
  t466 = extract<47:40>(v5988)
  t467 = extract<39:32>(v5988)
  t468 = extract<31:24>(v5988)
  t469 = extract<23:16>(v5988)
  t470 = extract<15:8>(v5988)
  t471 = extract<63:56>(v6023)
  t472 = extract<55:48>(v6023)
  t473 = extract<47:40>(v6023)
  t474 = extract<39:32>(v6023)
  t475 = extract<31:24>(v6023)
  t476 = extract<23:16>(v6023)
  t477 = extract<15:8>(v6023)
  t478 = extract<63:56>(v6185)
  t479 = extract<55:48>(v6185)
  t480 = extract<47:40>(v6185)
  t481 = extract<39:32>(v6185)
  t482 = extract<31:24>(v6185)
  t483 = extract<23:16>(v6185)
  t484 = extract<15:8>(v6185)
  t485 = extract<63:56>(v6613)
  t486 = extract<55:48>(v6613)
  t487 = extract<47:40>(v6613)
  t488 = extract<39:32>(v6613)
  t489 = extract<31:24>(v6613)
  t490 = extract<23:16>(v6613)
  t491 = extract<15:8>(v6613)
  t492 = extract<63:56>(v6617)
  t493 = extract<55:48>(v6617)
  t494 = extract<47:40>(v6617)
  t495 = extract<39:32>(v6617)
  t496 = extract<31:24>(v6617)
  t497 = extract<23:16>(v6617)
  t498 = extract<15:8>(v6617)
  t499 = extract<63:56>(v6637)
  t500 = extract<55:48>(v6637)
  t501 = extract<47:40>(v6637)
  t502 = extract<39:32>(v6637)
  t503 = extract<31:24>(v6637)
  t504 = extract<23:16>(v6637)
  t505 = extract<15:8>(v6637)
  t506 = extract<63:56>(v6633)
  t507 = extract<55:48>(v6633)
  t508 = extract<47:40>(v6633)
  t509 = extract<39:32>(v6633)
  t510 = extract<31:24>(v6633)
  t511 = extract<23:16>(v6633)
  t512 = extract<15:8>(v6633)
  t513 = extract<63:56>(v6591)
  t514 = extract<55:48>(v6591)
  t515 = extract<47:40>(v6591)
  t516 = extract<39:32>(v6591)
  t517 = extract<31:24>(v6591)
  t518 = extract<23:16>(v6591)
  t519 = extract<15:8>(v6591)
  t520 = extract<63:56>(v6647)
  t521 = extract<55:48>(v6647)
  t522 = extract<47:40>(v6647)
  t523 = extract<39:32>(v6647)
  t524 = extract<31:24>(v6647)
  t525 = extract<23:16>(v6647)
  t526 = extract<15:8>(v6647)
  t527 = extract<63:56>(v6625)
  t528 = extract<55:48>(v6625)
  t529 = extract<47:40>(v6625)
  t530 = extract<39:32>(v6625)
  t531 = extract<31:24>(v6625)
  t532 = extract<23:16>(v6625)
  t533 = extract<15:8>(v6625)
  t534 = extract<63:56>(v6837)
  t535 = extract<55:48>(v6837)
  t536 = extract<47:40>(v6837)
  t537 = extract<39:32>(v6837)
  t538 = extract<31:24>(v6837)
  t539 = extract<23:16>(v6837)
  t540 = extract<15:8>(v6837)
  t541 = extract<63:56>(v6807)
  t542 = extract<55:48>(v6807)
  t543 = extract<47:40>(v6807)
  t544 = extract<39:32>(v6807)
  t545 = extract<31:24>(v6807)
  t546 = extract<23:16>(v6807)
  t547 = extract<15:8>(v6807)
  t548 = extract<63:56>(v6831)
  t549 = extract<55:48>(v6831)
  t550 = extract<47:40>(v6831)
  t551 = extract<39:32>(v6831)
  t552 = extract<31:24>(v6831)
  t553 = extract<23:16>(v6831)
  t554 = extract<15:8>(v6831)
  t555 = extract<63:56>(v6800)
  t556 = extract<55:48>(v6800)
  t557 = extract<47:40>(v6800)
  t558 = extract<39:32>(v6800)
  t559 = extract<31:24>(v6800)
  t560 = extract<23:16>(v6800)
  t561 = extract<15:8>(v6800)
  t562 = extract<63:56>(v6852)
  t563 = extract<55:48>(v6852)
  t564 = extract<47:40>(v6852)
  t565 = extract<39:32>(v6852)
  t566 = extract<31:24>(v6852)
  t567 = extract<23:16>(v6852)
  t568 = extract<15:8>(v6852)
  t569 = extract<63:56>(v6849)
  t570 = extract<55:48>(v6849)
  t571 = extract<47:40>(v6849)
  t572 = extract<39:32>(v6849)
  t573 = extract<31:24>(v6849)
  t574 = extract<23:16>(v6849)
  t575 = extract<15:8>(v6849)
  t576 = extract<63:56>(v6619)
  t577 = extract<55:48>(v6619)
  t578 = extract<47:40>(v6619)
  t579 = extract<39:32>(v6619)
  t580 = extract<31:24>(v6619)
  t581 = extract<23:16>(v6619)
  t582 = extract<15:8>(v6619)
  t583 = extract<63:56>(v7044)
  t584 = extract<55:48>(v7044)
  t585 = extract<47:40>(v7044)
  t586 = extract<39:32>(v7044)
  t587 = extract<31:24>(v7044)
  t588 = extract<23:16>(v7044)
  t589 = extract<15:8>(v7044)
  t590 = extract<63:56>(v6840)
  t591 = extract<55:48>(v6840)
  t592 = extract<47:40>(v6840)
  t593 = extract<39:32>(v6840)
  t594 = extract<31:24>(v6840)
  t595 = extract<23:16>(v6840)
  t596 = extract<15:8>(v6840)
  t597 = extract<63:56>(v6846)
  t598 = extract<55:48>(v6846)
  t599 = extract<47:40>(v6846)
  t600 = extract<39:32>(v6846)
  t601 = extract<31:24>(v6846)
  t602 = extract<23:16>(v6846)
  t603 = extract<15:8>(v6846)
  t604 = extract<63:56>(v6834)
  t605 = extract<55:48>(v6834)
  t606 = extract<47:40>(v6834)
  t607 = extract<39:32>(v6834)
  t608 = extract<31:24>(v6834)
  t609 = extract<23:16>(v6834)
  t610 = extract<15:8>(v6834)
  t611 = (v7911 - v7918)
  t612 = (extract<31:0>(v7930) & extract<31:0>(v7858))
  t613 = extract<63:56>(v7933)
  t614 = extract<55:48>(v7933)
  t615 = extract<47:40>(v7933)
  t616 = extract<39:32>(v7933)
  t617 = extract<31:24>(v7932)
  t618 = extract<23:16>(v7932)
  t619 = extract<15:8>(v7932)
  t620 = extract<63:56>(v7629)
  t621 = extract<55:48>(v7629)
  t622 = extract<47:40>(v7629)
  t623 = extract<39:32>(v7629)
  t624 = extract<31:24>(v7629)
  t625 = extract<23:16>(v7629)
  t626 = extract<15:8>(v7629)
  t627 = (v8284 - v8291)
  t628 = extract<63:56>(v8378)
  t629 = extract<55:48>(v8378)
  t630 = extract<47:40>(v8378)
  t631 = extract<39:32>(v8378)
  t632 = extract<31:24>(v8378)
  t633 = extract<23:16>(v8378)
  t634 = extract<15:8>(v8378)
  t635 = extract<63:56>(v8454)
  t636 = extract<55:48>(v8454)
  t637 = extract<47:40>(v8454)
  t638 = extract<39:32>(v8454)
  t639 = extract<31:24>(v8454)
  t640 = extract<23:16>(v8454)
  t641 = extract<15:8>(v8454)
  t642 = extract<63:56>(v8801)
  t643 = extract<55:48>(v8801)
  t644 = extract<47:40>(v8801)
  t645 = extract<39:32>(v8801)
  t646 = extract<31:24>(v8801)
  t647 = extract<23:16>(v8801)
  t648 = extract<15:8>(v8801)
  t649 = extract<63:56>(v8816)
  t650 = extract<55:48>(v8816)
  t651 = extract<47:40>(v8816)
  t652 = extract<39:32>(v8816)
  t653 = extract<31:24>(v8816)
  t654 = extract<23:16>(v8816)
  t655 = extract<15:8>(v8816)
  t656 = ((v8840 == 1) ? 0x1 : 0x0)
  t657 = extract<63:56>(v10766)
  t658 = extract<55:48>(v10766)
  t659 = extract<47:40>(v10766)
  t660 = extract<39:32>(v10766)
  t661 = extract<31:24>(v10766)
  t662 = extract<23:16>(v10766)
  t663 = extract<15:8>(v10766)
  t664 = extract<63:56>(v11122)
  t665 = extract<55:48>(v11122)
  t666 = extract<47:40>(v11122)
  t667 = extract<39:32>(v11122)
  t668 = extract<31:24>(v11122)
  t669 = extract<23:16>(v11122)
  t670 = extract<15:8>(v11122)
  t671 = extract<63:56>(v11137)
  t672 = extract<55:48>(v11137)
  t673 = extract<47:40>(v11137)
  t674 = extract<39:32>(v11137)
  t675 = extract<31:24>(v11137)
  t676 = extract<23:16>(v11137)
  t677 = extract<15:8>(v11137)
  t678 = extract<63:56>(v11404)
  t679 = extract<55:48>(v11404)
  t680 = extract<47:40>(v11404)
  t681 = extract<39:32>(v11404)
  t682 = extract<31:24>(v11404)
  t683 = extract<23:16>(v11404)
  t684 = extract<15:8>(v11404)
  t685 = extract<63:56>(v11419)
  t686 = extract<55:48>(v11419)
  t687 = extract<47:40>(v11419)
  t688 = extract<39:32>(v11419)
  t689 = extract<31:24>(v11419)
  t690 = extract<23:16>(v11419)
  t691 = extract<15:8>(v11419)
  t692 = extract<63:56>(v11504)
  t693 = extract<55:48>(v11504)
  t694 = extract<47:40>(v11504)
  t695 = extract<39:32>(v11504)
  t696 = extract<31:24>(v11504)
  t697 = extract<23:16>(v11504)
  t698 = extract<15:8>(v11504)
  t699 = (0x69 & (0xfe | (((v8840 == 1) ? 0x1 : 0x0) | 0x1)))
  t700 = zext<?>(v11617)
  t701 = (v11618 & 0x1)
  t702 = extract<63:56>(v11652)
  t703 = extract<55:48>(v11652)
  t704 = extract<47:40>(v11652)
  t705 = extract<39:32>(v11652)
  t706 = extract<31:24>(v11652)
  t707 = extract<23:16>(v11652)
  t708 = extract<15:8>(v11652)
  t709 = extract<63:56>(v11683)
  t710 = extract<55:48>(v11683)
  t711 = extract<47:40>(v11683)
  t712 = extract<39:32>(v11683)
  t713 = extract<31:24>(v11683)
  t714 = extract<23:16>(v11683)
  t715 = extract<15:8>(v11683)
  t716 = extract<63:56>(v11714)
  t717 = extract<55:48>(v11714)
  t718 = extract<47:40>(v11714)
  t719 = extract<39:32>(v11714)
  t720 = extract<31:24>(v11714)
  t721 = extract<23:16>(v11714)
  t722 = extract<15:8>(v11714)
  t723 = extract<63:56>(v12107)
  t724 = extract<55:48>(v12107)
  t725 = extract<47:40>(v12107)
  t726 = extract<39:32>(v12107)
  t727 = extract<31:24>(v12107)
  t728 = extract<23:16>(v12107)
  t729 = extract<15:8>(v12107)
  t730 = extract<63:56>(v12111)
  t731 = extract<55:48>(v12111)
  t732 = extract<47:40>(v12111)
  t733 = extract<39:32>(v12111)
  t734 = extract<31:24>(v12111)
  t735 = extract<23:16>(v12111)
  t736 = extract<15:8>(v12111)
  t737 = extract<63:56>(v12131)
  t738 = extract<55:48>(v12131)
  t739 = extract<47:40>(v12131)
  t740 = extract<39:32>(v12131)
  t741 = extract<31:24>(v12131)
  t742 = extract<23:16>(v12131)
  t743 = extract<15:8>(v12131)
  t744 = extract<63:56>(v12127)
  t745 = extract<55:48>(v12127)
  t746 = extract<47:40>(v12127)
  t747 = extract<39:32>(v12127)
  t748 = extract<31:24>(v12127)
  t749 = extract<23:16>(v12127)
  t750 = extract<15:8>(v12127)
  t751 = extract<63:56>(v12085)
  t752 = extract<55:48>(v12085)
  t753 = extract<47:40>(v12085)
  t754 = extract<39:32>(v12085)
  t755 = extract<31:24>(v12085)
  t756 = extract<23:16>(v12085)
  t757 = extract<15:8>(v12085)
  t758 = extract<63:56>(v12141)
  t759 = extract<55:48>(v12141)
  t760 = extract<47:40>(v12141)
  t761 = extract<39:32>(v12141)
  t762 = extract<31:24>(v12141)
  t763 = extract<23:16>(v12141)
  t764 = extract<15:8>(v12141)
  t765 = extract<63:56>(v12119)
  t766 = extract<55:48>(v12119)
  t767 = extract<47:40>(v12119)
  t768 = extract<39:32>(v12119)
  t769 = extract<31:24>(v12119)
  t770 = extract<23:16>(v12119)
  t771 = extract<15:8>(v12119)
  t772 = extract<63:56>(v12269)
  t773 = extract<55:48>(v12269)
  t774 = extract<47:40>(v12269)
  t775 = extract<39:32>(v12269)
  t776 = extract<31:24>(v12269)
  t777 = extract<23:16>(v12269)
  t778 = extract<15:8>(v12269)
  t779 = extract<7:0>(v12480)
  t780 = (0x2 * extract<7:0>(v12480))
  t781 = (0x3 * extract<7:0>(v12480))
  t782 = (0x4 * extract<7:0>(v12480))
  t783 = (0x5 * extract<7:0>(v12480))
  t784 = (0x6 * extract<7:0>(v12480))
  t785 = (0x7 * extract<7:0>(v12480))
  t786 = (0x8 * extract<7:0>(v12480))
  t787 = (0x9 * extract<7:0>(v12480))
  t788 = (0xa * extract<7:0>(v12480))
  t789 = (0xb * extract<7:0>(v12480))
  t790 = (0xc * extract<7:0>(v12480))
  t791 = (0xd * extract<7:0>(v12480))
  t792 = (0xe * extract<7:0>(v12480))
  t793 = (0xf * extract<7:0>(v12480))
  t794 = (0x10 * extract<7:0>(v12480))
  t795 = (0x11 * extract<7:0>(v12480))
  t796 = (0x12 * extract<7:0>(v12480))
  t797 = (0x13 * extract<7:0>(v12480))
  t798 = (0x14 * extract<7:0>(v12480))
  t799 = (0x15 * extract<7:0>(v12480))
  t800 = (0x16 * extract<7:0>(v12480))
  t801 = (0x17 * extract<7:0>(v12480))
  t802 = (0x18 * extract<7:0>(v12480))
  t803 = (0x19 * extract<7:0>(v12480))
  t804 = (0x1a * extract<7:0>(v12480))
  t805 = (0x1b * extract<7:0>(v12480))
  t806 = (0x1c * extract<7:0>(v12480))
  t807 = (0x1d * extract<7:0>(v12480))
  t808 = (0x1e * extract<7:0>(v12480))
  t809 = (0x1f * extract<7:0>(v12480))
  t810 = (0x20 * extract<7:0>(v12480))
  t811 = (0x21 * extract<7:0>(v12480))
  t812 = (0x22 * extract<7:0>(v12480))
  t813 = (0x23 * extract<7:0>(v12480))
  t814 = (0x24 * extract<7:0>(v12480))
  t815 = (0x25 * extract<7:0>(v12480))
  t816 = (0x26 * extract<7:0>(v12480))
  t817 = (0x27 * extract<7:0>(v12480))
  t818 = (0x28 * extract<7:0>(v12480))
  t819 = (0x29 * extract<7:0>(v12480))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1813575e5: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180e1ec2d: mov rbp, rsp
    rbp = v2770;

    // 0x180e1ec37: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180e1ec3f: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180e1ec48: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180e1ec54: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x180e1ec63: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x180e1ec8b: mov r9, rsi
    r9 = v2872;

    // 0x180e1ecb6: setb bl
    rbx = t1;

    // 0x180e1ecb9: add rdi, rax
    rdi = t2;

    // 0x180e1ecc3: mov rsi, rdx
    rsi = v2937;

    // 0x180e1ecc6: sub rsi, rdi
    rsi = t3;

    // 0x180e1ecd3: add r8, rsi
    r8 = t4;

    // 0x180e1ecd6: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180e1ecdf: or bl, r9b
    rbx = t1;

    // 0x180e1ece9: add r8, rdi
    r8 = v2929;

    // 0x180e1ecec: mov rax, r12
    rax = v2673;

    // 0x180e1ecef: mov r12, qword ptr [r12 + 0xa0]
    r12 = v2055;

    // 0x180e1ecfe: mov rdi, qword ptr [rax + 0xb8]
    rdi = v2054;

    // 0x180e1ed0c: mov r9, qword ptr [rax + 0xc0]
    r9 = v2398;

    // 0x180e1ed13: mov r13, qword ptr [rax + 0xf0]
    r13 = v2247;

    // 0x180e1ed21: mov rdi, qword ptr [rax + 0x138]
    rdi = v2053;

    // 0x180e1ed2f: mov rcx, qword ptr [rax + 0x170]
    rcx = v2411;

    // 0x180e1ed3a: mov r15, qword ptr [rax + 0x178]
    r15 = v2057;

    // 0x180e1ed45: mov rbx, qword ptr [rax + 0x80]
    rbx = v2049;

    // 0x180e1ed53: mov r11, qword ptr [rax + 0xc8]
    r11 = v2051;

    // 0x180e1ed79: mov rcx, r10
    rcx = v2844;

    // 0x180e1ed7c: mov r8, rdx
    r8 = v2937;

    // 0x180e1ed82: mov rax, r9
    rax = v3021;

    // 0x180e1ed85: mov r9, r8
    r9 = v3118;

    // 0x180e1ed9f: add rdi, r10
    rdi = v3152;

    // 0x180e1edd8: mov r10, rax
    r10 = v3126;

    // 0x180e1ede2: add rdi, r9
    rdi = v3214;

    // 0x180e1edfd: imul r15, rsi
    r15 = t5;

    // 0x180e1ee08: add rbx, r15
    rbx = t6;

    // 0x180e1ee1c: imul r13, rsi
    r13 = t7;

    // 0x180e1ee27: add r11, r13
    r11 = t8;

    // 0x180e1ee3b: imul rax, r12
    rax = t9;

    // 0x180e1ee3f: lea esi, [rax + 8]
    rsi = t10;

    // 0x180e1ee42: and esi, 0x1fffffff
    rsi = t11;

    // 0x180e1ee48: mov r8, rax
    r8 = v3330;

    // 0x180e1ee52: shr r8, 0x1d
    r8 = t12;

    // 0x180e1ee5b: setb dil
    rdi = t13;

    // 0x180e1ee5f: add r8d, edi
    r8 = t14;

    // 0x180e1ee62: mov r9, r8
    r9 = v3383;

    // 0x180e1ee65: shl r9, 0x1d
    r9 = t15;

    // 0x180e1ee69: or rsi, r9
    rsi = t16;

    // 0x180e1ee6c: mov r9, rax
    r9 = v3330;

    // 0x180e1ee6f: shr r9, 0x3a
    r9 = t17;

    // 0x180e1ee7a: sete bl
    rbx = t18;

    // 0x180e1ee7d: and dil, bl
    rdi = t19;

    // 0x180e1ee80: add dil, r9b
    rdi = t20;

    // 0x180e1ee8d: and r8, rsi
    r8 = t21;

    // 0x180e1ee90: movzx esi, dil
    rsi = t22;

    // 0x180e1ee94: shl rsi, 0x3a
    rsi = t23;

    // 0x180e1ee98: or r8, rsi
    r8 = t24;

    // 0x180e1eea8: mov r12, rcx
    r12 = v3114;

    // 0x180e1eeae: sub rsi, r8
    rsi = t25;

    // 0x180e1eebb: add rdi, rsi
    rdi = t26;

    // 0x180e1eebe: mov r15, qword ptr [rbp - 0x20]
    r15 = v2904;

    // 0x180e1eec2: imul rdi, r15
    rdi = v3496;

    // 0x180e1eec6: sub rdx, r8
    rdx = t27;

    // 0x180e1eec9: lea rsi, [rdi + r8]
    rsi = t28;

    // 0x180e1eecd: sub rdx, rdi
    rdx = t29;

    // 0x180e1eed0: mov r13, qword ptr [rbp - 0x18]
    r13 = v2872;

    // 0x180e1eee6: mov r8, rax
    r8 = v3534;

    // 0x180e1eee9: mov rdx, rax
    rdx = v3534;

    // 0x180e1eeec: xor r8, rsi
    r8 = v3536;

    // 0x180e1eef3: mov rcx, r8
    rcx = v3549;

    // 0x180e1eefa: mov rax, r8
    rax = v3549;

    // 0x180e1ef0e: mov r10, rdx
    r10 = v3540;

    // 0x180e1ef11: xor r10, r9
    r10 = v3578;

    // 0x180e1ef18: mov rcx, r10
    rcx = v3589;

    // 0x180e1ef1f: mov rdi, r10
    rdi = v3589;

    // 0x180e1ef41: mov r9, rdx
    r9 = v3540;

    // 0x180e1ef44: xor r9, r8
    r9 = v3640;

    // 0x180e1ef4b: mov rcx, r9
    rcx = v3651;

    // 0x180e1ef52: mov rsi, r9
    rsi = v3651;

    // 0x180e1ef70: mov r9, rdx
    r9 = v3540;

    // 0x180e1ef7a: xor r9, r8
    r9 = v3698;

    // 0x180e1ef81: mov rcx, r9
    rcx = v3720;

    // 0x180e1ef88: mov r10, r9
    r10 = v3720;

    // 0x180e1efdf: mov r9, rdx
    r9 = v3540;

    // 0x180e1efe2: xor r9, r8
    r9 = v3829;

    // 0x180e1efe9: mov rcx, r9
    rcx = v3840;

    // 0x180e1eff0: mov r10, r9
    r10 = v3840;

    // 0x180e1f02c: mov r14, qword ptr [rbp - 0x10]
    r14 = v3170;

    // 0x180e1f030: mov r9, r14
    r9 = v3921;

    // 0x180e1f033: xor r9, r8
    r9 = v3919;

    // 0x180e1f03a: mov rcx, r9
    rcx = v3932;

    // 0x180e1f041: mov rdi, r9
    rdi = v3932;

    // 0x180e1f055: mov r11, r14
    r11 = v3921;

    // 0x180e1f058: xor r11, r10
    r11 = v3961;

    // 0x180e1f05f: mov rcx, r11
    rcx = v3972;

    // 0x180e1f066: mov rbx, r11
    rbx = v3972;

    // 0x180e1f098: mov r10, r14
    r10 = v3921;

    // 0x180e1f09b: xor r10, r8
    r10 = v4039;

    // 0x180e1f0a2: mov rcx, r10
    rcx = v4050;

    // 0x180e1f0a9: mov r11, r10
    r11 = v4050;

    // 0x180e1f0e5: sub r8, rsi
    r8 = v4130;

    // 0x180e1f0e8: imul r8, rax
    r8 = v4132;

    // 0x180e1f0fc: mov r10, r14
    r10 = v3921;

    // 0x180e1f0ff: xor r10, r9
    r10 = v4153;

    // 0x180e1f106: mov rcx, r10
    rcx = v4164;

    // 0x180e1f10d: mov r11, r10
    r11 = v4164;

    // 0x180e1f136: mov r11, rax
    r11 = v4235;

    // 0x180e1f143: mov r10, r14
    r10 = v3921;

    // 0x180e1f146: xor r10, r9
    r10 = v4239;

    // 0x180e1f14d: mov rcx, r10
    rcx = v4250;

    // 0x180e1f154: mov rax, r10
    rax = v4250;

    // 0x180e1f17a: add r8, rsi
    r8 = v4140;

    // 0x180e1f17d: mov rcx, rax
    rcx = v4310;

    // 0x180e1f194: add r14, r8
    r14 = v4328;

    // 0x180e1f1a1: mov r15, qword ptr [rbp - 8]
    r15 = v3049;

    // 0x180e1f1a5: mov rdi, r15
    rdi = v4370;

    // 0x180e1f1a8: xor rdi, rsi
    rdi = v4368;

    // 0x180e1f1af: mov rcx, rdi
    rcx = v4381;

    // 0x180e1f1b6: mov rdx, rdi
    rdx = v4381;

    // 0x180e1f1ca: mov r9, r15
    r9 = v4370;

    // 0x180e1f1cd: xor r9, r8
    r9 = v4410;

    // 0x180e1f1d4: mov rcx, r9
    rcx = v4421;

    // 0x180e1f1db: mov r10, r9
    r10 = v4421;

    // 0x180e1f20d: mov r8, r15
    r8 = v4370;

    // 0x180e1f210: xor r8, rdi
    r8 = v4488;

    // 0x180e1f217: mov rcx, r8
    rcx = v4499;

    // 0x180e1f21e: mov r9, r8
    r9 = v4499;

    // 0x180e1f23f: mov r9, r12
    r9 = v3476;

    // 0x180e1f245: mov r10, r13
    r10 = v3528;

    // 0x180e1f273: mov rdi, r15
    rdi = v4370;

    // 0x180e1f276: xor rdi, rsi
    rdi = v4604;

    // 0x180e1f27d: mov rcx, rdi
    rcx = v4615;

    // 0x180e1f284: mov r8, rdi
    r8 = v4615;

    // 0x180e1f2b5: mov rdi, rcx
    rdi = v4685;

    // 0x180e1f2c6: mov rsi, r15
    rsi = v4370;

    // 0x180e1f2c9: xor rsi, rax
    rsi = v4705;

    // 0x180e1f2d0: mov rcx, rsi
    rcx = v4716;

    // 0x180e1f2d7: mov r8, rsi
    r8 = v4716;

    // 0x180e1f2f2: mov rax, r8
    rax = v4756;

    // 0x180e1f2f8: sub rax, r12
    rax = v4776;

    // 0x180e1f319: mov r10, r9
    r10 = v4555;

    // 0x180e1f331: mov rdi, r15
    rdi = v4370;

    // 0x180e1f334: xor rdi, rsi
    rdi = v4831;

    // 0x180e1f33b: mov rcx, rdi
    rcx = v4842;

    // 0x180e1f342: mov rdx, rdi
    rdx = v4842;

    // 0x180e1f35d: mov rdi, r15
    rdi = v4370;

    // 0x180e1f360: xor rdi, rsi
    rdi = v4882;

    // 0x180e1f367: mov rcx, rdi
    rcx = v4893;

    // 0x180e1f36e: mov r13, rdi
    r13 = v4893;

    // 0x180e1f38c: mov rdi, r15
    rdi = v4370;

    // 0x180e1f38f: xor rdi, rsi
    rdi = v4940;

    // 0x180e1f396: mov rcx, rdi
    rcx = v4951;

    // 0x180e1f39d: mov r9, rdi
    r9 = v4951;

    // 0x180e1f3d5: add rdi, r14
    rdi = v4360;

    // 0x180e1f3ed: mov rbx, r9
    rbx = v5045;

    // 0x180e1f404: mov r9, r15
    r9 = v4370;

    // 0x180e1f407: xor r9, rdx
    r9 = v5073;

    // 0x180e1f40e: mov rcx, r9
    rcx = v5084;

    // 0x180e1f415: mov r10, r9
    r10 = v5084;

    // 0x180e1f441: mov rdx, rcx
    rdx = v5157;

    // 0x180e1f44e: mov rax, r15
    rax = v4370;

    // 0x180e1f463: mov rcx, r15
    rcx = v4370;

    // 0x180e1f495: xor rax, r10
    rax = v5238;

    // 0x180e1f49c: mov rcx, rax
    rcx = v5247;

    // 0x180e1f4a3: mov r15, rax
    r15 = v5247;

    // 0x180e1f4bd: mov rax, r15
    rax = v5296;

    // 0x180e1f4c3: sub rax, r12
    rax = v5305;

    // 0x180e1f4c6: sub rax, r8
    rax = v5313;

    // 0x180e1f4c9: sub rax, rsi
    rax = v5321;

    // 0x180e1f4dd: add rdi, rsi
    rdi = v5347;

    // 0x180e1f4f1: mov r13, rdx
    r13 = v5278;

    // 0x180e1f4f8: add rax, rcx
    rax = v5365;

    // 0x180e1f4fb: mov r12, rax
    r12 = v5390;

    // 0x180e1f50c: mov rdx, qword ptr [rbp - 0x88]
    rdx = v4555;

    // 0x180e1f53a: mov r9, qword ptr [rbp - 0x98]
    r9 = v4112;

    // 0x180e1f541: imul rsi, r9
    rsi = v5449;

    // 0x180e1f545: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2805;

    // 0x180e1f549: sub rcx, rax
    rcx = t30;

    // 0x180e1f54c: sub rcx, rsi
    rcx = t31;

    // 0x180e1f54f: mov rdx, rcx
    rdx = v5473;

    // 0x180e1f55c: add rcx, rdx
    rcx = t32;

    // 0x180e1f56f: mov r8, qword ptr [rbp - 0xc8]
    r8 = v3258;

    // 0x180e1f576: add r8, qword ptr [rbp - 0xe8]
    r8 = t33;

    // 0x180e1f57d: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3170;

    // 0x180e1f581: mov r11, qword ptr [rbp - 0xa8]
    r11 = v3540;

    // 0x180e1f588: sub rdx, r11
    rdx = v5521;

    // 0x180e1f58b: mov r14, qword ptr [rbp - 0x40]
    r14 = v4281;

    // 0x180e1f58f: mov rsi, r14
    rsi = v5533;

    // 0x180e1f592: or rsi, r9
    rsi = v5457;

    // 0x180e1f599: mov rdi, rdx
    rdi = v5544;

    // 0x180e1f59c: imul r8, rsi
    r8 = v5513;

    // 0x180e1f5a0: mov r10, qword ptr [rbp - 0x18]
    r10 = v4685;

    // 0x180e1f5a4: or r10, rbx
    r10 = v5051;

    // 0x180e1f5ab: or r10, qword ptr [rbp - 0x20]
    r10 = v4578;

    // 0x180e1f5af: mov rbx, r13
    rbx = v5377;

    // 0x180e1f5b2: or rbx, r10
    rbx = v5574;

    // 0x180e1f5b5: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2959;

    // 0x180e1f5b9: sub rdx, r11
    rdx = v5590;

    // 0x180e1f5bc: sub rdx, rdi
    rdx = v5592;

    // 0x180e1f5c3: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3273;

    // 0x180e1f5ca: sub rsi, r8
    rsi = t34;

    // 0x180e1f5d1: or rbx, r14
    rbx = v5533;

    // 0x180e1f5d8: add rax, rcx
    rax = v5503;

    // 0x180e1f5db: mov r14, qword ptr [rbp - 0x90]
    r14 = v2993;

    // 0x180e1f5e9: add rdi, r11
    rdi = v5523;

    // 0x180e1f5ec: add rdx, rdi
    rdx = v5669;

    // 0x180e1f5fd: imul rax, qword ptr [rbp - 0x50]
    rax = t35;

    // 0x180e1f606: add r8, rax
    r8 = t36;

    // 0x180e1f609: add rsi, r8
    rsi = v5713;

    // 0x180e1f613: mov r8, qword ptr [rbp - 0xe0]
    r8 = v3294;

    // 0x180e1f61a: add r8, r11
    r8 = v5740;

    // 0x180e1f627: mov r13, qword ptr [rbp - 0xb0]
    r13 = v3901;

    // 0x180e1f640: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v3309;

    // 0x180e1f64b: sub r8, r13
    r8 = v5742;

    // 0x180e1f64e: imul r8, r9
    r8 = v5770;

    // 0x180e1f652: mov rax, qword ptr [rbp - 0x48]
    rax = v3092;

    // 0x180e1f656: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5184;

    // 0x180e1f65a: add rcx, rax
    rcx = v5782;

    // 0x180e1f66b: add rax, r11
    rax = v5798;

    // 0x180e1f66e: imul rax, r9
    rax = v5800;

    // 0x180e1f676: mov rax, r9
    rax = v5457;

    // 0x180e1f679: or rax, qword ptr [rbp - 8]
    rax = v5823;

    // 0x180e1f67d: or rax, r10
    rax = v5825;

    // 0x180e1f68a: imul r10, qword ptr [rbp - 0x100]
    r10 = t37;

    // 0x180e1f692: mov r9, qword ptr [rbp - 0x40]
    r9 = v4281;

    // 0x180e1f696: or rax, r9
    rax = v5832;

    // 0x180e1f699: imul r10, rax
    r10 = v5841;

    // 0x180e1f69d: add r10, qword ptr [rbp - 0xf0]
    r10 = t38;

    // 0x180e1f6b5: imul r10, rax
    r10 = v5877;

    // 0x180e1f6c6: imul r12, qword ptr [rbp - 0x110]
    r12 = v3008;

    // 0x180e1f6df: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3023;

    // 0x180e1f6e6: imul r10, rdx
    r10 = t39;

    // 0x180e1f6ea: sub rsi, r13
    rsi = v5764;

    // 0x180e1f6ed: add r13, r10
    r13 = v5912;

    // 0x180e1f6f0: add r13, r8
    r13 = t40;

    // 0x180e1f6f3: sub rsi, r8
    rsi = t41;

    // 0x180e1f6fa: add rsi, r13
    rsi = v5932;

    // 0x180e1f711: imul rbx, rdx
    rbx = t42;

    // 0x180e1f715: imul rbx, rax
    rbx = v5980;

    // 0x180e1f719: add rbx, r10
    rbx = t43;

    // 0x180e1f72d: imul r10, rax
    r10 = v6007;

    // 0x180e1f73e: imul rbx, qword ptr [rbp - 0x118]
    rbx = v3036;

    // 0x180e1f75c: add r10, qword ptr [rbp - 0x38]
    r10 = v5184;

    // 0x180e1f760: mov rdx, qword ptr [rbp - 0x78]
    rdx = v5165;

    // 0x180e1f764: add rdx, rcx
    rdx = v5794;

    // 0x180e1f767: sub r10, rcx
    r10 = v6044;

    // 0x180e1f76a: mov r13, r9
    r13 = v5845;

    // 0x180e1f771: add rcx, r10
    rcx = v6072;

    // 0x180e1f774: mov r8, qword ptr [rbp - 0x68]
    r8 = v5201;

    // 0x180e1f778: sub r8, rcx
    r8 = v6084;

    // 0x180e1f77b: mov r9, qword ptr [rbp - 0x60]
    r9 = v5223;

    // 0x180e1f77f: sub r9, rcx
    r9 = v6094;

    // 0x180e1f782: mov rsi, qword ptr [rbp - 0x20]
    rsi = v4578;

    // 0x180e1f78a: mov r12, qword ptr [rbp - 8]
    r12 = v5278;

    // 0x180e1f78e: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5556;

    // 0x180e1f792: or rcx, r12
    rcx = v6110;

    // 0x180e1f795: sub r9, r8
    r9 = v6096;

    // 0x180e1f79c: add r10, rdx
    r10 = v6054;

    // 0x180e1f79f: add r10, r8
    r10 = v6106;

    // 0x180e1f7a2: add r10, r9
    r10 = v6129;

    // 0x180e1f7b9: imul rcx, qword ptr [rbp - 0x50]
    rcx = t44;

    // 0x180e1f7be: imul rcx, rax
    rcx = v6177;

    // 0x180e1f7c2: add rcx, qword ptr [rbp - 0x30]
    rcx = t45;

    // 0x180e1f7cd: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3785;

    // 0x180e1f7d4: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v4310;

    // 0x180e1f7ef: add rax, rcx
    rax = v6204;

    // 0x180e1f7f2: mov rcx, qword ptr [rbp - 0x120]
    rcx = v2818;

    // 0x180e1f7f9: add rdi, rcx
    rdi = v6238;

    // 0x180e1f817: sub rcx, rdx
    rcx = v6256;

    // 0x180e1f827: mov rbx, qword ptr [rbp - 0x18]
    rbx = v4685;

    // 0x180e1f83d: sub r10, rcx
    r10 = v6304;

    // 0x180e1f846: sub r15, rdx
    r15 = v6322;

    // 0x180e1f849: sub r15, r8
    r15 = v6330;

    // 0x180e1f84c: mov r8, qword ptr [rbp - 0x70]
    r8 = v5045;

    // 0x180e1f854: sub r15, r10
    r15 = v6338;

    // 0x180e1f868: add rax, rcx
    rax = v6370;

    // 0x180e1f86b: add rax, r10
    rax = v6378;

    // 0x180e1f87b: mov r9, r12
    r9 = v6110;

    // 0x180e1f882: add rcx, rdx
    rcx = v6396;

    // 0x180e1f88c: mov rcx, r13
    rcx = v6070;

    // 0x180e1f88f: or rcx, rsi
    rcx = v6104;

    // 0x180e1f892: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5808;

    // 0x180e1f8aa: sub r11, rax
    r11 = v6440;

    // 0x180e1f8be: or r9, r8
    r9 = v6346;

    // 0x180e1f8c1: sub r11, rcx
    r11 = v6462;

    // 0x180e1f8d8: add rdi, rax
    rdi = v6513;

    // 0x180e1f8db: add rdi, rcx
    rdi = v6521;

    // 0x180e1f8de: add rdi, rdx
    rdi = v6529;

    // 0x180e1f8f2: mov r12, r14
    r12 = v5645;

    // 0x180e1f8fc: pop rbp
    rbp = v2057;

    // 0x1803964b7: mov rsp, r12
    rsp = v6563;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5637;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5677;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5721;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v5858;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v5893;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v5952;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v5988;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v6023;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v6149;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v6185;

    // 0x180019c50: mov r15, r8
    r15 = v6597;

    // 0x180019c53: mov rbp, rdx
    rbp = v6607;

    // 0x180019c56: mov rsi, rcx
    rsi = v6605;

    // 0x180019c59: mov r14, qword ptr [rsp + 0xd0]
    r14 = v3092;

    // 0x180019c6b: mov rdi, r9
    rdi = v6619;

    // 0x180019c6e: imul rdi, rdx
    rdi = t46;

    // 0x180019c72: mov r8, rdi
    r8 = v6785;

    // 0x180019c75: shr r8, 0x20
    r8 = t47;

    // 0x180019c79: mov rcx, rdi
    rcx = v6785;

    // 0x180019c7c: shr rcx, 0x3c
    rcx = t48;

    // 0x180019c80: shr r8, cl
    r8 = t49;

    // 0x180019e8d: pop rbx
    rbx = v6625;

    // 0x180019e8e: pop rbp
    rbp = v6647;

    // 0x180019e8f: pop rdi
    rdi = v6591;

    // 0x180019e90: pop rsi
    rsi = v6633;

    // 0x180019e91: pop r12
    r12 = v6627;

    // 0x180019e93: pop r13
    r13 = v6637;

    // 0x180019e95: pop r14
    r14 = v6617;

    // 0x180019e97: pop r15
    r15 = v6613;

    // 0x180390143: pop rax
    rax = v6645;

    // 0x18039025e: pop rbx
    rbx = v6831;

    // 0x18039025f: pop rax
    rax = v6920;

    // 0x1803901b4: pop rax
    rax = v7047;

    // 0x18016f8d9: mov rax, qword ptr [r12]
    rax = v7474;

    // 0x180ec3fc5: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v6849;

    // 0x180ec3fd7: mov rdi, rdx
    rdi = v7587;

    // 0x180ec3fda: xor rdi, rax
    rdi = t50;

    // 0x180ec3fdd: imul rdi, rax
    rdi = t51;

    // 0x180ec3fe1: mov rcx, rdi
    rcx = v7600;

    // 0x180ec3fe4: shr rcx, 0x3c
    rcx = t52;

    // 0x180ec3fe8: mov rsi, rdi
    rsi = v7600;

    // 0x180ec3feb: shr rsi, 0x20
    rsi = t53;

    // 0x180ec3fef: shr rsi, cl
    rsi = t54;

    // 0x180ec3ff2: mov r14, qword ptr [r12 + 0xc8]
    r14 = v6619;

    // 0x180ec3ffa: xor rsi, rdi
    rsi = t55;

    // 0x180ec3ffd: imul rsi, rax
    rsi = t56;

    // 0x180ec400b: mov rdi, rdx
    rdi = v7587;

    // 0x180ec400e: xor rdi, rax
    rdi = t57;

    // 0x180ec4011: imul rdi, rax
    rdi = t58;

    // 0x180ec4015: mov rcx, rdi
    rcx = v7653;

    // 0x180ec4018: shr rcx, 0x3c
    rcx = t59;

    // 0x180ec401c: mov r8, rdi
    r8 = v7653;

    // 0x180ec401f: shr r8, 0x20
    r8 = t60;

    // 0x180ec4023: shr r8, cl
    r8 = t61;

    // 0x180ec4026: xor r8, rdi
    r8 = t62;

    // 0x180ec4029: imul r8, rax
    r8 = t63;

    // 0x180ec402d: xor r8, rsi
    r8 = t64;

    // 0x180ec403a: add rax, r8
    rax = t65;

    // 0x180ec4047: mov r8, rdx
    r8 = v7587;

    // 0x180ec404a: xor r8, rdi
    r8 = t66;

    // 0x180ec404d: imul r8, rdi
    r8 = t67;

    // 0x180ec4051: mov rcx, r8
    rcx = v7721;

    // 0x180ec4054: shr rcx, 0x3c
    rcx = t68;

    // 0x180ec4058: mov r9, r8
    r9 = v7721;

    // 0x180ec405b: shr r9, 0x20
    r9 = t69;

    // 0x180ec405f: shr r9, cl
    r9 = t70;

    // 0x180ec4062: xor r9, r8
    r9 = t71;

    // 0x180ec4065: imul r9, rdi
    r9 = t72;

    // 0x180ec4069: xor r9, rsi
    r9 = t73;

    // 0x180ec4080: mov r10, rdx
    r10 = v7587;

    // 0x180ec4083: xor r10, rdi
    r10 = t74;

    // 0x180ec4086: imul r10, rdi
    r10 = t75;

    // 0x180ec408a: mov rcx, r10
    rcx = v7781;

    // 0x180ec408d: shr rcx, 0x3c
    rcx = t76;

    // 0x180ec4091: mov r11, r10
    r11 = v7781;

    // 0x180ec4094: shr r11, 0x20
    r11 = t77;

    // 0x180ec4098: shr r11, cl
    r11 = t78;

    // 0x180ec409b: xor r8, r9
    r8 = t79;

    // 0x180ec409e: xor r11, r10
    r11 = t80;

    // 0x180ec40a1: imul r11, rdi
    r11 = t81;

    // 0x180ec40a5: xor r11, rsi
    r11 = t82;

    // 0x180ec40b2: xor rcx, r11
    rcx = t83;

    // 0x180ec40b7: or rcx, r8
    rcx = t84;

    // 0x180ec40ba: sete dil
    rdi = t85;

    // 0x180ec40c8: xor rdx, r8
    rdx = t86;

    // 0x180ec40cb: imul rdx, r8
    rdx = t87;

    // 0x180ec40cf: mov rcx, rdx
    rcx = v7869;

    // 0x180ec40d2: shr rcx, 0x3c
    rcx = t88;

    // 0x180ec40d6: mov r9, rdx
    r9 = v7869;

    // 0x180ec40d9: shr r9, 0x20
    r9 = t89;

    // 0x180ec40dd: shr r9, cl
    r9 = t90;

    // 0x180ec40e0: mov r15, qword ptr [r12 + 0x198]
    r15 = v7528;

    // 0x180ec40e8: xor r9, rdx
    r9 = t91;

    // 0x180ec40eb: imul r9, r8
    r9 = t92;

    // 0x180ec40ef: xor r9, rsi
    r9 = t93;

    // 0x180ec4104: sete cl
    rcx = t94;

    // 0x180ec4107: and ecx, edi
    rcx = t95;

    // 0x180ec4111: imul rax, rcx
    rax = t96;

    // 0x180ec4135: mov r9, rcx
    r9 = v7985;

    // 0x180ec4151: mov r8, r14
    r8 = v7629;

    // 0x180ec4154: xor r8, rdi
    r8 = t97;

    // 0x180ec4157: imul r8, rdi
    r8 = t98;

    // 0x180ec415b: mov rcx, r8
    rcx = v8018;

    // 0x180ec415e: shr rcx, 0x3c
    rcx = t99;

    // 0x180ec4162: mov rdx, r8
    rdx = v8018;

    // 0x180ec4165: shr rdx, 0x20
    rdx = t100;

    // 0x180ec4169: shr rdx, cl
    rdx = t101;

    // 0x180ec416c: sub rsi, rax
    rsi = t102;

    // 0x180ec4173: xor rdx, r8
    rdx = t103;

    // 0x180ec4176: imul rdx, rdi
    rdx = t104;

    // 0x180ec4184: mov r9, r14
    r9 = v7629;

    // 0x180ec4187: xor r9, rdi
    r9 = t105;

    // 0x180ec418a: imul r9, rdi
    r9 = t106;

    // 0x180ec418e: mov rcx, r9
    rcx = v8081;

    // 0x180ec4191: shr rcx, 0x3c
    rcx = t107;

    // 0x180ec4195: mov r8, r9
    r8 = v8081;

    // 0x180ec4198: shr r8, 0x20
    r8 = t108;

    // 0x180ec419c: shr r8, cl
    r8 = t109;

    // 0x180ec419f: xor r8, r9
    r8 = t110;

    // 0x180ec41a2: imul r8, rdi
    r8 = t111;

    // 0x180ec41a6: xor rdx, r8
    rdx = t112;

    // 0x180ec41b3: mov r9, r14
    r9 = v7629;

    // 0x180ec41b6: xor r9, rdi
    r9 = t113;

    // 0x180ec41b9: imul r9, rdi
    r9 = t114;

    // 0x180ec41bd: mov rcx, r9
    rcx = v8139;

    // 0x180ec41c0: shr rcx, 0x3c
    rcx = t115;

    // 0x180ec41c4: mov r10, r9
    r10 = v8139;

    // 0x180ec41c7: shr r10, 0x20
    r10 = t116;

    // 0x180ec41d5: shr r10, cl
    r10 = t117;

    // 0x180ec41d8: xor r11, rdx
    r11 = t118;

    // 0x180ec41db: xor r10, r9
    r10 = t119;

    // 0x180ec41de: imul r10, rdi
    r10 = t120;

    // 0x180ec41e2: xor r10, r8
    r10 = t121;

    // 0x180ec41ef: xor rcx, r10
    rcx = t122;

    // 0x180ec41f2: or rcx, r11
    rcx = t123;

    // 0x180ec41f5: sete dl
    rdx = t124;

    // 0x180ec4202: mov r10, r14
    r10 = v7629;

    // 0x180ec420d: xor r10, r9
    r10 = t125;

    // 0x180ec4210: imul r10, r9
    r10 = t126;

    // 0x180ec4214: mov rcx, r10
    rcx = v8235;

    // 0x180ec4217: shr rcx, 0x3c
    rcx = t127;

    // 0x180ec421b: mov r11, r10
    r11 = v8235;

    // 0x180ec421e: shr r11, 0x20
    r11 = t128;

    // 0x180ec4222: shr r11, cl
    r11 = t129;

    // 0x180ec4225: mov rdi, qword ptr [r12 + 0xa0]
    rdi = v6852;

    // 0x180ec422f: xor r11, r10
    r11 = t130;

    // 0x180ec4232: imul r11, r9
    r11 = t131;

    // 0x180ec4236: xor r11, r8
    r11 = t132;

    // 0x180ec424b: sete dl
    rdx = t133;

    // 0x180ec4253: mov r10, rdx
    r10 = v8307;

    // 0x180ec4268: mov r9, r14
    r9 = v7629;

    // 0x180ec426b: xor r9, rdx
    r9 = t134;

    // 0x180ec426e: imul r9, rdx
    r9 = t135;

    // 0x180ec4272: mov rcx, r9
    rcx = v8338;

    // 0x180ec4275: shr rcx, 0x3c
    rcx = t136;

    // 0x180ec4279: mov r11, r9
    r11 = v8338;

    // 0x180ec427c: shr r11, 0x20
    r11 = t137;

    // 0x180ec4280: shr r11, cl
    r11 = t138;

    // 0x180ec4283: xor r11, r9
    r11 = t139;

    // 0x180ec4286: imul r11, rdx
    r11 = t140;

    // 0x180ec428a: xor r11, r8
    r11 = t141;

    // 0x180ec4295: add rsi, rax
    rsi = v7951;

    // 0x180ec4298: mov rax, r11
    rax = v8378;

    // 0x180ec429b: sub rax, rsi
    rax = t142;

    // 0x180ec42a8: add r11, rax
    r11 = t143;

    // 0x180ec42d1: add r11, rsi
    r11 = v8396;

    // 0x180ec42de: mov r8, rdi
    r8 = v8264;

    // 0x180ec42e1: xor r8, rsi
    r8 = t144;

    // 0x180ec42e4: imul r8, rsi
    r8 = t145;

    // 0x180ec42e8: mov rcx, r8
    rcx = v8473;

    // 0x180ec42eb: shr rcx, 0x3c
    rcx = t146;

    // 0x180ec42ef: mov rdx, r8
    rdx = v8473;

    // 0x180ec42f2: shr rdx, 0x20
    rdx = t147;

    // 0x180ec42f6: shr rdx, cl
    rdx = t148;

    // 0x180ec4303: mov r10, rdi
    r10 = v8264;

    // 0x180ec4306: xor r10, r9
    r10 = t149;

    // 0x180ec4309: imul r10, r9
    r10 = t150;

    // 0x180ec430d: mov rcx, r10
    rcx = v8513;

    // 0x180ec4310: shr rcx, 0x3c
    rcx = t151;

    // 0x180ec4314: mov rax, r10
    rax = v8513;

    // 0x180ec4317: shr rax, 0x20
    rax = t152;

    // 0x180ec431b: shr rax, cl
    rax = t153;

    // 0x180ec431e: xor rdx, r8
    rdx = t154;

    // 0x180ec4321: imul rdx, rsi
    rdx = t155;

    // 0x180ec4325: xor rax, r10
    rax = t156;

    // 0x180ec4328: imul rax, r9
    rax = t157;

    // 0x180ec432c: xor rdx, rax
    rdx = t158;

    // 0x180ec4339: xor rsi, rdx
    rsi = t159;

    // 0x180ec4346: mov r8, rdi
    r8 = v8264;

    // 0x180ec4349: xor r8, rdx
    r8 = t160;

    // 0x180ec434c: imul r8, rdx
    r8 = t161;

    // 0x180ec4350: mov rcx, r8
    rcx = v8591;

    // 0x180ec4353: shr rcx, 0x3c
    rcx = t162;

    // 0x180ec4357: mov r9, r8
    r9 = v8591;

    // 0x180ec435a: shr r9, 0x20
    r9 = t163;

    // 0x180ec435e: shr r9, cl
    r9 = t164;

    // 0x180ec4361: xor r9, r8
    r9 = t165;

    // 0x180ec4364: imul r9, rdx
    r9 = t166;

    // 0x180ec4368: xor r9, rax
    r9 = t167;

    // 0x180ec4375: xor rdx, r9
    rdx = t168;

    // 0x180ec4378: or rdx, rsi
    rdx = t169;

    // 0x180ec4385: xor rdi, rsi
    rdi = t170;

    // 0x180ec4388: imul rdi, rsi
    rdi = t171;

    // 0x180ec438c: mov rcx, rdi
    rcx = v8663;

    // 0x180ec438f: shr rcx, 0x3c
    rcx = t172;

    // 0x180ec4393: mov r8, rdi
    r8 = v8663;

    // 0x180ec4396: shr r8, 0x20
    r8 = t173;

    // 0x180ec439a: shr r8, cl
    r8 = t174;

    // 0x180ec439d: xor r8, rdi
    r8 = t175;

    // 0x180ec43b4: imul r8, rsi
    r8 = t176;

    // 0x180ec43c0: xor r8, rax
    r8 = t177;

    // 0x180ec43cd: xor rcx, r8
    rcx = t178;

    // 0x180ec43df: sub rax, r11
    rax = t179;

    // 0x180ec43eb: lea rsi, [r11 + rax]
    rsi = v8454;

    // 0x180ec43fe: sub rax, rsi
    rax = t180;

    // 0x180ec4406: or rcx, rdx
    rcx = t181;

    // 0x180ec4409: setne al
    rax = t182;

    // 0x180ec4411: and al, bl
    rax = t183;

    // 0x180ec4417: mov rcx, qword ptr [r12 + 0x80]
    rcx = v6781;

    // 0x180ec4432: mov r10, rax
    r10 = v8874;

    // 0x180ec44a7: sete r14b
    r14 = t184;

    // 0x180ec453f: mov rax, qword ptr [rsp + 8]
    rax = v9052;

    // 0x180ec454b: mov rdi, qword ptr [rsp + 0x40]
    rdi = v8930;

    // 0x180ec4559: mov rsi, qword ptr [rsp + 0x28]
    rsi = v8874;

    // 0x180ec455e: mov rax, rsi
    rax = v9377;

    // 0x180ec4568: mov r14, rax
    r14 = v9388;

    // 0x180ec4574: or rcx, r8
    rcx = v9140;

    // 0x180ec458b: or rdi, rax
    rdi = v9425;

    // 0x180ec4598: mov rax, rdi
    rax = v9441;

    // 0x180ec45a2: mov rcx, rax
    rcx = v9459;

    // 0x180ec45a9: mov r8, rax
    r8 = v9459;

    // 0x180ec45bd: mov r11, rdi
    r11 = v9441;

    // 0x180ec45c7: mov rcx, r11
    rcx = v9499;

    // 0x180ec45ce: mov rbx, r11
    rbx = v9499;

    // 0x180ec4600: mov r10, rdi
    r10 = v9441;

    // 0x180ec460a: mov rcx, r10
    rcx = v9577;

    // 0x180ec4611: mov r11, r10
    r11 = v9577;

    // 0x180ec4646: mov rcx, rdi
    rcx = v9649;

    // 0x180ec464d: mov r10, rdi
    r10 = v9649;

    // 0x180ec4676: mov rdx, rsi
    rdx = v9377;

    // 0x180ec46bb: mov r11, qword ptr [rsp + 0x18]
    r11 = v8816;

    // 0x180ec46d5: mov r14, qword ptr [rsp + 0x38]
    r14 = v7898;

    // 0x180ec46e1: mov r13, qword ptr [rsp + 0xc8]
    r13 = v7470;

    // 0x180ec46e9: mov rcx, qword ptr [r13 + 0x170]
    rcx = v7208;

    // 0x180ec46fa: mov rdx, rcx
    rdx = v9884;

    // 0x180ec46fd: mov r10, rcx
    r10 = v9884;

    // 0x180ec4700: xor rdx, rax
    rdx = v9886;

    // 0x180ec4707: mov rcx, rdx
    rcx = v9899;

    // 0x180ec470e: mov rdi, rdx
    rdi = v9899;

    // 0x180ec4725: mov r9, r10
    r9 = v9890;

    // 0x180ec4728: xor r9, r8
    r9 = v9935;

    // 0x180ec472f: mov rcx, r9
    rcx = v9946;

    // 0x180ec4736: mov rdx, r9
    rdx = v9946;

    // 0x180ec4758: mov r8, r10
    r8 = v9890;

    // 0x180ec475b: xor r8, rax
    r8 = v9997;

    // 0x180ec4762: mov rcx, r8
    rcx = v10008;

    // 0x180ec4769: mov r9, r8
    r9 = v10008;

    // 0x180ec47a4: mov r8, r10
    r8 = v9890;

    // 0x180ec47ac: xor r8, rdi
    r8 = v10080;

    // 0x180ec47b3: mov rcx, r8
    rcx = v10102;

    // 0x180ec47ba: mov r9, r8
    r9 = v10102;

    // 0x180ec47e3: mov rax, qword ptr [rsp + 0x10]
    rax = v8801;

    // 0x180ec47e8: add rax, r11
    rax = v10174;

    // 0x180ec47f5: sub r15, rax
    r15 = t185;

    // 0x180ec4806: mov r9, rax
    r9 = v10194;

    // 0x180ec4809: xor r9, r8
    r9 = v10196;

    // 0x180ec4810: mov rcx, r9
    rcx = v10207;

    // 0x180ec4817: mov rdi, r9
    rdi = v10207;

    // 0x180ec481e: shr rdi, cl
    rdi = v10222;

    // 0x180ec482b: mov r11, rax
    r11 = v10194;

    // 0x180ec482e: xor r11, r10
    r11 = v10236;

    // 0x180ec4835: mov rcx, r11
    rcx = v10247;

    // 0x180ec483c: mov rbx, r11
    rbx = v10247;

    // 0x180ec486e: mov r10, rax
    r10 = v10194;

    // 0x180ec4871: xor r10, r9
    r10 = v10314;

    // 0x180ec4878: mov rcx, r10
    rcx = v10325;

    // 0x180ec487f: mov r11, r10
    r11 = v10325;

    // 0x180ec48ab: or rcx, r8
    rcx = v10307;

    // 0x180ec48bb: mov r9, rax
    r9 = v10194;

    // 0x180ec48be: xor r9, r8
    r9 = v10412;

    // 0x180ec48c5: mov rcx, r9
    rcx = v10423;

    // 0x180ec48cc: mov r10, r9
    r10 = v10423;

    // 0x180ec48ff: xor rax, r9
    rax = v10496;

    // 0x180ec4906: mov rcx, rax
    rcx = v10505;

    // 0x180ec490d: mov r8, rax
    r8 = v10505;

    // 0x180ec493c: mov rcx, qword ptr [r13]
    rcx = v7507;

    // 0x180ec4940: mov rax, rcx
    rax = v10581;

    // 0x180ec4943: mov rbx, rcx
    rbx = v10581;

    // 0x180ec4966: mov r12, qword ptr [rsp + 0x58]
    r12 = v8736;

    // 0x180ec496f: sub rax, rcx
    rax = v10598;

    // 0x180ec4972: mov rbp, rcx
    rbp = v10629;

    // 0x180ec498d: mov rsi, qword ptr [rsp + 0x60]
    rsi = v8454;

    // 0x180ec4992: sub r8, rsi
    r8 = t186;

    // 0x180ec4995: mov r9, qword ptr [rsp + 0x68]
    r9 = v8786;

    // 0x180ec499a: sub r8, r9
    r8 = v10674;

    // 0x180ec499d: mov r11, qword ptr [rsp + 0x18]
    r11 = v9846;

    // 0x180ec49a2: sub r8, r11
    r8 = v10684;

    // 0x180ec49a5: sub r8, r15
    r8 = v10694;

    // 0x180ec49b2: add rcx, r8
    rcx = t187;

    // 0x180ec49b5: add rsi, rbx
    rsi = t188;

    // 0x180ec49b8: add rsi, r9
    rsi = v10720;

    // 0x180ec49bb: add rsi, r11
    rsi = v10728;

    // 0x180ec49be: add rsi, r15
    rsi = v10736;

    // 0x180ec49cb: add r8, rsi
    r8 = t189;

    // 0x180ec49d2: add r8, rcx
    r8 = v10754;

    // 0x180ec49dd: mov rdx, qword ptr [rsp + 0x48]
    rdx = v9268;

    // 0x180ec49e6: mov rcx, qword ptr [rsp + 0x50]
    rcx = v9180;

    // 0x180ec49ee: mov rdx, qword ptr [rsp + 0x30]
    rdx = v9388;

    // 0x180ec4a0e: mov r11, rsi
    r11 = v10831;

    // 0x180ec4a23: mov rdx, qword ptr [rsp + 0xd0]
    rdx = v9826;

    // 0x180ec4a37: sub rcx, rbp
    rcx = v10877;

    // 0x180ec4a3a: sub rcx, rdi
    rcx = v10885;

    // 0x180ec4a4a: mov r8, qword ptr [rsp + 0x10]
    r8 = v10381;

    // 0x180ec4a58: sub rax, rdi
    rax = v10664;

    // 0x180ec4a5b: sub rax, rsi
    rax = v10928;

    // 0x180ec4a70: mov rsi, qword ptr [rsp + 0x80]
    rsi = v8307;

    // 0x180ec4a78: mov r15, qword ptr [rsp + 0x78]
    r15 = v7985;

    // 0x180ec4a7d: or rsi, r15
    rsi = v10967;

    // 0x180ec4a8a: imul r9, qword ptr [rsp + 0x88]
    r9 = t190;

    // 0x180ec4a9d: add rax, r9
    rax = t191;

    // 0x180ec4aa9: sub r9, rax
    r9 = v10978;

    // 0x180ec4ab6: add rax, r9
    rax = t192;

    // 0x180ec4ab9: mov r10, r12
    r10 = v10627;

    // 0x180ec4ac5: sub r9, rax
    r9 = v11007;

    // 0x180ec4ad2: lea rdi, [r9 + rax]
    rdi = t193;

    // 0x180ec4adf: mov rbp, rdx
    rbp = v10860;

    // 0x180ec4ae2: sub r9, rdi
    r9 = v11042;

    // 0x180ec4aef: add rdx, r9
    rdx = t194;

    // 0x180ec4afb: sub r9, rdx
    r9 = v11071;

    // 0x180ec4afe: add r9, rax
    r9 = t195;

    // 0x180ec4b01: mov rdx, qword ptr [r13 + 0x78]
    rdx = v6800;

    // 0x180ec4b05: mov rax, qword ptr [r13 + 0x120]
    rax = v6840;

    // 0x180ec4b14: mov r12, r13
    r12 = v9882;

    // 0x180ec4b17: sub rdx, rax
    rdx = t196;

    // 0x180ec4b22: or r15, r10
    r15 = v11025;

    // 0x180ec4b2f: mov rcx, qword ptr [rsp + 0x70]
    rcx = v8859;

    // 0x180ec4b38: mov r8, qword ptr [r13 + 0x138]
    r8 = v6846;

    // 0x180ec4b3f: sub rcx, r8
    rcx = t197;

    // 0x180ec4b46: add r8, rsi
    r8 = v11171;

    // 0x180ec4b49: mov rax, qword ptr [rsp + 0x28]
    rax = v8874;

    // 0x180ec4b4e: sub rax, r8
    rax = t198;

    // 0x180ec4b68: mov rax, qword ptr [r13 + 0x190]
    rax = v6651;

    // 0x180ec4b74: sub rbx, rax
    rbx = v11220;

    // 0x180ec4b77: mov rdi, r10
    rdi = v11025;

    // 0x180ec4b7e: mov rax, qword ptr [rsp + 0x20]
    rax = v9890;

    // 0x180ec4ba8: add r10, r14
    r10 = v11276;

    // 0x180ec4baf: mov r13, rbp
    r13 = v11069;

    // 0x180ec4bb2: sub r14, r10
    r14 = v11276;

    // 0x180ec4bc3: add rdi, r14
    rdi = v11294;

    // 0x180ec4bc6: mov rax, qword ptr [rsp + 0x10]
    rax = v10381;

    // 0x180ec4bcf: sub rdi, r14
    rdi = v11308;

    // 0x180ec4bd2: mov r11, qword ptr [rsp + 0xa0]
    r11 = v10536;

    // 0x180ec4bde: mov rbp, qword ptr [rsp + 8]
    rbp = v10946;

    // 0x180ec4bf0: or r11, rax
    r11 = v11316;

    // 0x180ec4bf3: mov rax, r15
    rax = v11156;

    // 0x180ec4bf6: or rax, qword ptr [rsp + 0x80]
    rax = v8307;

    // 0x180ec4bfe: or rax, r11
    rax = v11357;

    // 0x180ec4c01: or rax, r13
    rax = v11292;

    // 0x180ec4c0d: mov r15, qword ptr [r12 + 0x50]
    r15 = v7031;

    // 0x180ec4c17: mov r15, qword ptr [rsp + 0xa8]
    r15 = v10766;

    // 0x180ec4c23: mov rbp, qword ptr [rsp + 0x98]
    rbp = v11122;

    // 0x180ec4c2b: add rax, rbp
    rax = v11417;

    // 0x180ec4c33: mov rax, qword ptr [rsp + 0x28]
    rax = v11203;

    // 0x180ec4c38: add rsi, rax
    rsi = v11438;

    // 0x180ec4c3b: sub rcx, rsi
    rcx = v11173;

    // 0x180ec4c3e: sub rdx, r8
    rdx = t199;

    // 0x180ec4c41: sub rdx, rax
    rdx = v11456;

    // 0x180ec4c44: add rax, r8
    rax = v11185;

    // 0x180ec4c4b: sub rcx, rdx
    rcx = v11448;

    // 0x180ec4c4e: add rax, rdx
    rax = v11472;

    // 0x180ec4c55: add rax, rcx
    rax = v11492;

    // 0x180ec4c64: mov al, byte ptr [rsp + 6]
    rax = t200;

    // 0x180ec4c68: or al, dl
    rax = t201;

    // 0x180ec4c72: or rcx, r11
    rcx = v11538;

    // 0x180ec4c75: or rcx, r13
    rcx = v11545;

    // 0x180ec4c82: imul rsi, rcx
    rsi = v11559;

    // 0x180ec4ca4: mov cl, byte ptr [rsp + 5]
    rcx = t202;

    // 0x180ec4ca8: or cl, dl
    rcx = t203;

    // 0x180ec4cb0: or dl, cl
    rdx = t204;

    // 0x180ec4cb2: and al, dl
    rax = t205;

    // 0x180ec4cb4: movzx eax, al
    rax = t206;

    // 0x180ec4cb7: and eax, 1
    rax = t207;

    // 0x180ec4cba: or rax, r11
    rax = v11622;

    // 0x180ec4cc7: imul rcx, rax
    rcx = t208;

    // 0x180ec4cd5: add rsi, rcx
    rsi = t209;

    // 0x180ec4cd8: imul rsi, qword ptr [rsp + 0xd8]
    rsi = t210;

    // 0x180ec4cf3: imul rcx, rax
    rcx = t211;

    // 0x180ec4d01: add rsi, rcx
    rsi = t212;

    // 0x180ec4d04: imul rsi, qword ptr [r12 + 0xf0]
    rsi = t213;

    // 0x180ec4d1f: imul rcx, rax
    rcx = t214;

    // 0x180ec4d2d: add rax, rcx
    rax = t215;

    // 0x180ec4d30: imul rax, rbp
    rax = t216;

    // 0x180ec4d4c: add rax, qword ptr [rsp + 0x20]
    rax = v9890;

    // 0x180ec4d51: add rax, r10
    rax = v11288;

    // 0x180ec4d54: add rax, r14
    rax = v11318;

    // 0x180ec4d57: add rdi, rax
    rdi = v11751;

    // 0x180ec4d72: mov rcx, qword ptr [rsp + 0x78]
    rcx = v11224;

    // 0x180ec4d77: sub rax, rcx
    rax = v11780;

    // 0x180ec4d7a: sub rax, rbx
    rax = v11786;

    // 0x180ec4d81: add rax, rbx
    rax = v11247;

    // 0x180ec4d84: add rcx, rax
    rcx = v11806;

    // 0x180ec4d8e: add rax, rcx
    rax = v11814;

    // 0x180ec4d99: mov rax, qword ptr [rsp + 0xb0]
    rax = v10629;

    // 0x180ec4da1: add rax, qword ptr [rsp + 0xb8]
    rax = v10574;

    // 0x180ec4da9: add rax, qword ptr [rsp + 0x18]
    rax = v11855;

    // 0x180ec4dae: add rax, qword ptr [rsp + 0x68]
    rax = v11863;

    // 0x180ec4db3: mov rcx, rax
    rcx = v11871;

    // 0x180ec4dc3: add rax, qword ptr [rsp + 8]
    rax = v11883;

    // 0x180ec4dda: add rax, qword ptr [rsp + 0xe0]
    rax = t217;

    // 0x180ec4df2: sub rcx, rax
    rcx = v11924;

    // 0x180ec4dfb: mov rdx, qword ptr [rsp + 0xc0]
    rdx = v10581;

    // 0x180ec4e03: mov rsi, qword ptr [rsp + 0x58]
    rsi = v11391;

    // 0x180ec4e0b: add rdx, rax
    rdx = v11942;

    // 0x180ec4e1b: add rax, rcx
    rax = v11960;

    // 0x180ec4e30: imul rax, qword ptr [rsp + 0x88]
    rax = t218;

    // 0x180ec4e39: add rax, rsi
    rax = t219;

    // 0x180ec4e3c: add rax, qword ptr [rsp + 0x60]
    rax = v11993;

    // 0x180ec4e41: add rax, qword ptr [rsp + 0x50]
    rax = v12001;

    // 0x180ec4e46: add rax, qword ptr [rsp + 0x48]
    rax = v12009;

    // 0x180ec4e4b: add rax, qword ptr [rsp + 0x38]
    rax = v12017;

    // 0x180ec4e50: add rax, r9
    rax = v12025;

    // 0x180ec4e53: add rax, r15
    rax = t220;

    // 0x180ec4e60: add rcx, rax
    rcx = t221;

    // 0x180ec4e6a: pop rbp
    rbp = v6834;

    // 0x1803d3142: mov rsp, r12
    rsp = v11135;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6837;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6807;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v11419;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v11504;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v11575;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6852;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v6849;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v11652;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v11683;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v6843;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v11714;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v6846;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v11759;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v6834;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v11834;

    // 0x180185c29: mov r15, rdx
    r15 = v12101;

    // 0x180185c2c: mov r8, rcx
    r8 = v12099;

    // 0x180185c2f: movabs r10, 0xf384325fc887ed70
    r10 = 0xf384325fc887ed70;

    // 0x180185c75: mov rax, r15
    rax = v12267;

    // 0x180185c78: imul rax, rdx
    rax = t222;

    // 0x180185c7c: mov rbp, rax
    rbp = v12287;

    // 0x180185c7f: shr rbp, 0x20
    rbp = t223;

    // 0x180185c83: mov rcx, rax
    rcx = v12287;

    // 0x180185c86: shr rcx, 0x3c
    rcx = t224;

    // 0x180185c8a: shr rbp, cl
    rbp = t225;

    // 0x180185ca1: xor rbp, rax
    rbp = t226;

    // 0x180185cae: imul rbp, rdx
    rbp = t227;

    // 0x180185cb2: xor rbp, r15
    rbp = t228;

    // 0x180185e2a: imul rax, rbp
    rax = t229;

    // 0x180185e2e: xor r14, r15
    r14 = t230;

    // 0x180185e31: xor r14, rax
    r14 = t231;

    // 0x180185e34: imul rsi, rbp
    rsi = t232;

    // 0x180185e38: xor rbx, r15
    rbx = t233;

    // 0x180185e3b: xor rbx, rsi
    rbx = t234;

    // 0x180185e3e: imul rdi, rbp
    rdi = t235;

    // 0x180185e42: xor rdi, r10
    rdi = t236;

    // 0x180185e45: imul r12, rbp
    r12 = t237;

    // 0x180185e50: neg r12
    r12 = t238;

    // 0x180185e53: mov r15, qword ptr [rax + r12]
    r15 = 0x0;

    // 0x180185e61: imul rax, rbp
    rax = t239;

    // 0x180185e6c: neg rax
    rax = t240;

    // 0x180185e6f: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185e7d: imul rax, rbp
    rax = t241;

    // 0x180185e88: neg rax
    rax = t242;

    // 0x180185e8b: mov r12, qword ptr [rdx + rax]
    r12 = 0x0;

    // 0x180185e8f: imul r13, rbp
    r13 = t243;

    // 0x180185e9a: neg r13
    r13 = t244;

    // 0x180185e9d: mov rdx, qword ptr [rax + r13]
    rdx = 0x0;

    // 0x180185ea1: imul r9, rbp
    r9 = t245;

    // 0x180185eac: sub rax, r9
    rax = t246;

    // 0x180185eaf: mov r8, r14
    r8 = v12370;

    // 0x180185eb2: call rax
    rsp = 0x7fff001fef68;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t247;
    *(uint8_t*)0x7fff001fee4e = t248;
    *(uint8_t*)0x7fff001fee4d = t249;
    *(uint8_t*)0x7fff001fee4c = t250;
    *(uint8_t*)0x7fff001fee4b = t251;
    *(uint8_t*)0x7fff001fee4a = t252;
    *(uint8_t*)0x7fff001fee49 = t253;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t254;
    *(uint8_t*)0x7fff001fee7e = t255;
    *(uint8_t*)0x7fff001fee7d = t256;
    *(uint8_t*)0x7fff001fee7c = t257;
    *(uint8_t*)0x7fff001fee7b = t258;
    *(uint8_t*)0x7fff001fee7a = t259;
    *(uint8_t*)0x7fff001fee79 = t260;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t261;
    *(uint8_t*)0x7fff001fee26 = t262;
    *(uint8_t*)0x7fff001fee25 = t263;
    *(uint8_t*)0x7fff001fee24 = t264;
    *(uint8_t*)0x7fff001fee23 = t265;
    *(uint8_t*)0x7fff001fee22 = t266;
    *(uint8_t*)0x7fff001fee21 = t267;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t268;
    *(uint8_t*)0x7fff001feebe = t269;
    *(uint8_t*)0x7fff001feebd = t270;
    *(uint8_t*)0x7fff001feebc = t271;
    *(uint8_t*)0x7fff001feebb = t272;
    *(uint8_t*)0x7fff001feeba = t273;
    *(uint8_t*)0x7fff001feeb9 = t274;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t275;
    *(uint8_t*)0x7fff001feec6 = t276;
    *(uint8_t*)0x7fff001feec5 = t277;
    *(uint8_t*)0x7fff001feec4 = t278;
    *(uint8_t*)0x7fff001feec3 = t279;
    *(uint8_t*)0x7fff001feec2 = t280;
    *(uint8_t*)0x7fff001feec1 = t281;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t282;
    *(uint8_t*)0x7fff001feee6 = t283;
    *(uint8_t*)0x7fff001feee5 = t284;
    *(uint8_t*)0x7fff001feee4 = t285;
    *(uint8_t*)0x7fff001feee3 = t286;
    *(uint8_t*)0x7fff001feee2 = t287;
    *(uint8_t*)0x7fff001feee1 = t288;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t289;
    *(uint8_t*)0x7fff001feefe = t290;
    *(uint8_t*)0x7fff001feefd = t291;
    *(uint8_t*)0x7fff001feefc = t292;
    *(uint8_t*)0x7fff001feefb = t293;
    *(uint8_t*)0x7fff001feefa = t294;
    *(uint8_t*)0x7fff001feef9 = t295;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t296;
    *(uint8_t*)0x7fff001fef0e = t297;
    *(uint8_t*)0x7fff001fef0d = t298;
    *(uint8_t*)0x7fff001fef0c = t299;
    *(uint8_t*)0x7fff001fef0b = t300;
    *(uint8_t*)0x7fff001fef0a = t301;
    *(uint8_t*)0x7fff001fef09 = t302;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t303;
    *(uint8_t*)0x7fff001fef36 = t304;
    *(uint8_t*)0x7fff001fef35 = t305;
    *(uint8_t*)0x7fff001fef34 = t306;
    *(uint8_t*)0x7fff001fef33 = t307;
    *(uint8_t*)0x7fff001fef32 = t308;
    *(uint8_t*)0x7fff001fef31 = t309;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t310;
    *(uint8_t*)0x7fff001fef66 = t311;
    *(uint8_t*)0x7fff001fef65 = t312;
    *(uint8_t*)0x7fff001fef64 = t313;
    *(uint8_t*)0x7fff001fef63 = t314;
    *(uint8_t*)0x7fff001fef62 = t315;
    *(uint8_t*)0x7fff001fef61 = t316;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t317;
    *(uint8_t*)0x7fff001fef7e = t318;
    *(uint8_t*)0x7fff001fef7d = t319;
    *(uint8_t*)0x7fff001fef7c = t320;
    *(uint8_t*)0x7fff001fef7b = t321;
    *(uint8_t*)0x7fff001fef7a = t322;
    *(uint8_t*)0x7fff001fef79 = t323;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t324;
    *(uint8_t*)0x7fff001fefbe = t325;
    *(uint8_t*)0x7fff001fefbd = t326;
    *(uint8_t*)0x7fff001fefbc = t327;
    *(uint8_t*)0x7fff001fefbb = t328;
    *(uint8_t*)0x7fff001fefba = t329;
    *(uint8_t*)0x7fff001fefb9 = t330;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x1803f5ab7: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1813575f6: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181357607: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180e1ec2c: push rbp
    *(uint8_t*)0x7fff001fee37 = t324;
    *(uint8_t*)0x7fff001fee36 = t325;
    *(uint8_t*)0x7fff001fee35 = t326;
    *(uint8_t*)0x7fff001fee34 = t327;
    *(uint8_t*)0x7fff001fee33 = t328;
    *(uint8_t*)0x7fff001fee32 = t329;
    *(uint8_t*)0x7fff001fee31 = t330;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180e1ec3b: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v2792;

    // 0x180e1ec44: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t331;
    *(uint8_t*)0x7fff001fee06 = t332;
    *(uint8_t*)0x7fff001fee05 = t333;
    *(uint8_t*)0x7fff001fee04 = t334;
    *(uint8_t*)0x7fff001fee03 = t335;
    *(uint8_t*)0x7fff001fee02 = t336;
    *(uint8_t*)0x7fff001fee01 = t337;
    *(uint64_t*)0x7fff001fee00 = v2805;

    // 0x180e1ec4d: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x7f;
    *(uint8_t*)0x7fff001fed12 = 0xff;
    *(uint8_t*)0x7fff001fed11 = 0xb6;
    *(uint64_t*)0x7fff001fed10 = v2818;

    // 0x180e1ec5c: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t338;
    *(uint8_t*)0x7fff001fed4e = t339;
    *(uint8_t*)0x7fff001fed4d = t340;
    *(uint8_t*)0x7fff001fed4c = t341;
    *(uint8_t*)0x7fff001fed4b = t342;
    *(uint8_t*)0x7fff001fed4a = t343;
    *(uint8_t*)0x7fff001fed49 = t344;
    *(uint64_t*)0x7fff001fed48 = v2831;

    // 0x180e1ec84: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xf3f0ae245e40bd7e;

    // 0x180e1ec8e: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2872;

    // 0x180e1ec9e: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x2012833fe796652a;

    // 0x180e1eca5: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2904;

    // 0x180e1ecb3: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x2012833fe7966529;

    // 0x180e1ecdb: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t345;
    *(uint8_t*)0x7fff001fee0e = t346;
    *(uint8_t*)0x7fff001fee0d = t347;
    *(uint8_t*)0x7fff001fee0c = t348;
    *(uint8_t*)0x7fff001fee0b = t349;
    *(uint8_t*)0x7fff001fee0a = t350;
    *(uint8_t*)0x7fff001fee09 = t351;
    *(uint64_t*)0x7fff001fee08 = v2959;

    // 0x180e1ecf7: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = t352;
    *(uint8_t*)0x7fff001fed36 = t353;
    *(uint8_t*)0x7fff001fed35 = t354;
    *(uint8_t*)0x7fff001fed34 = t355;
    *(uint8_t*)0x7fff001fed33 = t356;
    *(uint8_t*)0x7fff001fed32 = t357;
    *(uint8_t*)0x7fff001fed31 = t358;
    *(uint64_t*)0x7fff001fed30 = v2995;

    // 0x180e1ed05: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = t359;
    *(uint8_t*)0x7fff001fed26 = t360;
    *(uint8_t*)0x7fff001fed25 = t361;
    *(uint8_t*)0x7fff001fed24 = t362;
    *(uint8_t*)0x7fff001fed23 = t363;
    *(uint8_t*)0x7fff001fed22 = t364;
    *(uint8_t*)0x7fff001fed21 = t365;
    *(uint64_t*)0x7fff001fed20 = v3008;

    // 0x180e1ed1a: mov qword ptr [rbp - 0x108], r13
    *(uint8_t*)0x7fff001fed2f = t366;
    *(uint8_t*)0x7fff001fed2e = t367;
    *(uint8_t*)0x7fff001fed2d = t368;
    *(uint8_t*)0x7fff001fed2c = t369;
    *(uint8_t*)0x7fff001fed2b = t370;
    *(uint8_t*)0x7fff001fed2a = t371;
    *(uint8_t*)0x7fff001fed29 = t372;
    *(uint64_t*)0x7fff001fed28 = v3023;

    // 0x180e1ed28: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = t373;
    *(uint8_t*)0x7fff001fed1e = t374;
    *(uint8_t*)0x7fff001fed1d = t375;
    *(uint8_t*)0x7fff001fed1c = t376;
    *(uint8_t*)0x7fff001fed1b = t377;
    *(uint8_t*)0x7fff001fed1a = t378;
    *(uint8_t*)0x7fff001fed19 = t379;
    *(uint64_t*)0x7fff001fed18 = v3036;

    // 0x180e1ed36: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v3049;

    // 0x180e1ed41: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = t380;
    *(uint8_t*)0x7fff001fede6 = t381;
    *(uint8_t*)0x7fff001fede5 = t382;
    *(uint8_t*)0x7fff001fede4 = t383;
    *(uint8_t*)0x7fff001fede3 = t384;
    *(uint8_t*)0x7fff001fede2 = t385;
    *(uint8_t*)0x7fff001fede1 = t386;
    *(uint64_t*)0x7fff001fede0 = v3062;

    // 0x180e1ed4c: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v2993;

    // 0x180e1ed68: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v3092;

    // 0x180e1edb0: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v3170;

    // 0x180e1eddb: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v3126;

    // 0x180e1edef: mov qword ptr [rsi + rdi], r14
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v3092;

    // 0x180e1ee01: mov qword ptr [rbp - 0xc8], r15
    *(uint8_t*)0x7fff001fed6f = t387;
    *(uint8_t*)0x7fff001fed6e = t388;
    *(uint8_t*)0x7fff001fed6d = t389;
    *(uint8_t*)0x7fff001fed6c = t390;
    *(uint8_t*)0x7fff001fed6b = t391;
    *(uint8_t*)0x7fff001fed6a = t392;
    *(uint8_t*)0x7fff001fed69 = t393;
    *(uint64_t*)0x7fff001fed68 = v3258;

    // 0x180e1ee0b: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = t394;
    *(uint8_t*)0x7fff001fed66 = t395;
    *(uint8_t*)0x7fff001fed65 = t396;
    *(uint8_t*)0x7fff001fed64 = t397;
    *(uint8_t*)0x7fff001fed63 = t398;
    *(uint8_t*)0x7fff001fed62 = t399;
    *(uint8_t*)0x7fff001fed61 = t400;
    *(uint64_t*)0x7fff001fed60 = v3273;

    // 0x180e1ee20: mov qword ptr [rbp - 0xe0], r13
    *(uint8_t*)0x7fff001fed57 = t401;
    *(uint8_t*)0x7fff001fed56 = t402;
    *(uint8_t*)0x7fff001fed55 = t403;
    *(uint8_t*)0x7fff001fed54 = t404;
    *(uint8_t*)0x7fff001fed53 = t405;
    *(uint8_t*)0x7fff001fed52 = t406;
    *(uint8_t*)0x7fff001fed51 = t407;
    *(uint64_t*)0x7fff001fed50 = v3294;

    // 0x180e1ee2a: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = t408;
    *(uint8_t*)0x7fff001fed3e = t409;
    *(uint8_t*)0x7fff001fed3d = t410;
    *(uint8_t*)0x7fff001fed3c = t411;
    *(uint8_t*)0x7fff001fed3b = t412;
    *(uint8_t*)0x7fff001fed3a = t413;
    *(uint8_t*)0x7fff001fed39 = t414;
    *(uint64_t*)0x7fff001fed38 = v3309;

    // 0x180e1ee3f: lea esi, [rax + 8]
    *(bytes<0>*)<sym> = t415;

    // 0x180e1ee42: and esi, 0x1fffffff
    *(bytes<0>*)<sym> = t416;

    // 0x180e1ee4b: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t417;
    *(uint8_t*)0x7fff001fed46 = t418;
    *(uint8_t*)0x7fff001fed45 = t419;
    *(uint8_t*)0x7fff001fed44 = t420;
    *(uint8_t*)0x7fff001fed43 = t421;
    *(uint8_t*)0x7fff001fed42 = t422;
    *(uint8_t*)0x7fff001fed41 = t423;
    *(uint64_t*)0x7fff001fed40 = v3330;

    // 0x180e1ee58: cmp esi, 8
    *(bytes<0>*)<sym> = t424;

    // 0x180e1ee5f: add r8d, edi
    *(bytes<0>*)<sym> = t425;

    // 0x180e1ee73: test r8d, 0x1fffffff
    *(bytes<0>*)<sym> = t426;

    // 0x180e1ee90: movzx esi, dil
    *(bytes<0>*)<sym> = t427;
    *(bytes<0>*)<sym> = t428;

    // 0x180e1ef73: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v3540;

    // 0x180e1efb9: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v3785;

    // 0x180e1f00e: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xaa25729d91f46f46;

    // 0x180e1f01b: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v3901;

    // 0x180e1f0d4: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v4112;

    // 0x180e1f130: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x90eab811b24ba854;

    // 0x180e1f165: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v4281;

    // 0x180e1f173: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v4310;

    // 0x180e1f25b: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v4578;

    // 0x180e1f2a5: cmp r8, rax
    *(bytes<0>*)<sym> = 0x4a51132059ed4997;

    // 0x180e1f2b8: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4685;

    // 0x180e1f2eb: mov qword ptr [rbp - 0xa0], r8
    *(uint64_t*)0x7fff001fed90 = v4756;

    // 0x180e1f316: cmp r9, rax
    *(bytes<0>*)<sym> = 0xd5ccd2a734da1906;

    // 0x180e1f31c: mov qword ptr [rbp - 0x88], r9
    *(uint64_t*)0x7fff001feda8 = v4555;

    // 0x180e1f3f0: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v5045;

    // 0x180e1f43b: cmp r10, rax
    *(bytes<0>*)<sym> = 0x982b7cf50a129fc1;

    // 0x180e1f455: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v5165;

    // 0x180e1f46a: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v5184;

    // 0x180e1f47c: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v5201;

    // 0x180e1f487: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v5223;

    // 0x180e1f4f4: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v5278;

    // 0x180e1f4fe: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v5390;

    // 0x180e1f5a7: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v5556;

    // 0x180e1f5e2: mov qword ptr [r14], r12
    *(uint64_t*)0x7fff001fee40 = v5398;

    // 0x180e1f5e5: mov qword ptr [r14 + 0x38], rax
    *(uint64_t*)0x7fff001fee78 = v5637;

    // 0x180e1f5ef: mov qword ptr [r14 + 0x78], rdx
    *(uint64_t*)0x7fff001feeb8 = v5677;

    // 0x180e1f602: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t429;
    *(uint8_t*)0x7fff001fee06 = t430;
    *(uint8_t*)0x7fff001fee05 = t431;
    *(uint8_t*)0x7fff001fee04 = t432;
    *(uint8_t*)0x7fff001fee03 = t433;
    *(uint8_t*)0x7fff001fee02 = t434;
    *(uint8_t*)0x7fff001fee01 = t435;
    *(uint64_t*)0x7fff001fee00 = v5698;

    // 0x180e1f60c: mov qword ptr [r14 + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = t436;
    *(uint8_t*)0x7fff001feec6 = t437;
    *(uint8_t*)0x7fff001feec5 = t438;
    *(uint8_t*)0x7fff001feec4 = t439;
    *(uint8_t*)0x7fff001feec3 = t440;
    *(uint8_t*)0x7fff001feec2 = t441;
    *(uint8_t*)0x7fff001feec1 = t442;
    *(uint64_t*)0x7fff001feec0 = v5721;

    // 0x180e1f672: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v5808;

    // 0x180e1f6a4: mov qword ptr [r14 + 0xa0], r10
    *(uint8_t*)0x7fff001feee7 = t443;
    *(uint8_t*)0x7fff001feee6 = t444;
    *(uint8_t*)0x7fff001feee5 = t445;
    *(uint8_t*)0x7fff001feee4 = t446;
    *(uint8_t*)0x7fff001feee3 = t447;
    *(uint8_t*)0x7fff001feee2 = t448;
    *(uint8_t*)0x7fff001feee1 = t449;
    *(uint64_t*)0x7fff001feee0 = v5858;

    // 0x180e1f6ce: mov qword ptr [r14 + 0xb8], r12
    *(uint8_t*)0x7fff001feeff = t450;
    *(uint8_t*)0x7fff001feefe = t451;
    *(uint8_t*)0x7fff001feefd = t452;
    *(uint8_t*)0x7fff001feefc = t453;
    *(uint8_t*)0x7fff001feefb = t454;
    *(uint8_t*)0x7fff001feefa = t455;
    *(uint8_t*)0x7fff001feef9 = t456;
    *(uint64_t*)0x7fff001feef8 = v5893;

    // 0x180e1f6fd: mov qword ptr [r14 + 0xc8], rsi
    *(uint8_t*)0x7fff001fef0f = t457;
    *(uint8_t*)0x7fff001fef0e = t458;
    *(uint8_t*)0x7fff001fef0d = t459;
    *(uint8_t*)0x7fff001fef0c = t460;
    *(uint8_t*)0x7fff001fef0b = t461;
    *(uint8_t*)0x7fff001fef0a = t462;
    *(uint8_t*)0x7fff001fef09 = t463;
    *(uint64_t*)0x7fff001fef08 = v5952;

    // 0x180e1f71c: mov qword ptr [r14 + 0xf0], rbx
    *(uint8_t*)0x7fff001fef37 = t464;
    *(uint8_t*)0x7fff001fef36 = t465;
    *(uint8_t*)0x7fff001fef35 = t466;
    *(uint8_t*)0x7fff001fef34 = t467;
    *(uint8_t*)0x7fff001fef33 = t468;
    *(uint8_t*)0x7fff001fef32 = t469;
    *(uint8_t*)0x7fff001fef31 = t470;
    *(uint64_t*)0x7fff001fef30 = v5988;

    // 0x180e1f746: mov qword ptr [r14 + 0x138], rbx
    *(uint8_t*)0x7fff001fef7f = t471;
    *(uint8_t*)0x7fff001fef7e = t472;
    *(uint8_t*)0x7fff001fef7d = t473;
    *(uint8_t*)0x7fff001fef7c = t474;
    *(uint8_t*)0x7fff001fef7b = t475;
    *(uint8_t*)0x7fff001fef7a = t476;
    *(uint8_t*)0x7fff001fef79 = t477;
    *(uint64_t*)0x7fff001fef78 = v6023;

    // 0x180e1f7a5: mov qword ptr [r14 + 0x170], r10
    *(uint64_t*)0x7fff001fefb0 = v6149;

    // 0x180e1f7c6: mov qword ptr [r14 + 0x178], rcx
    *(uint8_t*)0x7fff001fefbf = t478;
    *(uint8_t*)0x7fff001fefbe = t479;
    *(uint8_t*)0x7fff001fefbd = t480;
    *(uint8_t*)0x7fff001fefbc = t481;
    *(uint8_t*)0x7fff001fefbb = t482;
    *(uint8_t*)0x7fff001fefba = t483;
    *(uint8_t*)0x7fff001fefb9 = t484;
    *(uint64_t*)0x7fff001fefb8 = v6185;

    // 0x180e1f885: mov qword ptr [r14 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v6410;

    // 0x180019c40: push r15
    *(uint8_t*)0x7fff001feff7 = t485;
    *(uint8_t*)0x7fff001feff6 = t486;
    *(uint8_t*)0x7fff001feff5 = t487;
    *(uint8_t*)0x7fff001feff4 = t488;
    *(uint8_t*)0x7fff001feff3 = t489;
    *(uint8_t*)0x7fff001feff2 = t490;
    *(uint8_t*)0x7fff001feff1 = t491;
    *(uint64_t*)0x7fff001feff0 = v6613;

    // 0x180019c42: push r14
    *(uint8_t*)0x7fff001fefef = t492;
    *(uint8_t*)0x7fff001fefee = t493;
    *(uint8_t*)0x7fff001fefed = t494;
    *(uint8_t*)0x7fff001fefec = t495;
    *(uint8_t*)0x7fff001fefeb = t496;
    *(uint8_t*)0x7fff001fefea = t497;
    *(uint8_t*)0x7fff001fefe9 = t498;
    *(uint64_t*)0x7fff001fefe8 = v6617;

    // 0x180019c44: push r13
    *(uint8_t*)0x7fff001fefe7 = t499;
    *(uint8_t*)0x7fff001fefe6 = t500;
    *(uint8_t*)0x7fff001fefe5 = t501;
    *(uint8_t*)0x7fff001fefe4 = t502;
    *(uint8_t*)0x7fff001fefe3 = t503;
    *(uint8_t*)0x7fff001fefe2 = t504;
    *(uint8_t*)0x7fff001fefe1 = t505;
    *(uint64_t*)0x7fff001fefe0 = v6637;

    // 0x180019c46: push r12
    *(uint64_t*)0x7fff001fefd8 = v6627;

    // 0x180019c48: push rsi
    *(uint8_t*)0x7fff001fefd7 = t506;
    *(uint8_t*)0x7fff001fefd6 = t507;
    *(uint8_t*)0x7fff001fefd5 = t508;
    *(uint8_t*)0x7fff001fefd4 = t509;
    *(uint8_t*)0x7fff001fefd3 = t510;
    *(uint8_t*)0x7fff001fefd2 = t511;
    *(uint8_t*)0x7fff001fefd1 = t512;
    *(uint64_t*)0x7fff001fefd0 = v6633;

    // 0x180019c49: push rdi
    *(uint8_t*)0x7fff001fefcf = t513;
    *(uint8_t*)0x7fff001fefce = t514;
    *(uint8_t*)0x7fff001fefcd = t515;
    *(uint8_t*)0x7fff001fefcc = t516;
    *(uint8_t*)0x7fff001fefcb = t517;
    *(uint8_t*)0x7fff001fefca = t518;
    *(uint8_t*)0x7fff001fefc9 = t519;
    *(uint64_t*)0x7fff001fefc8 = v6591;

    // 0x180019c4a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t520;
    *(uint8_t*)0x7fff001fefc6 = t521;
    *(uint8_t*)0x7fff001fefc5 = t522;
    *(uint8_t*)0x7fff001fefc4 = t523;
    *(uint8_t*)0x7fff001fefc3 = t524;
    *(uint8_t*)0x7fff001fefc2 = t525;
    *(uint8_t*)0x7fff001fefc1 = t526;
    *(uint64_t*)0x7fff001fefc0 = v6647;

    // 0x180019c4b: push rbx
    *(uint8_t*)0x7fff001fefbf = t527;
    *(uint8_t*)0x7fff001fefbe = t528;
    *(uint8_t*)0x7fff001fefbd = t529;
    *(uint8_t*)0x7fff001fefbc = t530;
    *(uint8_t*)0x7fff001fefbb = t531;
    *(uint8_t*)0x7fff001fefba = t532;
    *(uint8_t*)0x7fff001fefb9 = t533;
    *(uint64_t*)0x7fff001fefb8 = v6625;

    // 0x180019c83: test r14, r14
    *(bytes<0>*)<sym> = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t534;
    *(uint8_t*)0x7fff001fee4e = t535;
    *(uint8_t*)0x7fff001fee4d = t536;
    *(uint8_t*)0x7fff001fee4c = t537;
    *(uint8_t*)0x7fff001fee4b = t538;
    *(uint8_t*)0x7fff001fee4a = t539;
    *(uint8_t*)0x7fff001fee49 = t540;
    *(uint64_t*)0x7fff001fee48 = v6837;

    // 0x18039013b: push rax
    *(uint64_t*)0x7fff001fee30 = v6645;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v6906;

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
    *(uint8_t*)0x7fff001fee7f = t541;
    *(uint8_t*)0x7fff001fee7e = t542;
    *(uint8_t*)0x7fff001fee7d = t543;
    *(uint8_t*)0x7fff001fee7c = t544;
    *(uint8_t*)0x7fff001fee7b = t545;
    *(uint8_t*)0x7fff001fee7a = t546;
    *(uint8_t*)0x7fff001fee79 = t547;
    *(uint64_t*)0x7fff001fee78 = v6807;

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
    *(uint64_t*)0x7fff001fee28 = v6920;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t548;
    *(uint8_t*)0x7fff001fee26 = t549;
    *(uint8_t*)0x7fff001fee25 = t550;
    *(uint8_t*)0x7fff001fee24 = t551;
    *(uint8_t*)0x7fff001fee23 = t552;
    *(uint8_t*)0x7fff001fee22 = t553;
    *(uint8_t*)0x7fff001fee21 = t554;
    *(uint64_t*)0x7fff001fee20 = v6831;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v7031;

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
    *(uint8_t*)0x7fff001feebf = t555;
    *(uint8_t*)0x7fff001feebe = t556;
    *(uint8_t*)0x7fff001feebd = t557;
    *(uint8_t*)0x7fff001feebc = t558;
    *(uint8_t*)0x7fff001feebb = t559;
    *(uint8_t*)0x7fff001feeba = t560;
    *(uint8_t*)0x7fff001feeb9 = t561;
    *(uint64_t*)0x7fff001feeb8 = v6800;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint64_t*)0x7fff001feec0 = v6781;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint64_t*)0x7fff001feec8 = v6609;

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
    *(uint8_t*)0x7fff001feee7 = t562;
    *(uint8_t*)0x7fff001feee6 = t563;
    *(uint8_t*)0x7fff001feee5 = t564;
    *(uint8_t*)0x7fff001feee4 = t565;
    *(uint8_t*)0x7fff001feee3 = t566;
    *(uint8_t*)0x7fff001feee2 = t567;
    *(uint8_t*)0x7fff001feee1 = t568;
    *(uint64_t*)0x7fff001feee0 = v6852;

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
    *(uint8_t*)0x7fff001feeff = t569;
    *(uint8_t*)0x7fff001feefe = t570;
    *(uint8_t*)0x7fff001feefd = t571;
    *(uint8_t*)0x7fff001feefc = t572;
    *(uint8_t*)0x7fff001feefb = t573;
    *(uint8_t*)0x7fff001feefa = t574;
    *(uint8_t*)0x7fff001feef9 = t575;
    *(uint64_t*)0x7fff001feef8 = v6849;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v7047;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v7195;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t576;
    *(uint8_t*)0x7fff001fef0e = t577;
    *(uint8_t*)0x7fff001fef0d = t578;
    *(uint8_t*)0x7fff001fef0c = t579;
    *(uint8_t*)0x7fff001fef0b = t580;
    *(uint8_t*)0x7fff001fef0a = t581;
    *(uint8_t*)0x7fff001fef09 = t582;
    *(uint64_t*)0x7fff001fef08 = v6619;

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
    *(uint8_t*)0x7fff001fef37 = t583;
    *(uint8_t*)0x7fff001fef36 = t584;
    *(uint8_t*)0x7fff001fef35 = t585;
    *(uint8_t*)0x7fff001fef34 = t586;
    *(uint8_t*)0x7fff001fef33 = t587;
    *(uint8_t*)0x7fff001fef32 = t588;
    *(uint8_t*)0x7fff001fef31 = t589;
    *(uint64_t*)0x7fff001fef30 = v7044;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v6843;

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
    *(uint8_t*)0x7fff001fef67 = t590;
    *(uint8_t*)0x7fff001fef66 = t591;
    *(uint8_t*)0x7fff001fef65 = t592;
    *(uint8_t*)0x7fff001fef64 = t593;
    *(uint8_t*)0x7fff001fef63 = t594;
    *(uint8_t*)0x7fff001fef62 = t595;
    *(uint8_t*)0x7fff001fef61 = t596;
    *(uint64_t*)0x7fff001fef60 = v6840;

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
    *(uint8_t*)0x7fff001fef7f = t597;
    *(uint8_t*)0x7fff001fef7e = t598;
    *(uint8_t*)0x7fff001fef7d = t599;
    *(uint8_t*)0x7fff001fef7c = t600;
    *(uint8_t*)0x7fff001fef7b = t601;
    *(uint8_t*)0x7fff001fef7a = t602;
    *(uint8_t*)0x7fff001fef79 = t603;
    *(uint64_t*)0x7fff001fef78 = v6846;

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
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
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

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v7208;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t604;
    *(uint8_t*)0x7fff001fefbe = t605;
    *(uint8_t*)0x7fff001fefbd = t606;
    *(uint8_t*)0x7fff001fefbc = t607;
    *(uint8_t*)0x7fff001fefbb = t608;
    *(uint8_t*)0x7fff001fefba = t609;
    *(uint8_t*)0x7fff001fefb9 = t610;
    *(uint64_t*)0x7fff001fefb8 = v6834;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = v6651;

    // 0x1803964e3: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v7474;

    // 0x18016f8ea: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v7507;

    // 0x18016f8fb: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v7528;

    // 0x180ec3fbd: push rbp
    *(uint8_t*)0x7fff001fee37 = t604;
    *(uint8_t*)0x7fff001fee36 = t605;
    *(uint8_t*)0x7fff001fee35 = t606;
    *(uint8_t*)0x7fff001fee34 = t607;
    *(uint8_t*)0x7fff001fee33 = t608;
    *(uint8_t*)0x7fff001fee32 = t609;
    *(uint8_t*)0x7fff001fee31 = t610;
    *(uint64_t*)0x7fff001fee30 = v6834;

    // 0x180ec40fc: cmp r9, rcx
    *(bytes<0>*)<sym> = t611;

    // 0x180ec4107: and ecx, edi
    *(bytes<0>*)<sym> = t612;

    // 0x180ec4109: mov qword ptr [rsp + 0x88], rcx
    *(uint8_t*)0x7fff001fedd7 = t613;
    *(uint8_t*)0x7fff001fedd6 = t614;
    *(uint8_t*)0x7fff001fedd5 = t615;
    *(uint8_t*)0x7fff001fedd4 = t616;
    *(uint8_t*)0x7fff001fedd3 = t617;
    *(uint8_t*)0x7fff001fedd2 = t618;
    *(uint8_t*)0x7fff001fedd1 = t619;
    *(uint64_t*)0x7fff001fedd0 = v7933;

    // 0x180ec4121: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xd0b6b5805cdac5a8;

    // 0x180ec4138: mov qword ptr [rsp + 0x78], rcx
    *(uint64_t*)0x7fff001fedc0 = v7985;

    // 0x180ec4205: mov qword ptr [rsp + 0xd8], r14
    *(uint8_t*)0x7fff001fee27 = t620;
    *(uint8_t*)0x7fff001fee26 = t621;
    *(uint8_t*)0x7fff001fee25 = t622;
    *(uint8_t*)0x7fff001fee24 = t623;
    *(uint8_t*)0x7fff001fee23 = t624;
    *(uint8_t*)0x7fff001fee22 = t625;
    *(uint8_t*)0x7fff001fee21 = t626;
    *(uint64_t*)0x7fff001fee20 = v7629;

    // 0x180ec4243: cmp r11, rcx
    *(bytes<0>*)<sym> = t627;

    // 0x180ec4256: mov qword ptr [rsp + 0x80], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v8307;

    // 0x180ec428d: mov qword ptr [rsp + 0xe0], r11
    *(uint8_t*)0x7fff001fee2f = t628;
    *(uint8_t*)0x7fff001fee2e = t629;
    *(uint8_t*)0x7fff001fee2d = t630;
    *(uint8_t*)0x7fff001fee2c = t631;
    *(uint8_t*)0x7fff001fee2b = t632;
    *(uint8_t*)0x7fff001fee2a = t633;
    *(uint8_t*)0x7fff001fee29 = t634;
    *(uint64_t*)0x7fff001fee28 = v8378;

    // 0x180ec42b9: cmp r15, rax
    *(bytes<0>*)<sym> = 0xc28e4e11d9186d53;

    // 0x180ec42bc: setb byte ptr [rsp + 7]
    *(uint8_t*)0x7fff001fed4f = 0x1;

    // 0x180ec42cb: cmp r15, rax
    *(bytes<0>*)<sym> = 0xc28e4e11d9186d54;

    // 0x180ec43a0: mov qword ptr [rsp + 0x38], r15
    *(uint64_t*)0x7fff001fed80 = v7898;

    // 0x180ec43ab: mov byte ptr [rsp + 6], cl
    *(uint8_t*)0x7fff001fed4e = 0x68;

    // 0x180ec43bb: mov qword ptr [rsp + 0x58], rsi
    *(uint64_t*)0x7fff001feda0 = v8736;

    // 0x180ec43da: mov qword ptr [rsp + 0x60], r11
    *(uint8_t*)0x7fff001fedaf = t635;
    *(uint8_t*)0x7fff001fedae = t636;
    *(uint8_t*)0x7fff001fedad = t637;
    *(uint8_t*)0x7fff001fedac = t638;
    *(uint8_t*)0x7fff001fedab = t639;
    *(uint8_t*)0x7fff001fedaa = t640;
    *(uint8_t*)0x7fff001feda9 = t641;
    *(uint64_t*)0x7fff001feda8 = v8454;

    // 0x180ec43e6: mov qword ptr [rsp + 0x68], rax
    *(uint64_t*)0x7fff001fedb0 = v8786;

    // 0x180ec43ef: mov qword ptr [rsp + 0x10], rsi
    *(uint8_t*)0x7fff001fed5f = t642;
    *(uint8_t*)0x7fff001fed5e = t643;
    *(uint8_t*)0x7fff001fed5d = t644;
    *(uint8_t*)0x7fff001fed5c = t645;
    *(uint8_t*)0x7fff001fed5b = t646;
    *(uint8_t*)0x7fff001fed5a = t647;
    *(uint8_t*)0x7fff001fed59 = t648;
    *(uint64_t*)0x7fff001fed58 = v8801;

    // 0x180ec4401: mov qword ptr [rsp + 0x18], rax
    *(uint8_t*)0x7fff001fed67 = t649;
    *(uint8_t*)0x7fff001fed66 = t650;
    *(uint8_t*)0x7fff001fed65 = t651;
    *(uint8_t*)0x7fff001fed64 = t652;
    *(uint8_t*)0x7fff001fed63 = t653;
    *(uint8_t*)0x7fff001fed62 = t654;
    *(uint8_t*)0x7fff001fed61 = t655;
    *(uint64_t*)0x7fff001fed60 = v8816;

    // 0x180ec440c: sete byte ptr [rsp + 5]
    *(uint8_t*)0x7fff001fed4d = t656;
    *(uint8_t*)0x7fff001fed4d = t656;

    // 0x180ec441f: mov qword ptr [rsp + 0x70], rcx
    *(uint64_t*)0x7fff001fedb8 = v8859;

    // 0x180ec444b: cmp edx, 0x3f
    *(bytes<0>*)<sym> = 0x3627ca9d;

    // 0x180ec4455: test esi, 0x3fffffff
    *(bytes<0>*)<sym> = 0x1b429024;

    // 0x180ec4463: mov qword ptr [rsp + 0x40], rdi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint64_t*)0x7fff001fed88 = v8930;

    // 0x180ec446c: mov qword ptr [rsp + 0x28], rax
    *(uint64_t*)0x7fff001fed70 = v8874;

    // 0x180ec4471: mov qword ptr [rsp + 0xc8], r12
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x7f;
    *(uint8_t*)0x7fff001fee14 = 0xff;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x1f;
    *(uint8_t*)0x7fff001fee11 = 0xee;
    *(uint64_t*)0x7fff001fee10 = v7470;

    // 0x180ec4487: cmp r12d, ebx
    *(bytes<0>*)<sym> = 0xf627cadc;

    // 0x180ec449b: cmp r11d, r9d
    *(bytes<0>*)<sym> = 0xdb429025;

    // 0x180ec44a1: test esi, 0x3fffffff
    *(bytes<0>*)<sym> = 0x1b429025;

    // 0x180ec44b4: mov qword ptr [rsp + 8], rbp
    *(uint64_t*)0x7fff001fed50 = v9052;

    // 0x180ec44ee: cmp r14d, r8d
    *(bytes<0>*)<sym> = 0x9d83540;

    // 0x180ec44f8: mov qword ptr [rsp + 0x50], rdi
    *(uint64_t*)0x7fff001fed98 = v9180;

    // 0x180ec44ff: cmp edi, r12d
    *(bytes<0>*)<sym> = 0x24;

    // 0x180ec4515: cmp r10d, eax
    *(bytes<0>*)<sym> = 0x24bd6fdb;

    // 0x180ec451d: mov qword ptr [rsp + 0x48], rsi
    *(uint64_t*)0x7fff001fed90 = v9268;

    // 0x180ec4528: test edx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x1b429025;

    // 0x180ec4537: cmp r9d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ec4546: mov qword ptr [rsp + 8], rax
    *(uint64_t*)0x7fff001fed50 = v9338;

    // 0x180ec456b: mov qword ptr [rsp + 0x30], rax
    *(uint64_t*)0x7fff001fed78 = v9388;

    // 0x180ec46a8: mov dword ptr [rsp + 0x40], ecx
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint32_t*)0x7fff001fed88 = 0x1;

    // 0x180ec46b3: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v9826;

    // 0x180ec46c4: mov qword ptr [rsp + 0x18], r11
    *(uint64_t*)0x7fff001fed60 = v9846;

    // 0x180ec46da: cmp r14, rax
    *(bytes<0>*)<sym> = 0x84eea75f0ba09370;

    // 0x180ec47a7: mov qword ptr [rsp + 0x20], r10
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v9890;

    // 0x180ec48a2: mov qword ptr [rsp + 0x10], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v10381;

    // 0x180ec48ef: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ec491d: mov qword ptr [rsp + 0xa0], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v10536;

    // 0x180ec4946: mov qword ptr [rsp + 0xc0], rcx
    *(uint8_t*)0x7fff001fee0f = 0x81;
    *(uint8_t*)0x7fff001fee0e = 0xd9;
    *(uint8_t*)0x7fff001fee0d = 0xee;
    *(uint8_t*)0x7fff001fee0c = 0x31;
    *(uint8_t*)0x7fff001fee0b = 0x5e;
    *(uint8_t*)0x7fff001fee0a = 0xc1;
    *(uint8_t*)0x7fff001fee09 = 0x3a;
    *(uint64_t*)0x7fff001fee08 = v10581;

    // 0x180ec4951: mov qword ptr [rsp + 0xb8], r10
    *(uint8_t*)0x7fff001fee07 = 0xbf;
    *(uint8_t*)0x7fff001fee06 = 0xa5;
    *(uint8_t*)0x7fff001fee05 = 0x8b;
    *(uint8_t*)0x7fff001fee04 = 0xd3;
    *(uint8_t*)0x7fff001fee03 = 0xb2;
    *(uint8_t*)0x7fff001fee02 = 0xb5;
    *(uint8_t*)0x7fff001fee01 = 0x31;
    *(uint64_t*)0x7fff001fee00 = v10574;

    // 0x180ec4975: mov qword ptr [rsp + 0xb0], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v10629;

    // 0x180ec49d5: mov qword ptr [rsp + 0xa8], r8
    *(uint8_t*)0x7fff001fedf7 = t657;
    *(uint8_t*)0x7fff001fedf6 = t658;
    *(uint8_t*)0x7fff001fedf5 = t659;
    *(uint8_t*)0x7fff001fedf4 = t660;
    *(uint8_t*)0x7fff001fedf3 = t661;
    *(uint8_t*)0x7fff001fedf2 = t662;
    *(uint8_t*)0x7fff001fedf1 = t663;
    *(uint64_t*)0x7fff001fedf0 = v10766;

    // 0x180ec4a11: mov qword ptr [rsp + 0x30], rsi
    *(uint8_t*)0x7fff001fed7f = 0x46;
    *(uint8_t*)0x7fff001fed7e = 0xd0;
    *(uint8_t*)0x7fff001fed7d = 0xa4;
    *(uint8_t*)0x7fff001fed7c = 0x9;
    *(uint8_t*)0x7fff001fed7b = 0x36;
    *(uint8_t*)0x7fff001fed7a = 0x27;
    *(uint8_t*)0x7fff001fed79 = 0xca;
    *(uint64_t*)0x7fff001fed78 = v10831;

    // 0x180ec4a2f: mov qword ptr [rsp + 0x18], rdi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v10862;

    // 0x180ec4a53: mov qword ptr [rsp + 0x68], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v10913;

    // 0x180ec4a6b: mov qword ptr [rsp + 8], rcx
    *(uint64_t*)0x7fff001fed50 = v10946;

    // 0x180ec4aa4: mov qword ptr [rsp + 0x60], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v10992;

    // 0x180ec4ac0: mov qword ptr [rsp + 0x50], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v11027;

    // 0x180ec4ada: mov qword ptr [rsp + 0x48], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v11054;

    // 0x180ec4af6: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v11089;

    // 0x180ec4b0c: mov qword ptr [rsp + 0x98], rax
    *(uint8_t*)0x7fff001fede7 = t664;
    *(uint8_t*)0x7fff001fede6 = t665;
    *(uint8_t*)0x7fff001fede5 = t666;
    *(uint8_t*)0x7fff001fede4 = t667;
    *(uint8_t*)0x7fff001fede3 = t668;
    *(uint8_t*)0x7fff001fede2 = t669;
    *(uint8_t*)0x7fff001fede1 = t670;
    *(uint64_t*)0x7fff001fede0 = v11122;

    // 0x180ec4b1a: mov qword ptr [rsp + 0x90], rdx
    *(uint8_t*)0x7fff001feddf = t671;
    *(uint8_t*)0x7fff001fedde = t672;
    *(uint8_t*)0x7fff001feddd = t673;
    *(uint8_t*)0x7fff001feddc = t674;
    *(uint8_t*)0x7fff001feddb = t675;
    *(uint8_t*)0x7fff001fedda = t676;
    *(uint8_t*)0x7fff001fedd9 = t677;
    *(uint64_t*)0x7fff001fedd8 = v11137;

    // 0x180ec4b55: mov qword ptr [rsp + 0x28], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v11203;

    // 0x180ec4b6f: mov qword ptr [rsp + 0x78], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v11224;

    // 0x180ec4b87: mov qword ptr [rsp + 0x70], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v11253;

    // 0x180ec4be7: mov qword ptr [rsp + 8], rbp
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v11338;

    // 0x180ec4c12: mov qword ptr [rsp + 0x58], r15
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x7f;
    *(uint8_t*)0x7fff001feda2 = 0xff;
    *(uint8_t*)0x7fff001feda1 = 0xb6;
    *(uint64_t*)0x7fff001feda0 = v11391;

    // 0x180ec4c1f: mov qword ptr [r12], r15
    *(uint8_t*)0x7fff001fee47 = t678;
    *(uint8_t*)0x7fff001fee46 = t679;
    *(uint8_t*)0x7fff001fee45 = t680;
    *(uint8_t*)0x7fff001fee44 = t681;
    *(uint8_t*)0x7fff001fee43 = t682;
    *(uint8_t*)0x7fff001fee42 = t683;
    *(uint8_t*)0x7fff001fee41 = t684;
    *(uint64_t*)0x7fff001fee40 = v11404;

    // 0x180ec4c2e: mov qword ptr [r12 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t685;
    *(uint8_t*)0x7fff001feebe = t686;
    *(uint8_t*)0x7fff001feebd = t687;
    *(uint8_t*)0x7fff001feebc = t688;
    *(uint8_t*)0x7fff001feebb = t689;
    *(uint8_t*)0x7fff001feeba = t690;
    *(uint8_t*)0x7fff001feeb9 = t691;
    *(uint64_t*)0x7fff001feeb8 = v11419;

    // 0x180ec4c58: mov qword ptr [r12 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t692;
    *(uint8_t*)0x7fff001feec6 = t693;
    *(uint8_t*)0x7fff001feec5 = t694;
    *(uint8_t*)0x7fff001feec4 = t695;
    *(uint8_t*)0x7fff001feec3 = t696;
    *(uint8_t*)0x7fff001feec2 = t697;
    *(uint8_t*)0x7fff001feec1 = t698;
    *(uint64_t*)0x7fff001feec0 = v11504;

    // 0x180ec4c9c: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v11575;

    // 0x180ec4cb4: movzx eax, al
    *(bytes<0>*)<sym> = t699;
    *(bytes<0>*)<sym> = t700;

    // 0x180ec4cb7: and eax, 1
    *(bytes<0>*)<sym> = t701;

    // 0x180ec4ce1: mov qword ptr [r12 + 0xc8], rsi
    *(uint8_t*)0x7fff001fef0f = t702;
    *(uint8_t*)0x7fff001fef0e = t703;
    *(uint8_t*)0x7fff001fef0d = t704;
    *(uint8_t*)0x7fff001fef0c = t705;
    *(uint8_t*)0x7fff001fef0b = t706;
    *(uint8_t*)0x7fff001fef0a = t707;
    *(uint8_t*)0x7fff001fef09 = t708;
    *(uint64_t*)0x7fff001fef08 = v11652;

    // 0x180ec4d0d: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t709;
    *(uint8_t*)0x7fff001fef36 = t710;
    *(uint8_t*)0x7fff001fef35 = t711;
    *(uint8_t*)0x7fff001fef34 = t712;
    *(uint8_t*)0x7fff001fef33 = t713;
    *(uint8_t*)0x7fff001fef32 = t714;
    *(uint8_t*)0x7fff001fef31 = t715;
    *(uint64_t*)0x7fff001fef30 = v11683;

    // 0x180ec4d34: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t716;
    *(uint8_t*)0x7fff001fef66 = t717;
    *(uint8_t*)0x7fff001fef65 = t718;
    *(uint8_t*)0x7fff001fef64 = t719;
    *(uint8_t*)0x7fff001fef63 = t720;
    *(uint8_t*)0x7fff001fef62 = t721;
    *(uint8_t*)0x7fff001fef61 = t722;
    *(uint64_t*)0x7fff001fef60 = v11714;

    // 0x180ec4d5a: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v11759;

    // 0x180ec4d91: mov qword ptr [r12 + 0x190], rax
    *(uint64_t*)0x7fff001fefd0 = v11834;

    // 0x180ec4dc8: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v11891;

    // 0x180ec4e1e: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v11968;

    // 0x1803d3145: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x31;
    *(uint64_t*)0x7fff001fee38 = 0x1803d314a;

    // 0x1803d3152: call 0x180185c19
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x31;
    *(uint64_t*)0x7fff001feff8 = 0x1803d3157;

    // 0x180185c19: push r15
    *(uint8_t*)0x7fff001feff7 = t723;
    *(uint8_t*)0x7fff001feff6 = t724;
    *(uint8_t*)0x7fff001feff5 = t725;
    *(uint8_t*)0x7fff001feff4 = t726;
    *(uint8_t*)0x7fff001feff3 = t727;
    *(uint8_t*)0x7fff001feff2 = t728;
    *(uint8_t*)0x7fff001feff1 = t729;
    *(uint64_t*)0x7fff001feff0 = v12107;

    // 0x180185c1b: push r14
    *(uint8_t*)0x7fff001fefef = t730;
    *(uint8_t*)0x7fff001fefee = t731;
    *(uint8_t*)0x7fff001fefed = t732;
    *(uint8_t*)0x7fff001fefec = t733;
    *(uint8_t*)0x7fff001fefeb = t734;
    *(uint8_t*)0x7fff001fefea = t735;
    *(uint8_t*)0x7fff001fefe9 = t736;
    *(uint64_t*)0x7fff001fefe8 = v12111;

    // 0x180185c1d: push r13
    *(uint8_t*)0x7fff001fefe7 = t737;
    *(uint8_t*)0x7fff001fefe6 = t738;
    *(uint8_t*)0x7fff001fefe5 = t739;
    *(uint8_t*)0x7fff001fefe4 = t740;
    *(uint8_t*)0x7fff001fefe3 = t741;
    *(uint8_t*)0x7fff001fefe2 = t742;
    *(uint8_t*)0x7fff001fefe1 = t743;
    *(uint64_t*)0x7fff001fefe0 = v12131;

    // 0x180185c1f: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v12121;

    // 0x180185c21: push rsi
    *(uint8_t*)0x7fff001fefd7 = t744;
    *(uint8_t*)0x7fff001fefd6 = t745;
    *(uint8_t*)0x7fff001fefd5 = t746;
    *(uint8_t*)0x7fff001fefd4 = t747;
    *(uint8_t*)0x7fff001fefd3 = t748;
    *(uint8_t*)0x7fff001fefd2 = t749;
    *(uint8_t*)0x7fff001fefd1 = t750;
    *(uint64_t*)0x7fff001fefd0 = v12127;

    // 0x180185c22: push rdi
    *(uint8_t*)0x7fff001fefcf = t751;
    *(uint8_t*)0x7fff001fefce = t752;
    *(uint8_t*)0x7fff001fefcd = t753;
    *(uint8_t*)0x7fff001fefcc = t754;
    *(uint8_t*)0x7fff001fefcb = t755;
    *(uint8_t*)0x7fff001fefca = t756;
    *(uint8_t*)0x7fff001fefc9 = t757;
    *(uint64_t*)0x7fff001fefc8 = v12085;

    // 0x180185c23: push rbp
    *(uint8_t*)0x7fff001fefc7 = t758;
    *(uint8_t*)0x7fff001fefc6 = t759;
    *(uint8_t*)0x7fff001fefc5 = t760;
    *(uint8_t*)0x7fff001fefc4 = t761;
    *(uint8_t*)0x7fff001fefc3 = t762;
    *(uint8_t*)0x7fff001fefc2 = t763;
    *(uint8_t*)0x7fff001fefc1 = t764;
    *(uint64_t*)0x7fff001fefc0 = v12141;

    // 0x180185c24: push rbx
    *(uint8_t*)0x7fff001fefbf = t765;
    *(uint8_t*)0x7fff001fefbe = t766;
    *(uint8_t*)0x7fff001fefbd = t767;
    *(uint8_t*)0x7fff001fefbc = t768;
    *(uint8_t*)0x7fff001fefbb = t769;
    *(uint8_t*)0x7fff001fefba = t770;
    *(uint8_t*)0x7fff001fefb9 = t771;
    *(uint64_t*)0x7fff001fefb8 = v12119;

    // 0x180185cb5: test r8, r8
    *(bytes<0>*)<sym> = v12269;

    // 0x180185cb8: mov qword ptr [rsp + 0x28], r8
    *(uint8_t*)0x7fff001fef9f = t772;
    *(uint8_t*)0x7fff001fef9e = t773;
    *(uint8_t*)0x7fff001fef9d = t774;
    *(uint8_t*)0x7fff001fef9c = t775;
    *(uint8_t*)0x7fff001fef9b = t776;
    *(uint8_t*)0x7fff001fef9a = t777;
    *(uint8_t*)0x7fff001fef99 = t778;
    *(uint64_t*)0x7fff001fef98 = v12269;

    // 0x180185eb2: call rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x1;
    *(uint8_t*)0x7fff001fef6b = 0x80;
    *(uint8_t*)0x7fff001fef6a = 0x18;
    *(uint8_t*)0x7fff001fef69 = 0x5e;
    *(uint64_t*)0x7fff001fef68 = 0x180185eb4;

    // 0xa7a9e26ed394751e: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t779;
    *(uint8_t*)0xa7a9e26ed394751e = t779;

    // 0xa7a9e26ed3947520: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t780;
    *(uint8_t*)0xa7a9e26ed394751e = t780;

    // 0xa7a9e26ed3947522: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t781;
    *(uint8_t*)0xa7a9e26ed394751e = t781;

    // 0xa7a9e26ed3947524: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t782;
    *(uint8_t*)0xa7a9e26ed394751e = t782;

    // 0xa7a9e26ed3947526: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t783;
    *(uint8_t*)0xa7a9e26ed394751e = t783;

    // 0xa7a9e26ed3947528: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t784;
    *(uint8_t*)0xa7a9e26ed394751e = t784;

    // 0xa7a9e26ed394752a: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t785;
    *(uint8_t*)0xa7a9e26ed394751e = t785;

    // 0xa7a9e26ed394752c: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t786;
    *(uint8_t*)0xa7a9e26ed394751e = t786;

    // 0xa7a9e26ed394752e: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t787;
    *(uint8_t*)0xa7a9e26ed394751e = t787;

    // 0xa7a9e26ed3947530: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t788;
    *(uint8_t*)0xa7a9e26ed394751e = t788;

    // 0xa7a9e26ed3947532: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t789;
    *(uint8_t*)0xa7a9e26ed394751e = t789;

    // 0xa7a9e26ed3947534: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t790;
    *(uint8_t*)0xa7a9e26ed394751e = t790;

    // 0xa7a9e26ed3947536: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t791;
    *(uint8_t*)0xa7a9e26ed394751e = t791;

    // 0xa7a9e26ed3947538: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t792;
    *(uint8_t*)0xa7a9e26ed394751e = t792;

    // 0xa7a9e26ed394753a: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t793;
    *(uint8_t*)0xa7a9e26ed394751e = t793;

    // 0xa7a9e26ed394753c: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t794;
    *(uint8_t*)0xa7a9e26ed394751e = t794;

    // 0xa7a9e26ed394753e: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t795;
    *(uint8_t*)0xa7a9e26ed394751e = t795;

    // 0xa7a9e26ed3947540: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t796;
    *(uint8_t*)0xa7a9e26ed394751e = t796;

    // 0xa7a9e26ed3947542: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t797;
    *(uint8_t*)0xa7a9e26ed394751e = t797;

    // 0xa7a9e26ed3947544: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t798;
    *(uint8_t*)0xa7a9e26ed394751e = t798;

    // 0xa7a9e26ed3947546: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t799;
    *(uint8_t*)0xa7a9e26ed394751e = t799;

    // 0xa7a9e26ed3947548: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t800;
    *(uint8_t*)0xa7a9e26ed394751e = t800;

    // 0xa7a9e26ed394754a: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t801;
    *(uint8_t*)0xa7a9e26ed394751e = t801;

    // 0xa7a9e26ed394754c: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t802;
    *(uint8_t*)0xa7a9e26ed394751e = t802;

    // 0xa7a9e26ed394754e: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t803;
    *(uint8_t*)0xa7a9e26ed394751e = t803;

    // 0xa7a9e26ed3947550: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t804;
    *(uint8_t*)0xa7a9e26ed394751e = t804;

    // 0xa7a9e26ed3947552: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t805;
    *(uint8_t*)0xa7a9e26ed394751e = t805;

    // 0xa7a9e26ed3947554: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t806;
    *(uint8_t*)0xa7a9e26ed394751e = t806;

    // 0xa7a9e26ed3947556: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t807;
    *(uint8_t*)0xa7a9e26ed394751e = t807;

    // 0xa7a9e26ed3947558: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t808;
    *(uint8_t*)0xa7a9e26ed394751e = t808;

    // 0xa7a9e26ed394755a: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t809;
    *(uint8_t*)0xa7a9e26ed394751e = t809;

    // 0xa7a9e26ed394755c: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t810;
    *(uint8_t*)0xa7a9e26ed394751e = t810;

    // 0xa7a9e26ed394755e: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t811;
    *(uint8_t*)0xa7a9e26ed394751e = t811;

    // 0xa7a9e26ed3947560: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t812;
    *(uint8_t*)0xa7a9e26ed394751e = t812;

    // 0xa7a9e26ed3947562: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t813;
    *(uint8_t*)0xa7a9e26ed394751e = t813;

    // 0xa7a9e26ed3947564: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t814;
    *(uint8_t*)0xa7a9e26ed394751e = t814;

    // 0xa7a9e26ed3947566: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t815;
    *(uint8_t*)0xa7a9e26ed394751e = t815;

    // 0xa7a9e26ed3947568: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t816;
    *(uint8_t*)0xa7a9e26ed394751e = t816;

    // 0xa7a9e26ed394756a: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t817;
    *(uint8_t*)0xa7a9e26ed394751e = t817;

    // 0xa7a9e26ed394756c: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t818;
    *(uint8_t*)0xa7a9e26ed394751e = t818;

    // 0xa7a9e26ed394756e: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t819;
    *(uint8_t*)0xa7a9e26ed394751e = t819;
```
