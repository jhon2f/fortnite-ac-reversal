# Devirtualized pseudocode — chain driver_14040280f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14040280f` |
| seed | `0xc1d7a6a0672e7d45` |
| insns_emulated | `3774` |
| expected_insns | `1140` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x74ed77ed19d4933` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1070 |
| raw mem_writes | 6336 |
| stmts after lifting | 2346 |
| constant-only writes before fold | 1292 |
| constant-only writes after fold  | 1292 |
| byte-stores coalesced | 114 |
| stmts killed by DCE | 703 |
| CSE duplicate RHS avoided | 61 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.42 |

## Final register state (meta.final_regs)

```
   rax = 0x74ed77ed19d351b
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x74ed77ed19d4935
```

## CSE common sub-expressions

```
    t1 = (v2798 & v2796)
    t2 = (0x18 + v2792)
    t3 = (v2809 >> 0x28)
    t4 = (v2807 & v2796)
    t5 = zext<?>(v2835)
    t6 = zext<?>(v2838)
    t7 = (v2839 << 0x28)
    t8 = (v2847 | v2820)
    t9 = (v3015 - v2854)
   t10 = (0x50 + v2811)
   t11 = (v3198 & v2796)
   t12 = zext<?>(v3215)
   t13 = zext<?>(v3218)
   t14 = (v3219 << 0x28)
   t15 = (v3227 | v3200)
   t16 = (v3271 - v3234)
   t17 = (0x60 + v2811)
   t18 = (v3296 & v2796)
   t19 = zext<?>(v3313)
   t20 = (v3314 << 0x28)
   t21 = (v3322 | v3298)
   t22 = (v3355 - v3329)
   t23 = (v3464 - v3122)
   t24 = (v3466 + v3457)
   t25 = (v3474 - v3484)
   t26 = (v3499 + v3491)
   t27 = (v3515 - v3122)
   t28 = (v3525 - v3484)
   t29 = (v3527 - v3511)
   t30 = (v3543 + v3535)
   t31 = (v3484 + v3122)
   t32 = (v3553 + v3511)
   t33 = (v3561 + v3571)
   t34 = (v3609 - v3122)
   t35 = (v3622 + v3600)
   t36 = (v3630 - v3640)
   t37 = (v3655 + v3647)
   t38 = (v3517 - v3640)
   t39 = (v3669 - v3665)
   t40 = (v3685 + v3677)
   t41 = (v3640 + v3122)
   t42 = (v3695 + v3665)
   t43 = (v3703 + v3711)
   t44 = (v5829 ^ v5825)
   t45 = (v5831 * v5825)
   t46 = (v5842 >> 0x3c)
   t47 = (v5851 >> 0x20)
   t48 = (v5853 >> (zext<64>(extract<7:0>(v5844)) & 0x3f))
   t49 = (v5869 ^ v5867)
   t50 = (v5873 * v5867)
   t51 = (v5884 >> 0x3c)
   t52 = (v5893 >> 0x20)
   t53 = (v5895 >> (zext<64>(extract<7:0>(v5886)) & 0x3f))
   t54 = (v5860 ^ v5838)
   t55 = (v5909 * v5825)
   t56 = (v5902 ^ v5880)
   t57 = (v5920 * v5867)
   t58 = (v5927 ^ v5916)
   t59 = (v5978 ^ v5971)
   t60 = concat(0x0, ((v5992 == 0) ? 0x1 : 0x0))
   t61 = (v6009 ^ v6007)
   t62 = (v6011 * v6007)
   t63 = (v6022 >> 0x3c)
   t64 = (v6031 >> 0x20)
   t65 = (v6033 >> (zext<64>(extract<7:0>(v6024)) & 0x3f))
   t66 = (v6040 ^ v6018)
   t67 = (v6047 * v6007)
   t68 = (v6054 ^ v5916)
   t69 = (v6065 ^ v6058)
   t70 = concat(0x0, ((v6079 == 0) ? 0x1 : 0x0))
   t71 = (v6074 | v5987)
   t72 = concat(extract<63:8>(v5987), ((v6099 == 1) ? 0x1 : 0x0))
   t73 = (v6105 ^ v6103)
   t74 = (v6107 * v6103)
   t75 = (v6118 >> 0x3c)
   t76 = (v6127 >> 0x20)
   t77 = (v6129 >> (zext<64>(extract<7:0>(v6120)) & 0x3f))
   t78 = (v6136 ^ v6114)
   t79 = (v6143 * v6103)
   t80 = concat(0x0, (0x1 & ((v6099 == 1) ? 0x1 : 0x0)))
   t81 = (v6150 ^ v5916)
   t82 = concat(0x0, ((v6192 == 0) ? 0x1 : 0x0))
   t83 = concat(0x0, ((v6192 == 1) ? 0x1 : 0x0))
   t84 = (v6213 ^ v6211)
   t85 = (v6215 * v6211)
   t86 = (v6226 >> 0x3c)
   t87 = (v6235 >> 0x20)
   t88 = (v6237 >> (zext<64>(extract<7:0>(v6228)) & 0x3f))
   t89 = zext<?>(v6252)
   t90 = zext<?>(v6257)
   t91 = (v6244 ^ v6222)
   t92 = (v6276 * v6211)
   t93 = (v6283 ^ v5916)
   t94 = (v6313 - v6305)
   t95 = (v6323 + v6315)
   t96 = (v6325 * v6258)
   t97 = (v6333 + v6305)
   t98 = (v6349 ^ v6345)
   t99 = (v6351 * v6345)
  t100 = (v6362 >> 0x3c)
  t101 = (v6371 >> 0x20)
  t102 = (v6373 >> (zext<64>(extract<7:0>(v6364)) & 0x3f))
  t103 = (v6389 ^ v6387)
  t104 = (v6393 * v6387)
  t105 = (v6404 >> 0x3c)
  t106 = (v6413 >> 0x20)
  t107 = (v6415 >> (zext<64>(extract<7:0>(v6406)) & 0x3f))
  t108 = (v6380 ^ v6358)
  t109 = (v6429 * v6345)
  t110 = (v6422 ^ v6400)
  t111 = (v6440 * v6387)
  t112 = (v6447 ^ v6436)
  t113 = (v6458 ^ v6451)
  t114 = (v6469 ^ v6467)
  t115 = (v6471 * v6467)
  t116 = (v6482 >> 0x3c)
  t117 = (v6491 >> 0x20)
  t118 = (v6493 >> (zext<64>(extract<7:0>(v6484)) & 0x3f))
  t119 = (v6500 ^ v6478)
  t120 = (v6507 * v6467)
  t121 = (v6514 ^ v6436)
  t122 = (v6525 ^ v6518)
  t123 = (v6547 - v6337)
  t124 = (v6527 | v6460)
  t125 = concat(0x0, ((v6581 == 1) ? 0x1 : 0x0))
  t126 = (v6587 ^ v6585)
  t127 = (v6589 * v6585)
  t128 = (v6600 >> 0x3c)
  t129 = (v6609 >> 0x20)
  t130 = (v6611 >> (zext<64>(extract<7:0>(v6602)) & 0x3f))
  t131 = concat(0x0, (((v6581 == 1) ? 0x1 : 0x0) & 0x1))
  t132 = (v6618 ^ v6596)
  t133 = (v6632 * v6585)
  t134 = (v6639 ^ v6436)
  t135 = concat(0x0, ((v6665 == 1) ? 0x1 : 0x0))
  t136 = (v6673 ^ v6671)
  t137 = (v6675 * v6671)
  t138 = (v6686 >> 0x3c)
  t139 = (v6695 >> 0x20)
  t140 = (v6697 >> (zext<64>(extract<7:0>(v6688)) & 0x3f))
  t141 = zext<?>(v6712)
  t142 = zext<?>(v6715)
  t143 = (v6704 ^ v6682)
  t144 = (v6734 * v6671)
  t145 = (v6741 ^ v6436)
  t146 = (v6745 - v6337)
  t147 = (v6752 - v6574)
  t148 = (v6819 + v6760)
  t149 = (v6821 * v6716)
  t150 = (v6574 + v6976)
  t151 = (v6991 + v6337)
  t152 = (v7001 - v6993)
  t153 = (v7231 - v6337)
  t154 = (v7233 - v6574)
  t155 = (v7241 - v6976)
  t156 = (v7265 + v7257)
  t157 = (v6993 + v3029)
  t158 = (v7324 - v7331)
  t159 = (v7345 * v7331)
  t160 = (v7347 - v7341)
  t161 = (v7351 * v7359)
  t162 = (v7361 + v7341)
  t163 = (v7365 + v7331)
  t164 = -(v7365)
  t165 = (v7383 - v7331)
  t166 = (v7393 + v7385)
  t167 = (v7385 + v3137)
  t168 = (v7373 + v7413)
  t169 = (v7375 - v7413)
  t170 = (v7403 - v7413)
  t171 = (v7441 * v7443)
  t172 = (v7417 + v7445)
  t173 = (v7433 - v7445)
  t174 = (v7425 - v7445)
  t175 = (v7518 + v7295)
  t176 = (v7520 + 0xfffffffffff21116)
  t177 = (v7571 | v6081)
  t178 = (v7580 | v7573)
  t179 = (v7602 - v7604)
  t180 = (v7582 | v7623)
  t181 = (v7675 | v7359)
  t182 = (v7677 | v7650)
  t183 = (v7691 * v7684)
  t184 = (v7693 + v7604)
  t185 = (v7716 - v7593)
  t186 = (v7726 + v7718)
  t187 = (v7728 * v7684)
  t188 = (v7738 + v7746)
  t189 = (v7668 | v7641)
  t190 = (v7778 - v7780)
  t191 = (v7801 | v7359)
  t192 = (v7808 | v7790)
  t193 = (v7817 * v7782)
  t194 = (v7824 + v7780)
  t195 = (v7847 * v7769)
  t196 = (v7853 + v7849)
  t197 = (v7855 * v3081)
  t198 = (v7981 - v7974)
  t199 = (v7983 * v7684)
  t200 = (v7991 + v7974)
  t201 = (v8038 * v7815)
  t202 = (v8046 + v8026)
  t203 = -(v8050)
  t204 = (v8070 + v5277)
  t205 = (v8058 + v8088)
  t206 = (v8060 - v8088)
  t207 = (v8100 * v7790)
  t208 = (v8108 + v8092)
  t209 = (v8151 - v8149)
  t210 = (v8142 * v8153)
  t211 = (v8161 + v8149)
  t212 = (v8184 - v8186)
  t213 = (v8188 * v7684)
  t214 = (v8196 + v8186)
  t215 = (v8226 - v8228)
  t216 = (v8238 | v8245)
  t217 = (v8247 | v7815)
  t218 = (v8256 * v8230)
  t219 = (v8267 - v8228)
  t220 = (v8228 + v8263)
  t221 = (v8269 - v8263)
  t222 = (v8230 - v8263)
  t223 = (v8372 + v8364)
  t224 = (v8374 * v8254)
  t225 = (v8390 - v8382)
  t226 = (v8408 + v8406)
  t227 = (v8418 + v8382)
  t228 = (v8434 + v8426)
  t229 = (v8497 * v8386)
  t230 = (v8487 - v8505)
  t231 = (v8517 + v8509)
  t232 = (v8509 - v8527)
  t233 = (v8539 + v8531)
  t234 = (v8541 * v8245)
  t235 = (v8531 - v8549)
  t236 = (v8561 + v8553)
  t237 = (v8581 + v8575)
  t238 = (v8609 + v8505)
  t239 = (v8617 + v8527)
  t240 = (v8625 + v8549)
  t241 = (v8657 + v8649)
  t242 = (v8659 + v7528)
  t243 = extract<63:56>(v2048)
  t244 = extract<55:48>(v2048)
  t245 = extract<47:40>(v2048)
  t246 = extract<39:32>(v2048)
  t247 = extract<31:24>(v2048)
  t248 = extract<23:16>(v2048)
  t249 = extract<15:8>(v2048)
  t250 = extract<63:56>(v2050)
  t251 = extract<55:48>(v2050)
  t252 = extract<47:40>(v2050)
  t253 = extract<39:32>(v2050)
  t254 = extract<31:24>(v2050)
  t255 = extract<23:16>(v2050)
  t256 = extract<15:8>(v2050)
  t257 = extract<63:56>(v2054)
  t258 = extract<55:48>(v2054)
  t259 = extract<47:40>(v2054)
  t260 = extract<39:32>(v2054)
  t261 = extract<31:24>(v2054)
  t262 = extract<23:16>(v2054)
  t263 = extract<15:8>(v2054)
  t264 = extract<63:56>(v2058)
  t265 = extract<55:48>(v2058)
  t266 = extract<47:40>(v2058)
  t267 = extract<39:32>(v2058)
  t268 = extract<31:24>(v2058)
  t269 = extract<23:16>(v2058)
  t270 = extract<15:8>(v2058)
  t271 = extract<63:56>(v2056)
  t272 = extract<55:48>(v2056)
  t273 = extract<47:40>(v2056)
  t274 = extract<39:32>(v2056)
  t275 = extract<31:24>(v2056)
  t276 = extract<23:16>(v2056)
  t277 = extract<15:8>(v2056)
  t278 = extract<63:56>(v2051)
  t279 = extract<55:48>(v2051)
  t280 = extract<47:40>(v2051)
  t281 = extract<39:32>(v2051)
  t282 = extract<31:24>(v2051)
  t283 = extract<23:16>(v2051)
  t284 = extract<15:8>(v2051)
  t285 = extract<63:56>(v2053)
  t286 = extract<55:48>(v2053)
  t287 = extract<47:40>(v2053)
  t288 = extract<39:32>(v2053)
  t289 = extract<31:24>(v2053)
  t290 = extract<23:16>(v2053)
  t291 = extract<15:8>(v2053)
  t292 = extract<63:56>(v2055)
  t293 = extract<55:48>(v2055)
  t294 = extract<47:40>(v2055)
  t295 = extract<39:32>(v2055)
  t296 = extract<31:24>(v2055)
  t297 = extract<23:16>(v2055)
  t298 = extract<15:8>(v2055)
  t299 = extract<63:56>(v2057)
  t300 = extract<55:48>(v2057)
  t301 = extract<47:40>(v2057)
  t302 = extract<39:32>(v2057)
  t303 = extract<31:24>(v2057)
  t304 = extract<23:16>(v2057)
  t305 = extract<15:8>(v2057)
  t306 = extract<63:56>(v2403)
  t307 = extract<55:48>(v2403)
  t308 = extract<47:40>(v2403)
  t309 = extract<39:32>(v2403)
  t310 = extract<31:24>(v2403)
  t311 = extract<23:16>(v2403)
  t312 = extract<15:8>(v2403)
  t313 = extract<63:56>(v2059)
  t314 = extract<55:48>(v2059)
  t315 = extract<47:40>(v2059)
  t316 = extract<39:32>(v2059)
  t317 = extract<31:24>(v2059)
  t318 = extract<23:16>(v2059)
  t319 = extract<15:8>(v2059)
  t320 = extract<63:56>(v2049)
  t321 = extract<55:48>(v2049)
  t322 = extract<47:40>(v2049)
  t323 = extract<39:32>(v2049)
  t324 = extract<31:24>(v2049)
  t325 = extract<23:16>(v2049)
  t326 = extract<15:8>(v2049)
  t327 = (v2820 - 0x18)
  t328 = extract<31:0>(v2813)
  t329 = (v2835 + zext<?>(v2829))
  t330 = extract<63:56>(v3042)
  t331 = extract<55:48>(v3042)
  t332 = extract<47:40>(v3042)
  t333 = extract<39:32>(v3042)
  t334 = extract<31:24>(v3042)
  t335 = extract<23:16>(v3042)
  t336 = extract<15:8>(v3042)
  t337 = extract<63:56>(v3055)
  t338 = extract<55:48>(v3055)
  t339 = extract<47:40>(v3055)
  t340 = extract<39:32>(v3055)
  t341 = extract<31:24>(v3055)
  t342 = extract<23:16>(v3055)
  t343 = extract<15:8>(v3055)
  t344 = extract<63:56>(v3068)
  t345 = extract<55:48>(v3068)
  t346 = extract<47:40>(v3068)
  t347 = extract<39:32>(v3068)
  t348 = extract<31:24>(v3068)
  t349 = extract<23:16>(v3068)
  t350 = extract<15:8>(v3068)
  t351 = extract<63:56>(v3096)
  t352 = extract<55:48>(v3096)
  t353 = extract<47:40>(v3096)
  t354 = extract<39:32>(v3096)
  t355 = extract<31:24>(v3096)
  t356 = extract<23:16>(v3096)
  t357 = extract<15:8>(v3096)
  t358 = extract<63:56>(v3124)
  t359 = extract<55:48>(v3124)
  t360 = extract<47:40>(v3124)
  t361 = extract<39:32>(v3124)
  t362 = extract<31:24>(v3124)
  t363 = extract<23:16>(v3124)
  t364 = extract<15:8>(v3124)
  t365 = extract<63:56>(v3137)
  t366 = extract<55:48>(v3137)
  t367 = extract<47:40>(v3137)
  t368 = extract<39:32>(v3137)
  t369 = extract<31:24>(v3137)
  t370 = extract<23:16>(v3137)
  t371 = extract<15:8>(v3137)
  t372 = extract<63:56>(v3150)
  t373 = extract<55:48>(v3150)
  t374 = extract<47:40>(v3150)
  t375 = extract<39:32>(v3150)
  t376 = extract<31:24>(v3150)
  t377 = extract<23:16>(v3150)
  t378 = extract<15:8>(v3150)
  t379 = extract<63:56>(v3163)
  t380 = extract<55:48>(v3163)
  t381 = extract<47:40>(v3163)
  t382 = extract<39:32>(v3163)
  t383 = extract<31:24>(v3163)
  t384 = extract<23:16>(v3163)
  t385 = extract<15:8>(v3163)
  t386 = extract<63:56>(v2811)
  t387 = extract<55:48>(v2811)
  t388 = extract<47:40>(v2811)
  t389 = extract<39:32>(v2811)
  t390 = extract<31:24>(v2811)
  t391 = extract<23:16>(v2811)
  t392 = extract<15:8>(v2811)
  t393 = (v3200 - v2800)
  t394 = (v3215 + zext<?>(v3209))
  t395 = (v3298 - v2800)
  t396 = (extract<31:0>(v2813) + zext<?>(v3307))
  t397 = extract<63:56>(v3122)
  t398 = extract<55:48>(v3122)
  t399 = extract<47:40>(v3122)
  t400 = extract<39:32>(v3122)
  t401 = extract<31:24>(v3122)
  t402 = extract<23:16>(v3122)
  t403 = extract<15:8>(v3122)
  t404 = (v6163 - v6170)
  t405 = (0x1 & ((v6099 == 1) ? 0x1 : 0x0))
  t406 = zext<?>(v6251)
  t407 = (extract<31:0>(v6255) & v6252)
  t408 = extract<63:56>(v6258)
  t409 = extract<55:48>(v6258)
  t410 = extract<47:40>(v6258)
  t411 = extract<39:32>(v6258)
  t412 = extract<31:24>(v6257)
  t413 = extract<23:16>(v6257)
  t414 = extract<15:8>(v6257)
  t415 = extract<63:56>(v6287)
  t416 = extract<55:48>(v6287)
  t417 = extract<47:40>(v6287)
  t418 = extract<39:32>(v6287)
  t419 = extract<31:24>(v6287)
  t420 = extract<23:16>(v6287)
  t421 = extract<15:8>(v6287)
  t422 = (v6643 - v6650)
  t423 = (((v6581 == 1) ? 0x1 : 0x0) & 0x1)
  t424 = zext<?>(v6711)
  t425 = (extract<31:0>(v6669) & v6712)
  t426 = extract<63:56>(v6716)
  t427 = extract<55:48>(v6716)
  t428 = extract<47:40>(v6716)
  t429 = extract<39:32>(v6716)
  t430 = extract<31:24>(v6715)
  t431 = extract<23:16>(v6715)
  t432 = extract<15:8>(v6715)
  t433 = extract<63:56>(v6574)
  t434 = extract<55:48>(v6574)
  t435 = extract<47:40>(v6574)
  t436 = extract<39:32>(v6574)
  t437 = extract<31:24>(v6574)
  t438 = extract<23:16>(v6574)
  t439 = extract<15:8>(v6574)
  t440 = extract<63:56>(v7528)
  t441 = extract<55:48>(v7528)
  t442 = extract<47:40>(v7528)
  t443 = extract<39:32>(v7528)
  t444 = extract<31:24>(v7528)
  t445 = extract<23:16>(v7528)
  t446 = extract<15:8>(v7528)
  t447 = extract<63:56>(v7510)
  t448 = extract<55:48>(v7510)
  t449 = extract<47:40>(v7510)
  t450 = extract<39:32>(v7510)
  t451 = extract<31:24>(v7510)
  t452 = extract<23:16>(v7510)
  t453 = extract<15:8>(v7510)
  t454 = extract<63:56>(v7650)
  t455 = extract<55:48>(v7650)
  t456 = extract<47:40>(v7650)
  t457 = extract<39:32>(v7650)
  t458 = extract<63:56>(v7697)
  t459 = extract<55:48>(v7697)
  t460 = extract<47:40>(v7697)
  t461 = extract<39:32>(v7697)
  t462 = extract<31:24>(v7697)
  t463 = extract<23:16>(v7697)
  t464 = extract<15:8>(v7697)
  t465 = extract<63:56>(v7750)
  t466 = extract<55:48>(v7750)
  t467 = extract<47:40>(v7750)
  t468 = extract<39:32>(v7750)
  t469 = extract<31:24>(v7750)
  t470 = extract<23:16>(v7750)
  t471 = extract<15:8>(v7750)
  t472 = extract<63:56>(v7828)
  t473 = extract<55:48>(v7828)
  t474 = extract<47:40>(v7828)
  t475 = extract<39:32>(v7828)
  t476 = extract<31:24>(v7828)
  t477 = extract<23:16>(v7828)
  t478 = extract<15:8>(v7828)
  t479 = extract<63:56>(v7863)
  t480 = extract<55:48>(v7863)
  t481 = extract<47:40>(v7863)
  t482 = extract<39:32>(v7863)
  t483 = extract<31:24>(v7863)
  t484 = extract<23:16>(v7863)
  t485 = extract<15:8>(v7863)
  t486 = extract<63:56>(v7995)
  t487 = extract<55:48>(v7995)
  t488 = extract<47:40>(v7995)
  t489 = extract<39:32>(v7995)
  t490 = extract<31:24>(v7995)
  t491 = extract<23:16>(v7995)
  t492 = extract<15:8>(v7995)
  t493 = extract<63:56>(v8112)
  t494 = extract<55:48>(v8112)
  t495 = extract<47:40>(v8112)
  t496 = extract<39:32>(v8112)
  t497 = extract<31:24>(v8112)
  t498 = extract<23:16>(v8112)
  t499 = extract<15:8>(v8112)
  t500 = extract<63:56>(v8165)
  t501 = extract<55:48>(v8165)
  t502 = extract<47:40>(v8165)
  t503 = extract<39:32>(v8165)
  t504 = extract<31:24>(v8165)
  t505 = extract<23:16>(v8165)
  t506 = extract<15:8>(v8165)
  t507 = extract<63:56>(v8200)
  t508 = extract<55:48>(v8200)
  t509 = extract<47:40>(v8200)
  t510 = extract<39:32>(v8200)
  t511 = extract<31:24>(v8200)
  t512 = extract<23:16>(v8200)
  t513 = extract<15:8>(v8200)
  t514 = extract<63:56>(v8327)
  t515 = extract<55:48>(v8327)
  t516 = extract<47:40>(v8327)
  t517 = extract<39:32>(v8327)
  t518 = extract<31:24>(v8327)
  t519 = extract<23:16>(v8327)
  t520 = extract<15:8>(v8327)
  t521 = extract<63:56>(v8448)
  t522 = extract<55:48>(v8448)
  t523 = extract<47:40>(v8448)
  t524 = extract<39:32>(v8448)
  t525 = extract<31:24>(v8448)
  t526 = extract<23:16>(v8448)
  t527 = extract<15:8>(v8448)
  t528 = extract<7:0>(v8733)
  t529 = (0x2 * extract<7:0>(v8733))
  t530 = (0x3 * extract<7:0>(v8733))
  t531 = (0x4 * extract<7:0>(v8733))
  t532 = (0x5 * extract<7:0>(v8733))
  t533 = (0x6 * extract<7:0>(v8733))
  t534 = (0x7 * extract<7:0>(v8733))
  t535 = (0x8 * extract<7:0>(v8733))
  t536 = (0x9 * extract<7:0>(v8733))
  t537 = (0xa * extract<7:0>(v8733))
  t538 = (0xb * extract<7:0>(v8733))
  t539 = (0xc * extract<7:0>(v8733))
  t540 = (0xd * extract<7:0>(v8733))
  t541 = (0xe * extract<7:0>(v8733))
  t542 = (0xf * extract<7:0>(v8733))
  t543 = (0x10 * extract<7:0>(v8733))
  t544 = (0x11 * extract<7:0>(v8733))
  t545 = (0x12 * extract<7:0>(v8733))
  t546 = (0x13 * extract<7:0>(v8733))
  t547 = (0x14 * extract<7:0>(v8733))
  t548 = (0x15 * extract<7:0>(v8733))
  t549 = (0x16 * extract<7:0>(v8733))
  t550 = (0x17 * extract<7:0>(v8733))
  t551 = (0x18 * extract<7:0>(v8733))
  t552 = (0x19 * extract<7:0>(v8733))
  t553 = (0x1a * extract<7:0>(v8733))
  t554 = (0x1b * extract<7:0>(v8733))
  t555 = (0x1c * extract<7:0>(v8733))
  t556 = (0x1d * extract<7:0>(v8733))
  t557 = (0x1e * extract<7:0>(v8733))
  t558 = (0x1f * extract<7:0>(v8733))
  t559 = (0x20 * extract<7:0>(v8733))
  t560 = (0x21 * extract<7:0>(v8733))
  t561 = (0x22 * extract<7:0>(v8733))
  t562 = (0x23 * extract<7:0>(v8733))
  t563 = (0x24 * extract<7:0>(v8733))
  t564 = (0x25 * extract<7:0>(v8733))
  t565 = (0x26 * extract<7:0>(v8733))
  t566 = (0x27 * extract<7:0>(v8733))
  t567 = (0x28 * extract<7:0>(v8733))
  t568 = (0x29 * extract<7:0>(v8733))
  t569 = (0x2a * extract<7:0>(v8733))
  t570 = (0x2b * extract<7:0>(v8733))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140fdd61b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142aad567: mov rbp, rsp
    rbp = v2770;

    // 0x142aad571: mov rdi, qword ptr [r12 + 8]
    rdi = v2048;

    // 0x142aad576: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x142aad588: mov rsi, rdi
    rsi = v2792;

    // 0x142aad58b: and rsi, rbx
    rsi = t1;

    // 0x142aad58e: lea rax, [rdi + 0x18]
    rax = t2;

    // 0x142aad592: mov rdx, rdi
    rdx = v2792;

    // 0x142aad595: mov r13, rdi
    r13 = v2792;

    // 0x142aad598: shr rdx, 0x28
    rdx = t3;

    // 0x142aad59c: and rax, rbx
    rax = t4;

    // 0x142aad5a3: mov ecx, edx
    rcx = t5;

    // 0x142aad5a5: adc ecx, 0
    rcx = t6;

    // 0x142aad5a8: shl rcx, 0x28
    rcx = t7;

    // 0x142aad5ac: or rcx, rax
    rcx = t8;

    // 0x142aad5dc: mov r9, rdi
    r9 = v2908;

    // 0x142aad60d: mov r8, rdi
    r8 = v2970;

    // 0x142aad631: mov rax, r8
    rax = v2972;

    // 0x142aad634: or rax, r9
    rax = v2910;

    // 0x142aad63e: mov r8, r15
    r8 = v3013;

    // 0x142aad641: sub r8, rcx
    r8 = t9;

    // 0x142aad644: imul r8, rax
    r8 = v3017;

    // 0x142aad648: mov r9, qword ptr [r12]
    r9 = v2710;

    // 0x142aad653: mov r9, qword ptr [r12 + 0x30]
    r9 = v2050;

    // 0x142aad65f: mov r9, qword ptr [r12 + 0x50]
    r9 = v2054;

    // 0x142aad66b: mov r9, qword ptr [r12 + 0x88]
    r9 = v2058;

    // 0x142aad67a: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x142aad686: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x142aad68e: mov r10, qword ptr [r12 + 0xe8]
    r10 = v2051;

    // 0x142aad69d: mov r10, qword ptr [r12 + 0xf0]
    r10 = v2406;

    // 0x142aad6a9: mov r10, qword ptr [r12 + 0xf8]
    r10 = v2053;

    // 0x142aad6b1: mov r11, qword ptr [r12 + 0x100]
    r11 = v2055;

    // 0x142aad6c0: mov r11, qword ptr [r12 + 0x120]
    r11 = v2057;

    // 0x142aad6cc: mov r11, qword ptr [r12 + 0x158]
    r11 = v2059;

    // 0x142aad6d8: mov r11, qword ptr [r12 + 0x170]
    r11 = v2049;

    // 0x142aad6f2: lea rcx, [r13 + 0x50]
    rcx = t10;

    // 0x142aad6f6: and rcx, rbx
    rcx = t11;

    // 0x142aad6fc: mov edi, edx
    rdi = t12;

    // 0x142aad6fe: adc edi, 0
    rdi = t13;

    // 0x142aad701: shl rdi, 0x28
    rdi = t14;

    // 0x142aad705: or rdi, rcx
    rdi = t15;

    // 0x142aad729: mov rcx, r15
    rcx = v3013;

    // 0x142aad72c: sub rcx, rdi
    rcx = t16;

    // 0x142aad72f: imul rcx, rax
    rcx = v3273;

    // 0x142aad737: lea rcx, [r13 + 0x60]
    rcx = t17;

    // 0x142aad73b: and rcx, rbx
    rcx = t18;

    // 0x142aad741: adc edx, 0
    rdx = t19;

    // 0x142aad744: shl rdx, 0x28
    rdx = t20;

    // 0x142aad748: or rdx, rcx
    rdx = t21;

    // 0x142aad765: mov rcx, r15
    rcx = v3013;

    // 0x142aad768: sub rcx, rdx
    rcx = t22;

    // 0x142aad76b: imul rcx, rax
    rcx = v3357;

    // 0x142aad78a: mov rdx, r15
    rdx = v3013;

    // 0x142aad79d: imul rsi, rax
    rsi = v3420;

    // 0x142aad7ae: mov rax, qword ptr [rax + rsi]
    rax = v3347;

    // 0x142aad7c3: mov rcx, r9
    rcx = v3094;

    // 0x142aad7c6: sub rcx, r10
    rcx = t23;

    // 0x142aad7c9: add rcx, rax
    rcx = t24;

    // 0x142aad7d9: sub rcx, rdx
    rcx = t25;

    // 0x142aad7e6: add rsi, rcx
    rsi = t26;

    // 0x142aad7e9: mov r9, qword ptr [rbp - 8]
    r9 = v2940;

    // 0x142aad7ed: imul rsi, r9
    rsi = v3501;

    // 0x142aad7f1: mov rax, r15
    rax = v3013;

    // 0x142aad7f4: sub rax, r10
    rax = t27;

    // 0x142aad7f7: mov rcx, rax
    rcx = v3517;

    // 0x142aad7fa: sub rcx, rdx
    rcx = t28;

    // 0x142aad7fd: sub rcx, rsi
    rcx = t29;

    // 0x142aad80a: add rdi, rcx
    rdi = t30;

    // 0x142aad80d: add rdx, r10
    rdx = t31;

    // 0x142aad810: add rdx, rsi
    rdx = t32;

    // 0x142aad813: mov r15, qword ptr [rbp - 0x10]
    r15 = v2908;

    // 0x142aad817: imul rdi, r15
    rdi = v3545;

    // 0x142aad81b: add rdx, rdi
    rdx = t33;

    // 0x142aad828: mov rcx, qword ptr [rcx + rdx]
    rcx = v3347;

    // 0x142aad840: mov r13, qword ptr [rbp - 0x68]
    r13 = v3081;

    // 0x142aad844: mov rdx, r13
    rdx = v3607;

    // 0x142aad84b: sub rdx, r10
    rdx = t34;

    // 0x142aad84e: add rdx, rcx
    rdx = t35;

    // 0x142aad85e: sub rdx, rcx
    rdx = t36;

    // 0x142aad86b: add rsi, rdx
    rsi = t37;

    // 0x142aad86e: imul rsi, r9
    rsi = v3657;

    // 0x142aad872: sub rax, rcx
    rax = t38;

    // 0x142aad875: sub rax, rsi
    rax = t39;

    // 0x142aad882: add rdx, rax
    rdx = t40;

    // 0x142aad885: add rcx, r10
    rcx = t41;

    // 0x142aad888: add rcx, rsi
    rcx = t42;

    // 0x142aad88b: imul rdx, r15
    rdx = v3687;

    // 0x142aad88f: add rcx, rdx
    rcx = t43;

    // 0x142aad89c: mov rax, qword ptr [rax + rcx]
    rax = v3347;

    // 0x142aad8a5: mov r9, rax
    r9 = v3725;

    // 0x142aad8b2: mov r11, rsi
    r11 = v3738;

    // 0x142aad8b9: mov r10, rax
    r10 = v3725;

    // 0x142aad8d1: mov r8, rdi
    r8 = v3778;

    // 0x142aad8e2: mov rcx, r8
    rcx = v3795;

    // 0x142aad92c: mov r10, r8
    r10 = v3805;

    // 0x142aad942: mov rax, r8
    rax = v3899;

    // 0x142aad96f: mov rdx, rax
    rdx = v4002;

    // 0x142aad98c: mov rcx, r13
    rcx = v3607;

    // 0x142aad995: mov r13, qword ptr [rbp - 8]
    r13 = v2940;

    // 0x142aad999: imul rax, r13
    rax = v4040;

    // 0x142aad9c0: imul r9, r15
    r9 = v4081;

    // 0x142aad9dd: mov rbx, rdx
    rbx = v4137;

    // 0x142aad9f1: mov r15, r14
    r15 = v2794;

    // 0x142aada0e: mov rdx, rax
    rdx = v4200;

    // 0x142aada1b: mov r11, qword ptr [rbp - 0x90]
    r11 = v3585;

    // 0x142aada43: mov r8, rcx
    r8 = v4235;

    // 0x142aada51: mov r10, rax
    r10 = v4214;

    // 0x142aadaa4: mov r10, rax
    r10 = v4392;

    // 0x142aadabd: mov r11, rsi
    r11 = v4424;

    // 0x142aadacb: mov rcx, rdx
    rcx = v4437;

    // 0x142aadadc: mov r8, rcx
    r8 = v4454;

    // 0x142aadb4a: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3109;

    // 0x142aadb4e: mov r14, rcx
    r14 = v4626;

    // 0x142aadb54: mov rdx, rcx
    rdx = v4626;

    // 0x142aadb57: mov r15, rcx
    r15 = v4626;

    // 0x142aadb61: mov rax, qword ptr [rbp - 0xa8]
    rax = v3094;

    // 0x142aadb72: imul rsi, r13
    rsi = v4676;

    // 0x142aadb84: mov rdi, rsi
    rdi = v4707;

    // 0x142aadb96: add rdi, rax
    rdi = v4720;

    // 0x142aadba0: mov r11, rax
    r11 = v4743;

    // 0x142aadba7: add r11, rdi
    r11 = v4735;

    // 0x142aadc00: mov rbx, r10
    rbx = v4773;

    // 0x142aadcf6: mov rcx, rax
    rcx = v5277;

    // 0x142aadd07: mov r15, qword ptr [rbp - 0x20]
    r15 = v2794;

    // 0x142aadd19: mov r13, qword ptr [rbp - 0x10]
    r13 = v2908;

    // 0x142aadd1d: imul rcx, r13
    rcx = v5324;

    // 0x142aadd39: add rcx, r9
    rcx = v5338;

    // 0x142aadd6b: mov r10, qword ptr [rbp - 8]
    r10 = v2940;

    // 0x142aadd6f: imul rdx, r10
    rdx = v5416;

    // 0x142aadd87: mov r9, qword ptr [rbp - 0x60]
    r9 = v3109;

    // 0x142aadd8b: mov rdx, r9
    rdx = v5451;

    // 0x142aadd8e: xor rdx, rax
    rdx = v5449;

    // 0x142aadd95: mov rcx, rdx
    rcx = v5462;

    // 0x142aadd9c: mov rsi, rdx
    rsi = v5462;

    // 0x142aaddb0: mov r8, r9
    r8 = v5451;

    // 0x142aaddb3: mov r12, r9
    r12 = v5451;

    // 0x142aaddb6: xor r8, rdi
    r8 = v5491;

    // 0x142aaddbd: mov rcx, r8
    rcx = v5504;

    // 0x142aaddc4: mov r9, r8
    r9 = v5504;

    // 0x142aadde6: mov rdi, r12
    rdi = v5495;

    // 0x142aadde9: xor rdi, rdx
    rdi = v5555;

    // 0x142aaddf0: mov rcx, rdi
    rcx = v5566;

    // 0x142aaddf7: mov rax, rdi
    rax = v5566;

    // 0x142aade15: mov rdi, r12
    rdi = v5495;

    // 0x142aade18: xor rdi, rdx
    rdi = v5613;

    // 0x142aade1f: mov rcx, rdi
    rcx = v5624;

    // 0x142aade26: mov r8, rdi
    r8 = v5624;

    // 0x142aade7a: mov r8, r12
    r8 = v5495;

    // 0x142aade7d: xor r8, rdi
    r8 = v5733;

    // 0x142aade84: mov rcx, r8
    rcx = v5744;

    // 0x142aade8b: mov r9, r8
    r9 = v5744;

    // 0x142aadeb6: mov rbx, rcx
    rbx = v5805;

    // 0x142aadeca: mov r11, qword ptr [rbp - 0x70]
    r11 = v3122;

    // 0x142aadece: mov rdi, r11
    rdi = v5827;

    // 0x142aaded1: xor rdi, rax
    rdi = t44;

    // 0x142aaded4: imul rdi, rax
    rdi = t45;

    // 0x142aaded8: mov rcx, rdi
    rcx = v5838;

    // 0x142aadedb: shr rcx, 0x3c
    rcx = t46;

    // 0x142aadedf: mov rsi, rdi
    rsi = v5838;

    // 0x142aadee2: shr rsi, 0x20
    rsi = t47;

    // 0x142aadee6: shr rsi, cl
    rsi = t48;

    // 0x142aadef3: mov r9, r11
    r9 = v5827;

    // 0x142aadef6: mov r14, r11
    r14 = v5827;

    // 0x142aadef9: xor r9, r8
    r9 = t49;

    // 0x142aadefc: imul r9, r8
    r9 = t50;

    // 0x142aadf00: mov rcx, r9
    rcx = v5880;

    // 0x142aadf03: shr rcx, 0x3c
    rcx = t51;

    // 0x142aadf07: mov r11, r9
    r11 = v5880;

    // 0x142aadf0a: shr r11, 0x20
    r11 = t52;

    // 0x142aadf0e: shr r11, cl
    r11 = t53;

    // 0x142aadf11: xor rsi, rdi
    rsi = t54;

    // 0x142aadf14: imul rsi, rax
    rsi = t55;

    // 0x142aadf18: xor r11, r9
    r11 = t56;

    // 0x142aadf1b: imul r11, r8
    r11 = t57;

    // 0x142aadf26: mov rbx, r10
    rbx = v5424;

    // 0x142aadf39: sub rdi, rdx
    rdi = v5957;

    // 0x142aadf3c: imul rdi, rax
    rdi = v5959;

    // 0x142aadf40: xor r11, rsi
    r11 = t58;

    // 0x142aadf4f: xor rax, r11
    rax = t59;

    // 0x142aadf52: setne cl
    rcx = t60;

    // 0x142aadf66: mov r9, r14
    r9 = v5871;

    // 0x142aadf69: xor r9, r8
    r9 = t61;

    // 0x142aadf6c: imul r9, r8
    r9 = t62;

    // 0x142aadf70: mov rcx, r9
    rcx = v6018;

    // 0x142aadf73: shr rcx, 0x3c
    rcx = t63;

    // 0x142aadf77: mov r11, r9
    r11 = v6018;

    // 0x142aadf7a: shr r11, 0x20
    r11 = t64;

    // 0x142aadf7e: shr r11, cl
    r11 = t65;

    // 0x142aadf81: xor r11, r9
    r11 = t66;

    // 0x142aadf84: imul r11, r8
    r11 = t67;

    // 0x142aadf88: xor r11, rsi
    r11 = t68;

    // 0x142aadf98: xor rcx, r11
    rcx = t69;

    // 0x142aadf9b: setne r8b
    r8 = t70;

    // 0x142aadfa6: or rcx, rax
    rcx = t71;

    // 0x142aadfa9: sete al
    rax = t72;

    // 0x142aadfb6: mov r9, r14
    r9 = v5871;

    // 0x142aadfb9: xor r9, r8
    r9 = t73;

    // 0x142aadfbc: imul r9, r8
    r9 = t74;

    // 0x142aadfc0: mov rcx, r9
    rcx = v6114;

    // 0x142aadfc3: shr rcx, 0x3c
    rcx = t75;

    // 0x142aadfc7: mov r11, r9
    r11 = v6114;

    // 0x142aadfca: shr r11, 0x20
    r11 = t76;

    // 0x142aadfce: shr r11, cl
    r11 = t77;

    // 0x142aadfd1: xor r11, r9
    r11 = t78;

    // 0x142aadfd4: imul r11, r8
    r11 = t79;

    // 0x142aadfd8: mov r9, r10
    r9 = v5424;

    // 0x142aadfdb: and r9b, al
    r9 = t80;

    // 0x142aadfde: xor r11, rsi
    r11 = t81;

    // 0x142aadff3: setne r8b
    r8 = t82;

    // 0x142aadffe: sete cl
    rcx = t83;

    // 0x142aae001: mov r11, rcx
    r11 = v6207;

    // 0x142aae00e: mov r8, r14
    r8 = v5871;

    // 0x142aae011: xor r8, rax
    r8 = t84;

    // 0x142aae014: imul r8, rax
    r8 = t85;

    // 0x142aae018: mov rcx, r8
    rcx = v6222;

    // 0x142aae01b: shr rcx, 0x3c
    rcx = t86;

    // 0x142aae01f: mov rbx, r8
    rbx = v6222;

    // 0x142aae022: shr rbx, 0x20
    rbx = t87;

    // 0x142aae026: shr rbx, cl
    rbx = t88;

    // 0x142aae029: movzx ecx, r9b
    rcx = t89;

    // 0x142aae02d: mov r9, r11
    r9 = v6209;

    // 0x142aae030: and r9d, ecx
    r9 = t90;

    // 0x142aae03a: xor rbx, r8
    rbx = t91;

    // 0x142aae03d: imul rbx, rax
    rbx = t92;

    // 0x142aae041: xor rbx, rsi
    rbx = t93;

    // 0x142aae04b: add rdi, rdx
    rdi = v5967;

    // 0x142aae04e: mov rax, rbx
    rax = v6287;

    // 0x142aae051: sub rax, rdi
    rax = t94;

    // 0x142aae05e: add r11, rax
    r11 = t95;

    // 0x142aae061: imul r11, r9
    r11 = t96;

    // 0x142aae065: add r11, rdi
    r11 = t97;

    // 0x142aae072: mov r8, qword ptr [rbp - 0x78]
    r8 = v3150;

    // 0x142aae076: mov rsi, r8
    rsi = v6347;

    // 0x142aae079: xor rsi, rdx
    rsi = t98;

    // 0x142aae07c: imul rsi, rdx
    rsi = t99;

    // 0x142aae080: mov rcx, rsi
    rcx = v6358;

    // 0x142aae083: shr rcx, 0x3c
    rcx = t100;

    // 0x142aae087: mov rax, rsi
    rax = v6358;

    // 0x142aae08a: shr rax, 0x20
    rax = t101;

    // 0x142aae08e: shr rax, cl
    rax = t102;

    // 0x142aae09b: mov r9, r8
    r9 = v6347;

    // 0x142aae09e: mov rbx, r8
    rbx = v6347;

    // 0x142aae0a1: xor r9, rdi
    r9 = t103;

    // 0x142aae0a4: imul r9, rdi
    r9 = t104;

    // 0x142aae0a8: mov rcx, r9
    rcx = v6400;

    // 0x142aae0ab: shr rcx, 0x3c
    rcx = t105;

    // 0x142aae0af: mov r14, r9
    r14 = v6400;

    // 0x142aae0b2: shr r14, 0x20
    r14 = t106;

    // 0x142aae0b6: shr r14, cl
    r14 = t107;

    // 0x142aae0b9: xor rax, rsi
    rax = t108;

    // 0x142aae0bc: imul rax, rdx
    rax = t109;

    // 0x142aae0c0: xor r14, r9
    r14 = t110;

    // 0x142aae0c3: imul r14, rdi
    r14 = t111;

    // 0x142aae0c7: xor r14, rax
    r14 = t112;

    // 0x142aae0d4: xor rdx, r14
    rdx = t113;

    // 0x142aae0e1: mov rdi, r8
    rdi = v6347;

    // 0x142aae0e4: xor rdi, rsi
    rdi = t114;

    // 0x142aae0e7: imul rdi, rsi
    rdi = t115;

    // 0x142aae0eb: mov rcx, rdi
    rcx = v6478;

    // 0x142aae0ee: shr rcx, 0x3c
    rcx = t116;

    // 0x142aae0f2: mov r9, rdi
    r9 = v6478;

    // 0x142aae0f5: shr r9, 0x20
    r9 = t117;

    // 0x142aae0f9: shr r9, cl
    r9 = t118;

    // 0x142aae0fc: xor r9, rdi
    r9 = t119;

    // 0x142aae0ff: imul r9, rsi
    r9 = t120;

    // 0x142aae103: xor r9, rax
    r9 = t121;

    // 0x142aae110: xor rcx, r9
    rcx = t122;

    // 0x142aae113: mov r8, r13
    r8 = v5332;

    // 0x142aae119: mov r13, r15
    r13 = v5299;

    // 0x142aae129: sub rdi, r11
    rdi = t123;

    // 0x142aae134: imul rdi, rsi
    rdi = v6549;

    // 0x142aae138: mov r9, rdi
    r9 = v6570;

    // 0x142aae13b: or rcx, rdx
    rcx = t124;

    // 0x142aae13e: sete sil
    rsi = t125;

    // 0x142aae14c: mov rdi, rbx
    rdi = v6391;

    // 0x142aae14f: xor rdi, rdx
    rdi = t126;

    // 0x142aae152: imul rdi, rdx
    rdi = t127;

    // 0x142aae156: mov rcx, rdi
    rcx = v6596;

    // 0x142aae159: shr rcx, 0x3c
    rcx = t128;

    // 0x142aae15d: mov r15, rdi
    r15 = v6596;

    // 0x142aae160: shr r15, 0x20
    r15 = t129;

    // 0x142aae164: shr r15, cl
    r15 = t130;

    // 0x142aae167: and sil, r8b
    rsi = t131;

    // 0x142aae16a: xor r15, rdi
    r15 = t132;

    // 0x142aae16d: imul r15, rdx
    r15 = t133;

    // 0x142aae171: xor r15, rax
    r15 = t134;

    // 0x142aae183: sete dl
    rdx = t135;

    // 0x142aae186: mov r8, rdx
    r8 = v6667;

    // 0x142aae193: mov r15, rbx
    r15 = v6391;

    // 0x142aae196: xor r15, rdi
    r15 = t136;

    // 0x142aae199: imul r15, rdi
    r15 = t137;

    // 0x142aae19d: mov rcx, r15
    rcx = v6682;

    // 0x142aae1a0: shr rcx, 0x3c
    rcx = t138;

    // 0x142aae1a4: mov rdx, r15
    rdx = v6682;

    // 0x142aae1a7: shr rdx, 0x20
    rdx = t139;

    // 0x142aae1ab: shr rdx, cl
    rdx = t140;

    // 0x142aae1ae: movzx ecx, sil
    rcx = t141;

    // 0x142aae1b2: and r8d, ecx
    r8 = t142;

    // 0x142aae1b9: xor rdx, r15
    rdx = t143;

    // 0x142aae1bc: imul rdx, rdi
    rdx = t144;

    // 0x142aae1c0: xor rdx, rax
    rdx = t145;

    // 0x142aae1c3: sub rdx, r11
    rdx = t146;

    // 0x142aae1c6: sub rdx, r9
    rdx = t147;

    // 0x142aae1da: mov r15, r12
    r15 = v5495;

    // 0x142aae1dd: xor r15, rax
    r15 = v6779;

    // 0x142aae1e4: mov rcx, r15
    rcx = v6790;

    // 0x142aae1eb: mov rsi, r15
    rsi = v6790;

    // 0x142aae1ff: add r10, rdx
    r10 = t148;

    // 0x142aae213: mov r15, r12
    r15 = v5495;

    // 0x142aae216: mov rdx, r12
    rdx = v5495;

    // 0x142aae219: xor r15, rax
    r15 = v6840;

    // 0x142aae220: mov rcx, r15
    rcx = v6853;

    // 0x142aae227: mov rdi, r15
    rdi = v6853;

    // 0x142aae252: mov rsi, rdx
    rsi = v6844;

    // 0x142aae255: xor rsi, rax
    rsi = v6909;

    // 0x142aae25c: mov rcx, rsi
    rcx = v6920;

    // 0x142aae263: mov r15, rsi
    r15 = v6920;

    // 0x142aae284: imul r10, r8
    r10 = t149;

    // 0x142aae288: mov r14, qword ptr [rbp - 0x30]
    r14 = v4137;

    // 0x142aae292: lea r8, [r9 + r10]
    r8 = t150;

    // 0x142aae296: add r8, r11
    r8 = t151;

    // 0x142aae2a3: sub rsi, r8
    rsi = t152;

    // 0x142aae2c3: mov r9, rdx
    r9 = v6844;

    // 0x142aae2c6: xor rdx, r12
    rdx = v7037;

    // 0x142aae2cd: mov rcx, rdx
    rcx = v7048;

    // 0x142aae2d4: mov rax, rdx
    rax = v7048;

    // 0x142aae2de: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4101;

    // 0x142aae2e2: mov r15, qword ptr [rbp - 0x48]
    r15 = v4253;

    // 0x142aae2e6: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v5368;

    // 0x142aae318: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v5430;

    // 0x142aae31f: mov rax, qword ptr [rax + rcx]
    rax = v3347;

    // 0x142aae335: xor r9, rax
    r9 = v7155;

    // 0x142aae33c: mov rcx, r9
    rcx = v7164;

    // 0x142aae343: mov rbx, r9
    rbx = v7164;

    // 0x142aae362: mov rax, rbx
    rax = v7213;

    // 0x142aae365: sub rax, r11
    rax = t153;

    // 0x142aae368: sub rax, qword ptr [rbp - 0xc0]
    rax = t154;

    // 0x142aae36f: sub rax, r10
    rax = t155;

    // 0x142aae372: sub rax, rsi
    rax = v7249;

    // 0x142aae37f: add rcx, rax
    rcx = t156;

    // 0x142aae382: add r8, qword ptr [rbp - 0xb8]
    r8 = t157;

    // 0x142aae389: add r8, rsi
    r8 = v7275;

    // 0x142aae390: add r8, rcx
    r8 = v7283;

    // 0x142aae393: mov r9, qword ptr [rbp - 0x20]
    r9 = v2794;

    // 0x142aae3a0: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3442;

    // 0x142aae3a7: mov rsi, qword ptr [rbp - 0x110]
    rsi = v2811;

    // 0x142aae3ae: sub rdx, rsi
    rdx = t158;

    // 0x142aae3b1: imul rdx, qword ptr [rbp - 0x28]
    rdx = v7333;

    // 0x142aae3c0: imul rax, rsi
    rax = t159;

    // 0x142aae3c4: sub rax, rdx
    rax = t160;

    // 0x142aae3c7: mov r13, qword ptr [rbp - 0xc8]
    r13 = v6258;

    // 0x142aae3ce: imul rax, r13
    rax = t161;

    // 0x142aae3d2: add rax, rdx
    rax = t162;

    // 0x142aae3d5: lea rcx, [rax + rsi]
    rcx = t163;

    // 0x142aae3d9: neg rax
    rax = t164;

    // 0x142aae3dc: mov rdx, rax
    rdx = v7375;

    // 0x142aae3df: sub rdx, rsi
    rdx = t165;

    // 0x142aae3e2: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3124;

    // 0x142aae3e9: add rsi, rdx
    rsi = t166;

    // 0x142aae3ec: add rdx, qword ptr [rbp - 0x58]
    rdx = t167;

    // 0x142aae3f0: mov rbx, qword ptr [rbp - 8]
    rbx = v6557;

    // 0x142aae3f4: imul rsi, rbx
    rsi = v7395;

    // 0x142aae3f8: add rcx, rsi
    rcx = t168;

    // 0x142aae3fb: sub rax, rsi
    rax = t169;

    // 0x142aae3fe: sub rdx, rsi
    rdx = t170;

    // 0x142aae401: mov rsi, rax
    rsi = v7425;

    // 0x142aae404: mov r14, qword ptr [rbp - 0x10]
    r14 = v6716;

    // 0x142aae408: imul rsi, r14
    rsi = t171;

    // 0x142aae40c: add rcx, rsi
    rcx = t172;

    // 0x142aae40f: sub rdx, rsi
    rdx = t173;

    // 0x142aae412: sub rax, rsi
    rax = t174;

    // 0x142aae415: mov r10, qword ptr [rbp - 0x18]
    r10 = v7011;

    // 0x142aae41d: add rcx, rdx
    rcx = v7449;

    // 0x142aae420: sub rax, rdx
    rax = v7465;

    // 0x142aae42b: add rax, rcx
    rax = v7479;

    // 0x142aae438: add rcx, r8
    rcx = t175;

    // 0x142aae43b: add rcx, -0xdeeea
    rcx = t176;

    // 0x142aae446: mov r12, qword ptr [rbp - 0x108]
    r12 = v2673;

    // 0x142aae456: mov rax, qword ptr [rbp - 0xd0]
    rax = v6194;

    // 0x142aae45d: or rax, qword ptr [rbp - 0xd8]
    rax = t177;

    // 0x142aae464: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v5994;

    // 0x142aae46b: or rcx, rax
    rcx = t178;

    // 0x142aae478: mov rax, r9
    rax = v7303;

    // 0x142aae480: mov r11, qword ptr [rbp - 0x118]
    r11 = v3042;

    // 0x142aae487: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3725;

    // 0x142aae48e: sub r11, rsi
    r11 = t179;

    // 0x142aae491: mov r8, rbx
    r8 = v7411;

    // 0x142aae494: or r8, qword ptr [rbp - 0x98]
    r8 = v7614;

    // 0x142aae49b: or r8, r10
    r8 = v7616;

    // 0x142aae4a4: mov r9, r14
    r9 = v7443;

    // 0x142aae4a7: or r9, r15
    r9 = v7639;

    // 0x142aae4aa: mov rax, r9
    rax = v7641;

    // 0x142aae4ad: or rax, rdx
    rax = v7648;

    // 0x142aae4b4: or rcx, r8
    rcx = t180;

    // 0x142aae4b7: mov r14, r8
    r14 = v7623;

    // 0x142aae4ba: or r14, r13
    r14 = t181;

    // 0x142aae4bd: or r14, rax
    r14 = t182;

    // 0x142aae4c0: mov rax, r11
    rax = v7606;

    // 0x142aae4c3: imul rax, r14
    rax = t183;

    // 0x142aae4c7: add rax, rsi
    rax = t184;

    // 0x142aae4cf: mov rax, qword ptr [rbp - 0x120]
    rax = v3055;

    // 0x142aae4d6: sub rax, rdi
    rax = t185;

    // 0x142aae4e3: add r8, rax
    r8 = t186;

    // 0x142aae4f3: imul r8, r14
    r8 = t187;

    // 0x142aae4f7: add r11, r8
    r11 = t188;

    // 0x142aae4ff: or rcx, r9
    rcx = t189;

    // 0x142aae502: mov rdi, r9
    rdi = v7641;

    // 0x142aae505: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3068;

    // 0x142aae50c: mov rax, qword ptr [rbp - 0x50]
    rax = v7140;

    // 0x142aae510: sub r8, rax
    r8 = t190;

    // 0x142aae513: or rdi, r10
    rdi = v7776;

    // 0x142aae516: mov r9, rbx
    r9 = v7411;

    // 0x142aae519: mov r10, qword ptr [rbp - 0x28]
    r10 = v5939;

    // 0x142aae520: or r9, r13
    r9 = t191;

    // 0x142aae523: mov rbx, r13
    rbx = v7359;

    // 0x142aae526: or r9, rdi
    r9 = t192;

    // 0x142aae529: imul r9, r8
    r9 = t193;

    // 0x142aae52d: add r9, rax
    r9 = t194;

    // 0x142aae542: imul r8, rcx
    r8 = t195;

    // 0x142aae550: add r9, r8
    r9 = t196;

    // 0x142aae553: imul r9, qword ptr [rbp - 0x68]
    r9 = t197;

    // 0x142aae560: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3442;

    // 0x142aae564: mov r8, rsi
    r8 = v7878;

    // 0x142aae5a8: mov rax, qword ptr [rbp - 0x130]
    rax = v3096;

    // 0x142aae5af: sub rax, r13
    rax = t198;

    // 0x142aae5b2: imul rax, r14
    rax = t199;

    // 0x142aae5b6: add rax, r13
    rax = t200;

    // 0x142aae5c1: mov rax, qword ptr [rbp - 0x128]
    rax = v3252;

    // 0x142aae5c8: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3109;

    // 0x142aae5cc: sub rax, rsi
    rax = v8014;

    // 0x142aae5cf: imul rax, r10
    rax = v8018;

    // 0x142aae5d3: mov r13, r10
    r13 = v7799;

    // 0x142aae5e7: imul r8, rbx
    r8 = t201;

    // 0x142aae5eb: add r8, rax
    r8 = t202;

    // 0x142aae5ee: lea r9, [r8 + rsi]
    r9 = v8050;

    // 0x142aae5f2: neg r8
    r8 = t203;

    // 0x142aae5f5: mov r11, r8
    r11 = v8060;

    // 0x142aae5f8: sub r11, rsi
    r11 = v8068;

    // 0x142aae5fb: add r11, qword ptr [rbp - 0x40]
    r11 = t204;

    // 0x142aae5ff: mov r15, qword ptr [rbp - 8]
    r15 = v6557;

    // 0x142aae603: imul r11, r15
    r11 = v8078;

    // 0x142aae607: add r9, r11
    r9 = t205;

    // 0x142aae60a: sub r8, r11
    r8 = t206;

    // 0x142aae60d: imul r8, rdi
    r8 = t207;

    // 0x142aae611: add r8, r9
    r8 = t208;

    // 0x142aae61c: mov rdi, qword ptr [rbp - 0x140]
    rdi = v2878;

    // 0x142aae623: mov r11, qword ptr [rbp - 0x18]
    r11 = v7011;

    // 0x142aae627: or rdi, r11
    rdi = v8133;

    // 0x142aae62a: or rdi, qword ptr [rbp - 0x20]
    rdi = v7650;

    // 0x142aae62e: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3068;

    // 0x142aae635: mov rax, qword ptr [rbp - 0xb0]
    rax = v3124;

    // 0x142aae63c: sub rax, rsi
    rax = t209;

    // 0x142aae63f: imul rdi, rax
    rdi = t210;

    // 0x142aae643: add rdi, rsi
    rdi = t211;

    // 0x142aae64e: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3150;

    // 0x142aae652: mov rax, qword ptr [rbp - 0x88]
    rax = v3725;

    // 0x142aae659: sub rsi, rax
    rsi = t212;

    // 0x142aae65c: imul rsi, r14
    rsi = t213;

    // 0x142aae660: add rsi, rax
    rsi = t214;

    // 0x142aae66b: or rdx, qword ptr [rbp - 0x98]
    rdx = v2970;

    // 0x142aae672: mov rsi, qword ptr [rbp - 0x138]
    rsi = v3163;

    // 0x142aae679: mov rax, qword ptr [rbp - 0x90]
    rax = v3585;

    // 0x142aae680: sub rsi, rax
    rsi = t215;

    // 0x142aae683: or rdx, r15
    rdx = v8086;

    // 0x142aae686: mov r14, qword ptr [rbp - 0x10]
    r14 = v6716;

    // 0x142aae68a: or rdx, r14
    rdx = t216;

    // 0x142aae68d: mov r8, rbx
    r8 = v7815;

    // 0x142aae690: or rdx, rbx
    rdx = t217;

    // 0x142aae693: imul rdx, rsi
    rdx = t218;

    // 0x142aae697: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3122;

    // 0x142aae69b: sub rdi, rax
    rdi = t219;

    // 0x142aae69e: add rax, rdx
    rax = t220;

    // 0x142aae6a1: sub rdi, rdx
    rdi = t221;

    // 0x142aae6a4: sub rsi, rdx
    rsi = t222;

    // 0x142aae6ab: add rax, rdi
    rax = v8277;

    // 0x142aae6ae: sub rsi, rdi
    rsi = v8293;

    // 0x142aae6b1: mov rbx, qword ptr [rbp - 0x48]
    rbx = v7195;

    // 0x142aae6b9: add rsi, rax
    rsi = v8305;

    // 0x142aae6d2: mov r10, qword ptr [rbp - 0x100]
    r10 = v5805;

    // 0x142aae6dd: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v6287;

    // 0x142aae6e4: sub rsi, rax
    rsi = v8362;

    // 0x142aae6f1: add rdx, rsi
    rdx = t223;

    // 0x142aae6f4: imul rdx, r8
    rdx = t224;

    // 0x142aae6f8: mov rdi, r8
    rdi = v8254;

    // 0x142aae6fb: mov rsi, qword ptr [rbp - 0x30]
    rsi = v7213;

    // 0x142aae6ff: sub rsi, rax
    rsi = v8388;

    // 0x142aae702: sub rsi, rdx
    rsi = t225;

    // 0x142aae705: mov r8, rsi
    r8 = v8398;

    // 0x142aae712: add rsi, r8
    rsi = t226;

    // 0x142aae715: add rax, qword ptr [rbp - 0xb8]
    rax = v3029;

    // 0x142aae71c: add rax, rdx
    rax = t227;

    // 0x142aae729: add rdx, rax
    rdx = t228;

    // 0x142aae730: add rdx, rsi
    rdx = v8436;

    // 0x142aae753: add rdx, rax
    rdx = v8473;

    // 0x142aae756: imul rdx, r13
    rdx = v8475;

    // 0x142aae76a: imul rsi, rdi
    rsi = t229;

    // 0x142aae76e: sub rax, rsi
    rax = t230;

    // 0x142aae77b: add rdi, rax
    rdi = t231;

    // 0x142aae77e: imul rdi, r15
    rdi = v8519;

    // 0x142aae782: sub rax, rdi
    rax = t232;

    // 0x142aae78f: add r8, rax
    r8 = t233;

    // 0x142aae792: imul r8, r14
    r8 = t234;

    // 0x142aae796: sub rax, r8
    rax = t235;

    // 0x142aae7a3: add r9, rax
    r9 = t236;

    // 0x142aae7b8: sub rax, r9
    rax = v8553;

    // 0x142aae7bb: add rax, rcx
    rax = t237;

    // 0x142aae7c2: add r10, qword ptr [rbp - 0xa8]
    r10 = v3094;

    // 0x142aae7cc: add r10, rsi
    r10 = t238;

    // 0x142aae7cf: add r10, rdi
    r10 = t239;

    // 0x142aae7d2: add r10, r8
    r10 = t240;

    // 0x142aae7d5: add r10, r9
    r10 = v8633;

    // 0x142aae7d8: add r10, rax
    r10 = v8641;

    // 0x142aae7e5: add rax, r10
    rax = t241;

    // 0x142aae7e8: add rax, qword ptr [rbp - 0x58]
    rax = t242;

    // 0x142aae7f3: pop rbp
    rbp = v2057;

    // 0x140497f0c: mov rsp, r12
    rsp = v7547;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7510;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7697;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7750;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7828;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7995;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8112;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8165;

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
    rdi = v8200;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8327;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140497f1c: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t243;
    *(uint8_t*)0x7fff001fee4e = t244;
    *(uint8_t*)0x7fff001fee4d = t245;
    *(uint8_t*)0x7fff001fee4c = t246;
    *(uint8_t*)0x7fff001fee4b = t247;
    *(uint8_t*)0x7fff001fee4a = t248;
    *(uint8_t*)0x7fff001fee49 = t249;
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
    *(uint8_t*)0x7fff001fee77 = t250;
    *(uint8_t*)0x7fff001fee76 = t251;
    *(uint8_t*)0x7fff001fee75 = t252;
    *(uint8_t*)0x7fff001fee74 = t253;
    *(uint8_t*)0x7fff001fee73 = t254;
    *(uint8_t*)0x7fff001fee72 = t255;
    *(uint8_t*)0x7fff001fee71 = t256;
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
    *(uint8_t*)0x7fff001fee97 = t257;
    *(uint8_t*)0x7fff001fee96 = t258;
    *(uint8_t*)0x7fff001fee95 = t259;
    *(uint8_t*)0x7fff001fee94 = t260;
    *(uint8_t*)0x7fff001fee93 = t261;
    *(uint8_t*)0x7fff001fee92 = t262;
    *(uint8_t*)0x7fff001fee91 = t263;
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
    *(uint8_t*)0x7fff001feecf = t264;
    *(uint8_t*)0x7fff001feece = t265;
    *(uint8_t*)0x7fff001feecd = t266;
    *(uint8_t*)0x7fff001feecc = t267;
    *(uint8_t*)0x7fff001feecb = t268;
    *(uint8_t*)0x7fff001feeca = t269;
    *(uint8_t*)0x7fff001feec9 = t270;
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
    *(uint8_t*)0x7fff001fee27 = t271;
    *(uint8_t*)0x7fff001fee26 = t272;
    *(uint8_t*)0x7fff001fee25 = t273;
    *(uint8_t*)0x7fff001fee24 = t274;
    *(uint8_t*)0x7fff001fee23 = t275;
    *(uint8_t*)0x7fff001fee22 = t276;
    *(uint8_t*)0x7fff001fee21 = t277;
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
    *(uint8_t*)0x7fff001fef2f = t278;
    *(uint8_t*)0x7fff001fef2e = t279;
    *(uint8_t*)0x7fff001fef2d = t280;
    *(uint8_t*)0x7fff001fef2c = t281;
    *(uint8_t*)0x7fff001fef2b = t282;
    *(uint8_t*)0x7fff001fef2a = t283;
    *(uint8_t*)0x7fff001fef29 = t284;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t285;
    *(uint8_t*)0x7fff001fef3e = t286;
    *(uint8_t*)0x7fff001fef3d = t287;
    *(uint8_t*)0x7fff001fef3c = t288;
    *(uint8_t*)0x7fff001fef3b = t289;
    *(uint8_t*)0x7fff001fef3a = t290;
    *(uint8_t*)0x7fff001fef39 = t291;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t292;
    *(uint8_t*)0x7fff001fef46 = t293;
    *(uint8_t*)0x7fff001fef45 = t294;
    *(uint8_t*)0x7fff001fef44 = t295;
    *(uint8_t*)0x7fff001fef43 = t296;
    *(uint8_t*)0x7fff001fef42 = t297;
    *(uint8_t*)0x7fff001fef41 = t298;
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
    *(uint8_t*)0x7fff001fef67 = t299;
    *(uint8_t*)0x7fff001fef66 = t300;
    *(uint8_t*)0x7fff001fef65 = t301;
    *(uint8_t*)0x7fff001fef64 = t302;
    *(uint8_t*)0x7fff001fef63 = t303;
    *(uint8_t*)0x7fff001fef62 = t304;
    *(uint8_t*)0x7fff001fef61 = t305;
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
    *(uint8_t*)0x7fff001fef97 = t306;
    *(uint8_t*)0x7fff001fef96 = t307;
    *(uint8_t*)0x7fff001fef95 = t308;
    *(uint8_t*)0x7fff001fef94 = t309;
    *(uint8_t*)0x7fff001fef93 = t310;
    *(uint8_t*)0x7fff001fef92 = t311;
    *(uint8_t*)0x7fff001fef91 = t312;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t313;
    *(uint8_t*)0x7fff001fef9e = t314;
    *(uint8_t*)0x7fff001fef9d = t315;
    *(uint8_t*)0x7fff001fef9c = t316;
    *(uint8_t*)0x7fff001fef9b = t317;
    *(uint8_t*)0x7fff001fef9a = t318;
    *(uint8_t*)0x7fff001fef99 = t319;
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
    *(uint8_t*)0x7fff001fefb7 = t320;
    *(uint8_t*)0x7fff001fefb6 = t321;
    *(uint8_t*)0x7fff001fefb5 = t322;
    *(uint8_t*)0x7fff001fefb4 = t323;
    *(uint8_t*)0x7fff001fefb3 = t324;
    *(uint8_t*)0x7fff001fefb2 = t325;
    *(uint8_t*)0x7fff001fefb1 = t326;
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

    // 0x140402826: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140fdd62c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140fdd63d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142aad566: push rbp
    *(uint8_t*)0x7fff001fee37 = t299;
    *(uint8_t*)0x7fff001fee36 = t300;
    *(uint8_t*)0x7fff001fee35 = t301;
    *(uint8_t*)0x7fff001fee34 = t302;
    *(uint8_t*)0x7fff001fee33 = t303;
    *(uint8_t*)0x7fff001fee32 = t304;
    *(uint8_t*)0x7fff001fee31 = t305;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142aad59f: cmp rax, 0x18
    *(bytes<0>*)<sym> = t327;

    // 0x142aad5a3: mov ecx, edx
    *(bytes<0>*)<sym> = t328;

    // 0x142aad5a5: adc ecx, 0
    *(bytes<0>*)<sym> = t329;

    // 0x142aad5bb: cmp r14, rax
    *(bytes<0>*)<sym> = 0x63b747376d510f03;

    // 0x142aad5c2: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v2878;

    // 0x142aad5d5: cmp r14, rax
    *(bytes<0>*)<sym> = 0x63b747376d510f04;

    // 0x142aad5df: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2908;

    // 0x142aad5ef: cmp r14, rax
    *(bytes<0>*)<sym> = 0x80fea69f83c99802;

    // 0x142aad5f6: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v2940;

    // 0x142aad606: cmp r14, rax
    *(bytes<0>*)<sym> = 0x80fea69f83c99801;

    // 0x142aad610: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v2970;

    // 0x142aad64c: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0xdd;
    *(uint8_t*)0x7fff001fed7e = 0xc0;
    *(uint8_t*)0x7fff001fed7d = 0x6c;
    *(uint8_t*)0x7fff001fed7c = 0x9b;
    *(uint8_t*)0x7fff001fed7b = 0xae;
    *(uint8_t*)0x7fff001fed7a = 0xa1;
    *(uint8_t*)0x7fff001fed79 = 0xa0;
    *(uint64_t*)0x7fff001fed78 = v3029;

    // 0x142aad658: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = t330;
    *(uint8_t*)0x7fff001fed1e = t331;
    *(uint8_t*)0x7fff001fed1d = t332;
    *(uint8_t*)0x7fff001fed1c = t333;
    *(uint8_t*)0x7fff001fed1b = t334;
    *(uint8_t*)0x7fff001fed1a = t335;
    *(uint8_t*)0x7fff001fed19 = t336;
    *(uint64_t*)0x7fff001fed18 = v3042;

    // 0x142aad664: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = t337;
    *(uint8_t*)0x7fff001fed16 = t338;
    *(uint8_t*)0x7fff001fed15 = t339;
    *(uint8_t*)0x7fff001fed14 = t340;
    *(uint8_t*)0x7fff001fed13 = t341;
    *(uint8_t*)0x7fff001fed12 = t342;
    *(uint8_t*)0x7fff001fed11 = t343;
    *(uint64_t*)0x7fff001fed10 = v3055;

    // 0x142aad673: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = t344;
    *(uint8_t*)0x7fff001fed96 = t345;
    *(uint8_t*)0x7fff001fed95 = t346;
    *(uint8_t*)0x7fff001fed94 = t347;
    *(uint8_t*)0x7fff001fed93 = t348;
    *(uint8_t*)0x7fff001fed92 = t349;
    *(uint8_t*)0x7fff001fed91 = t350;
    *(uint64_t*)0x7fff001fed90 = v3068;

    // 0x142aad682: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xf0;
    *(uint64_t*)0x7fff001fedc8 = v3081;

    // 0x142aad696: mov qword ptr [rbp - 0x130], r10
    *(uint8_t*)0x7fff001fed07 = t351;
    *(uint8_t*)0x7fff001fed06 = t352;
    *(uint8_t*)0x7fff001fed05 = t353;
    *(uint8_t*)0x7fff001fed04 = t354;
    *(uint8_t*)0x7fff001fed03 = t355;
    *(uint8_t*)0x7fff001fed02 = t356;
    *(uint8_t*)0x7fff001fed01 = t357;
    *(uint64_t*)0x7fff001fed00 = v3096;

    // 0x142aad6a5: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3109;

    // 0x142aad6b9: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = t358;
    *(uint8_t*)0x7fff001fed86 = t359;
    *(uint8_t*)0x7fff001fed85 = t360;
    *(uint8_t*)0x7fff001fed84 = t361;
    *(uint8_t*)0x7fff001fed83 = t362;
    *(uint8_t*)0x7fff001fed82 = t363;
    *(uint8_t*)0x7fff001fed81 = t364;
    *(uint64_t*)0x7fff001fed80 = v3124;

    // 0x142aad6c8: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = t365;
    *(uint8_t*)0x7fff001fedde = t366;
    *(uint8_t*)0x7fff001feddd = t367;
    *(uint8_t*)0x7fff001feddc = t368;
    *(uint8_t*)0x7fff001feddb = t369;
    *(uint8_t*)0x7fff001fedda = t370;
    *(uint8_t*)0x7fff001fedd9 = t371;
    *(uint64_t*)0x7fff001fedd8 = v3137;

    // 0x142aad6d4: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = t372;
    *(uint8_t*)0x7fff001fedbe = t373;
    *(uint8_t*)0x7fff001fedbd = t374;
    *(uint8_t*)0x7fff001fedbc = t375;
    *(uint8_t*)0x7fff001fedbb = t376;
    *(uint8_t*)0x7fff001fedba = t377;
    *(uint8_t*)0x7fff001fedb9 = t378;
    *(uint64_t*)0x7fff001fedb8 = v3150;

    // 0x142aad6e0: mov qword ptr [rbp - 0x138], r11
    *(uint8_t*)0x7fff001fecff = t379;
    *(uint8_t*)0x7fff001fecfe = t380;
    *(uint8_t*)0x7fff001fecfd = t381;
    *(uint8_t*)0x7fff001fecfc = t382;
    *(uint8_t*)0x7fff001fecfb = t383;
    *(uint8_t*)0x7fff001fecfa = t384;
    *(uint8_t*)0x7fff001fecf9 = t385;
    *(uint64_t*)0x7fff001fecf8 = v3163;

    // 0x142aad6e7: mov qword ptr [r8 + rcx], rdi
    *(uint64_t*)0x7fff001fece8 = v2996;

    // 0x142aad6eb: mov qword ptr [rbp - 0x110], r13
    *(uint8_t*)0x7fff001fed27 = t386;
    *(uint8_t*)0x7fff001fed26 = t387;
    *(uint8_t*)0x7fff001fed25 = t388;
    *(uint8_t*)0x7fff001fed24 = t389;
    *(uint8_t*)0x7fff001fed23 = t390;
    *(uint8_t*)0x7fff001fed22 = t391;
    *(uint8_t*)0x7fff001fed21 = t392;
    *(uint64_t*)0x7fff001fed20 = v2811;

    // 0x142aad6f9: cmp rcx, rsi
    *(bytes<0>*)<sym> = t393;

    // 0x142aad6fc: mov edi, edx
    *(bytes<0>*)<sym> = t328;

    // 0x142aad6fe: adc edi, 0
    *(bytes<0>*)<sym> = t394;

    // 0x142aad722: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0xa9;
    *(uint8_t*)0x7fff001fed0e = 0x46;
    *(uint8_t*)0x7fff001fed0d = 0x5f;
    *(uint8_t*)0x7fff001fed0c = 0x69;
    *(uint8_t*)0x7fff001fed0b = 0x5a;
    *(uint8_t*)0x7fff001fed0a = 0xba;
    *(uint8_t*)0x7fff001fed09 = 0x2a;
    *(uint64_t*)0x7fff001fed08 = v3252;

    // 0x142aad733: mov qword ptr [rcx + rdi], r8
    *(uint64_t*)0x7fff001fece8 = v3252;

    // 0x142aad73e: cmp rcx, rsi
    *(bytes<0>*)<sym> = t395;

    // 0x142aad741: adc edx, 0
    *(bytes<0>*)<sym> = t396;

    // 0x142aad76f: mov qword ptr [rcx + rdx], rsi
    *(uint8_t*)0x7fff001fecef = 0x6c;
    *(uint8_t*)0x7fff001fecee = 0x72;
    *(uint8_t*)0x7fff001feced = 0xad;
    *(uint8_t*)0x7fff001fecec = 0xc4;
    *(uint8_t*)0x7fff001feceb = 0x1;
    *(uint8_t*)0x7fff001fecea = 0xcb;
    *(uint8_t*)0x7fff001fece9 = 0x31;
    *(uint64_t*)0x7fff001fece8 = v3347;

    // 0x142aad780: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v3094;

    // 0x142aad7b2: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x6c;
    *(uint8_t*)0x7fff001fedb6 = 0x72;
    *(uint8_t*)0x7fff001fedb5 = 0xad;
    *(uint8_t*)0x7fff001fedb4 = 0xc4;
    *(uint8_t*)0x7fff001fedb3 = 0x1;
    *(uint8_t*)0x7fff001fedb2 = 0xcb;
    *(uint8_t*)0x7fff001fedb1 = 0x31;
    *(uint64_t*)0x7fff001fedb0 = v3442;

    // 0x142aad82c: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x6c;
    *(uint8_t*)0x7fff001feda6 = 0x72;
    *(uint8_t*)0x7fff001feda5 = 0xad;
    *(uint8_t*)0x7fff001feda4 = 0xc4;
    *(uint8_t*)0x7fff001feda3 = 0x1;
    *(uint8_t*)0x7fff001feda2 = 0xcb;
    *(uint8_t*)0x7fff001feda1 = 0x31;
    *(uint64_t*)0x7fff001feda0 = v3585;

    // 0x142aad847: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = t397;
    *(uint8_t*)0x7fff001fedc6 = t398;
    *(uint8_t*)0x7fff001fedc5 = t399;
    *(uint8_t*)0x7fff001fedc4 = t400;
    *(uint8_t*)0x7fff001fedc3 = t401;
    *(uint8_t*)0x7fff001fedc2 = t402;
    *(uint8_t*)0x7fff001fedc1 = t403;
    *(uint64_t*)0x7fff001fedc0 = v3122;

    // 0x142aad8bc: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x6c;
    *(uint8_t*)0x7fff001fedae = 0x72;
    *(uint8_t*)0x7fff001fedad = 0xad;
    *(uint8_t*)0x7fff001fedac = 0xc4;
    *(uint8_t*)0x7fff001fedab = 0x1;
    *(uint8_t*)0x7fff001fedaa = 0xcb;
    *(uint8_t*)0x7fff001feda9 = 0x31;
    *(uint64_t*)0x7fff001feda8 = v3725;

    // 0x142aad94c: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xffd9db8400000000;

    // 0x142aad953: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xfff3793c00000000;

    // 0x142aad95d: cmp r9, r10
    *(bytes<0>*)<sym> = 0xffffffd59f3ecf0e;

    // 0x142aad9c7: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v4101;

    // 0x142aad9d7: cmp r14, r8
    *(bytes<0>*)<sym> = 0xca9aa61ba04b4db8;

    // 0x142aad9e0: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v4137;

    // 0x142aad9f4: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v2794;

    // 0x142aada4d: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v4253;

    // 0x142aada60: cmp r10, r9
    *(bytes<0>*)<sym> = 0x401cb318c;

    // 0x142aada88: cmp r8, r9
    *(bytes<0>*)<sym> = 0xfffffffe4836234f;

    // 0x142aada91: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x3090484486;

    // 0x142aadb17: cmp r14, r8
    *(bytes<0>*)<sym> = 0x738ab40000000;

    // 0x142aadb1e: cmp rcx, r8
    *(bytes<0>*)<sym> = 0xfff13f28a0000000;

    // 0x142aadb6b: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4657;

    // 0x142aadb76: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v4684;

    // 0x142aadb92: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v4720;

    // 0x142aadbe6: mov dword ptr [rbp - 0x40], ebx
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x142aadbef: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xee;
    *(uint64_t*)0x7fff001fed28 = v2673;

    // 0x142aadbf9: cmp r13d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142aadc2a: cmp qword ptr [rbp - 0x38], rdi
    *(bytes<0>*)<sym> = v4720;

    // 0x142aadc51: cmp r10, rdi
    *(bytes<0>*)<sym> = v4773;

    // 0x142aadc7c: cmp r8d, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = 0x9d351b;

    // 0x142aadcb9: test r10d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142aadcc9: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142aadcd4: cmp ebx, eax
    *(bytes<0>*)<sym> = 0xd77ed1;

    // 0x142aadcf9: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x7;
    *(uint8_t*)0x7fff001fedf6 = 0x4e;
    *(uint8_t*)0x7fff001fedf5 = 0xd7;
    *(uint8_t*)0x7fff001fedf4 = 0x7e;
    *(uint8_t*)0x7fff001fedf3 = 0xd1;
    *(uint8_t*)0x7fff001fedf2 = 0x9d;
    *(uint8_t*)0x7fff001fedf1 = 0x35;
    *(uint64_t*)0x7fff001fedf0 = v5277;

    // 0x142aadd3c: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x7;
    *(uint8_t*)0x7fff001fed46 = 0x4e;
    *(uint8_t*)0x7fff001fed45 = 0xd7;
    *(uint8_t*)0x7fff001fed44 = 0x7e;
    *(uint8_t*)0x7fff001fed43 = 0xd1;
    *(uint8_t*)0x7fff001fed42 = 0x9d;
    *(uint8_t*)0x7fff001fed41 = 0x35;
    *(uint64_t*)0x7fff001fed40 = v5368;

    // 0x142aadd76: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x88;
    *(uint8_t*)0x7fff001fed4e = 0x23;
    *(uint8_t*)0x7fff001fed4d = 0x8a;
    *(uint8_t*)0x7fff001fed4c = 0xb0;
    *(uint8_t*)0x7fff001fed4b = 0x5b;
    *(uint8_t*)0x7fff001fed4a = 0x28;
    *(uint8_t*)0x7fff001fed49 = 0x12;
    *(uint64_t*)0x7fff001fed48 = v5430;

    // 0x142aade57: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0xdc;
    *(uint8_t*)0x7fff001fedfe = 0x5f;
    *(uint8_t*)0x7fff001fedfd = 0x8;
    *(uint8_t*)0x7fff001fedfc = 0xc5;
    *(uint8_t*)0x7fff001fedfb = 0x99;
    *(uint8_t*)0x7fff001fedfa = 0xa7;
    *(uint8_t*)0x7fff001fedf9 = 0x20;
    *(uint64_t*)0x7fff001fedf8 = v5689;

    // 0x142aadea9: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x61053cc868126515;

    // 0x142aadeb9: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5805;

    // 0x142aadf2b: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5939;

    // 0x142aadf55: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5994;

    // 0x142aadf9f: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v6081;

    // 0x142aadff0: cmp r11, rax
    *(bytes<0>*)<sym> = t404;

    // 0x142aadff7: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v6194;

    // 0x142aae029: movzx ecx, r9b
    *(bytes<0>*)<sym> = t405;
    *(bytes<0>*)<sym> = t406;

    // 0x142aae030: and r9d, ecx
    *(bytes<0>*)<sym> = t407;

    // 0x142aae033: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = t408;
    *(uint8_t*)0x7fff001fed6e = t409;
    *(uint8_t*)0x7fff001fed6d = t410;
    *(uint8_t*)0x7fff001fed6c = t411;
    *(uint8_t*)0x7fff001fed6b = t412;
    *(uint8_t*)0x7fff001fed6a = t413;
    *(uint8_t*)0x7fff001fed69 = t414;
    *(uint64_t*)0x7fff001fed68 = v6258;

    // 0x142aae044: mov qword ptr [rbp - 0xf8], rbx
    *(uint8_t*)0x7fff001fed3f = t415;
    *(uint8_t*)0x7fff001fed3e = t416;
    *(uint8_t*)0x7fff001fed3d = t417;
    *(uint8_t*)0x7fff001fed3c = t418;
    *(uint8_t*)0x7fff001fed3b = t419;
    *(uint8_t*)0x7fff001fed3a = t420;
    *(uint8_t*)0x7fff001fed39 = t421;
    *(uint64_t*)0x7fff001fed38 = v6287;

    // 0x142aae130: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6557;

    // 0x142aae180: cmp r15, rcx
    *(bytes<0>*)<sym> = t422;

    // 0x142aae1ae: movzx ecx, sil
    *(bytes<0>*)<sym> = t423;
    *(bytes<0>*)<sym> = t424;

    // 0x142aae1b2: and r8d, ecx
    *(bytes<0>*)<sym> = t425;

    // 0x142aae1b5: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t426;
    *(uint8_t*)0x7fff001fee26 = t427;
    *(uint8_t*)0x7fff001fee25 = t428;
    *(uint8_t*)0x7fff001fee24 = t429;
    *(uint8_t*)0x7fff001fee23 = t430;
    *(uint8_t*)0x7fff001fee22 = t431;
    *(uint8_t*)0x7fff001fee21 = t432;
    *(uint64_t*)0x7fff001fee20 = v6716;

    // 0x142aae1c9: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = t433;
    *(uint8_t*)0x7fff001fed76 = t434;
    *(uint8_t*)0x7fff001fed75 = t435;
    *(uint8_t*)0x7fff001fed74 = t436;
    *(uint8_t*)0x7fff001fed73 = t437;
    *(uint8_t*)0x7fff001fed72 = t438;
    *(uint8_t*)0x7fff001fed71 = t439;
    *(uint64_t*)0x7fff001fed70 = v6574;

    // 0x142aae2aa: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7011;

    // 0x142aae2ed: mov qword ptr [r15 + rcx], rbx
    *(uint8_t*)0x7fff001ff00f = 0x7;
    *(uint8_t*)0x7fff001ff00e = 0x4e;
    *(uint8_t*)0x7fff001ff00d = 0xd7;
    *(uint8_t*)0x7fff001ff00c = 0x7e;
    *(uint8_t*)0x7fff001ff00b = 0xd1;
    *(uint8_t*)0x7fff001ff00a = 0x9d;
    *(uint8_t*)0x7fff001ff009 = 0x35;
    *(uint64_t*)0x7fff001ff008 = v7081;

    // 0x142aae30b: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x5b2fc91bd5176bef;

    // 0x142aae323: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x6c;
    *(uint8_t*)0x7fff001fede6 = 0x72;
    *(uint8_t*)0x7fff001fede5 = 0xad;
    *(uint8_t*)0x7fff001fede4 = 0xc4;
    *(uint8_t*)0x7fff001fede3 = 0x1;
    *(uint8_t*)0x7fff001fede2 = 0xcb;
    *(uint8_t*)0x7fff001fede1 = 0x31;
    *(uint64_t*)0x7fff001fede0 = v7140;

    // 0x142aae35e: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = 0x1a;
    *(uint8_t*)0x7fff001fee06 = 0x7c;
    *(uint8_t*)0x7fff001fee05 = 0xed;
    *(uint8_t*)0x7fff001fee04 = 0x47;
    *(uint8_t*)0x7fff001fee03 = 0x9f;
    *(uint8_t*)0x7fff001fee02 = 0xcb;
    *(uint8_t*)0x7fff001fee01 = 0xd7;
    *(uint64_t*)0x7fff001fee00 = v7213;

    // 0x142aae427: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7195;

    // 0x142aae442: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t440;
    *(uint8_t*)0x7fff001fedde = t441;
    *(uint8_t*)0x7fff001feddd = t442;
    *(uint8_t*)0x7fff001feddc = t443;
    *(uint8_t*)0x7fff001feddb = t444;
    *(uint8_t*)0x7fff001fedda = t445;
    *(uint8_t*)0x7fff001fedd9 = t446;
    *(uint64_t*)0x7fff001fedd8 = v7528;

    // 0x142aae44d: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t440;
    *(uint8_t*)0x7fff001fee46 = t441;
    *(uint8_t*)0x7fff001fee45 = t442;
    *(uint8_t*)0x7fff001fee44 = t443;
    *(uint8_t*)0x7fff001fee43 = t444;
    *(uint8_t*)0x7fff001fee42 = t445;
    *(uint8_t*)0x7fff001fee41 = t446;
    *(uint64_t*)0x7fff001fee40 = v7528;

    // 0x142aae451: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t447;
    *(uint8_t*)0x7fff001fee4e = t448;
    *(uint8_t*)0x7fff001fee4d = t449;
    *(uint8_t*)0x7fff001fee4c = t450;
    *(uint8_t*)0x7fff001fee4b = t451;
    *(uint8_t*)0x7fff001fee4a = t452;
    *(uint8_t*)0x7fff001fee49 = t453;
    *(uint64_t*)0x7fff001fee48 = v7510;

    // 0x142aae4b0: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t454;
    *(uint8_t*)0x7fff001fee16 = t455;
    *(uint8_t*)0x7fff001fee15 = t456;
    *(uint8_t*)0x7fff001fee14 = t457;
    *(uint8_t*)0x7fff001fee13 = t430;
    *(uint8_t*)0x7fff001fee12 = t431;
    *(uint8_t*)0x7fff001fee11 = t432;
    *(uint64_t*)0x7fff001fee10 = v7650;

    // 0x142aae4ca: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t458;
    *(uint8_t*)0x7fff001fee76 = t459;
    *(uint8_t*)0x7fff001fee75 = t460;
    *(uint8_t*)0x7fff001fee74 = t461;
    *(uint8_t*)0x7fff001fee73 = t462;
    *(uint8_t*)0x7fff001fee72 = t463;
    *(uint8_t*)0x7fff001fee71 = t464;
    *(uint64_t*)0x7fff001fee70 = v7697;

    // 0x142aae4fa: mov qword ptr [r12 + 0x50], r11
    *(uint8_t*)0x7fff001fee97 = t465;
    *(uint8_t*)0x7fff001fee96 = t466;
    *(uint8_t*)0x7fff001fee95 = t467;
    *(uint8_t*)0x7fff001fee94 = t468;
    *(uint8_t*)0x7fff001fee93 = t469;
    *(uint8_t*)0x7fff001fee92 = t470;
    *(uint8_t*)0x7fff001fee91 = t471;
    *(uint64_t*)0x7fff001fee90 = v7750;

    // 0x142aae530: mov qword ptr [r12 + 0x88], r9
    *(uint8_t*)0x7fff001feecf = t472;
    *(uint8_t*)0x7fff001feece = t473;
    *(uint8_t*)0x7fff001feecd = t474;
    *(uint8_t*)0x7fff001feecc = t475;
    *(uint8_t*)0x7fff001feecb = t476;
    *(uint8_t*)0x7fff001feeca = t477;
    *(uint8_t*)0x7fff001feec9 = t478;
    *(uint64_t*)0x7fff001feec8 = v7828;

    // 0x142aae558: mov qword ptr [r12 + 0xa8], r9
    *(uint8_t*)0x7fff001feeef = t479;
    *(uint8_t*)0x7fff001feeee = t480;
    *(uint8_t*)0x7fff001feeed = t481;
    *(uint8_t*)0x7fff001feeec = t482;
    *(uint8_t*)0x7fff001feeeb = t483;
    *(uint8_t*)0x7fff001feeea = t484;
    *(uint8_t*)0x7fff001feee9 = t485;
    *(uint64_t*)0x7fff001feee8 = v7863;

    // 0x142aae58b: cmp r11, rax
    *(bytes<0>*)<sym> = 0xffffffc401cb318c;

    // 0x142aae598: cmp r11, rsi
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x142aae5b9: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t486;
    *(uint8_t*)0x7fff001fef2e = t487;
    *(uint8_t*)0x7fff001fef2d = t488;
    *(uint8_t*)0x7fff001fef2c = t489;
    *(uint8_t*)0x7fff001fef2b = t490;
    *(uint8_t*)0x7fff001fef2a = t491;
    *(uint8_t*)0x7fff001fef29 = t492;
    *(uint64_t*)0x7fff001fef28 = v7995;

    // 0x142aae614: mov qword ptr [r12 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t493;
    *(uint8_t*)0x7fff001fef36 = t494;
    *(uint8_t*)0x7fff001fef35 = t495;
    *(uint8_t*)0x7fff001fef34 = t496;
    *(uint8_t*)0x7fff001fef33 = t497;
    *(uint8_t*)0x7fff001fef32 = t498;
    *(uint8_t*)0x7fff001fef31 = t499;
    *(uint64_t*)0x7fff001fef30 = v8112;

    // 0x142aae646: mov qword ptr [r12 + 0x100], rdi
    *(uint8_t*)0x7fff001fef47 = t500;
    *(uint8_t*)0x7fff001fef46 = t501;
    *(uint8_t*)0x7fff001fef45 = t502;
    *(uint8_t*)0x7fff001fef44 = t503;
    *(uint8_t*)0x7fff001fef43 = t504;
    *(uint8_t*)0x7fff001fef42 = t505;
    *(uint8_t*)0x7fff001fef41 = t506;
    *(uint64_t*)0x7fff001fef40 = v8165;

    // 0x142aae663: mov qword ptr [r12 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t507;
    *(uint8_t*)0x7fff001fef9e = t508;
    *(uint8_t*)0x7fff001fef9d = t509;
    *(uint8_t*)0x7fff001fef9c = t510;
    *(uint8_t*)0x7fff001fef9b = t511;
    *(uint8_t*)0x7fff001fef9a = t512;
    *(uint8_t*)0x7fff001fef99 = t513;
    *(uint64_t*)0x7fff001fef98 = v8200;

    // 0x142aae6bc: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t514;
    *(uint8_t*)0x7fff001fefb6 = t515;
    *(uint8_t*)0x7fff001fefb5 = t516;
    *(uint8_t*)0x7fff001fefb4 = t517;
    *(uint8_t*)0x7fff001fefb3 = t518;
    *(uint8_t*)0x7fff001fefb2 = t519;
    *(uint8_t*)0x7fff001fefb1 = t520;
    *(uint64_t*)0x7fff001fefb0 = v8327;

    // 0x142aae733: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t521;
    *(uint8_t*)0x7fff001fefde = t522;
    *(uint8_t*)0x7fff001fefdd = t523;
    *(uint8_t*)0x7fff001fefdc = t524;
    *(uint8_t*)0x7fff001fefdb = t525;
    *(uint8_t*)0x7fff001fefda = t526;
    *(uint8_t*)0x7fff001fefd9 = t527;
    *(uint64_t*)0x7fff001fefd8 = v8448;

    // 0x140497f0f: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0x7f;
    *(uint64_t*)0x7fff001fee38 = 0x140497f14;

    // 0x140497f1c: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0x7f;
    *(uint64_t*)0x7fff001feff8 = 0x140497f20;

    // 0x74ed77ed19d351b: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t528;
    *(uint8_t*)0x74ed77ed19d351b = t528;

    // 0x74ed77ed19d351d: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t529;
    *(uint8_t*)0x74ed77ed19d351b = t529;

    // 0x74ed77ed19d351f: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t530;
    *(uint8_t*)0x74ed77ed19d351b = t530;

    // 0x74ed77ed19d3521: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t531;
    *(uint8_t*)0x74ed77ed19d351b = t531;

    // 0x74ed77ed19d3523: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t532;
    *(uint8_t*)0x74ed77ed19d351b = t532;

    // 0x74ed77ed19d3525: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t533;
    *(uint8_t*)0x74ed77ed19d351b = t533;

    // 0x74ed77ed19d3527: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t534;
    *(uint8_t*)0x74ed77ed19d351b = t534;

    // 0x74ed77ed19d3529: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t535;
    *(uint8_t*)0x74ed77ed19d351b = t535;

    // 0x74ed77ed19d352b: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t536;
    *(uint8_t*)0x74ed77ed19d351b = t536;

    // 0x74ed77ed19d352d: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t537;
    *(uint8_t*)0x74ed77ed19d351b = t537;

    // 0x74ed77ed19d352f: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t538;
    *(uint8_t*)0x74ed77ed19d351b = t538;

    // 0x74ed77ed19d3531: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t539;
    *(uint8_t*)0x74ed77ed19d351b = t539;

    // 0x74ed77ed19d3533: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t540;
    *(uint8_t*)0x74ed77ed19d351b = t540;

    // 0x74ed77ed19d3535: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t541;
    *(uint8_t*)0x74ed77ed19d351b = t541;

    // 0x74ed77ed19d3537: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t542;
    *(uint8_t*)0x74ed77ed19d351b = t542;

    // 0x74ed77ed19d3539: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t543;
    *(uint8_t*)0x74ed77ed19d351b = t543;

    // 0x74ed77ed19d353b: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t544;
    *(uint8_t*)0x74ed77ed19d351b = t544;

    // 0x74ed77ed19d353d: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t545;
    *(uint8_t*)0x74ed77ed19d351b = t545;

    // 0x74ed77ed19d353f: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t546;
    *(uint8_t*)0x74ed77ed19d351b = t546;

    // 0x74ed77ed19d3541: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t547;
    *(uint8_t*)0x74ed77ed19d351b = t547;

    // 0x74ed77ed19d3543: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t548;
    *(uint8_t*)0x74ed77ed19d351b = t548;

    // 0x74ed77ed19d3545: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t549;
    *(uint8_t*)0x74ed77ed19d351b = t549;

    // 0x74ed77ed19d3547: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t550;
    *(uint8_t*)0x74ed77ed19d351b = t550;

    // 0x74ed77ed19d3549: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t551;
    *(uint8_t*)0x74ed77ed19d351b = t551;

    // 0x74ed77ed19d354b: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t552;
    *(uint8_t*)0x74ed77ed19d351b = t552;

    // 0x74ed77ed19d354d: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t553;
    *(uint8_t*)0x74ed77ed19d351b = t553;

    // 0x74ed77ed19d354f: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t554;
    *(uint8_t*)0x74ed77ed19d351b = t554;

    // 0x74ed77ed19d3551: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t555;
    *(uint8_t*)0x74ed77ed19d351b = t555;

    // 0x74ed77ed19d3553: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t556;
    *(uint8_t*)0x74ed77ed19d351b = t556;

    // 0x74ed77ed19d3555: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t557;
    *(uint8_t*)0x74ed77ed19d351b = t557;

    // 0x74ed77ed19d3557: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t558;
    *(uint8_t*)0x74ed77ed19d351b = t558;

    // 0x74ed77ed19d3559: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t559;
    *(uint8_t*)0x74ed77ed19d351b = t559;

    // 0x74ed77ed19d355b: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t560;
    *(uint8_t*)0x74ed77ed19d351b = t560;

    // 0x74ed77ed19d355d: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t561;
    *(uint8_t*)0x74ed77ed19d351b = t561;

    // 0x74ed77ed19d355f: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t562;
    *(uint8_t*)0x74ed77ed19d351b = t562;

    // 0x74ed77ed19d3561: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t563;
    *(uint8_t*)0x74ed77ed19d351b = t563;

    // 0x74ed77ed19d3563: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t564;
    *(uint8_t*)0x74ed77ed19d351b = t564;

    // 0x74ed77ed19d3565: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t565;
    *(uint8_t*)0x74ed77ed19d351b = t565;

    // 0x74ed77ed19d3567: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t566;
    *(uint8_t*)0x74ed77ed19d351b = t566;

    // 0x74ed77ed19d3569: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t567;
    *(uint8_t*)0x74ed77ed19d351b = t567;

    // 0x74ed77ed19d356b: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t568;
    *(uint8_t*)0x74ed77ed19d351b = t568;

    // 0x74ed77ed19d356d: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t569;
    *(uint8_t*)0x74ed77ed19d351b = t569;

    // 0x74ed77ed19d356f: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t570;
    *(uint8_t*)0x74ed77ed19d351b = t570;
```
