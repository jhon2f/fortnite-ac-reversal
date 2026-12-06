# Devirtualized pseudocode — chain bdll_1803ffb11

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803ffb11` |
| seed | `0x959618e725b5a90b` |
| insns_emulated | `3727` |
| expected_insns | `999` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xba55b3fbcac312de` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 995 |
| raw mem_writes | 6431 |
| stmts after lifting | 2278 |
| constant-only writes before fold | 1242 |
| constant-only writes after fold  | 1242 |
| byte-stores coalesced | 117 |
| stmts killed by DCE | 718 |
| CSE duplicate RHS avoided | 56 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.49 |

## Final register state (meta.final_regs)

```
   rax = 0xba55b3fbcac2fe6e
   rcx = 0x0
   rdx = 0x0
   r12 = 0x28177c96e4b9632e
   r13 = 0x106654a6309c4588
   rsp = 0x7fff001fef78
   rip = 0xba55b3fbcac312e0
```

## CSE common sub-expressions

```
    t1 = (v3287 ^ v3285)
    t2 = (v3291 * v3285)
    t3 = (v3302 >> 0x3c)
    t4 = (v3311 >> 0x20)
    t5 = (v3313 >> (zext<64>(extract<7:0>(v3304)) & 0x3f))
    t6 = (v3320 ^ v3298)
    t7 = (v3333 * v3285)
    t8 = (v3348 ^ v3344)
    t9 = (v3350 * v3344)
   t10 = (v3361 >> 0x3c)
   t11 = (v3370 >> 0x20)
   t12 = (v3372 >> (zext<64>(extract<7:0>(v3363)) & 0x3f))
   t13 = (v3379 ^ v3357)
   t14 = (v3386 * v3344)
   t15 = (v3393 ^ v3340)
   t16 = (v3406 ^ v3397)
   t17 = (v3417 ^ v3415)
   t18 = (v3430 * v3415)
   t19 = (v3441 >> 0x3c)
   t20 = (v3450 >> 0x20)
   t21 = (v3452 >> (zext<64>(extract<7:0>(v3443)) & 0x3f))
   t22 = (v3459 ^ v3437)
   t23 = (v3466 * v3415)
   t24 = (v3473 ^ v3404)
   t25 = (v3497 ^ v3495)
   t26 = (v3499 * v3495)
   t27 = (v3510 >> 0x3c)
   t28 = (v3519 >> 0x20)
   t29 = (v3521 >> (zext<64>(extract<7:0>(v3512)) & 0x3f))
   t30 = (v3535 ^ v3477)
   t31 = (v3537 | v3408)
   t32 = (v3528 ^ v3506)
   t33 = (v3551 * v3495)
   t34 = (v3558 ^ v3404)
   t35 = (v3569 ^ v3562)
   t36 = (v3571 | v3544)
   t37 = concat(0x0, ((v3623 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v3629)
   t39 = (v3659 ^ v2057)
   t40 = (v3715 + v3707)
   t41 = -(v4183)
   t42 = (v3667 - v3804)
   t43 = (v4212 | v3580)
   t44 = (v4214 | v3600)
   t45 = (v4204 * v4221)
   t46 = (v4185 - v4239)
   t47 = (v5617 ^ v5613)
   t48 = (v5619 * v5613)
   t49 = (v5630 >> 0x3c)
   t50 = (v5639 >> 0x20)
   t51 = (v5641 >> (zext<64>(extract<7:0>(v5632)) & 0x3f))
   t52 = (v5648 ^ v5626)
   t53 = (v5665 * v5613)
   t54 = (v5672 ^ v3404)
   t55 = (v5676 - v5687)
   t56 = (v5705 ^ v5703)
   t57 = (v5707 * v5703)
   t58 = (v5718 >> 0x3c)
   t59 = (v5727 >> 0x20)
   t60 = (v5729 >> (zext<64>(extract<7:0>(v5720)) & 0x3f))
   t61 = (v5743 + v5695)
   t62 = (v5736 ^ v5714)
   t63 = (v5753 * v5703)
   t64 = (v5766 ^ v5764)
   t65 = (v5768 * v5764)
   t66 = (v5779 >> 0x3c)
   t67 = (v5788 >> 0x20)
   t68 = (v5790 >> (zext<64>(extract<7:0>(v5781)) & 0x3f))
   t69 = (v5797 ^ v5775)
   t70 = (v5804 * v5764)
   t71 = (v5811 ^ v5760)
   t72 = (v5824 ^ v5822)
   t73 = (v5826 * v5822)
   t74 = (v5837 >> 0x3c)
   t75 = (v5846 >> 0x20)
   t76 = (v5848 >> (zext<64>(extract<7:0>(v5839)) & 0x3f))
   t77 = (v5862 ^ v5815)
   t78 = (v5855 ^ v5833)
   t79 = (v5871 * v5822)
   t80 = (v5878 ^ v5760)
   t81 = (v5615 ^ v5889)
   t82 = (v5891 * v5889)
   t83 = (v5902 >> 0x3c)
   t84 = (v5911 >> 0x20)
   t85 = (v5913 >> (zext<64>(extract<7:0>(v5904)) & 0x3f))
   t86 = (v5927 ^ v5882)
   t87 = (v5929 | v5864)
   t88 = (v5920 ^ v5898)
   t89 = (v5954 * v5889)
   t90 = (v5961 ^ v5760)
   t91 = (v5745 * v3630)
   t92 = (v5976 ^ v5965)
   t93 = concat(0x0, ((v5990 == 1) ? 0x1 : 0x0))
   t94 = (v5985 | v5936)
   t95 = concat(0x0, ((v6013 == 0) ? 0x1 : 0x0))
   t96 = (v6019 - v5972)
   t97 = (v6135 - v5972)
   t98 = (v6185 + v6177)
   t99 = (v6218 + v5972)
  t100 = (v6242 + v6234)
  t101 = -(v6367)
  t102 = (v6592 + v6590)
  t103 = (v6602 ^ v6604)
  t104 = (v6613 + v6606)
  t105 = (v3858 + v4254)
  t106 = (v6689 - v6590)
  t107 = (v6691 * v6699)
  t108 = (v6732 - v6701)
  t109 = (v6682 + v6734)
  t110 = (v6805 * v6590)
  t111 = (v6787 + v6590)
  t112 = (v6807 - v6787)
  t113 = -(v6892)
  t114 = (v7119 * v7112)
  t115 = (v7127 - v7121)
  t116 = (v7143 + v7135)
  t117 = (v7121 + v7155)
  t118 = (v7194 * v3736)
  t119 = (v7201 + v7155)
  t120 = (v7228 - v7235)
  t121 = (v7245 + v7237)
  t122 = -(v7235)
  t123 = (v7263 - v7257)
  t124 = (v7283 | v7285)
  t125 = (v7287 * v7279)
  t126 = (v7294 + v7257)
  t127 = (v7235 + v7298)
  t128 = -(v7298)
  t129 = (v7354 - v6606)
  t130 = concat(0x0, ((v7377 == 1) ? 0x1 : 0x0))
  t131 = zext<?>(v7381)
  t132 = zext<?>(v7384)
  t133 = zext<?>(v7394)
  t134 = zext<?>(v7417)
  t135 = (v7425 * v7356)
  t136 = (v7432 + v6606)
  t137 = (v7727 * v7285)
  t138 = (v7721 - v7735)
  t139 = (v7747 + v7739)
  t140 = (v7771 + v7769)
  t141 = (v7785 + v7735)
  t142 = (v7809 + v6258)
  t143 = (v7825 + v7817)
  t144 = (v8064 * v8062)
  t145 = (v8070 >> 0x20)
  t146 = (v8079 >> 0x3c)
  t147 = (v8072 >> (zext<64>(extract<7:0>(v8081)) & 0x3f))
  t148 = (v8088 ^ v8066)
  t149 = (v8095 * v8062)
  t150 = (v8102 ^ v8054)
  t151 = (v8113 * v8106)
  t152 = -(v8115)
  t153 = (v8131 * v8106)
  t154 = -(v8133)
  t155 = (v8060 * v8106)
  t156 = -(v8149)
  t157 = (v8165 * v8106)
  t158 = (v8171 ^ v8054)
  t159 = (v8173 ^ v8167)
  t160 = (v8058 * v8106)
  t161 = (v8191 - v8187)
  t162 = extract<63:56>(v2059)
  t163 = extract<55:48>(v2059)
  t164 = extract<47:40>(v2059)
  t165 = extract<39:32>(v2059)
  t166 = extract<31:24>(v2059)
  t167 = extract<23:16>(v2059)
  t168 = extract<15:8>(v2059)
  t169 = extract<63:56>(v2050)
  t170 = extract<55:48>(v2050)
  t171 = extract<47:40>(v2050)
  t172 = extract<39:32>(v2050)
  t173 = extract<31:24>(v2050)
  t174 = extract<23:16>(v2050)
  t175 = extract<15:8>(v2050)
  t176 = extract<63:56>(v2056)
  t177 = extract<55:48>(v2056)
  t178 = extract<47:40>(v2056)
  t179 = extract<39:32>(v2056)
  t180 = extract<31:24>(v2056)
  t181 = extract<23:16>(v2056)
  t182 = extract<15:8>(v2056)
  t183 = extract<63:56>(v2048)
  t184 = extract<55:48>(v2048)
  t185 = extract<47:40>(v2048)
  t186 = extract<39:32>(v2048)
  t187 = extract<31:24>(v2048)
  t188 = extract<23:16>(v2048)
  t189 = extract<15:8>(v2048)
  t190 = extract<63:56>(v2049)
  t191 = extract<55:48>(v2049)
  t192 = extract<47:40>(v2049)
  t193 = extract<39:32>(v2049)
  t194 = extract<31:24>(v2049)
  t195 = extract<23:16>(v2049)
  t196 = extract<15:8>(v2049)
  t197 = extract<63:56>(v2055)
  t198 = extract<55:48>(v2055)
  t199 = extract<47:40>(v2055)
  t200 = extract<39:32>(v2055)
  t201 = extract<31:24>(v2055)
  t202 = extract<23:16>(v2055)
  t203 = extract<15:8>(v2055)
  t204 = extract<63:56>(v2054)
  t205 = extract<55:48>(v2054)
  t206 = extract<47:40>(v2054)
  t207 = extract<39:32>(v2054)
  t208 = extract<31:24>(v2054)
  t209 = extract<23:16>(v2054)
  t210 = extract<15:8>(v2054)
  t211 = extract<63:56>(v2051)
  t212 = extract<55:48>(v2051)
  t213 = extract<47:40>(v2051)
  t214 = extract<39:32>(v2051)
  t215 = extract<31:24>(v2051)
  t216 = extract<23:16>(v2051)
  t217 = extract<15:8>(v2051)
  t218 = extract<63:56>(v2247)
  t219 = extract<55:48>(v2247)
  t220 = extract<47:40>(v2247)
  t221 = extract<39:32>(v2247)
  t222 = extract<31:24>(v2247)
  t223 = extract<23:16>(v2247)
  t224 = extract<15:8>(v2247)
  t225 = extract<63:56>(v2058)
  t226 = extract<55:48>(v2058)
  t227 = extract<47:40>(v2058)
  t228 = extract<39:32>(v2058)
  t229 = extract<31:24>(v2058)
  t230 = extract<23:16>(v2058)
  t231 = extract<15:8>(v2058)
  t232 = extract<63:56>(v2053)
  t233 = extract<55:48>(v2053)
  t234 = extract<47:40>(v2053)
  t235 = extract<39:32>(v2053)
  t236 = extract<31:24>(v2053)
  t237 = extract<23:16>(v2053)
  t238 = extract<15:8>(v2053)
  t239 = extract<63:56>(v2057)
  t240 = extract<55:48>(v2057)
  t241 = extract<47:40>(v2057)
  t242 = extract<39:32>(v2057)
  t243 = extract<31:24>(v2057)
  t244 = extract<23:16>(v2057)
  t245 = extract<15:8>(v2057)
  t246 = extract<63:56>(v3346)
  t247 = extract<55:48>(v3346)
  t248 = extract<47:40>(v3346)
  t249 = extract<39:32>(v3346)
  t250 = extract<31:24>(v3346)
  t251 = extract<23:16>(v3346)
  t252 = extract<15:8>(v3346)
  t253 = extract<63:56>(v3404)
  t254 = extract<55:48>(v3404)
  t255 = extract<47:40>(v3404)
  t256 = extract<39:32>(v3404)
  t257 = extract<31:24>(v3404)
  t258 = extract<23:16>(v3404)
  t259 = extract<15:8>(v3404)
  t260 = (extract<31:0>(v3627) & 0x1)
  t261 = extract<63:56>(v3630)
  t262 = extract<55:48>(v3630)
  t263 = extract<47:40>(v3630)
  t264 = extract<39:32>(v3630)
  t265 = extract<31:24>(v3629)
  t266 = extract<23:16>(v3629)
  t267 = extract<15:8>(v3629)
  t268 = extract<63:56>(v3717)
  t269 = extract<55:48>(v3717)
  t270 = extract<47:40>(v3717)
  t271 = extract<39:32>(v3717)
  t272 = extract<31:24>(v3717)
  t273 = extract<23:16>(v3717)
  t274 = extract<15:8>(v3717)
  t275 = extract<63:56>(v3778)
  t276 = extract<55:48>(v3778)
  t277 = extract<47:40>(v3778)
  t278 = extract<39:32>(v3778)
  t279 = extract<31:24>(v3778)
  t280 = extract<23:16>(v3778)
  t281 = extract<15:8>(v3778)
  t282 = extract<63:56>(v3806)
  t283 = extract<55:48>(v3806)
  t284 = extract<47:40>(v3806)
  t285 = extract<39:32>(v3806)
  t286 = extract<31:24>(v3806)
  t287 = extract<23:16>(v3806)
  t288 = extract<15:8>(v3806)
  t289 = extract<63:56>(v3819)
  t290 = extract<55:48>(v3819)
  t291 = extract<47:40>(v3819)
  t292 = extract<39:32>(v3819)
  t293 = extract<31:24>(v3819)
  t294 = extract<23:16>(v3819)
  t295 = extract<15:8>(v3819)
  t296 = extract<63:56>(v3832)
  t297 = extract<55:48>(v3832)
  t298 = extract<47:40>(v3832)
  t299 = extract<39:32>(v3832)
  t300 = extract<31:24>(v3832)
  t301 = extract<23:16>(v3832)
  t302 = extract<15:8>(v3832)
  t303 = extract<63:56>(v3858)
  t304 = extract<55:48>(v3858)
  t305 = extract<47:40>(v3858)
  t306 = extract<39:32>(v3858)
  t307 = extract<31:24>(v3858)
  t308 = extract<23:16>(v3858)
  t309 = extract<15:8>(v3858)
  t310 = extract<63:56>(v3804)
  t311 = extract<55:48>(v3804)
  t312 = extract<47:40>(v3804)
  t313 = extract<39:32>(v3804)
  t314 = extract<31:24>(v3804)
  t315 = extract<23:16>(v3804)
  t316 = extract<15:8>(v3804)
  t317 = extract<63:56>(v4185)
  t318 = extract<55:48>(v4185)
  t319 = extract<47:40>(v4185)
  t320 = extract<39:32>(v4185)
  t321 = extract<31:24>(v4185)
  t322 = extract<23:16>(v4185)
  t323 = extract<15:8>(v4185)
  t324 = extract<63:56>(v4221)
  t325 = extract<55:48>(v4221)
  t326 = extract<47:40>(v4221)
  t327 = extract<39:32>(v4221)
  t328 = extract<31:24>(v4221)
  t329 = extract<23:16>(v4221)
  t330 = extract<15:8>(v4221)
  t331 = extract<63:56>(v4239)
  t332 = extract<55:48>(v4239)
  t333 = extract<47:40>(v4239)
  t334 = extract<39:32>(v4239)
  t335 = extract<31:24>(v4239)
  t336 = extract<23:16>(v4239)
  t337 = extract<15:8>(v4239)
  t338 = extract<63:56>(v4254)
  t339 = extract<55:48>(v4254)
  t340 = extract<47:40>(v4254)
  t341 = extract<39:32>(v4254)
  t342 = extract<31:24>(v4254)
  t343 = extract<23:16>(v4254)
  t344 = extract<15:8>(v4254)
  t345 = extract<63:56>((v3858 + v4254))
  t346 = extract<55:48>((v3858 + v4254))
  t347 = extract<47:40>((v3858 + v4254))
  t348 = extract<39:32>((v3858 + v4254))
  t349 = extract<31:24>((v3858 + v4254))
  t350 = extract<23:16>((v3858 + v4254))
  t351 = extract<15:8>((v3858 + v4254))
  t352 = extract<63:56>(v5936)
  t353 = extract<55:48>(v5936)
  t354 = extract<47:40>(v5936)
  t355 = extract<39:32>(v5936)
  t356 = extract<31:24>(v5936)
  t357 = extract<23:16>(v5936)
  t358 = extract<15:8>(v5936)
  t359 = extract<31:0>(v5992)
  t360 = extract<63:56>(v6258)
  t361 = extract<55:48>(v6258)
  t362 = extract<47:40>(v6258)
  t363 = extract<39:32>(v6258)
  t364 = extract<31:24>(v6258)
  t365 = extract<23:16>(v6258)
  t366 = extract<15:8>(v6258)
  t367 = extract<63:56>(v6266)
  t368 = extract<55:48>(v6266)
  t369 = extract<47:40>(v6266)
  t370 = extract<39:32>(v6266)
  t371 = extract<31:24>(v6266)
  t372 = extract<23:16>(v6266)
  t373 = extract<15:8>(v6266)
  t374 = extract<63:56>(v6537)
  t375 = extract<55:48>(v6537)
  t376 = extract<47:40>(v6537)
  t377 = extract<39:32>(v6537)
  t378 = extract<31:24>(v6537)
  t379 = extract<23:16>(v6537)
  t380 = extract<15:8>(v6537)
  t381 = extract<63:56>(v6653)
  t382 = extract<55:48>(v6653)
  t383 = extract<47:40>(v6653)
  t384 = extract<39:32>(v6653)
  t385 = extract<31:24>(v6653)
  t386 = extract<23:16>(v6653)
  t387 = extract<15:8>(v6653)
  t388 = extract<63:56>(v6873)
  t389 = extract<55:48>(v6873)
  t390 = extract<47:40>(v6873)
  t391 = extract<39:32>(v6873)
  t392 = extract<31:24>(v6873)
  t393 = extract<23:16>(v6873)
  t394 = extract<15:8>(v6873)
  t395 = extract<63:56>(v7007)
  t396 = extract<55:48>(v7007)
  t397 = extract<47:40>(v7007)
  t398 = extract<39:32>(v7007)
  t399 = extract<31:24>(v7007)
  t400 = extract<23:16>(v7007)
  t401 = extract<15:8>(v7007)
  t402 = extract<63:56>(v7175)
  t403 = extract<55:48>(v7175)
  t404 = extract<47:40>(v7175)
  t405 = extract<39:32>(v7175)
  t406 = extract<31:24>(v7175)
  t407 = extract<23:16>(v7175)
  t408 = extract<15:8>(v7175)
  t409 = extract<63:56>(v7205)
  t410 = extract<55:48>(v7205)
  t411 = extract<47:40>(v7205)
  t412 = extract<39:32>(v7205)
  t413 = extract<31:24>(v7205)
  t414 = extract<23:16>(v7205)
  t415 = extract<15:8>(v7205)
  t416 = extract<63:56>(v7335)
  t417 = extract<55:48>(v7335)
  t418 = extract<47:40>(v7335)
  t419 = extract<39:32>(v7335)
  t420 = extract<31:24>(v7335)
  t421 = extract<23:16>(v7335)
  t422 = extract<15:8>(v7335)
  t423 = (v7381 & extract<31:0>(v7379))
  t424 = (v7384 | 0x1)
  t425 = (0xff & v7394)
  t426 = extract<63:56>(v7436)
  t427 = extract<55:48>(v7436)
  t428 = extract<47:40>(v7436)
  t429 = extract<39:32>(v7436)
  t430 = extract<31:24>(v7436)
  t431 = extract<23:16>(v7436)
  t432 = extract<15:8>(v7436)
  t433 = extract<63:56>(v7883)
  t434 = extract<55:48>(v7883)
  t435 = extract<47:40>(v7883)
  t436 = extract<39:32>(v7883)
  t437 = extract<31:24>(v7883)
  t438 = extract<23:16>(v7883)
  t439 = extract<15:8>(v7883)
  t440 = extract<63:56>(v7887)
  t441 = extract<55:48>(v7887)
  t442 = extract<47:40>(v7887)
  t443 = extract<39:32>(v7887)
  t444 = extract<31:24>(v7887)
  t445 = extract<23:16>(v7887)
  t446 = extract<15:8>(v7887)
  t447 = extract<63:56>(v7907)
  t448 = extract<55:48>(v7907)
  t449 = extract<47:40>(v7907)
  t450 = extract<39:32>(v7907)
  t451 = extract<31:24>(v7907)
  t452 = extract<23:16>(v7907)
  t453 = extract<15:8>(v7907)
  t454 = extract<63:56>(v7897)
  t455 = extract<55:48>(v7897)
  t456 = extract<47:40>(v7897)
  t457 = extract<39:32>(v7897)
  t458 = extract<31:24>(v7897)
  t459 = extract<23:16>(v7897)
  t460 = extract<15:8>(v7897)
  t461 = extract<63:56>(v7903)
  t462 = extract<55:48>(v7903)
  t463 = extract<47:40>(v7903)
  t464 = extract<39:32>(v7903)
  t465 = extract<31:24>(v7903)
  t466 = extract<23:16>(v7903)
  t467 = extract<15:8>(v7903)
  t468 = extract<63:56>(v7861)
  t469 = extract<55:48>(v7861)
  t470 = extract<47:40>(v7861)
  t471 = extract<39:32>(v7861)
  t472 = extract<31:24>(v7861)
  t473 = extract<23:16>(v7861)
  t474 = extract<15:8>(v7861)
  t475 = extract<63:56>(v7917)
  t476 = extract<55:48>(v7917)
  t477 = extract<47:40>(v7917)
  t478 = extract<39:32>(v7917)
  t479 = extract<31:24>(v7917)
  t480 = extract<23:16>(v7917)
  t481 = extract<15:8>(v7917)
  t482 = extract<63:56>(v7895)
  t483 = extract<55:48>(v7895)
  t484 = extract<47:40>(v7895)
  t485 = extract<39:32>(v7895)
  t486 = extract<31:24>(v7895)
  t487 = extract<23:16>(v7895)
  t488 = extract<15:8>(v7895)
  t489 = extract<63:56>(v7877)
  t490 = extract<55:48>(v7877)
  t491 = extract<47:40>(v7877)
  t492 = extract<39:32>(v7877)
  t493 = extract<31:24>(v7877)
  t494 = extract<23:16>(v7877)
  t495 = extract<15:8>(v7877)
  t496 = extract<63:56>(v8187)
  t497 = extract<55:48>(v8187)
  t498 = extract<47:40>(v8187)
  t499 = extract<39:32>(v8187)
  t500 = extract<31:24>(v8187)
  t501 = extract<23:16>(v8187)
  t502 = extract<15:8>(v8187)
  t503 = extract<7:0>(v8204)
  t504 = (0x2 * extract<7:0>(v8204))
  t505 = (0x3 * extract<7:0>(v8204))
  t506 = (0x4 * extract<7:0>(v8204))
  t507 = (0x5 * extract<7:0>(v8204))
  t508 = (0x6 * extract<7:0>(v8204))
  t509 = (0x7 * extract<7:0>(v8204))
  t510 = (0x8 * extract<7:0>(v8204))
  t511 = (0x9 * extract<7:0>(v8204))
  t512 = (0xa * extract<7:0>(v8204))
  t513 = (0xb * extract<7:0>(v8204))
  t514 = (0xc * extract<7:0>(v8204))
  t515 = (0xd * extract<7:0>(v8204))
  t516 = (0xe * extract<7:0>(v8204))
  t517 = (0xf * extract<7:0>(v8204))
  t518 = (0x10 * extract<7:0>(v8204))
  t519 = (0x11 * extract<7:0>(v8204))
  t520 = (0x12 * extract<7:0>(v8204))
  t521 = (0x13 * extract<7:0>(v8204))
  t522 = (0x14 * extract<7:0>(v8204))
  t523 = (0x15 * extract<7:0>(v8204))
  t524 = (0x16 * extract<7:0>(v8204))
  t525 = (0x17 * extract<7:0>(v8204))
  t526 = (0x18 * extract<7:0>(v8204))
  t527 = (0x19 * extract<7:0>(v8204))
  t528 = (0x1a * extract<7:0>(v8204))
  t529 = (0x1b * extract<7:0>(v8204))
  t530 = (0x1c * extract<7:0>(v8204))
  t531 = (0x1d * extract<7:0>(v8204))
  t532 = (0x1e * extract<7:0>(v8204))
  t533 = (0x1f * extract<7:0>(v8204))
  t534 = (0x20 * extract<7:0>(v8204))
  t535 = (0x21 * extract<7:0>(v8204))
  t536 = (0x22 * extract<7:0>(v8204))
  t537 = (0x23 * extract<7:0>(v8204))
  t538 = (0x24 * extract<7:0>(v8204))
  t539 = (0x25 * extract<7:0>(v8204))
  t540 = (0x26 * extract<7:0>(v8204))
  t541 = (0x27 * extract<7:0>(v8204))
  t542 = (0x28 * extract<7:0>(v8204))
  t543 = (0x29 * extract<7:0>(v8204))
  t544 = (0x2a * extract<7:0>(v8204))
  t545 = (0x2b * extract<7:0>(v8204))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180f300eb: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181556d49: mov rbp, rsp
    rbp = v2770;

    // 0x181556d53: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x181556d5b: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2411;

    // 0x181556d6a: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x181556d83: mov rsi, rax
    rsi = v2792;

    // 0x181556da2: mov r8, rcx
    r8 = v2840;

    // 0x181556da5: mov r11, rcx
    r11 = v2840;

    // 0x181556da8: xor r8, rdi
    r8 = v2842;

    // 0x181556daf: mov rcx, r8
    rcx = v2855;

    // 0x181556db6: mov r9, r8
    r9 = v2855;

    // 0x181556dd4: mov rdi, r11
    rdi = v2846;

    // 0x181556dd7: xor rdi, rsi
    rdi = v2903;

    // 0x181556dde: mov rcx, rdi
    rcx = v2914;

    // 0x181556de5: mov r8, rdi
    r8 = v2914;

    // 0x181556df9: mov rbx, r9
    rbx = v2899;

    // 0x181556e13: mov r8, r11
    r8 = v2846;

    // 0x181556e1a: xor r8, rsi
    r8 = v2972;

    // 0x181556e21: mov rcx, r8
    rcx = v2994;

    // 0x181556e28: mov r9, r8
    r9 = v2994;

    // 0x181556e4f: or rcx, rdi
    rcx = v2965;

    // 0x181556e60: mov r8, r11
    r8 = v2846;

    // 0x181556e63: xor r8, rdi
    r8 = v3077;

    // 0x181556e6a: mov rcx, r8
    rcx = v3088;

    // 0x181556e71: mov r9, r8
    r9 = v3088;

    // 0x181556ea0: imul rdx, rcx
    rdx = v2884;

    // 0x181556f05: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x181556f14: mov r9, rcx
    r9 = v3283;

    // 0x181556f17: mov r10, rcx
    r10 = v3283;

    // 0x181556f1a: xor r9, r8
    r9 = t1;

    // 0x181556f1d: imul r9, r8
    r9 = t2;

    // 0x181556f21: mov rcx, r9
    rcx = v3298;

    // 0x181556f24: shr rcx, 0x3c
    rcx = t3;

    // 0x181556f28: mov r11, r9
    r11 = v3298;

    // 0x181556f2b: shr r11, 0x20
    r11 = t4;

    // 0x181556f2f: shr r11, cl
    r11 = t5;

    // 0x181556f39: xor r11, r9
    r11 = t6;

    // 0x181556f3c: imul r11, r8
    r11 = t7;

    // 0x181556f4a: mov rbx, r10
    rbx = v3289;

    // 0x181556f4d: mov r9, r10
    r9 = v3289;

    // 0x181556f50: xor r9, r8
    r9 = t8;

    // 0x181556f53: imul r9, r8
    r9 = t9;

    // 0x181556f57: mov rcx, r9
    rcx = v3357;

    // 0x181556f5a: shr rcx, 0x3c
    rcx = t10;

    // 0x181556f5e: mov r10, r9
    r10 = v3357;

    // 0x181556f61: shr r10, 0x20
    r10 = t11;

    // 0x181556f65: shr r10, cl
    r10 = t12;

    // 0x181556f68: xor r10, r9
    r10 = t13;

    // 0x181556f6b: imul r10, r8
    r10 = t14;

    // 0x181556f6f: xor r10, r11
    r10 = t15;

    // 0x181556f72: mov r13, r11
    r13 = v3340;

    // 0x181556f7f: xor r9, r10
    r9 = t16;

    // 0x181556f8c: mov r11, rbx
    r11 = v3346;

    // 0x181556f93: xor r11, r10
    r11 = t17;

    // 0x181556f96: imul r11, r10
    r11 = t18;

    // 0x181556f9a: mov rcx, r11
    rcx = v3437;

    // 0x181556f9d: shr rcx, 0x3c
    rcx = t19;

    // 0x181556fa1: mov r8, r11
    r8 = v3437;

    // 0x181556fa4: shr r8, 0x20
    r8 = t20;

    // 0x181556fa8: shr r8, cl
    r8 = t21;

    // 0x181556fab: xor r8, r11
    r8 = t22;

    // 0x181556fae: imul r8, r10
    r8 = t23;

    // 0x181556fb2: xor r8, r13
    r8 = t24;

    // 0x181556fc3: mov r11, rbx
    r11 = v3346;

    // 0x181556fc6: xor r11, r10
    r11 = t25;

    // 0x181556fc9: imul r11, r10
    r11 = t26;

    // 0x181556fcd: mov rcx, r11
    rcx = v3506;

    // 0x181556fd0: shr rcx, 0x3c
    rcx = t27;

    // 0x181556fd4: mov rbx, r11
    rbx = v3506;

    // 0x181556fd7: shr rbx, 0x20
    rbx = t28;

    // 0x181556fdb: shr rbx, cl
    rbx = t29;

    // 0x181556fe8: xor rcx, r8
    rcx = t30;

    // 0x181556feb: or rcx, r9
    rcx = t31;

    // 0x181556fee: xor rbx, r11
    rbx = t32;

    // 0x181556ff1: imul rbx, r10
    rbx = t33;

    // 0x181556ff5: xor rbx, r13
    rbx = t34;

    // 0x181557002: xor r8, rbx
    r8 = t35;

    // 0x18155700f: mov r13, qword ptr [rbp - 0x20]
    r13 = v3149;

    // 0x18155701a: or r8, rcx
    r8 = t36;

    // 0x181557022: sete cl
    rcx = t37;

    // 0x181557025: and ecx, edi
    rcx = t38;

    // 0x181557045: xor rbx, qword ptr [r12 + 0x178]
    rbx = t39;

    // 0x181557075: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2247;

    // 0x18155707d: add rdi, rcx
    rdi = t40;

    // 0x18155709d: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x1815570a8: mov rdx, qword ptr [r12 + 0x38]
    rdx = v2050;

    // 0x1815570b4: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2234;

    // 0x1815570c0: mov r11, qword ptr [r12 + 0x80]
    r11 = v2049;

    // 0x1815570c8: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v2051;

    // 0x1815570d7: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2058;

    // 0x1815570e6: mov rdx, qword ptr [r12 + 0x138]
    rdx = v2053;

    // 0x1815570fe: mov rdx, qword ptr [r12 + 0x78]
    rdx = v2048;

    // 0x18155711e: mov rdx, rax
    rdx = v2792;

    // 0x181557175: mov r9, r15
    r9 = v3972;

    // 0x181557178: xor r9, r8
    r9 = v3974;

    // 0x18155717f: mov rcx, r9
    rcx = v3985;

    // 0x181557186: mov rdi, r9
    rdi = v3985;

    // 0x18155719d: mov rax, r15
    rax = v3972;

    // 0x1815571a0: xor rax, r9
    rax = v4021;

    // 0x1815571a7: mov rcx, rax
    rcx = v4032;

    // 0x1815571ae: mov r10, rax
    r10 = v4032;

    // 0x1815571c6: mov rax, r10
    rax = v4072;

    // 0x1815571d3: mov r9, r15
    r9 = v3972;

    // 0x1815571d6: xor r9, r8
    r9 = v4085;

    // 0x1815571dd: mov rcx, r9
    rcx = v4096;

    // 0x1815571e4: mov r10, r9
    r10 = v4096;

    // 0x181557220: mov r9, r11
    r9 = v3804;

    // 0x181557223: neg r9
    r9 = t41;

    // 0x18155722d: sub rbx, r11
    rbx = t42;

    // 0x181557230: mov r10, qword ptr [rbp - 0x50]
    r10 = v3630;

    // 0x181557234: or r10, qword ptr [rbp - 0x48]
    r10 = t43;

    // 0x181557238: or r10, r13
    r10 = t44;

    // 0x181557242: imul rbx, r10
    rbx = t45;

    // 0x18155724d: sub r9, rbx
    r9 = t46;

    // 0x18155725d: or r8, rcx
    r8 = v4127;

    // 0x18155726e: mov r9, r15
    r9 = v3972;

    // 0x181557271: xor r9, r8
    r9 = v4306;

    // 0x181557278: mov rcx, r9
    rcx = v4317;

    // 0x18155727f: mov r10, r9
    r10 = v4317;

    // 0x1815572be: imul r14, rcx
    r14 = v3960;

    // 0x1815572ca: mov rcx, r15
    rcx = v3972;

    // 0x1815572db: lea rsi, [r15 + rax]
    rsi = v4439;

    // 0x1815572df: mov r14, r15
    r14 = v3972;

    // 0x181557320: mov rdi, rax
    rdi = v4510;

    // 0x181557327: mov rsi, rax
    rsi = v4510;

    // 0x18155732d: mov rdx, rax
    rdx = v4510;

    // 0x181557336: mov r8, r15
    r8 = v3972;

    // 0x181557339: sub r8, rax
    r8 = v4565;

    // 0x18155733c: mov r15, rax
    r15 = v4510;

    // 0x18155733f: mov rax, r8
    rax = v4567;

    // 0x181557373: mov r8, r14
    r8 = v4443;

    // 0x18155737c: mov rbx, r15
    rbx = v4575;

    // 0x18155737f: sub rbx, r14
    rbx = v4692;

    // 0x1815573be: or r9, rax
    r9 = v4579;

    // 0x1815573cb: mov rsi, r9
    rsi = v4821;

    // 0x1815573ce: xor rsi, r14
    rsi = v4828;

    // 0x1815573d5: mov rcx, rsi
    rcx = v4839;

    // 0x1815573dc: mov rax, rsi
    rax = v4839;

    // 0x1815573f0: mov rdi, r9
    rdi = v4821;

    // 0x1815573f3: xor rdi, r11
    rdi = v4868;

    // 0x1815573fa: mov rcx, rdi
    rcx = v4879;

    // 0x181557401: mov rdx, rdi
    rdx = v4879;

    // 0x181557433: mov rdi, r9
    rdi = v4821;

    // 0x181557436: xor rdi, rax
    rdi = v4946;

    // 0x18155743d: mov rcx, rdi
    rcx = v4957;

    // 0x181557444: mov r11, rdi
    r11 = v4957;

    // 0x181557472: xor r9, rsi
    r9 = v5020;

    // 0x181557479: mov rcx, r9
    rcx = v5029;

    // 0x181557480: mov rdi, r9
    rdi = v5029;

    // 0x1815574b8: or rax, qword ptr [rbp - 0x18]
    rax = v5117;

    // 0x1815574bc: imul rax, r12
    rax = v4514;

    // 0x1815574cd: mov r11, qword ptr [rbp - 0x10]
    r11 = v3845;

    // 0x1815574d1: mov r8, r11
    r8 = v5151;

    // 0x1815574d4: xor r8, rsi
    r8 = v5149;

    // 0x1815574db: mov rcx, r8
    rcx = v5162;

    // 0x1815574e2: mov rdi, r8
    rdi = v5162;

    // 0x1815574f6: mov r10, r11
    r10 = v5151;

    // 0x1815574f9: xor r10, r9
    r10 = v5191;

    // 0x181557500: mov rcx, r10
    rcx = v5202;

    // 0x181557507: mov rdx, r10
    rdx = v5202;

    // 0x181557539: mov r8, r11
    r8 = v5151;

    // 0x18155753c: xor r8, rdi
    r8 = v5270;

    // 0x181557543: mov rcx, r8
    rcx = v5281;

    // 0x18155754a: mov r9, r8
    r9 = v5281;

    // 0x181557575: mov r9, r11
    r9 = v5151;

    // 0x181557578: xor r9, rdi
    r9 = v5337;

    // 0x18155757f: mov rcx, r9
    rcx = v5348;

    // 0x181557586: mov r10, r9
    r10 = v5348;

    // 0x1815575bf: mov r10, r11
    r10 = v5151;

    // 0x1815575c2: xor r10, r8
    r10 = v5424;

    // 0x1815575c9: mov rcx, r10
    rcx = v5435;

    // 0x1815575d0: mov r9, r10
    r9 = v5435;

    // 0x181557614: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2846;

    // 0x181557618: xor rsi, rdx
    rsi = v5520;

    // 0x18155761f: mov rcx, rsi
    rcx = v5531;

    // 0x181557626: mov rax, rsi
    rax = v5531;

    // 0x181557645: sub r8, r12
    r8 = v5578;

    // 0x181557648: imul r8, qword ptr [rbp - 0x48]
    r8 = v5580;

    // 0x18155764d: lea r13, [r12 + r8]
    r13 = v5588;

    // 0x181557665: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3346;

    // 0x181557669: mov r9, rdx
    r9 = v5615;

    // 0x18155766c: xor r9, rsi
    r9 = t47;

    // 0x18155766f: imul r9, rsi
    r9 = t48;

    // 0x181557673: mov rcx, r9
    rcx = v5626;

    // 0x181557676: shr rcx, 0x3c
    rcx = t49;

    // 0x18155767a: mov rdi, r9
    rdi = v5626;

    // 0x18155767d: shr rdi, 0x20
    rdi = t50;

    // 0x181557681: shr rdi, cl
    rdi = t51;

    // 0x181557691: xor rdi, r9
    rdi = t52;

    // 0x181557694: imul rdi, rsi
    rdi = t53;

    // 0x181557698: xor rdi, qword ptr [rbp - 0x28]
    rdi = t54;

    // 0x1815576a1: add r13, r15
    r13 = v5592;

    // 0x1815576a4: sub rdi, r13
    rdi = t55;

    // 0x1815576b1: mov r10, rdx
    r10 = v5615;

    // 0x1815576b4: xor r10, r9
    r10 = t56;

    // 0x1815576b7: imul r10, r9
    r10 = t57;

    // 0x1815576bb: mov rcx, r10
    rcx = v5714;

    // 0x1815576be: shr rcx, 0x3c
    rcx = t58;

    // 0x1815576c2: mov rsi, r10
    rsi = v5714;

    // 0x1815576c5: shr rsi, 0x20
    rsi = t59;

    // 0x1815576c9: shr rsi, cl
    rsi = t60;

    // 0x1815576d6: add rbx, rdi
    rbx = t61;

    // 0x1815576d9: xor rsi, r10
    rsi = t62;

    // 0x1815576dc: imul rsi, r9
    rsi = t63;

    // 0x1815576ea: mov r10, rdx
    r10 = v5615;

    // 0x1815576ed: xor r10, rdi
    r10 = t64;

    // 0x1815576f0: imul r10, rdi
    r10 = t65;

    // 0x1815576f4: mov rcx, r10
    rcx = v5775;

    // 0x1815576f7: shr rcx, 0x3c
    rcx = t66;

    // 0x1815576fb: mov r9, r10
    r9 = v5775;

    // 0x1815576fe: shr r9, 0x20
    r9 = t67;

    // 0x181557702: shr r9, cl
    r9 = t68;

    // 0x181557705: xor r9, r10
    r9 = t69;

    // 0x181557708: imul r9, rdi
    r9 = t70;

    // 0x18155770c: xor r9, rsi
    r9 = t71;

    // 0x181557719: mov r11, rdx
    r11 = v5615;

    // 0x18155771c: xor r11, r10
    r11 = t72;

    // 0x18155771f: imul r11, r10
    r11 = t73;

    // 0x181557723: mov rcx, r11
    rcx = v5833;

    // 0x181557726: shr rcx, 0x3c
    rcx = t74;

    // 0x18155772a: mov rdi, r11
    rdi = v5833;

    // 0x18155772d: shr rdi, 0x20
    rdi = t75;

    // 0x181557731: shr rdi, cl
    rdi = t76;

    // 0x18155773e: xor r14, r9
    r14 = t77;

    // 0x181557741: xor rdi, r11
    rdi = t78;

    // 0x181557744: imul rdi, r10
    rdi = t79;

    // 0x181557748: xor rdi, rsi
    rdi = t80;

    // 0x181557755: xor rdx, r9
    rdx = t81;

    // 0x181557758: imul rdx, r9
    rdx = t82;

    // 0x18155775c: mov rcx, rdx
    rcx = v5898;

    // 0x18155775f: shr rcx, 0x3c
    rcx = t83;

    // 0x181557763: mov r10, rdx
    r10 = v5898;

    // 0x181557766: shr r10, 0x20
    r10 = t84;

    // 0x18155776a: shr r10, cl
    r10 = t85;

    // 0x181557777: xor rax, rdi
    rax = t86;

    // 0x18155777a: or rax, r14
    rax = t87;

    // 0x181557781: xor r10, rdx
    r10 = t88;

    // 0x181557784: imul r10, r9
    r10 = t89;

    // 0x181557788: xor r10, rsi
    r10 = t90;

    // 0x18155778b: imul rbx, qword ptr [rbp - 0x50]
    rbx = t91;

    // 0x18155779c: xor rcx, r10
    rcx = t92;

    // 0x18155779f: sete dl
    rdx = t93;

    // 0x1815577a8: or rcx, rax
    rcx = t94;

    // 0x1815577ab: setne r10b
    r10 = t95;

    // 0x1815577bc: sub rdi, rbx
    rdi = t96;

    // 0x1815577bf: mov rcx, qword ptr [rbp - 8]
    rcx = v3214;

    // 0x1815577c6: mov rdx, qword ptr [rbp - 0x70]
    rdx = v5117;

    // 0x1815577d0: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4378;

    // 0x1815577e0: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3972;

    // 0x1815577e4: mov rax, rsi
    rax = v6066;

    // 0x1815577e7: xor rax, r11
    rax = v6064;

    // 0x1815577ee: mov rcx, rax
    rcx = v6077;

    // 0x1815577f5: mov r14, rax
    r14 = v6077;

    // 0x181557818: mov rax, r11
    rax = v6143;

    // 0x18155781b: or rax, r10
    rax = v6037;

    // 0x181557826: sub r14, rbx
    r14 = t97;

    // 0x181557829: sub r14, rdi
    r14 = v6169;

    // 0x181557836: add r9, r14
    r9 = t98;

    // 0x181557839: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3765;

    // 0x181557840: lea rax, [r12 + rcx]
    rax = v6195;

    // 0x18155784b: add r8, r15
    r8 = v6210;

    // 0x18155784e: add r8, rbx
    r8 = t99;

    // 0x181557851: add r8, rdi
    r8 = v6226;

    // 0x18155785e: add rax, r8
    rax = t100;

    // 0x181557865: mov r13, rdx
    r13 = v6057;

    // 0x181557868: add rax, r9
    rax = v6244;

    // 0x18155786b: mov rbx, rax
    rbx = v6258;

    // 0x18155787a: mov rdx, rax
    rdx = v6279;

    // 0x18155787d: or rdx, rcx
    rdx = v6281;

    // 0x181557883: lea rdi, [rax + rcx]
    rdi = v6281;

    // 0x181557891: add rax, rdx
    rax = v6292;

    // 0x1815578b2: mov r9, qword ptr [rbp - 0xf0]
    r9 = v3778;

    // 0x1815578b9: sub rax, r9
    rax = t101;

    // 0x1815578bc: add rax, r8
    rax = v6369;

    // 0x1815578c5: mov rdx, rdi
    rdx = v6389;

    // 0x1815578c8: or rdx, rcx
    rdx = v6281;

    // 0x1815578cb: add rcx, rdi
    rcx = v6281;

    // 0x1815578d1: add rdx, rdi
    rdx = v6408;

    // 0x1815578f3: mov rcx, r9
    rcx = v6367;

    // 0x1815578f6: sub rdx, r9
    rdx = t101;

    // 0x1815578f9: add rdx, r8
    rdx = v6481;

    // 0x1815578fc: sub rdx, rax
    rdx = v6489;

    // 0x181557903: add rdx, rax
    rdx = v6385;

    // 0x181557906: add rcx, rdx
    rcx = v6479;

    // 0x181557910: add rdx, rcx
    rdx = v6517;

    // 0x181557913: mov r12, qword ptr [rbp - 0xb8]
    r12 = v2673;

    // 0x18155792d: mov r9, qword ptr [rbp - 0xf8]
    r9 = v2807;

    // 0x181557944: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3804;

    // 0x18155794b: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4239;

    // 0x181557952: add rcx, rsi
    rcx = t102;

    // 0x181557955: mov r8, rax
    r8 = v6582;

    // 0x181557958: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3832;

    // 0x18155795c: xor r8, rdx
    r8 = t103;

    // 0x18155795f: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v4254;

    // 0x181557966: add rdi, r8
    rdi = t104;

    // 0x18155796e: add rcx, rdi
    rcx = v6594;

    // 0x181557971: mov rbx, rdi
    rbx = v6623;

    // 0x181557974: mov rdi, rcx
    rdi = v6627;

    // 0x181557977: mov rcx, qword ptr [rbp - 0x80]
    rcx = t105;

    // 0x18155797b: sub rcx, rbx
    rcx = v6639;

    // 0x181557982: add rcx, rdi
    rcx = v6637;

    // 0x18155798a: mov r15, qword ptr [rbp - 0xa0]
    r15 = v4694;

    // 0x181557998: mov rcx, rdx
    rcx = v6604;

    // 0x18155799b: sub rcx, rsi
    rcx = t106;

    // 0x18155799e: mov r14, qword ptr [rbp - 0xe0]
    r14 = v4221;

    // 0x1815579a5: imul rcx, r14
    rcx = t107;

    // 0x1815579ad: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v4763;

    // 0x1815579bd: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v4185;

    // 0x1815579c4: sub rdi, rcx
    rdi = t108;

    // 0x1815579c7: add r15, rdi
    r15 = t109;

    // 0x1815579ca: add r15, rdx
    r15 = v6742;

    // 0x1815579cd: add rdi, qword ptr [rbp - 0xc0]
    rdi = v6734;

    // 0x1815579d4: mov rdx, rbx
    rdx = v6713;

    // 0x1815579db: add rdi, rdx
    rdi = v6758;

    // 0x1815579e2: add rcx, r15
    rcx = v6701;

    // 0x1815579e5: sub rdi, r15
    rdi = v6775;

    // 0x1815579e8: mov r15, rdi
    r15 = v6795;

    // 0x1815579f5: imul rdx, rsi
    rdx = t110;

    // 0x1815579f9: lea rdi, [rcx + rsi]
    rdi = t111;

    // 0x1815579fd: sub rdx, rcx
    rdx = t112;

    // 0x181557a04: add rdi, r15
    rdi = v6811;

    // 0x181557a07: sub rdx, r15
    rdx = v6813;

    // 0x181557a11: mov rbx, r9
    rbx = v6571;

    // 0x181557a1a: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5492;

    // 0x181557a21: add rdx, rdi
    rdx = v6825;

    // 0x181557a2c: mov rdi, qword ptr [rbp - 0x100]
    rdi = v3806;

    // 0x181557a33: sub rsi, rdi
    rsi = t113;

    // 0x181557a36: mov r15, qword ptr [rbp - 0x68]
    r15 = v3972;

    // 0x181557a3a: mov rdx, r15
    rdx = v6902;

    // 0x181557a44: sub rdx, rdi
    rdx = t113;

    // 0x181557a47: sub rdx, rsi
    rdx = v6917;

    // 0x181557a4e: add rdx, rsi
    rdx = v6913;

    // 0x181557a51: add rdi, rdx
    rdi = v6892;

    // 0x181557a54: mov r11, rdi
    r11 = v6945;

    // 0x181557a68: mov r9, r15
    r9 = v6902;

    // 0x181557a6b: xor r9, rdi
    r9 = v6967;

    // 0x181557a72: mov rcx, r9
    rcx = v6978;

    // 0x181557a79: mov rsi, r9
    rsi = v6978;

    // 0x181557a83: add rdx, r11
    rdx = v6953;

    // 0x181557a9f: mov r9, r15
    r9 = v6902;

    // 0x181557aa2: xor r9, rdx
    r9 = v7037;

    // 0x181557aa9: mov rcx, r9
    rcx = v7048;

    // 0x181557ab0: mov rdi, r9
    rdi = v7048;

    // 0x181557adf: mov r10, qword ptr [rbp - 8]
    r10 = v6147;

    // 0x181557ae3: or r14, r10
    r14 = v6699;

    // 0x181557ae6: mov rsi, qword ptr [rbp - 0x108]
    rsi = v3717;

    // 0x181557aed: imul rsi, r14
    rsi = t114;

    // 0x181557af1: mov rdi, qword ptr [rbp - 0x110]
    rdi = v3676;

    // 0x181557afb: sub rdx, rsi
    rdx = t115;

    // 0x181557b08: add rcx, rdx
    rcx = t116;

    // 0x181557b1c: add rsi, rdx
    rsi = t117;

    // 0x181557b1f: add rsi, rcx
    rsi = v7167;

    // 0x181557b2a: or r14, r13
    r14 = v7112;

    // 0x181557b2d: imul r14, qword ptr [rbp - 0x118]
    r14 = t118;

    // 0x181557b35: add r14, rdx
    r14 = t119;

    // 0x181557b4a: mov r14, rbx
    r14 = v6847;

    // 0x181557b50: mov rsi, qword ptr [rbp - 0x120]
    rsi = v3819;

    // 0x181557b57: sub rcx, rsi
    rcx = t120;

    // 0x181557b64: add rdx, rcx
    rdx = t121;

    // 0x181557b67: mov r11, qword ptr [rbp - 0x48]
    r11 = v3580;

    // 0x181557b6b: imul rdx, r11
    rdx = v7247;

    // 0x181557b6f: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3871;

    // 0x181557b76: sub rcx, rsi
    rcx = t122;

    // 0x181557b79: sub rcx, rdx
    rcx = t123;

    // 0x181557b7c: mov rbx, rcx
    rbx = v7271;

    // 0x181557b7f: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3600;

    // 0x181557b83: mov rcx, rdi
    rcx = v7281;

    // 0x181557b86: mov r9, qword ptr [rbp - 0x50]
    r9 = v3630;

    // 0x181557b8a: or rcx, r9
    rcx = t124;

    // 0x181557b8d: imul rcx, rbx
    rcx = t125;

    // 0x181557b91: add rcx, rdx
    rcx = t126;

    // 0x181557b94: add rsi, rcx
    rsi = t127;

    // 0x181557b97: neg rcx
    rcx = t128;

    // 0x181557b9a: mov rdx, r10
    rdx = v7110;

    // 0x181557b9d: or rdx, r13
    rdx = v6256;

    // 0x181557ba4: add rdx, rsi
    rdx = v7306;

    // 0x181557baf: mov rbx, qword ptr [rbp - 0x78]
    rbx = v3832;

    // 0x181557bb3: sub rbx, r8
    rbx = t129;

    // 0x181557bbd: sete cl
    rcx = t130;

    // 0x181557bc0: mov edx, dword ptr [rbp - 0x38]
    rdx = t131;

    // 0x181557bc3: and edx, ecx
    rdx = t132;

    // 0x181557bc8: or edx, ecx
    rdx = t133;

    // 0x181557bca: mov esi, edx
    rsi = t133;

    // 0x181557bcc: mov rdx, qword ptr [rbp - 0x70]
    rdx = v5117;

    // 0x181557bd7: and ecx, esi
    rcx = t134;

    // 0x181557bd9: or ecx, r13d
    rcx = t134;

    // 0x181557bdc: imul rcx, rbx
    rcx = t135;

    // 0x181557be0: add rcx, r8
    rcx = t136;

    // 0x181557beb: mov rdx, qword ptr [rbp - 0x138]
    rdx = v2794;

    // 0x181557bf2: sub rax, rdx
    rax = v6582;

    // 0x181557c07: add rdx, rax
    rdx = v7465;

    // 0x181557c0a: sub rcx, rax
    rcx = v7471;

    // 0x181557c11: add rcx, rdx
    rcx = v7475;

    // 0x181557c29: mov r8, qword ptr [rbp - 0x130]
    r8 = v3791;

    // 0x181557c30: mov rcx, r8
    rcx = v7523;

    // 0x181557c36: mov rdx, rcx
    rdx = v7527;

    // 0x181557c5d: add rdx, rsi
    rdx = v7565;

    // 0x181557c68: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3765;

    // 0x181557c72: sub rcx, qword ptr [rbp - 0x98]
    rcx = v7598;

    // 0x181557c86: mov rsi, qword ptr [rbp - 0x40]
    rsi = v6197;

    // 0x181557c9e: add rcx, rax
    rcx = v7636;

    // 0x181557cc2: mov rcx, rdi
    rcx = v7281;

    // 0x181557cd2: imul rax, rcx
    rax = v7705;

    // 0x181557ce7: imul rsi, rcx
    rsi = v7713;

    // 0x181557cf8: imul rcx, r9
    rcx = t137;

    // 0x181557cfc: sub rsi, rcx
    rsi = t138;

    // 0x181557d09: add rdx, rsi
    rdx = t139;

    // 0x181557d10: sub rsi, rdx
    rsi = v7739;

    // 0x181557d13: mov rdi, rsi
    rdi = v7761;

    // 0x181557d20: add rsi, rdi
    rsi = t140;

    // 0x181557d2a: add rax, rcx
    rax = t141;

    // 0x181557d2d: add rax, rdx
    rax = v7793;

    // 0x181557d30: add rax, rsi
    rax = v7801;

    // 0x181557d33: add rax, qword ptr [rbp - 0x28]
    rax = t142;

    // 0x181557d41: add rcx, rax
    rcx = t143;

    // 0x181557d4b: pop rbp
    rbp = v2057;

    // 0x1803a0db1: mov rsp, r12
    rsp = v6545;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6537;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6653;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6873;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7007;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7175;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v7205;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7335;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v7436;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7495;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x18019956d: mov r14, rcx
    r14 = v7875;

    // 0x180199570: movabs rbp, 0xf57e61d515101e84
    rbp = 0xf57e61d515101e84;

    // 0x180199598: mov rdx, rcx
    rdx = v7875;

    // 0x18019959b: imul rdx, rax
    rdx = t144;

    // 0x18019959f: mov r12, rdx
    r12 = v8066;

    // 0x1801995a2: shr r12, 0x20
    r12 = t145;

    // 0x1801995a6: mov rcx, rdx
    rcx = v8066;

    // 0x1801995a9: shr rcx, 0x3c
    rcx = t146;

    // 0x1801995ad: shr r12, cl
    r12 = t147;

    // 0x1801995b0: xor r12, rdx
    r12 = t148;

    // 0x1801995b3: imul r12, rax
    r12 = t149;

    // 0x1801995b7: xor r12, r14
    r12 = t150;

    // 0x1801995c4: imul rax, r12
    rax = t151;

    // 0x1801995cf: neg rax
    rax = t152;

    // 0x1801995d2: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x1801995e0: imul rax, r12
    rax = t153;

    // 0x1801995eb: neg rax
    rax = t154;

    // 0x1801995ee: mov r15, qword ptr [rdx + rax]
    r15 = 0x0;

    // 0x1801995f2: imul r13, r12
    r13 = t155;

    // 0x1801995fd: neg r13
    r13 = t156;

    // 0x180199600: mov rdx, qword ptr [rax + r13]
    rdx = 0x0;

    // 0x18019960e: imul rax, r12
    rax = t157;

    // 0x18019961c: xor rdi, r14
    rdi = t158;

    // 0x18019961f: xor rdi, rax
    rdi = t159;

    // 0x180199622: imul r8, r12
    r8 = t160;

    // 0x180199632: sub rax, r8
    rax = t161;

    // 0x180199635: mov r8, rdi
    r8 = v8180;

    // 0x180199638: call rax
    rsp = 0x7fff001fef78;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t162;
    *(uint8_t*)0x7fff001fee4e = t163;
    *(uint8_t*)0x7fff001fee4d = t164;
    *(uint8_t*)0x7fff001fee4c = t165;
    *(uint8_t*)0x7fff001fee4b = t166;
    *(uint8_t*)0x7fff001fee4a = t167;
    *(uint8_t*)0x7fff001fee49 = t168;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v2109;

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
    *(uint8_t*)0x7fff001fee7f = t169;
    *(uint8_t*)0x7fff001fee7e = t170;
    *(uint8_t*)0x7fff001fee7d = t171;
    *(uint8_t*)0x7fff001fee7c = t172;
    *(uint8_t*)0x7fff001fee7b = t173;
    *(uint8_t*)0x7fff001fee7a = t174;
    *(uint8_t*)0x7fff001fee79 = t175;
    *(uint64_t*)0x7fff001fee78 = v2050;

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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t176;
    *(uint8_t*)0x7fff001fee26 = t177;
    *(uint8_t*)0x7fff001fee25 = t178;
    *(uint8_t*)0x7fff001fee24 = t179;
    *(uint8_t*)0x7fff001fee23 = t180;
    *(uint8_t*)0x7fff001fee22 = t181;
    *(uint8_t*)0x7fff001fee21 = t182;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v2234;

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
    *(uint8_t*)0x7fff001feebf = t183;
    *(uint8_t*)0x7fff001feebe = t184;
    *(uint8_t*)0x7fff001feebd = t185;
    *(uint8_t*)0x7fff001feebc = t186;
    *(uint8_t*)0x7fff001feebb = t187;
    *(uint8_t*)0x7fff001feeba = t188;
    *(uint8_t*)0x7fff001feeb9 = t189;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t190;
    *(uint8_t*)0x7fff001feec6 = t191;
    *(uint8_t*)0x7fff001feec5 = t192;
    *(uint8_t*)0x7fff001feec4 = t193;
    *(uint8_t*)0x7fff001feec3 = t194;
    *(uint8_t*)0x7fff001feec2 = t195;
    *(uint8_t*)0x7fff001feec1 = t196;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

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
    *(uint8_t*)0x7fff001feee7 = t197;
    *(uint8_t*)0x7fff001feee6 = t198;
    *(uint8_t*)0x7fff001feee5 = t199;
    *(uint8_t*)0x7fff001feee4 = t200;
    *(uint8_t*)0x7fff001feee3 = t201;
    *(uint8_t*)0x7fff001feee2 = t202;
    *(uint8_t*)0x7fff001feee1 = t203;
    *(uint64_t*)0x7fff001feee0 = v2055;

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
    *(uint8_t*)0x7fff001feeff = t204;
    *(uint8_t*)0x7fff001feefe = t205;
    *(uint8_t*)0x7fff001feefd = t206;
    *(uint8_t*)0x7fff001feefc = t207;
    *(uint8_t*)0x7fff001feefb = t208;
    *(uint8_t*)0x7fff001feefa = t209;
    *(uint8_t*)0x7fff001feef9 = t210;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t211;
    *(uint8_t*)0x7fff001fef0e = t212;
    *(uint8_t*)0x7fff001fef0d = t213;
    *(uint8_t*)0x7fff001fef0c = t214;
    *(uint8_t*)0x7fff001fef0b = t215;
    *(uint8_t*)0x7fff001fef0a = t216;
    *(uint8_t*)0x7fff001fef09 = t217;
    *(uint64_t*)0x7fff001fef08 = v2051;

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
    *(uint8_t*)0x7fff001fef37 = t218;
    *(uint8_t*)0x7fff001fef36 = t219;
    *(uint8_t*)0x7fff001fef35 = t220;
    *(uint8_t*)0x7fff001fef34 = t221;
    *(uint8_t*)0x7fff001fef33 = t222;
    *(uint8_t*)0x7fff001fef32 = t223;
    *(uint8_t*)0x7fff001fef31 = t224;
    *(uint64_t*)0x7fff001fef30 = v2247;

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
    *(uint8_t*)0x7fff001fef67 = t225;
    *(uint8_t*)0x7fff001fef66 = t226;
    *(uint8_t*)0x7fff001fef65 = t227;
    *(uint8_t*)0x7fff001fef64 = t228;
    *(uint8_t*)0x7fff001fef63 = t229;
    *(uint8_t*)0x7fff001fef62 = t230;
    *(uint8_t*)0x7fff001fef61 = t231;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef70 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t232;
    *(uint8_t*)0x7fff001fef7e = t233;
    *(uint8_t*)0x7fff001fef7d = t234;
    *(uint8_t*)0x7fff001fef7c = t235;
    *(uint8_t*)0x7fff001fef7b = t236;
    *(uint8_t*)0x7fff001fef7a = t237;
    *(uint8_t*)0x7fff001fef79 = t238;
    *(uint64_t*)0x7fff001fef78 = v2053;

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
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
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
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t239;
    *(uint8_t*)0x7fff001fefbe = t240;
    *(uint8_t*)0x7fff001fefbd = t241;
    *(uint8_t*)0x7fff001fefbc = t242;
    *(uint8_t*)0x7fff001fefbb = t243;
    *(uint8_t*)0x7fff001fefba = t244;
    *(uint8_t*)0x7fff001fefb9 = t245;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803ffb28: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180f300fc: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180f3010d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x181556d48: push rbp
    *(uint8_t*)0x7fff001fee37 = t239;
    *(uint8_t*)0x7fff001fee36 = t240;
    *(uint8_t*)0x7fff001fee35 = t241;
    *(uint8_t*)0x7fff001fee34 = t242;
    *(uint8_t*)0x7fff001fee33 = t243;
    *(uint8_t*)0x7fff001fee32 = t244;
    *(uint8_t*)0x7fff001fee31 = t245;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181556d63: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v2794;

    // 0x181556e16: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v2846;

    // 0x181556e39: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = 0xde;
    *(uint8_t*)0x7fff001fedfe = 0x44;
    *(uint8_t*)0x7fff001fedfd = 0x50;
    *(uint8_t*)0x7fff001fedfc = 0x80;
    *(uint64_t*)0x7fff001fedf8 = v2961;

    // 0x181556e8f: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181556e9c: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3149;

    // 0x181556eb0: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xa6fbf3f379e5e6f9;

    // 0x181556eb7: mov dword ptr [rbp - 0x5c], esi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x1;
    *(uint32_t*)0x7fff001fedd4 = 0x1;

    // 0x181556ec7: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xa6fbf3f379e5e6fa;

    // 0x181556eda: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x45890b20d023281e;

    // 0x181556eeb: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x45890b20d023281d;

    // 0x181556ef4: mov qword ptr [rbp - 8], r15
    *(uint64_t*)0x7fff001fee28 = v3214;

    // 0x181556f8f: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = t246;
    *(uint8_t*)0x7fff001fee06 = t247;
    *(uint8_t*)0x7fff001fee05 = t248;
    *(uint8_t*)0x7fff001fee04 = t249;
    *(uint8_t*)0x7fff001fee03 = t250;
    *(uint8_t*)0x7fff001fee02 = t251;
    *(uint8_t*)0x7fff001fee01 = t252;
    *(uint64_t*)0x7fff001fee00 = v3346;

    // 0x181556fb5: mov qword ptr [rbp - 0x28], r13
    *(uint8_t*)0x7fff001fee0f = t253;
    *(uint8_t*)0x7fff001fee0e = t254;
    *(uint8_t*)0x7fff001fee0d = t255;
    *(uint8_t*)0x7fff001fee0c = t256;
    *(uint8_t*)0x7fff001fee0b = t257;
    *(uint8_t*)0x7fff001fee0a = t258;
    *(uint8_t*)0x7fff001fee09 = t259;
    *(uint64_t*)0x7fff001fee08 = v3404;

    // 0x18155700b: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3580;

    // 0x181557016: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v3600;

    // 0x181557025: and ecx, edi
    *(bytes<0>*)<sym> = t260;

    // 0x181557027: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t261;
    *(uint8_t*)0x7fff001fede6 = t262;
    *(uint8_t*)0x7fff001fede5 = t263;
    *(uint8_t*)0x7fff001fede4 = t264;
    *(uint8_t*)0x7fff001fede3 = t265;
    *(uint8_t*)0x7fff001fede2 = t266;
    *(uint8_t*)0x7fff001fede1 = t267;
    *(uint64_t*)0x7fff001fede0 = v3630;

    // 0x18155705a: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = 0x99;
    *(uint8_t*)0x7fff001fed26 = 0x71;
    *(uint8_t*)0x7fff001fed25 = 0xc3;
    *(uint8_t*)0x7fff001fed24 = 0x4f;
    *(uint8_t*)0x7fff001fed23 = 0x4c;
    *(uint8_t*)0x7fff001fed22 = 0x49;
    *(uint8_t*)0x7fff001fed21 = 0xd7;
    *(uint64_t*)0x7fff001fed20 = v3676;

    // 0x181557061: mov qword ptr [rbp - 0xf8], r14
    *(uint8_t*)0x7fff001fed3f = 0x8a;
    *(uint8_t*)0x7fff001fed3e = 0xd5;
    *(uint8_t*)0x7fff001fed3d = 0xf6;
    *(uint8_t*)0x7fff001fed3c = 0x1f;
    *(uint8_t*)0x7fff001fed3b = 0xab;
    *(uint8_t*)0x7fff001fed3a = 0xa;
    *(uint8_t*)0x7fff001fed39 = 0x7c;
    *(uint64_t*)0x7fff001fed38 = v2807;

    // 0x181557080: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = t268;
    *(uint8_t*)0x7fff001fed2e = t269;
    *(uint8_t*)0x7fff001fed2d = t270;
    *(uint8_t*)0x7fff001fed2c = t271;
    *(uint8_t*)0x7fff001fed2b = t272;
    *(uint8_t*)0x7fff001fed2a = t273;
    *(uint8_t*)0x7fff001fed29 = t274;
    *(uint64_t*)0x7fff001fed28 = v3717;

    // 0x18155708f: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x93;
    *(uint8_t*)0x7fff001fed1e = 0xf7;
    *(uint8_t*)0x7fff001fed1d = 0xfd;
    *(uint8_t*)0x7fff001fed1c = 0x83;
    *(uint8_t*)0x7fff001fed1b = 0xc;
    *(uint8_t*)0x7fff001fed1a = 0x98;
    *(uint8_t*)0x7fff001fed19 = 0x3b;
    *(uint64_t*)0x7fff001fed18 = v3736;

    // 0x1815570a1: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x6e;
    *(uint8_t*)0x7fff001fedae = 0x61;
    *(uint8_t*)0x7fff001fedad = 0xbc;
    *(uint8_t*)0x7fff001fedac = 0x91;
    *(uint8_t*)0x7fff001fedab = 0x43;
    *(uint8_t*)0x7fff001fedaa = 0x22;
    *(uint8_t*)0x7fff001feda9 = 0x3b;
    *(uint64_t*)0x7fff001feda8 = v3765;

    // 0x1815570ad: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t275;
    *(uint8_t*)0x7fff001fed46 = t276;
    *(uint8_t*)0x7fff001fed45 = t277;
    *(uint8_t*)0x7fff001fed44 = t278;
    *(uint8_t*)0x7fff001fed43 = t279;
    *(uint8_t*)0x7fff001fed42 = t280;
    *(uint8_t*)0x7fff001fed41 = t281;
    *(uint64_t*)0x7fff001fed40 = v3778;

    // 0x1815570b9: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint8_t*)0x7fff001fed03 = 0x7f;
    *(uint8_t*)0x7fff001fed02 = 0xff;
    *(uint8_t*)0x7fff001fed01 = 0xb6;
    *(uint64_t*)0x7fff001fed00 = v3791;

    // 0x1815570d0: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t282;
    *(uint8_t*)0x7fff001fed36 = t283;
    *(uint8_t*)0x7fff001fed35 = t284;
    *(uint8_t*)0x7fff001fed34 = t285;
    *(uint8_t*)0x7fff001fed33 = t286;
    *(uint8_t*)0x7fff001fed32 = t287;
    *(uint8_t*)0x7fff001fed31 = t288;
    *(uint64_t*)0x7fff001fed30 = v3806;

    // 0x1815570df: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t289;
    *(uint8_t*)0x7fff001fed16 = t290;
    *(uint8_t*)0x7fff001fed15 = t291;
    *(uint8_t*)0x7fff001fed14 = t292;
    *(uint8_t*)0x7fff001fed13 = t293;
    *(uint8_t*)0x7fff001fed12 = t294;
    *(uint8_t*)0x7fff001fed11 = t295;
    *(uint64_t*)0x7fff001fed10 = v3819;

    // 0x1815570ee: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t296;
    *(uint8_t*)0x7fff001fedbe = t297;
    *(uint8_t*)0x7fff001fedbd = t298;
    *(uint8_t*)0x7fff001fedbc = t299;
    *(uint8_t*)0x7fff001fedbb = t300;
    *(uint8_t*)0x7fff001fedba = t301;
    *(uint8_t*)0x7fff001fedb9 = t302;
    *(uint64_t*)0x7fff001fedb8 = v3832;

    // 0x1815570fa: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3845;

    // 0x181557103: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t303;
    *(uint8_t*)0x7fff001fedb6 = t304;
    *(uint8_t*)0x7fff001fedb5 = t305;
    *(uint8_t*)0x7fff001fedb4 = t306;
    *(uint8_t*)0x7fff001fedb3 = t307;
    *(uint8_t*)0x7fff001fedb2 = t308;
    *(uint8_t*)0x7fff001fedb1 = t309;
    *(uint64_t*)0x7fff001fedb0 = v3858;

    // 0x18155710a: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3871;

    // 0x181557205: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x51;
    *(uint8_t*)0x7fff001fed8e = 0xc4;
    *(uint8_t*)0x7fff001fed8d = 0x88;
    *(uint8_t*)0x7fff001fed8c = 0x73;
    *(uint8_t*)0x7fff001fed8b = 0xf6;
    *(uint8_t*)0x7fff001fed8a = 0xcf;
    *(uint8_t*)0x7fff001fed89 = 0x3;
    *(uint64_t*)0x7fff001fed88 = v4083;

    // 0x181557219: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = t310;
    *(uint8_t*)0x7fff001fed5e = t311;
    *(uint8_t*)0x7fff001fed5d = t312;
    *(uint8_t*)0x7fff001fed5c = t313;
    *(uint8_t*)0x7fff001fed5b = t314;
    *(uint8_t*)0x7fff001fed5a = t315;
    *(uint8_t*)0x7fff001fed59 = t316;
    *(uint64_t*)0x7fff001fed58 = v3804;

    // 0x181557226: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = t317;
    *(uint8_t*)0x7fff001fed4e = t318;
    *(uint8_t*)0x7fff001fed4d = t319;
    *(uint8_t*)0x7fff001fed4c = t320;
    *(uint8_t*)0x7fff001fed4b = t321;
    *(uint8_t*)0x7fff001fed4a = t322;
    *(uint8_t*)0x7fff001fed49 = t323;
    *(uint64_t*)0x7fff001fed48 = v4185;

    // 0x18155723b: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = t324;
    *(uint8_t*)0x7fff001fed56 = t325;
    *(uint8_t*)0x7fff001fed55 = t326;
    *(uint8_t*)0x7fff001fed54 = t327;
    *(uint8_t*)0x7fff001fed53 = t328;
    *(uint8_t*)0x7fff001fed52 = t329;
    *(uint8_t*)0x7fff001fed51 = t330;
    *(uint64_t*)0x7fff001fed50 = v4221;

    // 0x181557246: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = t331;
    *(uint8_t*)0x7fff001fed6e = t332;
    *(uint8_t*)0x7fff001fed6d = t333;
    *(uint8_t*)0x7fff001fed6c = t334;
    *(uint8_t*)0x7fff001fed6b = t335;
    *(uint8_t*)0x7fff001fed6a = t336;
    *(uint8_t*)0x7fff001fed69 = t337;
    *(uint64_t*)0x7fff001fed68 = v4239;

    // 0x181557250: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = t338;
    *(uint8_t*)0x7fff001fed66 = t339;
    *(uint8_t*)0x7fff001fed65 = t340;
    *(uint8_t*)0x7fff001fed64 = t341;
    *(uint8_t*)0x7fff001fed63 = t342;
    *(uint8_t*)0x7fff001fed62 = t343;
    *(uint8_t*)0x7fff001fed61 = t344;
    *(uint64_t*)0x7fff001fed60 = v4254;

    // 0x181557257: add qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = t345;
    *(uint8_t*)0x7fff001fedb6 = t346;
    *(uint8_t*)0x7fff001fedb5 = t347;
    *(uint8_t*)0x7fff001fedb4 = t348;
    *(uint8_t*)0x7fff001fedb3 = t349;
    *(uint8_t*)0x7fff001fedb2 = t350;
    *(uint8_t*)0x7fff001fedb1 = t351;
    *(uint64_t*)0x7fff001fedb0 = t105;

    // 0x18155729d: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815572aa: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4378;

    // 0x1815572e2: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3972;

    // 0x1815572f3: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x181557304: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v2673;

    // 0x181557345: cmp rax, rdx
    *(bytes<0>*)<sym> = v4579;

    // 0x18155734f: cmp rdx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x181557364: cmp r8, rax
    *(bytes<0>*)<sym> = v4636;

    // 0x181557382: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4694;

    // 0x18155738c: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4713;

    // 0x181557393: cmp rbx, rsi
    *(bytes<0>*)<sym> = v4713;

    // 0x181557399: cmp r8, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1815573a2: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4763;

    // 0x1815574b4: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5117;

    // 0x1815575ee: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x1cdb9f52998eed2f;

    // 0x1815575f5: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5492;

    // 0x181557651: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5516;

    // 0x18155777d: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t352;
    *(uint8_t*)0x7fff001fee06 = t353;
    *(uint8_t*)0x7fff001fee05 = t354;
    *(uint8_t*)0x7fff001fee04 = t355;
    *(uint8_t*)0x7fff001fee03 = t356;
    *(uint8_t*)0x7fff001fee02 = t357;
    *(uint8_t*)0x7fff001fee01 = t358;
    *(uint64_t*)0x7fff001fee00 = v5936;

    // 0x1815577a2: mov dword ptr [rbp - 0x38], edx
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint32_t*)0x7fff001fedf8 = t359;

    // 0x18155780d: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = 0x11;
    *(uint8_t*)0x7fff001fee1e = 0xb8;
    *(uint8_t*)0x7fff001fee1d = 0xec;
    *(uint8_t*)0x7fff001fee1c = 0xdf;
    *(uint8_t*)0x7fff001fee1b = 0x88;
    *(uint8_t*)0x7fff001fee1a = 0x9;
    *(uint8_t*)0x7fff001fee19 = 0xf;
    *(uint64_t*)0x7fff001fee18 = v6117;

    // 0x18155781e: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6147;

    // 0x181557844: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x6e;
    *(uint8_t*)0x7fff001fedf6 = 0x61;
    *(uint8_t*)0x7fff001fedf5 = 0xbc;
    *(uint8_t*)0x7fff001fedf4 = 0x91;
    *(uint8_t*)0x7fff001fedf3 = 0x43;
    *(uint8_t*)0x7fff001fedf2 = 0x22;
    *(uint8_t*)0x7fff001fedf1 = 0x3b;
    *(uint64_t*)0x7fff001fedf0 = v6197;

    // 0x18155786e: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t360;
    *(uint8_t*)0x7fff001fee0e = t361;
    *(uint8_t*)0x7fff001fee0d = t362;
    *(uint8_t*)0x7fff001fee0c = t363;
    *(uint8_t*)0x7fff001fee0b = t364;
    *(uint8_t*)0x7fff001fee0a = t365;
    *(uint8_t*)0x7fff001fee09 = t366;
    *(uint64_t*)0x7fff001fee08 = v6258;

    // 0x18155788a: cmp rax, rdi
    *(bytes<0>*)<sym> = 0xfffffffffffffe01;

    // 0x18155789a: cmp rdi, rax
    *(bytes<0>*)<sym> = v6300;

    // 0x1815578de: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe01;

    // 0x1815578e5: cmp rcx, rdx
    *(bytes<0>*)<sym> = v6400;

    // 0x18155791a: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = t367;
    *(uint8_t*)0x7fff001fee46 = t368;
    *(uint8_t*)0x7fff001fee45 = t369;
    *(uint8_t*)0x7fff001fee44 = t370;
    *(uint8_t*)0x7fff001fee43 = t371;
    *(uint8_t*)0x7fff001fee42 = t372;
    *(uint8_t*)0x7fff001fee41 = t373;
    *(uint64_t*)0x7fff001fee40 = v6266;

    // 0x18155791e: mov qword ptr [r12 + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t374;
    *(uint8_t*)0x7fff001fee7e = t375;
    *(uint8_t*)0x7fff001fee7d = t376;
    *(uint8_t*)0x7fff001fee7c = t377;
    *(uint8_t*)0x7fff001fee7b = t378;
    *(uint8_t*)0x7fff001fee7a = t379;
    *(uint8_t*)0x7fff001fee79 = t380;
    *(uint64_t*)0x7fff001fee78 = v6537;

    // 0x181557985: mov qword ptr [r12 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t381;
    *(uint8_t*)0x7fff001feebe = t382;
    *(uint8_t*)0x7fff001feebd = t383;
    *(uint8_t*)0x7fff001feebc = t384;
    *(uint8_t*)0x7fff001feebb = t385;
    *(uint8_t*)0x7fff001feeba = t386;
    *(uint8_t*)0x7fff001feeb9 = t387;
    *(uint64_t*)0x7fff001feeb8 = v6653;

    // 0x1815579a9: cmp r15, 0x27
    *(bytes<0>*)<sym> = 0x0;

    // 0x181557a24: mov qword ptr [r12 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t388;
    *(uint8_t*)0x7fff001feec6 = t389;
    *(uint8_t*)0x7fff001feec5 = t390;
    *(uint8_t*)0x7fff001feec4 = t391;
    *(uint8_t*)0x7fff001feec3 = t392;
    *(uint8_t*)0x7fff001feec2 = t393;
    *(uint8_t*)0x7fff001feec1 = t394;
    *(uint64_t*)0x7fff001feec0 = v6873;

    // 0x181557a86: mov qword ptr [r12 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t395;
    *(uint8_t*)0x7fff001fef0e = t396;
    *(uint8_t*)0x7fff001fef0d = t397;
    *(uint8_t*)0x7fff001fef0c = t398;
    *(uint8_t*)0x7fff001fef0b = t399;
    *(uint8_t*)0x7fff001fef0a = t400;
    *(uint8_t*)0x7fff001fef09 = t401;
    *(uint64_t*)0x7fff001fef08 = v7007;

    // 0x181557b22: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t402;
    *(uint8_t*)0x7fff001fef36 = t403;
    *(uint8_t*)0x7fff001fef35 = t404;
    *(uint8_t*)0x7fff001fef34 = t405;
    *(uint8_t*)0x7fff001fef33 = t406;
    *(uint8_t*)0x7fff001fef32 = t407;
    *(uint8_t*)0x7fff001fef31 = t408;
    *(uint64_t*)0x7fff001fef30 = v7175;

    // 0x181557b38: mov qword ptr [r12 + 0xf8], r14
    *(uint8_t*)0x7fff001fef3f = t409;
    *(uint8_t*)0x7fff001fef3e = t410;
    *(uint8_t*)0x7fff001fef3d = t411;
    *(uint8_t*)0x7fff001fef3c = t412;
    *(uint8_t*)0x7fff001fef3b = t413;
    *(uint8_t*)0x7fff001fef3a = t414;
    *(uint8_t*)0x7fff001fef39 = t415;
    *(uint64_t*)0x7fff001fef38 = v7205;

    // 0x181557ba7: mov qword ptr [r12 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t416;
    *(uint8_t*)0x7fff001fef66 = t417;
    *(uint8_t*)0x7fff001fef65 = t418;
    *(uint8_t*)0x7fff001fef64 = t419;
    *(uint8_t*)0x7fff001fef63 = t420;
    *(uint8_t*)0x7fff001fef62 = t421;
    *(uint8_t*)0x7fff001fef61 = t422;
    *(uint64_t*)0x7fff001fef60 = v7335;

    // 0x181557bb8: cmp qword ptr [rbp - 0x30], 0
    *(bytes<0>*)<sym> = v5936;

    // 0x181557bc0: mov edx, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t359;

    // 0x181557bc3: and edx, ecx
    *(bytes<0>*)<sym> = t423;

    // 0x181557bc8: or edx, ecx
    *(bytes<0>*)<sym> = t424;

    // 0x181557bd7: and ecx, esi
    *(bytes<0>*)<sym> = t425;

    // 0x181557be3: mov qword ptr [r12 + 0x138], rcx
    *(uint8_t*)0x7fff001fef7f = t426;
    *(uint8_t*)0x7fff001fef7e = t427;
    *(uint8_t*)0x7fff001fef7d = t428;
    *(uint8_t*)0x7fff001fef7c = t429;
    *(uint8_t*)0x7fff001fef7b = t430;
    *(uint8_t*)0x7fff001fef7a = t431;
    *(uint8_t*)0x7fff001fef79 = t432;
    *(uint64_t*)0x7fff001fef78 = v7436;

    // 0x181557c14: mov qword ptr [r12 + 0x170], rcx
    *(uint64_t*)0x7fff001fefb0 = v7495;

    // 0x181557c60: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v7577;

    // 0x181557ca1: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v7648;

    // 0x181557cba: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v7677;

    // 0x1803a0db4: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xd;
    *(uint64_t*)0x7fff001fee38 = 0x1803a0db9;

    // 0x1803a0dc1: call 0x180199558
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xd;
    *(uint64_t*)0x7fff001feff8 = 0x1803a0dc6;

    // 0x180199558: push r15
    *(uint8_t*)0x7fff001feff7 = t433;
    *(uint8_t*)0x7fff001feff6 = t434;
    *(uint8_t*)0x7fff001feff5 = t435;
    *(uint8_t*)0x7fff001feff4 = t436;
    *(uint8_t*)0x7fff001feff3 = t437;
    *(uint8_t*)0x7fff001feff2 = t438;
    *(uint8_t*)0x7fff001feff1 = t439;
    *(uint64_t*)0x7fff001feff0 = v7883;

    // 0x18019955a: push r14
    *(uint8_t*)0x7fff001fefef = t440;
    *(uint8_t*)0x7fff001fefee = t441;
    *(uint8_t*)0x7fff001fefed = t442;
    *(uint8_t*)0x7fff001fefec = t443;
    *(uint8_t*)0x7fff001fefeb = t444;
    *(uint8_t*)0x7fff001fefea = t445;
    *(uint8_t*)0x7fff001fefe9 = t446;
    *(uint64_t*)0x7fff001fefe8 = v7887;

    // 0x18019955c: push r13
    *(uint8_t*)0x7fff001fefe7 = t447;
    *(uint8_t*)0x7fff001fefe6 = t448;
    *(uint8_t*)0x7fff001fefe5 = t449;
    *(uint8_t*)0x7fff001fefe4 = t450;
    *(uint8_t*)0x7fff001fefe3 = t451;
    *(uint8_t*)0x7fff001fefe2 = t452;
    *(uint8_t*)0x7fff001fefe1 = t453;
    *(uint64_t*)0x7fff001fefe0 = v7907;

    // 0x18019955e: push r12
    *(uint8_t*)0x7fff001fefdf = t454;
    *(uint8_t*)0x7fff001fefde = t455;
    *(uint8_t*)0x7fff001fefdd = t456;
    *(uint8_t*)0x7fff001fefdc = t457;
    *(uint8_t*)0x7fff001fefdb = t458;
    *(uint8_t*)0x7fff001fefda = t459;
    *(uint8_t*)0x7fff001fefd9 = t460;
    *(uint64_t*)0x7fff001fefd8 = v7897;

    // 0x180199560: push rsi
    *(uint8_t*)0x7fff001fefd7 = t461;
    *(uint8_t*)0x7fff001fefd6 = t462;
    *(uint8_t*)0x7fff001fefd5 = t463;
    *(uint8_t*)0x7fff001fefd4 = t464;
    *(uint8_t*)0x7fff001fefd3 = t465;
    *(uint8_t*)0x7fff001fefd2 = t466;
    *(uint8_t*)0x7fff001fefd1 = t467;
    *(uint64_t*)0x7fff001fefd0 = v7903;

    // 0x180199561: push rdi
    *(uint8_t*)0x7fff001fefcf = t468;
    *(uint8_t*)0x7fff001fefce = t469;
    *(uint8_t*)0x7fff001fefcd = t470;
    *(uint8_t*)0x7fff001fefcc = t471;
    *(uint8_t*)0x7fff001fefcb = t472;
    *(uint8_t*)0x7fff001fefca = t473;
    *(uint8_t*)0x7fff001fefc9 = t474;
    *(uint64_t*)0x7fff001fefc8 = v7861;

    // 0x180199562: push rbp
    *(uint8_t*)0x7fff001fefc7 = t475;
    *(uint8_t*)0x7fff001fefc6 = t476;
    *(uint8_t*)0x7fff001fefc5 = t477;
    *(uint8_t*)0x7fff001fefc4 = t478;
    *(uint8_t*)0x7fff001fefc3 = t479;
    *(uint8_t*)0x7fff001fefc2 = t480;
    *(uint8_t*)0x7fff001fefc1 = t481;
    *(uint64_t*)0x7fff001fefc0 = v7917;

    // 0x180199563: push rbx
    *(uint8_t*)0x7fff001fefbf = t482;
    *(uint8_t*)0x7fff001fefbe = t483;
    *(uint8_t*)0x7fff001fefbd = t484;
    *(uint8_t*)0x7fff001fefbc = t485;
    *(uint8_t*)0x7fff001fefbb = t486;
    *(uint8_t*)0x7fff001fefba = t487;
    *(uint8_t*)0x7fff001fefb9 = t488;
    *(uint64_t*)0x7fff001fefb8 = v7895;

    // 0x180199568: mov qword ptr [rsp + 0x30], rdx
    *(uint8_t*)0x7fff001fefb7 = t489;
    *(uint8_t*)0x7fff001fefb6 = t490;
    *(uint8_t*)0x7fff001fefb5 = t491;
    *(uint8_t*)0x7fff001fefb4 = t492;
    *(uint8_t*)0x7fff001fefb3 = t493;
    *(uint8_t*)0x7fff001fefb2 = t494;
    *(uint8_t*)0x7fff001fefb1 = t495;
    *(uint64_t*)0x7fff001fefb0 = v7877;

    // 0x18019962d: mov qword ptr [rsp + 0x20], r8
    *(uint8_t*)0x7fff001fefa7 = t496;
    *(uint8_t*)0x7fff001fefa6 = t497;
    *(uint8_t*)0x7fff001fefa5 = t498;
    *(uint8_t*)0x7fff001fefa4 = t499;
    *(uint8_t*)0x7fff001fefa3 = t500;
    *(uint8_t*)0x7fff001fefa2 = t501;
    *(uint8_t*)0x7fff001fefa1 = t502;
    *(uint64_t*)0x7fff001fefa0 = v8187;

    // 0x180199638: call rax
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x1;
    *(uint8_t*)0x7fff001fef7b = 0x80;
    *(uint8_t*)0x7fff001fef7a = 0x19;
    *(uint8_t*)0x7fff001fef79 = 0x96;
    *(uint64_t*)0x7fff001fef78 = 0x18019963a;

    // 0xba55b3fbcac2fe6e: add byte ptr [rax], al
    *(uint8_t*)0xba55b3fbcac2fe6e = t503;
    *(uint8_t*)0xba55b3fbcac2fe6e = t503;

    // 0xba55b3fbcac2fe70: add byte ptr [rax], al
    *(uint8_t*)0xba55b3fbcac2fe6e = t504;
    *(uint8_t*)0xba55b3fbcac2fe6e = t504;

    // 0xba55b3fbcac2fe72: add byte ptr [rax], al
    *(uint8_t*)0xba55b3fbcac2fe6e = t505;
    *(uint8_t*)0xba55b3fbcac2fe6e = t505;

    // 0xba55b3fbcac2fe74: add byte ptr [rax], al
    *(uint8_t*)0xba55b3fbcac2fe6e = t506;
    *(uint8_t*)0xba55b3fbcac2fe6e = t506;

    // 0xba55b3fbcac2fe76: add byte ptr [rax], al
    *(uint8_t*)0xba55b3fbcac2fe6e = t507;
    *(uint8_t*)0xba55b3fbcac2fe6e = t507;

    // 0xba55b3fbcac2fe78: add byte ptr [rax], al
    *(uint8_t*)0xba55b3fbcac2fe6e = t508;
    *(uint8_t*)0xba55b3fbcac2fe6e = t508;

    // 0xba55b3fbcac2fe7a: add byte ptr [rax], al
    *(uint8_t*)0xba55b3fbcac2fe6e = t509;
    *(uint8_t*)0xba55b3fbcac2fe6e = t509;

    // 0xba55b3fbcac2fe7c: add byte ptr [rax], al
    *(uint8_t*)0xba55b3fbcac2fe6e = t510;
    *(uint8_t*)0xba55b3fbcac2fe6e = t510;

    // 0xba55b3fbcac2fe7e: add byte ptr [rax], al
    *(uint8_t*)0xba55b3fbcac2fe6e = t511;
    *(uint8_t*)0xba55b3fbcac2fe6e = t511;

    // 0xba55b3fbcac2fe80: add byte ptr [rax], al
    *(uint8_t*)0xba55b3fbcac2fe6e = t512;
    *(uint8_t*)0xba55b3fbcac2fe6e = t512;

    // 0xba55b3fbcac2fe82: add byte ptr [rax], al
    *(uint8_t*)0xba55b3fbcac2fe6e = t513;
    *(uint8_t*)0xba55b3fbcac2fe6e = t513;

    // 0xba55b3fbcac2fe84: add byte ptr [rax], al
    *(uint8_t*)0xba55b3fbcac2fe6e = t514;
    *(uint8_t*)0xba55b3fbcac2fe6e = t514;

    // 0xba55b3fbcac2fe86: add byte ptr [rax], al
    *(uint8_t*)0xba55b3fbcac2fe6e = t515;
    *(uint8_t*)0xba55b3fbcac2fe6e = t515;

    // 0xba55b3fbcac2fe88: add byte ptr [rax], al
    *(uint8_t*)0xba55b3fbcac2fe6e = t516;
    *(uint8_t*)0xba55b3fbcac2fe6e = t516;

    // 0xba55b3fbcac2fe8a: add byte ptr [rax], al
    *(uint8_t*)0xba55b3fbcac2fe6e = t517;
    *(uint8_t*)0xba55b3fbcac2fe6e = t517;

    // 0xba55b3fbcac2fe8c: add byte ptr [rax], al
    *(uint8_t*)0xba55b3fbcac2fe6e = t518;
    *(uint8_t*)0xba55b3fbcac2fe6e = t518;

    // 0xba55b3fbcac2fe8e: add byte ptr [rax], al
    *(uint8_t*)0xba55b3fbcac2fe6e = t519;
    *(uint8_t*)0xba55b3fbcac2fe6e = t519;

    // 0xba55b3fbcac2fe90: add byte ptr [rax], al
    *(uint8_t*)0xba55b3fbcac2fe6e = t520;
    *(uint8_t*)0xba55b3fbcac2fe6e = t520;

    // 0xba55b3fbcac2fe92: add byte ptr [rax], al
    *(uint8_t*)0xba55b3fbcac2fe6e = t521;
    *(uint8_t*)0xba55b3fbcac2fe6e = t521;

    // 0xba55b3fbcac2fe94: add byte ptr [rax], al
    *(uint8_t*)0xba55b3fbcac2fe6e = t522;
    *(uint8_t*)0xba55b3fbcac2fe6e = t522;

    // 0xba55b3fbcac2fe96: add byte ptr [rax], al
    *(uint8_t*)0xba55b3fbcac2fe6e = t523;
    *(uint8_t*)0xba55b3fbcac2fe6e = t523;

    // 0xba55b3fbcac2fe98: add byte ptr [rax], al
    *(uint8_t*)0xba55b3fbcac2fe6e = t524;
    *(uint8_t*)0xba55b3fbcac2fe6e = t524;

    // 0xba55b3fbcac2fe9a: add byte ptr [rax], al
    *(uint8_t*)0xba55b3fbcac2fe6e = t525;
    *(uint8_t*)0xba55b3fbcac2fe6e = t525;

    // 0xba55b3fbcac2fe9c: add byte ptr [rax], al
    *(uint8_t*)0xba55b3fbcac2fe6e = t526;
    *(uint8_t*)0xba55b3fbcac2fe6e = t526;

    // 0xba55b3fbcac2fe9e: add byte ptr [rax], al
    *(uint8_t*)0xba55b3fbcac2fe6e = t527;
    *(uint8_t*)0xba55b3fbcac2fe6e = t527;

    // 0xba55b3fbcac2fea0: add byte ptr [rax], al
    *(uint8_t*)0xba55b3fbcac2fe6e = t528;
    *(uint8_t*)0xba55b3fbcac2fe6e = t528;

    // 0xba55b3fbcac2fea2: add byte ptr [rax], al
    *(uint8_t*)0xba55b3fbcac2fe6e = t529;
    *(uint8_t*)0xba55b3fbcac2fe6e = t529;

    // 0xba55b3fbcac2fea4: add byte ptr [rax], al
    *(uint8_t*)0xba55b3fbcac2fe6e = t530;
    *(uint8_t*)0xba55b3fbcac2fe6e = t530;

    // 0xba55b3fbcac2fea6: add byte ptr [rax], al
    *(uint8_t*)0xba55b3fbcac2fe6e = t531;
    *(uint8_t*)0xba55b3fbcac2fe6e = t531;

    // 0xba55b3fbcac2fea8: add byte ptr [rax], al
    *(uint8_t*)0xba55b3fbcac2fe6e = t532;
    *(uint8_t*)0xba55b3fbcac2fe6e = t532;

    // 0xba55b3fbcac2feaa: add byte ptr [rax], al
    *(uint8_t*)0xba55b3fbcac2fe6e = t533;
    *(uint8_t*)0xba55b3fbcac2fe6e = t533;

    // 0xba55b3fbcac2feac: add byte ptr [rax], al
    *(uint8_t*)0xba55b3fbcac2fe6e = t534;
    *(uint8_t*)0xba55b3fbcac2fe6e = t534;

    // 0xba55b3fbcac2feae: add byte ptr [rax], al
    *(uint8_t*)0xba55b3fbcac2fe6e = t535;
    *(uint8_t*)0xba55b3fbcac2fe6e = t535;

    // 0xba55b3fbcac2feb0: add byte ptr [rax], al
    *(uint8_t*)0xba55b3fbcac2fe6e = t536;
    *(uint8_t*)0xba55b3fbcac2fe6e = t536;

    // 0xba55b3fbcac2feb2: add byte ptr [rax], al
    *(uint8_t*)0xba55b3fbcac2fe6e = t537;
    *(uint8_t*)0xba55b3fbcac2fe6e = t537;

    // 0xba55b3fbcac2feb4: add byte ptr [rax], al
    *(uint8_t*)0xba55b3fbcac2fe6e = t538;
    *(uint8_t*)0xba55b3fbcac2fe6e = t538;

    // 0xba55b3fbcac2feb6: add byte ptr [rax], al
    *(uint8_t*)0xba55b3fbcac2fe6e = t539;
    *(uint8_t*)0xba55b3fbcac2fe6e = t539;

    // 0xba55b3fbcac2feb8: add byte ptr [rax], al
    *(uint8_t*)0xba55b3fbcac2fe6e = t540;
    *(uint8_t*)0xba55b3fbcac2fe6e = t540;

    // 0xba55b3fbcac2feba: add byte ptr [rax], al
    *(uint8_t*)0xba55b3fbcac2fe6e = t541;
    *(uint8_t*)0xba55b3fbcac2fe6e = t541;

    // 0xba55b3fbcac2febc: add byte ptr [rax], al
    *(uint8_t*)0xba55b3fbcac2fe6e = t542;
    *(uint8_t*)0xba55b3fbcac2fe6e = t542;

    // 0xba55b3fbcac2febe: add byte ptr [rax], al
    *(uint8_t*)0xba55b3fbcac2fe6e = t543;
    *(uint8_t*)0xba55b3fbcac2fe6e = t543;

    // 0xba55b3fbcac2fec0: add byte ptr [rax], al
    *(uint8_t*)0xba55b3fbcac2fe6e = t544;
    *(uint8_t*)0xba55b3fbcac2fe6e = t544;

    // 0xba55b3fbcac2fec2: add byte ptr [rax], al
    *(uint8_t*)0xba55b3fbcac2fe6e = t545;
    *(uint8_t*)0xba55b3fbcac2fe6e = t545;
```
