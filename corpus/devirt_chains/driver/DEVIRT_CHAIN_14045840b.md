# Devirtualized pseudocode — chain driver_14045840b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14045840b` |
| seed | `0x669f485a319df708` |
| insns_emulated | `3812` |
| expected_insns | `1117` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xaaa598fe38f353e0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1063 |
| raw mem_writes | 6495 |
| stmts after lifting | 2442 |
| constant-only writes before fold | 1311 |
| constant-only writes after fold  | 1311 |
| byte-stores coalesced | 122 |
| stmts killed by DCE | 663 |
| CSE duplicate RHS avoided | 61 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.32 |

## Final register state (meta.final_regs)

```
   rax = 0xaaa598fe38f33f90
   rcx = 0x8a90725684e69f39
   rdx = 0xf31b8b4d98a82b2a
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xaaa598fe38f353e2
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3055)
    t2 = (v2818 - v3069)
    t3 = concat(v3100, v3101, v3102, v3103, v3173, v3174, v3175, v3176)
    t4 = (v3398 - v3396)
    t5 = (v3408 + v3400)
    t6 = (v3429 - v3437)
    t7 = (v3449 + v3441)
    t8 = (v3437 + v3396)
    t9 = (v3467 + v3459)
   t10 = (v3485 ^ v3483)
   t11 = (v3487 * v3483)
   t12 = (v3498 >> 0x3c)
   t13 = (v3507 >> 0x20)
   t14 = (v3509 >> (zext<64>(extract<7:0>(v3500)) & 0x3f))
   t15 = (v3477 + v3479)
   t16 = (v3516 ^ v3494)
   t17 = (v3542 * v3483)
   t18 = (v3555 ^ v3553)
   t19 = (v3557 * v3553)
   t20 = (v3568 >> 0x3c)
   t21 = (v3577 >> 0x20)
   t22 = (v3579 >> (zext<64>(extract<7:0>(v3570)) & 0x3f))
   t23 = (v3586 ^ v3564)
   t24 = (v3604 ^ v3602)
   t25 = (v3606 * v3602)
   t26 = (v3617 >> 0x3c)
   t27 = (v3626 >> 0x20)
   t28 = (v3628 >> (zext<64>(extract<7:0>(v3619)) & 0x3f))
   t29 = (v3600 * v3553)
   t30 = (v3635 ^ v3613)
   t31 = (v3646 * v3602)
   t32 = (v3653 ^ v3549)
   t33 = (v3666 ^ v3664)
   t34 = (v3668 * v3664)
   t35 = (v3679 >> 0x3c)
   t36 = (v3688 >> 0x20)
   t37 = (v3690 >> (zext<64>(extract<7:0>(v3681)) & 0x3f))
   t38 = (v3704 ^ v3657)
   t39 = (v3697 ^ v3675)
   t40 = (v3713 * v3664)
   t41 = (v3720 ^ v3549)
   t42 = (v3731 ^ v3724)
   t43 = (v3642 ^ v3549)
   t44 = (v3758 + v3740)
   t45 = (v3733 | v3706)
   t46 = concat(0x0, ((v3780 == 1) ? 0x1 : 0x0))
   t47 = (v2988 ^ v3784)
   t48 = (v3786 * v3784)
   t49 = (v3797 >> 0x3c)
   t50 = (v3806 >> 0x20)
   t51 = (v3808 >> (zext<64>(extract<7:0>(v3799)) & 0x3f))
   t52 = (v3815 ^ v3793)
   t53 = (v3822 * v3784)
   t54 = (v3829 ^ v3549)
   t55 = concat(0x0, ((v3855 == 1) ? 0x1 : 0x0))
   t56 = (v3863 ^ v3861)
   t57 = (v3865 * v3861)
   t58 = (v3876 >> 0x3c)
   t59 = (v3885 >> 0x20)
   t60 = (v3887 >> (zext<64>(extract<7:0>(v3878)) & 0x3f))
   t61 = zext<?>(v3901)
   t62 = (v3894 ^ v3872)
   t63 = (v3922 * v3861)
   t64 = (v3935 ^ v3933)
   t65 = (v3937 * v3933)
   t66 = (v3948 >> 0x3c)
   t67 = (v3957 >> 0x20)
   t68 = (v3959 >> (zext<64>(extract<7:0>(v3950)) & 0x3f))
   t69 = (v3966 ^ v3944)
   t70 = (v3973 * v3933)
   t71 = (v3929 ^ v3980)
   t72 = (v3993 ^ v3991)
   t73 = (v3995 * v3991)
   t74 = (v4006 >> 0x3c)
   t75 = (v4015 >> 0x20)
   t76 = (v4017 >> (zext<64>(extract<7:0>(v4008)) & 0x3f))
   t77 = (v4031 ^ v3984)
   t78 = (v4024 ^ v4002)
   t79 = (v4040 * v3991)
   t80 = (v4047 ^ v3980)
   t81 = (v4058 ^ v4051)
   t82 = (v3760 * v3909)
   t83 = (v4084 - v4067)
   t84 = (v4060 | v4033)
   t85 = concat(0x0, ((v4116 == 1) ? 0x1 : 0x0))
   t86 = concat(0x0, (((v4116 == 1) ? 0x1 : 0x0) & 0x1))
   t87 = (v4129 ^ v4127)
   t88 = (v4131 * v4127)
   t89 = (v4142 >> 0x3c)
   t90 = (v4151 >> 0x20)
   t91 = (v4153 >> (zext<64>(extract<7:0>(v4144)) & 0x3f))
   t92 = (v4160 ^ v4138)
   t93 = (v4167 * v4127)
   t94 = (v4174 ^ v3980)
   t95 = concat(0x0, ((v4193 == 1) ? 0x1 : 0x0))
   t96 = zext<?>(v4200)
   t97 = zext<?>(v4203)
   t98 = (v3383 ^ v4224)
   t99 = (v4226 * v4224)
  t100 = (v4237 >> 0x3c)
  t101 = (v4246 >> 0x20)
  t102 = (v4248 >> (zext<64>(extract<7:0>(v4239)) & 0x3f))
  t103 = (v4255 ^ v4233)
  t104 = (v4262 * v4224)
  t105 = (v4269 ^ v3980)
  t106 = (v4107 + v4067)
  t107 = (v4299 - v4291)
  t108 = (v4309 + v4301)
  t109 = (v4311 * v4211)
  t110 = (v4361 + v4291)
  t111 = (v4529 - v4365)
  t112 = (v4704 - v4365)
  t113 = (v4711 - v4552)
  t114 = (v4727 + v4719)
  t115 = (v4946 + v4365)
  t116 = (v4956 - v4948)
  t117 = (v5162 - v4365)
  t118 = (v5164 - v4552)
  t119 = (v5180 - v4979)
  t120 = (v5196 + v5188)
  t121 = (v4948 + v2792)
  t122 = (v5206 + v4979)
  t123 = (v5222 + v5214)
  t124 = (v5268 - v5275)
  t125 = (v5285 + v5277)
  t126 = (v5295 + v5275)
  t127 = (v5307 - v5299)
  t128 = (v5317 | v4204)
  t129 = (v5309 * v5335)
  t130 = (v5353 + v5299)
  t131 = (v6294 - v6307)
  t132 = (v6303 - v6307)
  t133 = (v6307 + v6319)
  t134 = (v6323 - v6319)
  t135 = (v6417 - v6419)
  t136 = (v6410 | v4204)
  t137 = (v6421 * v6429)
  t138 = (v6474 - v6419)
  t139 = (v6440 + v6419)
  t140 = (v6493 - v6440)
  t141 = (v6517 - v6501)
  t142 = (v6501 + v6511)
  t143 = (v6521 - v6511)
  t144 = (v6545 + v6537)
  t145 = (v6578 * v6580)
  t146 = (v6611 - v6609)
  t147 = (v6613 * v6429)
  t148 = (v6621 + v6609)
  t149 = (v7262 - v7275)
  t150 = (v7271 - v7275)
  t151 = (v7275 + v7285)
  t152 = (v7289 - v7285)
  t153 = (v7358 - v2944)
  t154 = (v7360 - v6444)
  t155 = (v7378 + v7376)
  t156 = (v7436 ^ v7444)
  t157 = (v7453 - v7446)
  t158 = (v7463 + v7446)
  t159 = (v7475 - v7467)
  t160 = (v7477 * v5335)
  t161 = (v7485 + v7467)
  t162 = zext<?>(v7508)
  t163 = zext<?>(v7513)
  t164 = zext<?>(v7523)
  t165 = zext<?>(v7526)
  t166 = zext<?>(v7534)
  t167 = zext<?>(v7543)
  t168 = zext<?>(v7552)
  t169 = zext<?>(v7560)
  t170 = zext<?>(v7569)
  t171 = zext<?>(v7572)
  t172 = zext<?>(v7581)
  t173 = (v7589 >> 0x15)
  t174 = zext<?>(v7598)
  t175 = zext<?>(v7601)
  t176 = (v7609 >> 0x14)
  t177 = zext<?>(v7618)
  t178 = concat(0x0, (((~(v7635) & ~(v7639)) == 1) ? 0x1 : 0x0))
  t179 = zext<?>(v7668)
  t180 = zext<?>(v7679)
  t181 = zext<?>(v7688)
  t182 = (v7689 << 0x15)
  t183 = (v7582 | v7699)
  t184 = zext<?>(v7715)
  t185 = (v7723 >> 0x2a)
  t186 = zext<?>(v7732)
  t187 = zext<?>(v7735)
  t188 = (v7743 >> 0x29)
  t189 = zext<?>(v7752)
  t190 = zext<?>(v7760)
  t191 = zext<?>(v7768)
  t192 = zext<?>(v7776)
  t193 = concat(0x0, ((v7797 == 1) ? 0x1 : 0x0))
  t194 = zext<?>(v7801)
  t195 = zext<?>(v7804)
  t196 = concat(0x0, (((~(v7821) & ~(v7825)) == 1) ? 0x1 : 0x0))
  t197 = zext<?>(v7829)
  t198 = zext<?>(v7845)
  t199 = (v7706 & v7854)
  t200 = zext<?>(v7865)
  t201 = zext<?>(v7874)
  t202 = (v7875 << 0x2a)
  t203 = (v7856 | v7885)
  t204 = (v7899 >> 0x3f)
  t205 = (v7444 >> 0x3e)
  t206 = zext<?>(v7915)
  t207 = concat(extract<63:8>(v7916), (extract<7:0>(v7915) ^ v5265))
  t208 = zext<?>(v7932)
  t209 = zext<?>(v7940)
  t210 = concat(0x1fff, (((~(v7950) & ~(v7954)) == 1) ? 0x1 : 0x0))
  t211 = concat(0x1fff, ((((~(v7950) & ~(v7954)) == 1) ? 0x1 : 0x0) ^ (extract<7:0>(v7915) ^ v5265)))
  t212 = concat(0x0, (((v7797 == 1) ? 0x1 : 0x0) & (((~(v7635) & ~(v7639)) == 1) ? 0x1 : 0x0)))
  t213 = concat(0x0, ((((~(v7821) & ~(v7825)) == 1) ? 0x1 : 0x0) | (((v7797 == 1) ? 0x1 : 0x0) & (((~(v7635) & ~(v7639)) == 1) ? 0x1 : 0x0))))
  t214 = zext<?>(v7979)
  t215 = zext<?>(v7988)
  t216 = concat(0x0, ((v8002 == 1) ? 0x1 : 0x0))
  t217 = concat(0x0, (((v8002 == 1) ? 0x1 : 0x0) & ((((~(v7821) & ~(v7825)) == 1) ? 0x1 : 0x0) | (((v7797 == 1) ? 0x1 : 0x0) & (((~(v7635) & ~(v7639)) == 1) ? 0x1 : 0x0)))))
  t218 = concat(0x0, (((~(v8015) & ~(v8019)) == 1) ? 0x1 : 0x0))
  t219 = concat(0x0, ((((~(v8015) & ~(v8019)) == 1) ? 0x1 : 0x0) | (((v8002 == 1) ? 0x1 : 0x0) & ((((~(v7821) & ~(v7825)) == 1) ? 0x1 : 0x0) | (((v7797 == 1) ? 0x1 : 0x0) & (((~(v7635) & ~(v7639)) == 1) ? 0x1 : 0x0))))))
  t220 = concat(0x0, (((((~(v8015) & ~(v8019)) == 1) ? 0x1 : 0x0) | (((v8002 == 1) ? 0x1 : 0x0) & ((((~(v7821) & ~(v7825)) == 1) ? 0x1 : 0x0) | (((v7797 == 1) ? 0x1 : 0x0) & (((~(v7635) & ~(v7639)) == 1) ? 0x1 : 0x0))))) ^ ((((~(v7950) & ~(v7954)) == 1) ? 0x1 : 0x0) ^ (extract<7:0>(v7915) ^ v5265))))
  t221 = zext<?>(v8140)
  t222 = (v8141 << 0x3f)
  t223 = ((extract<0:0>((v7892 >> 0x3f)) == 0) ? v7892 : (v7892 & (v7892 - 0x8000000000000000)))
  t224 = (v8151 | v8143)
  t225 = (v8160 * v8153)
  t226 = (v8153 - v8166)
  t227 = (v8162 - v8166)
  t228 = (v8166 + v8178)
  t229 = (v8182 - v8178)
  t230 = (v8233 - v8231)
  t231 = (v8243 + v8235)
  t232 = (v8245 * v8253)
  t233 = (v8255 + v8231)
  t234 = (v8267 - v8259)
  t235 = (v8283 - v8259)
  t236 = (v8285 - v8279)
  t237 = (v8303 + v8301)
  t238 = (v8259 + v2792)
  t239 = (v8313 + v8279)
  t240 = (v8329 + v8321)
  t241 = (v8362 * v8364)
  t242 = (v8370 + v8366)
  t243 = (v8364 * v8384)
  t244 = (v8366 - v8380)
  t245 = (v8384 + v8390)
  t246 = (v8398 * v8253)
  t247 = (v8390 - v8406)
  t248 = (v8418 + v8410)
  t249 = (v8410 - v8428)
  t250 = (v8440 + v8432)
  t251 = (v8462 + v8454)
  t252 = (v8454 - v8472)
  t253 = (v8484 + v8476)
  t254 = (v8386 + v3003)
  t255 = (v8498 + v8380)
  t256 = (v8506 + v8406)
  t257 = (v8514 + v8428)
  t258 = (v8530 + v8472)
  t259 = (v8554 + v8546)
  t260 = (v8556 + v8021)
  t261 = (v8738 * v8736)
  t262 = (v8744 >> 0x20)
  t263 = (v8753 >> 0x3c)
  t264 = (v8746 >> (zext<64>(extract<7:0>(v8755)) & 0x3f))
  t265 = (v8762 ^ v8740)
  t266 = (v8771 * v8736)
  t267 = (v8778 ^ v8654)
  t268 = (v8734 << 0x1a)
  t269 = (v8789 | v8628)
  t270 = (v8816 * v8782)
  t271 = (v8822 ^ v8654)
  t272 = (v8824 ^ v8818)
  t273 = (v8782 * v8769)
  t274 = (v8842 - v8838)
  t275 = extract<63:56>(v2048)
  t276 = extract<55:48>(v2048)
  t277 = extract<47:40>(v2048)
  t278 = extract<39:32>(v2048)
  t279 = extract<31:24>(v2048)
  t280 = extract<23:16>(v2048)
  t281 = extract<15:8>(v2048)
  t282 = extract<63:56>(v2050)
  t283 = extract<55:48>(v2050)
  t284 = extract<47:40>(v2050)
  t285 = extract<39:32>(v2050)
  t286 = extract<31:24>(v2050)
  t287 = extract<23:16>(v2050)
  t288 = extract<15:8>(v2050)
  t289 = extract<63:56>(v2054)
  t290 = extract<55:48>(v2054)
  t291 = extract<47:40>(v2054)
  t292 = extract<39:32>(v2054)
  t293 = extract<31:24>(v2054)
  t294 = extract<23:16>(v2054)
  t295 = extract<15:8>(v2054)
  t296 = extract<63:56>(v2058)
  t297 = extract<55:48>(v2058)
  t298 = extract<47:40>(v2058)
  t299 = extract<39:32>(v2058)
  t300 = extract<31:24>(v2058)
  t301 = extract<23:16>(v2058)
  t302 = extract<15:8>(v2058)
  t303 = extract<63:56>(v2056)
  t304 = extract<55:48>(v2056)
  t305 = extract<47:40>(v2056)
  t306 = extract<39:32>(v2056)
  t307 = extract<31:24>(v2056)
  t308 = extract<23:16>(v2056)
  t309 = extract<15:8>(v2056)
  t310 = extract<63:56>(v2051)
  t311 = extract<55:48>(v2051)
  t312 = extract<47:40>(v2051)
  t313 = extract<39:32>(v2051)
  t314 = extract<31:24>(v2051)
  t315 = extract<23:16>(v2051)
  t316 = extract<15:8>(v2051)
  t317 = extract<63:56>(v2053)
  t318 = extract<55:48>(v2053)
  t319 = extract<47:40>(v2053)
  t320 = extract<39:32>(v2053)
  t321 = extract<31:24>(v2053)
  t322 = extract<23:16>(v2053)
  t323 = extract<15:8>(v2053)
  t324 = extract<63:56>(v2055)
  t325 = extract<55:48>(v2055)
  t326 = extract<47:40>(v2055)
  t327 = extract<39:32>(v2055)
  t328 = extract<31:24>(v2055)
  t329 = extract<23:16>(v2055)
  t330 = extract<15:8>(v2055)
  t331 = extract<63:56>(v2057)
  t332 = extract<55:48>(v2057)
  t333 = extract<47:40>(v2057)
  t334 = extract<39:32>(v2057)
  t335 = extract<31:24>(v2057)
  t336 = extract<23:16>(v2057)
  t337 = extract<15:8>(v2057)
  t338 = extract<63:56>(v2403)
  t339 = extract<55:48>(v2403)
  t340 = extract<47:40>(v2403)
  t341 = extract<39:32>(v2403)
  t342 = extract<31:24>(v2403)
  t343 = extract<23:16>(v2403)
  t344 = extract<15:8>(v2403)
  t345 = extract<63:56>(v2059)
  t346 = extract<55:48>(v2059)
  t347 = extract<47:40>(v2059)
  t348 = extract<39:32>(v2059)
  t349 = extract<31:24>(v2059)
  t350 = extract<23:16>(v2059)
  t351 = extract<15:8>(v2059)
  t352 = extract<63:56>(v2049)
  t353 = extract<55:48>(v2049)
  t354 = extract<47:40>(v2049)
  t355 = extract<39:32>(v2049)
  t356 = extract<31:24>(v2049)
  t357 = extract<23:16>(v2049)
  t358 = extract<15:8>(v2049)
  t359 = extract<63:56>(v2869)
  t360 = extract<55:48>(v2869)
  t361 = extract<47:40>(v2869)
  t362 = extract<39:32>(v2869)
  t363 = extract<31:24>(v2869)
  t364 = extract<23:16>(v2869)
  t365 = extract<15:8>(v2869)
  t366 = extract<63:56>(v2962)
  t367 = extract<55:48>(v2962)
  t368 = extract<47:40>(v2962)
  t369 = extract<39:32>(v2962)
  t370 = extract<31:24>(v2962)
  t371 = extract<23:16>(v2962)
  t372 = extract<15:8>(v2962)
  t373 = extract<63:56>(v2990)
  t374 = extract<55:48>(v2990)
  t375 = extract<47:40>(v2990)
  t376 = extract<39:32>(v2990)
  t377 = extract<31:24>(v2990)
  t378 = extract<23:16>(v2990)
  t379 = extract<15:8>(v2990)
  t380 = extract<63:56>(v3016)
  t381 = extract<55:48>(v3016)
  t382 = extract<47:40>(v3016)
  t383 = extract<39:32>(v3016)
  t384 = extract<31:24>(v3016)
  t385 = extract<23:16>(v3016)
  t386 = extract<15:8>(v3016)
  t387 = extract<63:56>(v3042)
  t388 = extract<55:48>(v3042)
  t389 = extract<47:40>(v3042)
  t390 = extract<39:32>(v3042)
  t391 = extract<31:24>(v3042)
  t392 = extract<23:16>(v3042)
  t393 = extract<15:8>(v3042)
  t394 = extract<31:0>(v2057)
  t395 = extract<63:56>(v3056)
  t396 = extract<55:48>(v3056)
  t397 = extract<47:40>(v3056)
  t398 = extract<39:32>(v3056)
  t399 = extract<63:56>(v3071)
  t400 = extract<55:48>(v3071)
  t401 = extract<47:40>(v3071)
  t402 = extract<39:32>(v3071)
  t403 = extract<31:24>(v3071)
  t404 = extract<23:16>(v3071)
  t405 = extract<15:8>(v3071)
  t406 = extract<63:56>(v3084)
  t407 = extract<55:48>(v3084)
  t408 = extract<47:40>(v3084)
  t409 = extract<39:32>(v3084)
  t410 = extract<31:24>(v3084)
  t411 = extract<23:16>(v3084)
  t412 = extract<15:8>(v3084)
  t413 = extract<63:56>(v3069)
  t414 = extract<55:48>(v3069)
  t415 = extract<47:40>(v3069)
  t416 = extract<39:32>(v3069)
  t417 = extract<31:24>(v3069)
  t418 = extract<23:16>(v3069)
  t419 = extract<15:8>(v3069)
  t420 = extract<63:56>(v3523)
  t421 = extract<55:48>(v3523)
  t422 = extract<47:40>(v3523)
  t423 = extract<39:32>(v3523)
  t424 = extract<31:24>(v3523)
  t425 = extract<23:16>(v3523)
  t426 = extract<15:8>(v3523)
  t427 = extract<63:56>(v3740)
  t428 = extract<55:48>(v3740)
  t429 = extract<47:40>(v3740)
  t430 = extract<39:32>(v3740)
  t431 = extract<31:24>(v3740)
  t432 = extract<23:16>(v3740)
  t433 = extract<15:8>(v3740)
  t434 = (v3833 - v3840)
  t435 = (extract<31:0>(v3859) & extract<31:0>(v3782))
  t436 = extract<63:56>(v3902)
  t437 = extract<55:48>(v3902)
  t438 = extract<47:40>(v3902)
  t439 = extract<39:32>(v3902)
  t440 = extract<31:24>(v3901)
  t441 = extract<23:16>(v3901)
  t442 = extract<15:8>(v3901)
  t443 = (v4178 - v4185)
  t444 = (((v4116 == 1) ? 0x1 : 0x0) & 0x1)
  t445 = zext<?>(v4199)
  t446 = (extract<31:0>(v4197) & v4200)
  t447 = extract<63:56>(v4204)
  t448 = extract<55:48>(v4204)
  t449 = extract<47:40>(v4204)
  t450 = extract<39:32>(v4204)
  t451 = extract<31:24>(v4203)
  t452 = extract<23:16>(v4203)
  t453 = extract<15:8>(v4203)
  t454 = extract<63:56>(v4273)
  t455 = extract<55:48>(v4273)
  t456 = extract<47:40>(v4273)
  t457 = extract<39:32>(v4273)
  t458 = extract<31:24>(v4273)
  t459 = extract<23:16>(v4273)
  t460 = extract<15:8>(v4273)
  t461 = extract<63:56>(v5236)
  t462 = extract<55:48>(v5236)
  t463 = extract<47:40>(v5236)
  t464 = extract<39:32>(v5236)
  t465 = extract<31:24>(v5236)
  t466 = extract<23:16>(v5236)
  t467 = extract<15:8>(v5236)
  t468 = extract<63:56>(v5335)
  t469 = extract<55:48>(v5335)
  t470 = extract<47:40>(v5335)
  t471 = extract<39:32>(v5335)
  t472 = extract<31:24>(v5335)
  t473 = extract<23:16>(v5335)
  t474 = extract<15:8>(v5335)
  t475 = extract<63:56>(v5357)
  t476 = extract<55:48>(v5357)
  t477 = extract<47:40>(v5357)
  t478 = extract<39:32>(v5357)
  t479 = extract<31:24>(v5357)
  t480 = extract<23:16>(v5357)
  t481 = extract<15:8>(v5357)
  t482 = extract<63:56>(v6353)
  t483 = extract<55:48>(v6353)
  t484 = extract<47:40>(v6353)
  t485 = extract<39:32>(v6353)
  t486 = extract<31:24>(v6353)
  t487 = extract<23:16>(v6353)
  t488 = extract<15:8>(v6353)
  t489 = extract<63:56>(v6559)
  t490 = extract<55:48>(v6559)
  t491 = extract<47:40>(v6559)
  t492 = extract<39:32>(v6559)
  t493 = extract<31:24>(v6559)
  t494 = extract<23:16>(v6559)
  t495 = extract<15:8>(v6559)
  t496 = extract<63:56>(v6590)
  t497 = extract<55:48>(v6590)
  t498 = extract<47:40>(v6590)
  t499 = extract<39:32>(v6590)
  t500 = extract<31:24>(v6590)
  t501 = extract<23:16>(v6590)
  t502 = extract<15:8>(v6590)
  t503 = extract<63:56>(v6654)
  t504 = extract<55:48>(v6654)
  t505 = extract<47:40>(v6654)
  t506 = extract<39:32>(v6654)
  t507 = extract<31:24>(v6654)
  t508 = extract<23:16>(v6654)
  t509 = extract<15:8>(v6654)
  t510 = extract<63:56>(v7489)
  t511 = extract<55:48>(v7489)
  t512 = extract<47:40>(v7489)
  t513 = extract<39:32>(v7489)
  t514 = extract<31:24>(v7489)
  t515 = extract<23:16>(v7489)
  t516 = extract<15:8>(v7489)
  t517 = extract<31:0>(v7444)
  t518 = (v7508 & 0x1fffff)
  t519 = (v7523 & 0x82b2a)
  t520 = (v7526 + v7526)
  t521 = (0x82b2a + extract<31:0>(v7444))
  t522 = (v7543 & 0x1fffff)
  t523 = -(v7534)
  t524 = extract<31:0>((v7444 + v7561))
  t525 = (v7569 + 0x82b2a)
  t526 = (v7572 & 0x1fffff)
  t527 = extract<31:0>(v7591)
  t528 = (v7598 & 0x1fffff)
  t529 = (extract<31:0>(v7611) & 0x14d98a)
  t530 = (v7581 - v7552)
  t531 = extract<63:56>(v7647)
  t532 = extract<55:48>(v7647)
  t533 = extract<47:40>(v7647)
  t534 = extract<39:32>(v7647)
  t535 = extract<31:24>(v7647)
  t536 = extract<23:16>(v7647)
  t537 = extract<15:8>(v7647)
  t538 = (v7552 - v7513)
  t539 = ((extract<31:0>(v7591) + 0x1a6cc5) + zext<?>(v7662))
  t540 = (v7668 - v7618)
  t541 = (v7679 - extract<31:0>(v7641))
  t542 = (v7688 & 0x1fffff)
  t543 = extract<31:0>(v7725)
  t544 = (v7732 & 0x1fffff)
  t545 = (extract<31:0>(v7745) & 0x198dc5)
  t546 = (v7668 & 0x1fffff)
  t547 = (v7618 | extract<31:0>(v7641))
  t548 = -(v7768)
  t549 = (v7776 & 0x1fffff)
  t550 = extract<31:0>(v7799)
  t551 = (v7801 & extract<31:0>(v7641))
  t552 = (v7715 - v7760)
  t553 = (v7804 | extract<31:0>(v7827))
  t554 = (v7760 - v7601)
  t555 = ((extract<31:0>(v7725) + 0x1cc6e2) + zext<?>(v7839))
  t556 = (v7845 - v7752)
  t557 = (v7865 - v7829)
  t558 = (extract<31:0>(v7908) ^ extract<31:0>(v7901))
  t559 = (v7874 & 0x1fffff)
  t560 = (v7845 & 0x1fffff)
  t561 = (v7735 - v7940)
  t562 = (v7829 + v7752)
  t563 = -(v7979)
  t564 = (v7988 & 0x1fffff)
  t565 = (v7932 - v7940)
  t566 = extract<63:56>(v8021)
  t567 = extract<55:48>(v8021)
  t568 = extract<47:40>(v8021)
  t569 = extract<39:32>(v8021)
  t570 = extract<31:24>(v8021)
  t571 = extract<23:16>(v8021)
  t572 = extract<15:8>(v8021)
  t573 = extract<63:56>(v8036)
  t574 = extract<55:48>(v8036)
  t575 = extract<47:40>(v8036)
  t576 = extract<39:32>(v8036)
  t577 = extract<31:24>(v8036)
  t578 = extract<23:16>(v8036)
  t579 = extract<15:8>(v8036)
  t580 = extract<63:56>(v8049)
  t581 = extract<55:48>(v8049)
  t582 = extract<47:40>(v8049)
  t583 = extract<39:32>(v8049)
  t584 = extract<31:24>(v8049)
  t585 = extract<23:16>(v8049)
  t586 = extract<15:8>(v8049)
  t587 = extract<63:56>(v8062)
  t588 = extract<55:48>(v8062)
  t589 = extract<47:40>(v8062)
  t590 = extract<39:32>(v8062)
  t591 = extract<31:24>(v8062)
  t592 = extract<23:16>(v8062)
  t593 = extract<15:8>(v8062)
  t594 = extract<63:56>(v7319)
  t595 = extract<55:48>(v7319)
  t596 = extract<47:40>(v7319)
  t597 = extract<39:32>(v7319)
  t598 = extract<31:24>(v7319)
  t599 = extract<23:16>(v7319)
  t600 = extract<15:8>(v7319)
  t601 = (((((~(v8015) & ~(v8019)) == 1) ? 0x1 : 0x0) | (((v8002 == 1) ? 0x1 : 0x0) & ((((~(v7821) & ~(v7825)) == 1) ? 0x1 : 0x0) | (((v7797 == 1) ? 0x1 : 0x0) & (((~(v7635) & ~(v7639)) == 1) ? 0x1 : 0x0))))) ^ ((((~(v7950) & ~(v7954)) == 1) ? 0x1 : 0x0) ^ (extract<7:0>(v7915) ^ v5265)))
  t602 = zext<?>(v8139)
  t603 = extract<63:56>(v8212)
  t604 = extract<55:48>(v8212)
  t605 = extract<47:40>(v8212)
  t606 = extract<39:32>(v8212)
  t607 = extract<31:24>(v8212)
  t608 = extract<23:16>(v8212)
  t609 = extract<15:8>(v8212)
  t610 = extract<63:56>(v8343)
  t611 = extract<55:48>(v8343)
  t612 = extract<47:40>(v8343)
  t613 = extract<39:32>(v8343)
  t614 = extract<31:24>(v8343)
  t615 = extract<23:16>(v8343)
  t616 = extract<15:8>(v8343)
  t617 = extract<63:56>(v8610)
  t618 = extract<55:48>(v8610)
  t619 = extract<47:40>(v8610)
  t620 = extract<39:32>(v8610)
  t621 = extract<31:24>(v8610)
  t622 = extract<23:16>(v8610)
  t623 = extract<15:8>(v8610)
  t624 = extract<63:56>(v8618)
  t625 = extract<55:48>(v8618)
  t626 = extract<47:40>(v8618)
  t627 = extract<39:32>(v8618)
  t628 = extract<31:24>(v8618)
  t629 = extract<23:16>(v8618)
  t630 = extract<15:8>(v8618)
  t631 = extract<63:56>(v8650)
  t632 = extract<55:48>(v8650)
  t633 = extract<47:40>(v8650)
  t634 = extract<39:32>(v8650)
  t635 = extract<31:24>(v8650)
  t636 = extract<23:16>(v8650)
  t637 = extract<15:8>(v8650)
  t638 = extract<63:56>(v8796)
  t639 = extract<55:48>(v8796)
  t640 = extract<47:40>(v8796)
  t641 = extract<39:32>(v8796)
  t642 = extract<31:24>(v8796)
  t643 = extract<23:16>(v8796)
  t644 = extract<15:8>(v8796)
  t645 = extract<7:0>(v8844)
  t646 = (0x2 * extract<7:0>(v8844))
  t647 = (0x3 * extract<7:0>(v8844))
  t648 = (0x4 * extract<7:0>(v8844))
  t649 = (0x5 * extract<7:0>(v8844))
  t650 = (0x6 * extract<7:0>(v8844))
  t651 = (0x7 * extract<7:0>(v8844))
  t652 = (0x8 * extract<7:0>(v8844))
  t653 = (0x9 * extract<7:0>(v8844))
  t654 = (0xa * extract<7:0>(v8844))
  t655 = (0xb * extract<7:0>(v8844))
  t656 = (0xc * extract<7:0>(v8844))
  t657 = (0xd * extract<7:0>(v8844))
  t658 = (0xe * extract<7:0>(v8844))
  t659 = (0xf * extract<7:0>(v8844))
  t660 = (0x10 * extract<7:0>(v8844))
  t661 = (0x11 * extract<7:0>(v8844))
  t662 = (0x12 * extract<7:0>(v8844))
  t663 = (0x13 * extract<7:0>(v8844))
  t664 = (0x14 * extract<7:0>(v8844))
  t665 = (0x15 * extract<7:0>(v8844))
  t666 = (0x16 * extract<7:0>(v8844))
  t667 = (0x17 * extract<7:0>(v8844))
  t668 = (0x18 * extract<7:0>(v8844))
  t669 = (0x19 * extract<7:0>(v8844))
  t670 = (0x1a * extract<7:0>(v8844))
  t671 = (0x1b * extract<7:0>(v8844))
  t672 = (0x1c * extract<7:0>(v8844))
  t673 = (0x1d * extract<7:0>(v8844))
  t674 = (0x1e * extract<7:0>(v8844))
  t675 = (0x1f * extract<7:0>(v8844))
  t676 = (0x20 * extract<7:0>(v8844))
  t677 = (0x21 * extract<7:0>(v8844))
  t678 = (0x22 * extract<7:0>(v8844))
  t679 = (0x23 * extract<7:0>(v8844))
  t680 = (0x24 * extract<7:0>(v8844))
  t681 = (0x25 * extract<7:0>(v8844))
  t682 = (0x26 * extract<7:0>(v8844))
  t683 = (0x27 * extract<7:0>(v8844))
  t684 = (0x28 * extract<7:0>(v8844))
  t685 = (0x29 * extract<7:0>(v8844))
  t686 = (0x2a * extract<7:0>(v8844))
  t687 = (0x2b * extract<7:0>(v8844))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14114bc7a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1422c16f2: mov rbp, rsp
    rbp = v2770;

    // 0x1422c16fc: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1422c1707: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x1422c170f: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x1422c172b: mov rax, rbx
    rax = v2818;

    // 0x1422c1731: mov rdx, rax
    rdx = v2822;

    // 0x1422c1758: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x1422c178c: mov r9, r11
    r9 = v2918;

    // 0x1422c178f: or r9, r15
    r9 = v2867;

    // 0x1422c1792: imul r8, r9
    r8 = v2842;

    // 0x1422c1796: mov r13, r10
    r13 = v2805;

    // 0x1422c179f: mov r8, qword ptr [r12 + 0x30]
    r8 = v2050;

    // 0x1422c17b4: mov r8, qword ptr [r12 + 0x50]
    r8 = v2054;

    // 0x1422c17b9: mov r11, qword ptr [r12 + 0x88]
    r11 = v2058;

    // 0x1422c17c5: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x1422c17d4: mov r11, qword ptr [r12 + 0xe8]
    r11 = v2051;

    // 0x1422c17e0: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x1422c17ec: mov r11, qword ptr [r12 + 0x100]
    r11 = v2055;

    // 0x1422c17fb: mov ecx, dword ptr [r12 + 0x120]
    rcx = t1;

    // 0x1422c1807: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x1422c180f: mov r11, qword ptr [r12 + 0x158]
    r11 = v2059;

    // 0x1422c181e: mov r11, qword ptr [r12 + 0x170]
    r11 = v2049;

    // 0x1422c1848: mov r10, rax
    r10 = v2822;

    // 0x1422c185b: imul r11, r9
    r11 = v3131;

    // 0x1422c187a: sub rbx, rdx
    rbx = t2;

    // 0x1422c1884: imul rbx, r9
    rbx = v3179;

    // 0x1422c18b2: imul r10, rsi
    r10 = v3230;

    // 0x1422c18bc: mov r11, r10
    r11 = v3242;

    // 0x1422c18cc: imul rdi, r15
    rdi = v3262;

    // 0x1422c18d0: mov r12, r15
    r12 = v2867;

    // 0x1422c191c: imul r10, rax
    r10 = v3336;

    // 0x1422c192a: mov rdi, qword ptr [rbx + rdx]
    rdi = t3;

    // 0x1422c193b: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3003;

    // 0x1422c1946: mov r10, rdi
    r10 = v3383;

    // 0x1422c1949: sub r10, r9
    r10 = t4;

    // 0x1422c1956: add r11, r10
    r11 = t5;

    // 0x1422c1966: mov rdx, r14
    rdx = v2807;

    // 0x1422c196c: imul r11, rsi
    r11 = v3410;

    // 0x1422c1970: sub r10, r11
    r10 = t6;

    // 0x1422c197d: add rbx, r10
    rbx = t7;

    // 0x1422c1980: add r11, r9
    r11 = t8;

    // 0x1422c198d: add rcx, r11
    rcx = t9;

    // 0x1422c1990: mov r14, rcx
    r14 = v3469;

    // 0x1422c1993: imul rbx, rax
    rbx = v3451;

    // 0x1422c19a1: mov r11, r8
    r11 = v2988;

    // 0x1422c19a4: xor r11, r9
    r11 = t10;

    // 0x1422c19a7: imul r11, r9
    r11 = t11;

    // 0x1422c19ab: mov rcx, r11
    rcx = v3494;

    // 0x1422c19ae: shr rcx, 0x3c
    rcx = t12;

    // 0x1422c19b2: mov r10, r11
    r10 = v3494;

    // 0x1422c19b5: shr r10, 0x20
    r10 = t13;

    // 0x1422c19b9: shr r10, cl
    r10 = t14;

    // 0x1422c19bc: add r14, rbx
    r14 = t15;

    // 0x1422c19c6: xor r10, r11
    r10 = t16;

    // 0x1422c19c9: imul r10, r9
    r10 = t17;

    // 0x1422c19d7: mov r11, r8
    r11 = v2988;

    // 0x1422c19da: xor r11, r9
    r11 = t18;

    // 0x1422c19dd: imul r11, r9
    r11 = t19;

    // 0x1422c19e1: mov rcx, r11
    rcx = v3564;

    // 0x1422c19e4: shr rcx, 0x3c
    rcx = t20;

    // 0x1422c19e8: mov rbx, r11
    rbx = v3564;

    // 0x1422c19eb: shr rbx, 0x20
    rbx = t21;

    // 0x1422c19ef: shr rbx, cl
    rbx = t22;

    // 0x1422c19f2: xor rbx, r11
    rbx = t23;

    // 0x1422c19f5: mov r13, rbx
    r13 = v3593;

    // 0x1422c1a02: mov r14, r8
    r14 = v2988;

    // 0x1422c1a05: xor r14, rbx
    r14 = t24;

    // 0x1422c1a08: imul r14, rbx
    r14 = t25;

    // 0x1422c1a0c: mov rcx, r14
    rcx = v3613;

    // 0x1422c1a0f: shr rcx, 0x3c
    rcx = t26;

    // 0x1422c1a13: mov r11, r14
    r11 = v3613;

    // 0x1422c1a16: shr r11, 0x20
    r11 = t27;

    // 0x1422c1a1a: shr r11, cl
    r11 = t28;

    // 0x1422c1a1d: imul r13, r9
    r13 = t29;

    // 0x1422c1a21: xor r11, r14
    r11 = t30;

    // 0x1422c1a24: imul r11, rbx
    r11 = t31;

    // 0x1422c1a28: xor r11, r10
    r11 = t32;

    // 0x1422c1a35: mov rbx, r8
    rbx = v2988;

    // 0x1422c1a38: xor rbx, r9
    rbx = t33;

    // 0x1422c1a3b: imul rbx, r9
    rbx = t34;

    // 0x1422c1a3f: mov rcx, rbx
    rcx = v3675;

    // 0x1422c1a42: shr rcx, 0x3c
    rcx = t35;

    // 0x1422c1a46: mov r14, rbx
    r14 = v3675;

    // 0x1422c1a49: shr r14, 0x20
    r14 = t36;

    // 0x1422c1a4d: shr r14, cl
    r14 = t37;

    // 0x1422c1a5a: xor rcx, r11
    rcx = t38;

    // 0x1422c1a5d: xor r14, rbx
    r14 = t39;

    // 0x1422c1a60: imul r14, r9
    r14 = t40;

    // 0x1422c1a64: xor r14, r10
    r14 = t41;

    // 0x1422c1a71: xor r11, r14
    r11 = t42;

    // 0x1422c1a74: xor r13, r10
    r13 = t43;

    // 0x1422c1a88: add r9, r13
    r9 = t44;

    // 0x1422c1a8d: or r11, rcx
    r11 = t45;

    // 0x1422c1a90: sete bl
    rbx = t46;

    // 0x1422c1a9d: xor r8, r11
    r8 = t47;

    // 0x1422c1aa0: imul r8, r11
    r8 = t48;

    // 0x1422c1aa4: mov rcx, r8
    rcx = v3793;

    // 0x1422c1aa7: shr rcx, 0x3c
    rcx = t49;

    // 0x1422c1aab: mov r14, r8
    r14 = v3793;

    // 0x1422c1aae: shr r14, 0x20
    r14 = t50;

    // 0x1422c1ab2: shr r14, cl
    r14 = t51;

    // 0x1422c1ab5: xor r14, r8
    r14 = t52;

    // 0x1422c1ab8: imul r14, r11
    r14 = t53;

    // 0x1422c1abc: xor r14, r10
    r14 = t54;

    // 0x1422c1acf: sete r8b
    r8 = t55;

    // 0x1422c1ad3: mov r14, r8
    r14 = v3857;

    // 0x1422c1ae0: mov r11, rdi
    r11 = v3383;

    // 0x1422c1ae3: xor r11, r8
    r11 = t56;

    // 0x1422c1ae6: imul r11, r8
    r11 = t57;

    // 0x1422c1aea: mov rcx, r11
    rcx = v3872;

    // 0x1422c1aed: shr rcx, 0x3c
    rcx = t58;

    // 0x1422c1af1: mov r10, r11
    r10 = v3872;

    // 0x1422c1af4: shr r10, 0x20
    r10 = t59;

    // 0x1422c1af8: shr r10, cl
    r10 = t60;

    // 0x1422c1afb: and r14d, ebx
    r14 = t61;

    // 0x1422c1afe: mov r13, r14
    r13 = v3902;

    // 0x1422c1b08: xor r10, r11
    r10 = t62;

    // 0x1422c1b0b: imul r10, r8
    r10 = t63;

    // 0x1422c1b19: mov rbx, rdi
    rbx = v3383;

    // 0x1422c1b1c: xor rbx, r11
    rbx = t64;

    // 0x1422c1b1f: imul rbx, r11
    rbx = t65;

    // 0x1422c1b23: mov rcx, rbx
    rcx = v3944;

    // 0x1422c1b26: shr rcx, 0x3c
    rcx = t66;

    // 0x1422c1b2a: mov r8, rbx
    r8 = v3944;

    // 0x1422c1b2d: shr r8, 0x20
    r8 = t67;

    // 0x1422c1b31: shr r8, cl
    r8 = t68;

    // 0x1422c1b34: xor r8, rbx
    r8 = t69;

    // 0x1422c1b37: imul r8, r11
    r8 = t70;

    // 0x1422c1b3b: xor r10, r8
    r10 = t71;

    // 0x1422c1b48: mov rbx, rdi
    rbx = v3383;

    // 0x1422c1b4b: xor rbx, r11
    rbx = t72;

    // 0x1422c1b4e: imul rbx, r11
    rbx = t73;

    // 0x1422c1b52: mov rcx, rbx
    rcx = v4002;

    // 0x1422c1b55: shr rcx, 0x3c
    rcx = t74;

    // 0x1422c1b59: mov r14, rbx
    r14 = v4002;

    // 0x1422c1b5c: shr r14, 0x20
    r14 = t75;

    // 0x1422c1b60: shr r14, cl
    r14 = t76;

    // 0x1422c1b6d: xor rcx, r10
    rcx = t77;

    // 0x1422c1b70: xor r14, rbx
    r14 = t78;

    // 0x1422c1b73: imul r14, r11
    r14 = t79;

    // 0x1422c1b77: xor r14, r8
    r14 = t80;

    // 0x1422c1b84: xor r11, r14
    r11 = t81;

    // 0x1422c1b87: imul r9, r13
    r9 = t82;

    // 0x1422c1b8b: mov r14, rsi
    r14 = v2899;

    // 0x1422c1b91: mov r13, rdx
    r13 = v3427;

    // 0x1422c1ba1: sub r10, r9
    r10 = t83;

    // 0x1422c1bae: imul r10, rsi
    r10 = v4086;

    // 0x1422c1bb2: or r11, rcx
    r11 = t84;

    // 0x1422c1bb5: sete bl
    rbx = t85;

    // 0x1422c1bb8: and bl, r14b
    rbx = t86;

    // 0x1422c1bc5: mov r11, rdi
    r11 = v3383;

    // 0x1422c1bc8: xor r11, rsi
    r11 = t87;

    // 0x1422c1bcb: imul r11, rsi
    r11 = t88;

    // 0x1422c1bcf: mov rcx, r11
    rcx = v4138;

    // 0x1422c1bd2: shr rcx, 0x3c
    rcx = t89;

    // 0x1422c1bd6: mov r14, r11
    r14 = v4138;

    // 0x1422c1bd9: shr r14, 0x20
    r14 = t90;

    // 0x1422c1bdd: shr r14, cl
    r14 = t91;

    // 0x1422c1be0: xor r14, r11
    r14 = t92;

    // 0x1422c1be3: imul r14, rsi
    r14 = t93;

    // 0x1422c1be7: xor r14, r8
    r14 = t94;

    // 0x1422c1bfc: sete sil
    rsi = t95;

    // 0x1422c1c00: movzx ecx, bl
    rcx = t96;

    // 0x1422c1c03: and esi, ecx
    rsi = t97;

    // 0x1422c1c05: mov r11, rsi
    r11 = v4204;

    // 0x1422c1c19: xor rdi, rsi
    rdi = t98;

    // 0x1422c1c1c: imul rdi, rsi
    rdi = t99;

    // 0x1422c1c20: mov rcx, rdi
    rcx = v4233;

    // 0x1422c1c23: shr rcx, 0x3c
    rcx = t100;

    // 0x1422c1c27: mov rbx, rdi
    rbx = v4233;

    // 0x1422c1c2a: shr rbx, 0x20
    rbx = t101;

    // 0x1422c1c2e: shr rbx, cl
    rbx = t102;

    // 0x1422c1c31: xor rbx, rdi
    rbx = t103;

    // 0x1422c1c34: imul rbx, rsi
    rbx = t104;

    // 0x1422c1c38: xor rbx, r8
    rbx = t105;

    // 0x1422c1c42: add r10, r9
    r10 = t106;

    // 0x1422c1c45: mov rcx, rbx
    rcx = v4273;

    // 0x1422c1c48: sub rcx, r10
    rcx = t107;

    // 0x1422c1c55: add rsi, rcx
    rsi = t108;

    // 0x1422c1c62: mov r15, qword ptr [rbp - 0x80]
    r15 = v3029;

    // 0x1422c1c66: mov r9, r15
    r9 = v4321;

    // 0x1422c1c69: xor r9, r8
    r9 = v4319;

    // 0x1422c1c70: mov rcx, r9
    rcx = v4332;

    // 0x1422c1c77: mov rdi, r9
    rdi = v4332;

    // 0x1422c1c81: imul rsi, r11
    rsi = t109;

    // 0x1422c1c85: add rsi, r10
    rsi = t110;

    // 0x1422c1c99: mov r10, r15
    r10 = v4321;

    // 0x1422c1c9c: xor r10, r9
    r10 = v4384;

    // 0x1422c1ca3: mov rcx, r10
    rcx = v4395;

    // 0x1422c1caa: mov r8, r10
    r8 = v4395;

    // 0x1422c1cc8: mov r10, r15
    r10 = v4321;

    // 0x1422c1ccb: xor r10, r9
    r10 = v4442;

    // 0x1422c1cd2: mov rcx, r10
    rcx = v4453;

    // 0x1422c1cd9: mov r11, r10
    r11 = v4453;

    // 0x1422c1d07: mov r10, r12
    r10 = v3274;

    // 0x1422c1d1a: sub rdi, rsi
    rdi = t111;

    // 0x1422c1d27: imul rdi, rdx
    rdi = v4531;

    // 0x1422c1d3e: mov r9, r15
    r9 = v4321;

    // 0x1422c1d41: xor r9, rdx
    r9 = v4572;

    // 0x1422c1d48: mov rcx, r9
    rcx = v4583;

    // 0x1422c1d4f: mov r10, r9
    r10 = v4583;

    // 0x1422c1d8a: mov r9, r15
    r9 = v4321;

    // 0x1422c1d8d: xor r9, rdx
    r9 = v4653;

    // 0x1422c1d94: mov rcx, r9
    rcx = v4664;

    // 0x1422c1d9b: mov r10, r9
    r10 = v4664;

    // 0x1422c1daf: sub r10, rsi
    r10 = t112;

    // 0x1422c1db2: sub r10, rdi
    r10 = t113;

    // 0x1422c1dbf: add rdx, r10
    rdx = t114;

    // 0x1422c1dcc: mov r10, r15
    r10 = v4321;

    // 0x1422c1dcf: xor r10, r9
    r10 = v4737;

    // 0x1422c1dd6: mov rcx, r10
    rcx = v4748;

    // 0x1422c1ddd: mov r8, r10
    r8 = v4748;

    // 0x1422c1df4: mov rbx, r15
    rbx = v4321;

    // 0x1422c1df7: xor rbx, r11
    rbx = v4784;

    // 0x1422c1dfe: mov rcx, rbx
    rcx = v4795;

    // 0x1422c1e05: mov r10, rbx
    r10 = v4795;

    // 0x1422c1e27: mov r11, r15
    r11 = v4321;

    // 0x1422c1e2a: xor r11, r9
    r11 = v4846;

    // 0x1422c1e31: mov rcx, r11
    rcx = v4857;

    // 0x1422c1e38: mov rbx, r11
    rbx = v4857;

    // 0x1422c1e76: lea r9, [rdi + rdx]
    r9 = v4552;

    // 0x1422c1e7a: add r9, rsi
    r9 = t115;

    // 0x1422c1e87: sub r10, r9
    r10 = t116;

    // 0x1422c1e91: imul r10, rbx
    r10 = v4958;

    // 0x1422c1ea7: mov r11, r15
    r11 = v4321;

    // 0x1422c1eaa: xor r11, rax
    r11 = v4999;

    // 0x1422c1eb1: mov rcx, r11
    rcx = v5010;

    // 0x1422c1eb8: mov r14, r11
    r14 = v5010;

    // 0x1422c1ee6: mov r14, rcx
    r14 = v5073;

    // 0x1422c1ef7: mov r11, r15
    r11 = v4321;

    // 0x1422c1efa: xor r11, rax
    r11 = v5093;

    // 0x1422c1f01: mov rcx, r11
    rcx = v5104;

    // 0x1422c1f08: mov rbx, r11
    rbx = v5104;

    // 0x1422c1f23: mov rax, rbx
    rax = v5144;

    // 0x1422c1f26: sub rax, rsi
    rax = t117;

    // 0x1422c1f29: sub rax, rdi
    rax = t118;

    // 0x1422c1f2c: sub rax, rdx
    rax = v5172;

    // 0x1422c1f2f: sub rax, r10
    rax = t119;

    // 0x1422c1f3c: add rcx, rax
    rcx = t120;

    // 0x1422c1f3f: add r9, qword ptr [rbp - 0xd0]
    r9 = t121;

    // 0x1422c1f46: add r9, r10
    r9 = t122;

    // 0x1422c1f53: add rax, r9
    rax = t123;

    // 0x1422c1f5a: add rax, rcx
    rax = v5224;

    // 0x1422c1f75: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3069;

    // 0x1422c1f7c: sub rax, rdx
    rax = t124;

    // 0x1422c1f89: add rcx, rax
    rcx = t125;

    // 0x1422c1f8c: imul rcx, qword ptr [rbp - 0x90]
    rcx = v5287;

    // 0x1422c1f94: add rcx, rdx
    rcx = t126;

    // 0x1422c1f97: mov rax, qword ptr [rbp - 0x10]
    rax = v2869;

    // 0x1422c1f9b: sub rax, rcx
    rax = t127;

    // 0x1422c1f9e: or r12, qword ptr [rbp - 0xb8]
    r12 = v4539;

    // 0x1422c1fa9: or r12, qword ptr [rbp - 0x88]
    r12 = t128;

    // 0x1422c1fb7: imul rax, r12
    rax = t129;

    // 0x1422c1fbb: add rax, rcx
    rax = t130;

    // 0x1422c1fc7: mov r8, r15
    r8 = v4321;

    // 0x1422c1fcd: mov rdx, r15
    rdx = v4321;

    // 0x1422c1fde: mov rax, rsi
    rax = v5403;

    // 0x1422c1fec: mov r9, r15
    r9 = v5416;

    // 0x1422c2001: add r9, rcx
    r9 = v5429;

    // 0x1422c2004: mov rcx, r9
    rcx = v5444;

    // 0x1422c2007: add r9, rax
    r9 = v5409;

    // 0x1422c205d: mov rax, r9
    rax = v5454;

    // 0x1422c2064: mov r10, rax
    r10 = v5585;

    // 0x1422c206b: mov rax, r9
    rax = v5454;

    // 0x1422c20f3: mov r8, qword ptr [rbp - 0x80]
    r8 = v3029;

    // 0x1422c2125: mov rsi, rdi
    rsi = v5503;

    // 0x1422c212e: mov r8, qword ptr [rbp - 0xe0]
    r8 = v5485;

    // 0x1422c221b: btr r12, 0x3f
    r12 = v6095;

    // 0x1422c2220: or r12, rax
    r12 = v6283;

    // 0x1422c2237: mov rax, qword ptr [rbp - 0x10]
    rax = v5357;

    // 0x1422c223b: sub r12, rax
    r12 = t131;

    // 0x1422c223e: mov r9, qword ptr [rbp - 0x78]
    r9 = v4966;

    // 0x1422c2242: imul r12, r9
    r12 = v6309;

    // 0x1422c2246: sub rcx, rax
    rcx = t132;

    // 0x1422c2249: add rax, r12
    rax = t133;

    // 0x1422c224c: sub rcx, r12
    rcx = t134;

    // 0x1422c224f: mov r10, qword ptr [rbp - 0x60]
    r10 = v5073;

    // 0x1422c2257: add rcx, rax
    rcx = v6331;

    // 0x1422c225e: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4075;

    // 0x1422c2270: or rax, qword ptr [rbp - 0x48]
    rax = v2918;

    // 0x1422c2274: or rax, qword ptr [rbp - 0x30]
    rax = v5317;

    // 0x1422c2278: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2962;

    // 0x1422c227c: mov r8, qword ptr [rbp - 0x38]
    r8 = v3056;

    // 0x1422c2280: sub rdx, r8
    rdx = t135;

    // 0x1422c2283: or rax, qword ptr [rbp - 0x88]
    rax = t136;

    // 0x1422c228a: imul rdx, rax
    rdx = t137;

    // 0x1422c228e: mov rsi, rdx
    rsi = v6436;

    // 0x1422c22ac: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v2944;

    // 0x1422c22bd: sub rcx, r8
    rcx = t138;

    // 0x1422c22c0: lea rdx, [rsi + r8]
    rdx = t139;

    // 0x1422c22c4: sub rcx, rsi
    rcx = t140;

    // 0x1422c22c7: imul rcx, r9
    rcx = v6503;

    // 0x1422c22d9: sub rsi, rdx
    rsi = t141;

    // 0x1422c22dc: add rdx, rcx
    rdx = t142;

    // 0x1422c22df: sub rsi, rcx
    rsi = t143;

    // 0x1422c22ec: add rcx, rsi
    rcx = t144;

    // 0x1422c22f3: add rcx, rdx
    rcx = v6529;

    // 0x1422c2304: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2990;

    // 0x1422c2308: imul rdx, rcx
    rdx = t145;

    // 0x1422c2310: add rdx, rcx
    rdx = v6580;

    // 0x1422c2317: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3042;

    // 0x1422c231e: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3016;

    // 0x1422c2322: sub rdx, rcx
    rdx = t146;

    // 0x1422c2325: imul rdx, rax
    rdx = t147;

    // 0x1422c233b: add rsi, rdi
    rsi = v6464;

    // 0x1422c2342: add rdx, rcx
    rdx = t148;

    // 0x1422c2349: mov rax, qword ptr [rbp - 0x58]
    rax = v5585;

    // 0x1422c2356: mov rcx, qword ptr [rbp - 0x68]
    rcx = v5618;

    // 0x1422c2377: mov rax, qword ptr [rbp - 0x100]
    rax = v5539;

    // 0x1422c2380: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v5454;

    // 0x1422c23ab: mov r9, qword ptr [rbp - 0xf0]
    r9 = v5576;

    // 0x1422c2439: mov rsi, rbx
    rsi = v7030;

    // 0x1422c244d: or r8, rsi
    r8 = v7049;

    // 0x1422c2479: mov r14, qword ptr [rbp - 0x68]
    r14 = v6695;

    // 0x1422c24c1: btr r8, 0x3f
    r8 = v7056;

    // 0x1422c24c6: or r8, rax
    r8 = v7260;

    // 0x1422c24d7: mov rax, qword ptr [rbp - 0x18]
    rax = v6654;

    // 0x1422c24db: sub r8, rax
    r8 = t149;

    // 0x1422c24de: imul r8, qword ptr [rbp - 0x78]
    r8 = v7277;

    // 0x1422c24e3: sub r11, rax
    r11 = t150;

    // 0x1422c24e6: add rax, r8
    rax = t151;

    // 0x1422c24e9: sub r11, r8
    r11 = t152;

    // 0x1422c24ec: mov rdx, qword ptr [rbp - 0x60]
    rdx = v5073;

    // 0x1422c24f4: add r11, rax
    r11 = v7297;

    // 0x1422c2501: mov rax, qword ptr [rbp - 0x80]
    rax = v3029;

    // 0x1422c250d: add rsi, rax
    rsi = v7329;

    // 0x1422c2514: mov rax, qword ptr [rbp - 0xb0]
    rax = v3069;

    // 0x1422c251b: sub rax, qword ptr [rbp - 0xc0]
    rax = t153;

    // 0x1422c2522: sub rax, qword ptr [rbp - 0x30]
    rax = t154;

    // 0x1422c2526: mov rcx, rax
    rcx = v7368;

    // 0x1422c2533: add rax, rcx
    rax = t155;

    // 0x1422c2536: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6383;

    // 0x1422c2543: or rbx, rdx
    rbx = v7313;

    // 0x1422c254a: add rbx, qword ptr [rbp - 0x40]
    rbx = v6474;

    // 0x1422c2569: mov r10, qword ptr [rbp - 0x158]
    r10 = v3071;

    // 0x1422c2570: xor rcx, r10
    rcx = t156;

    // 0x1422c2573: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3042;

    // 0x1422c257a: sub rdx, rcx
    rdx = t157;

    // 0x1422c257d: imul rdx, qword ptr [rbp - 0x90]
    rdx = v7455;

    // 0x1422c2585: add rdx, rcx
    rdx = t158;

    // 0x1422c2588: mov rax, qword ptr [rbp - 0x98]
    rax = v3084;

    // 0x1422c258f: sub rax, rdx
    rax = t159;

    // 0x1422c2592: imul rax, qword ptr [rbp - 0x108]
    rax = t160;

    // 0x1422c259a: add rax, rdx
    rax = t161;

    // 0x1422c25a4: mov eax, r10d
    rax = t162;

    // 0x1422c25ac: and eax, esi
    rax = t163;

    // 0x1422c25b3: mov ecx, r10d
    rcx = t164;

    // 0x1422c25b6: and ecx, edx
    rcx = t165;

    // 0x1422c25b8: add ecx, ecx
    rcx = t166;

    // 0x1422c25ba: add edx, r10d
    rdx = t167;

    // 0x1422c25bd: and edx, esi
    rdx = t168;

    // 0x1422c25bf: neg ecx
    rcx = t169;

    // 0x1422c25c1: lea edi, [r10 + rcx]
    rdi = t170;

    // 0x1422c25c5: add edi, 0x82b2a
    rdi = t171;

    // 0x1422c25cb: and edi, esi
    rdi = t172;

    // 0x1422c25cd: mov rcx, r10
    rcx = v7444;

    // 0x1422c25d0: shr rcx, 0x15
    rcx = t173;

    // 0x1422c25d4: mov r14d, ecx
    r14 = t174;

    // 0x1422c25d7: and r14d, esi
    r14 = t175;

    // 0x1422c25da: mov r15, r10
    r15 = v7444;

    // 0x1422c25dd: shr r15, 0x14
    r15 = t176;

    // 0x1422c25e1: and r15d, 0x14d98a
    r15 = t177;

    // 0x1422c25ed: seta r8b
    r8 = t178;

    // 0x1422c25fb: mov rsi, qword ptr [rbp - 0x148]
    rsi = v3364;

    // 0x1422c2602: mov r12, qword ptr [rbp - 0x140]
    r12 = v3523;

    // 0x1422c260f: adc ecx, 0x1a6cc5
    rcx = t179;

    // 0x1422c2615: mov eax, ecx
    rax = t179;

    // 0x1422c2617: sub eax, r15d
    rax = t180;

    // 0x1422c261a: sub eax, r8d
    rax = t181;

    // 0x1422c261d: mov edx, eax
    rdx = t181;

    // 0x1422c261f: shl rax, 0x15
    rax = t182;

    // 0x1422c2623: or rdi, rax
    rdi = t183;

    // 0x1422c262b: and edx, eax
    rdx = t184;

    // 0x1422c262d: mov r9, r10
    r9 = v7444;

    // 0x1422c2630: shr r9, 0x2a
    r9 = t185;

    // 0x1422c2634: mov r13d, r9d
    r13 = t186;

    // 0x1422c2637: and r13d, eax
    r13 = t187;

    // 0x1422c263a: mov rsi, r10
    rsi = v7444;

    // 0x1422c263d: shr rsi, 0x29
    rsi = t188;

    // 0x1422c2641: and esi, 0x198dc5
    rsi = t189;

    // 0x1422c2647: and ecx, eax
    rcx = t190;

    // 0x1422c2649: or r15d, r8d
    r15 = t191;

    // 0x1422c264c: neg r15d
    r15 = t192;

    // 0x1422c2658: sete al
    rax = t193;

    // 0x1422c265b: mov r12d, eax
    r12 = t194;

    // 0x1422c265e: and r12d, r8d
    r12 = t195;

    // 0x1422c2666: seta r15b
    r15 = t196;

    // 0x1422c266a: or r12d, r15d
    r12 = t197;

    // 0x1422c2670: adc r9d, 0x1cc6e2
    r9 = t198;

    // 0x1422c2681: and rdi, rcx
    rdi = t199;

    // 0x1422c2684: mov edx, r9d
    rdx = t198;

    // 0x1422c2687: sub edx, esi
    rdx = t200;

    // 0x1422c2689: sub edx, r12d
    rdx = t201;

    // 0x1422c268c: mov ecx, edx
    rcx = t201;

    // 0x1422c268e: shl rdx, 0x2a
    rdx = t202;

    // 0x1422c2692: or rdi, rdx
    rdi = t203;

    // 0x1422c2695: mov rdx, r10
    rdx = v7444;

    // 0x1422c2698: shr rdx, 0x3f
    rdx = t204;

    // 0x1422c269c: shr r10, 0x3e
    r10 = t205;

    // 0x1422c26a0: xor r10d, edx
    r10 = t206;

    // 0x1422c26a3: xor r10b, byte ptr [rbp - 0x70]
    r10 = t207;

    // 0x1422c26ac: and ecx, edx
    rcx = t208;

    // 0x1422c26ae: and r9d, edx
    r9 = t209;

    // 0x1422c26b4: seta dl
    rdx = t210;

    // 0x1422c26b7: xor dl, r10b
    rdx = t211;

    // 0x1422c26ba: and al, r8b
    rax = t212;

    // 0x1422c26bd: or r15b, al
    r15 = t213;

    // 0x1422c26c0: add r12d, esi
    r12 = t214;

    // 0x1422c26c3: neg r12d
    r12 = t215;

    // 0x1422c26cd: sete al
    rax = t216;

    // 0x1422c26d0: and al, r15b
    rax = t217;

    // 0x1422c26d6: mov r14, qword ptr [rbp - 0x118]
    r14 = v5236;

    // 0x1422c26dd: mov r12, qword ptr [rbp - 0x110]
    r12 = v2673;

    // 0x1422c26e8: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6353;

    // 0x1422c26f1: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6559;

    // 0x1422c26fa: mov rcx, qword ptr [rbp - 0x50]
    rcx = v6590;

    // 0x1422c2706: mov rcx, qword ptr [rbp - 0x48]
    rcx = v6635;

    // 0x1422c271a: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7339;

    // 0x1422c272e: seta cl
    rcx = t218;

    // 0x1422c2731: or cl, al
    rcx = t219;

    // 0x1422c2733: xor cl, dl
    rcx = t220;

    // 0x1422c2735: movzx eax, cl
    rax = t221;

    // 0x1422c2738: shl rax, 0x3f
    rax = t222;

    // 0x1422c273c: btr rdi, 0x3f
    rdi = t223;

    // 0x1422c2741: or rdi, rax
    rdi = t224;

    // 0x1422c274e: imul rax, rdi
    rax = t225;

    // 0x1422c2752: mov rcx, qword ptr [rbp - 0x98]
    rcx = v7489;

    // 0x1422c2759: sub rdi, rcx
    rdi = t226;

    // 0x1422c275c: mov r10, qword ptr [rbp - 0x78]
    r10 = v4966;

    // 0x1422c2760: imul rdi, r10
    rdi = v8168;

    // 0x1422c2764: sub rax, rcx
    rax = t227;

    // 0x1422c2767: add rcx, rdi
    rcx = t228;

    // 0x1422c276a: sub rax, rdi
    rax = t229;

    // 0x1422c276d: mov r11, qword ptr [rbp - 0x60]
    r11 = v5073;

    // 0x1422c2775: add rax, rcx
    rax = v8190;

    // 0x1422c2780: mov rcx, qword ptr [rbp - 0x150]
    rcx = v3740;

    // 0x1422c2787: mov rdx, qword ptr [rbp - 0x130]
    rdx = v4273;

    // 0x1422c278e: sub rdx, rcx
    rdx = t230;

    // 0x1422c279b: add rax, rdx
    rax = t231;

    // 0x1422c279e: mov rdi, qword ptr [rbp - 0x88]
    rdi = v4204;

    // 0x1422c27a5: imul rax, rdi
    rax = t232;

    // 0x1422c27a9: add rax, rcx
    rax = t233;

    // 0x1422c27b6: sub rcx, rax
    rcx = t234;

    // 0x1422c27b9: mov r8, qword ptr [rbp - 0xb8]
    r8 = v4539;

    // 0x1422c27c0: imul rcx, r8
    rcx = v8269;

    // 0x1422c27c4: mov rdx, qword ptr [rbp - 0x120]
    rdx = v5144;

    // 0x1422c27cb: sub rdx, rax
    rdx = t235;

    // 0x1422c27ce: sub rdx, rcx
    rdx = t236;

    // 0x1422c27d1: mov rsi, rdx
    rsi = v8293;

    // 0x1422c27de: add rdx, rsi
    rdx = t237;

    // 0x1422c27e1: add rax, qword ptr [rbp - 0xd0]
    rax = t238;

    // 0x1422c27e8: add rax, rcx
    rax = t239;

    // 0x1422c27f5: add rcx, rax
    rcx = t240;

    // 0x1422c27fc: add rcx, rdx
    rcx = v8331;

    // 0x1422c2811: mov rax, qword ptr [rbp - 0x138]
    rax = v3902;

    // 0x1422c2818: imul rdx, rax
    rdx = t241;

    // 0x1422c2826: add rcx, rdx
    rcx = t242;

    // 0x1422c2829: imul rcx, qword ptr [rbp - 0x90]
    rcx = v8372;

    // 0x1422c283b: imul rax, rsi
    rax = t243;

    // 0x1422c283f: sub rdx, rcx
    rdx = t244;

    // 0x1422c2842: add rsi, rdx
    rsi = t245;

    // 0x1422c2845: imul rsi, rdi
    rsi = t246;

    // 0x1422c2849: sub rdx, rsi
    rdx = t247;

    // 0x1422c2856: add rdi, rdx
    rdi = t248;

    // 0x1422c2859: imul rdi, r8
    rdi = v8420;

    // 0x1422c285d: sub rdx, rdi
    rdx = t249;

    // 0x1422c286a: add r8, rdx
    r8 = t250;

    // 0x1422c2875: sub rdx, r8
    rdx = v8432;

    // 0x1422c2882: add r9, rdx
    r9 = t251;

    // 0x1422c2885: imul r9, r10
    r9 = v8464;

    // 0x1422c2889: sub rdx, r9
    rdx = t252;

    // 0x1422c2896: add r10, rdx
    r10 = t253;

    // 0x1422c289d: add rax, qword ptr [rbp - 0xd8]
    rax = t254;

    // 0x1422c28a4: add rax, rcx
    rax = t255;

    // 0x1422c28a7: add rax, rsi
    rax = t256;

    // 0x1422c28aa: add rax, rdi
    rax = t257;

    // 0x1422c28ad: add rax, r8
    rax = v8522;

    // 0x1422c28b0: add rax, r9
    rax = t258;

    // 0x1422c28b3: add rax, r10
    rax = v8538;

    // 0x1422c28c0: add rcx, rax
    rcx = t259;

    // 0x1422c28c3: add rcx, r14
    rcx = t260;

    // 0x1422c28cd: pop rbp
    rbp = v2057;

    // 0x14043ec40: mov rsp, r12
    rsp = v8023;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8036;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8049;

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
    rsi = v8062;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7319;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8099;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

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
    rbx = v7417;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8212;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14000b5b3: mov rsi, r8
    rsi = v8604;

    // 0x14000b5b6: mov rax, rcx
    rax = v8598;

    // 0x14000b5b9: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14000b5c3: mov r10, rdx
    r10 = v8654;

    // 0x14000b5c6: imul r10, r8
    r10 = t261;

    // 0x14000b5ca: mov rbx, r10
    rbx = v8740;

    // 0x14000b5cd: shr rbx, 0x20
    rbx = t262;

    // 0x14000b5d1: mov rcx, r10
    rcx = v8740;

    // 0x14000b5d4: shr rcx, 0x3c
    rcx = t263;

    // 0x14000b5d8: shr rbx, cl
    rbx = t264;

    // 0x14000b5e5: xor rbx, r10
    rbx = t265;

    // 0x14000b5e8: imul rbx, r8
    rbx = t266;

    // 0x14000b5ec: xor rbx, rdx
    rbx = t267;

    // 0x14000b5ef: shl rax, 0x1a
    rax = t268;

    // 0x14000b5f3: or rax, r9
    rax = t269;

    // 0x14000b5f9: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x14000b60c: imul rax, rbx
    rax = t270;

    // 0x14000b61a: xor rdi, rdx
    rdi = t271;

    // 0x14000b61d: xor rdi, rax
    rdi = t272;

    // 0x14000b620: imul rbx, rcx
    rbx = t273;

    // 0x14000b62b: sub rax, rbx
    rax = t274;

    // 0x14000b62e: mov rcx, rdi
    rcx = v8831;

    // 0x14000b631: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t275;
    *(uint8_t*)0x7fff001fee4e = t276;
    *(uint8_t*)0x7fff001fee4d = t277;
    *(uint8_t*)0x7fff001fee4c = t278;
    *(uint8_t*)0x7fff001fee4b = t279;
    *(uint8_t*)0x7fff001fee4a = t280;
    *(uint8_t*)0x7fff001fee49 = t281;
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
    *(uint8_t*)0x7fff001fee77 = t282;
    *(uint8_t*)0x7fff001fee76 = t283;
    *(uint8_t*)0x7fff001fee75 = t284;
    *(uint8_t*)0x7fff001fee74 = t285;
    *(uint8_t*)0x7fff001fee73 = t286;
    *(uint8_t*)0x7fff001fee72 = t287;
    *(uint8_t*)0x7fff001fee71 = t288;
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
    *(uint8_t*)0x7fff001fee97 = t289;
    *(uint8_t*)0x7fff001fee96 = t290;
    *(uint8_t*)0x7fff001fee95 = t291;
    *(uint8_t*)0x7fff001fee94 = t292;
    *(uint8_t*)0x7fff001fee93 = t293;
    *(uint8_t*)0x7fff001fee92 = t294;
    *(uint8_t*)0x7fff001fee91 = t295;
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
    *(uint8_t*)0x7fff001feecf = t296;
    *(uint8_t*)0x7fff001feece = t297;
    *(uint8_t*)0x7fff001feecd = t298;
    *(uint8_t*)0x7fff001feecc = t299;
    *(uint8_t*)0x7fff001feecb = t300;
    *(uint8_t*)0x7fff001feeca = t301;
    *(uint8_t*)0x7fff001feec9 = t302;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t303;
    *(uint8_t*)0x7fff001fee26 = t304;
    *(uint8_t*)0x7fff001fee25 = t305;
    *(uint8_t*)0x7fff001fee24 = t306;
    *(uint8_t*)0x7fff001fee23 = t307;
    *(uint8_t*)0x7fff001fee22 = t308;
    *(uint8_t*)0x7fff001fee21 = t309;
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
    *(uint8_t*)0x7fff001fef2f = t310;
    *(uint8_t*)0x7fff001fef2e = t311;
    *(uint8_t*)0x7fff001fef2d = t312;
    *(uint8_t*)0x7fff001fef2c = t313;
    *(uint8_t*)0x7fff001fef2b = t314;
    *(uint8_t*)0x7fff001fef2a = t315;
    *(uint8_t*)0x7fff001fef29 = t316;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t317;
    *(uint8_t*)0x7fff001fef3e = t318;
    *(uint8_t*)0x7fff001fef3d = t319;
    *(uint8_t*)0x7fff001fef3c = t320;
    *(uint8_t*)0x7fff001fef3b = t321;
    *(uint8_t*)0x7fff001fef3a = t322;
    *(uint8_t*)0x7fff001fef39 = t323;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t324;
    *(uint8_t*)0x7fff001fef46 = t325;
    *(uint8_t*)0x7fff001fef45 = t326;
    *(uint8_t*)0x7fff001fef44 = t327;
    *(uint8_t*)0x7fff001fef43 = t328;
    *(uint8_t*)0x7fff001fef42 = t329;
    *(uint8_t*)0x7fff001fef41 = t330;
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
    *(uint8_t*)0x7fff001fef67 = t331;
    *(uint8_t*)0x7fff001fef66 = t332;
    *(uint8_t*)0x7fff001fef65 = t333;
    *(uint8_t*)0x7fff001fef64 = t334;
    *(uint8_t*)0x7fff001fef63 = t335;
    *(uint8_t*)0x7fff001fef62 = t336;
    *(uint8_t*)0x7fff001fef61 = t337;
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
    *(uint8_t*)0x7fff001fef97 = t338;
    *(uint8_t*)0x7fff001fef96 = t339;
    *(uint8_t*)0x7fff001fef95 = t340;
    *(uint8_t*)0x7fff001fef94 = t341;
    *(uint8_t*)0x7fff001fef93 = t342;
    *(uint8_t*)0x7fff001fef92 = t343;
    *(uint8_t*)0x7fff001fef91 = t344;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t345;
    *(uint8_t*)0x7fff001fef9e = t346;
    *(uint8_t*)0x7fff001fef9d = t347;
    *(uint8_t*)0x7fff001fef9c = t348;
    *(uint8_t*)0x7fff001fef9b = t349;
    *(uint8_t*)0x7fff001fef9a = t350;
    *(uint8_t*)0x7fff001fef99 = t351;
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
    *(uint8_t*)0x7fff001fefb7 = t352;
    *(uint8_t*)0x7fff001fefb6 = t353;
    *(uint8_t*)0x7fff001fefb5 = t354;
    *(uint8_t*)0x7fff001fefb4 = t355;
    *(uint8_t*)0x7fff001fefb3 = t356;
    *(uint8_t*)0x7fff001fefb2 = t357;
    *(uint8_t*)0x7fff001fefb1 = t358;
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

    // 0x140458422: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14114bc8b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14114bc9c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1422c16f1: push rbp
    *(uint8_t*)0x7fff001fee37 = t331;
    *(uint8_t*)0x7fff001fee36 = t332;
    *(uint8_t*)0x7fff001fee35 = t333;
    *(uint8_t*)0x7fff001fee34 = t334;
    *(uint8_t*)0x7fff001fee33 = t335;
    *(uint8_t*)0x7fff001fee32 = t336;
    *(uint8_t*)0x7fff001fee31 = t337;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1422c1700: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0xb0;
    *(uint8_t*)0x7fff001fed66 = 0xcd;
    *(uint8_t*)0x7fff001fed65 = 0x86;
    *(uint8_t*)0x7fff001fed64 = 0xaf;
    *(uint8_t*)0x7fff001fed63 = 0x37;
    *(uint8_t*)0x7fff001fed62 = 0xc2;
    *(uint8_t*)0x7fff001fed61 = 0x32;
    *(uint64_t*)0x7fff001fed60 = v2792;

    // 0x1422c1751: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x5180cd79f24c0090;

    // 0x1422c175d: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t359;
    *(uint8_t*)0x7fff001fee26 = t360;
    *(uint8_t*)0x7fff001fee25 = t361;
    *(uint8_t*)0x7fff001fee24 = t362;
    *(uint8_t*)0x7fff001fee23 = t363;
    *(uint8_t*)0x7fff001fee22 = t364;
    *(uint8_t*)0x7fff001fee21 = t365;
    *(uint64_t*)0x7fff001fee20 = v2869;

    // 0x1422c176d: cmp r14, r9
    *(bytes<0>*)<sym> = 0xb0c90d8e0922be18;

    // 0x1422c1781: cmp r14, r9
    *(bytes<0>*)<sym> = 0xb0c90d8e0922be17;

    // 0x1422c1788: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v2918;

    // 0x1422c17a4: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t366;
    *(uint8_t*)0x7fff001fedf6 = t367;
    *(uint8_t*)0x7fff001fedf5 = t368;
    *(uint8_t*)0x7fff001fedf4 = t369;
    *(uint8_t*)0x7fff001fedf3 = t370;
    *(uint8_t*)0x7fff001fedf2 = t371;
    *(uint8_t*)0x7fff001fedf1 = t372;
    *(uint64_t*)0x7fff001fedf0 = v2962;

    // 0x1422c17a8: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xee;
    *(uint64_t*)0x7fff001fed20 = v2673;

    // 0x1422c17c1: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = t373;
    *(uint8_t*)0x7fff001fede6 = t374;
    *(uint8_t*)0x7fff001fede5 = t375;
    *(uint8_t*)0x7fff001fede4 = t376;
    *(uint8_t*)0x7fff001fede3 = t377;
    *(uint8_t*)0x7fff001fede2 = t378;
    *(uint8_t*)0x7fff001fede1 = t379;
    *(uint64_t*)0x7fff001fede0 = v2990;

    // 0x1422c17cd: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x3d;
    *(uint64_t*)0x7fff001fed58 = v3003;

    // 0x1422c17dc: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = t380;
    *(uint8_t*)0x7fff001fee1e = t381;
    *(uint8_t*)0x7fff001fee1d = t382;
    *(uint8_t*)0x7fff001fee1c = t383;
    *(uint8_t*)0x7fff001fee1b = t384;
    *(uint8_t*)0x7fff001fee1a = t385;
    *(uint8_t*)0x7fff001fee19 = t386;
    *(uint64_t*)0x7fff001fee18 = v3016;

    // 0x1422c17e8: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3029;

    // 0x1422c17f4: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = t387;
    *(uint8_t*)0x7fff001fed6e = t388;
    *(uint8_t*)0x7fff001fed6d = t389;
    *(uint8_t*)0x7fff001fed6c = t390;
    *(uint8_t*)0x7fff001fed6b = t391;
    *(uint8_t*)0x7fff001fed6a = t392;
    *(uint8_t*)0x7fff001fed69 = t393;
    *(uint64_t*)0x7fff001fed68 = v3042;

    // 0x1422c17fb: mov ecx, dword ptr [r12 + 0x120]
    *(bytes<0>*)<sym> = t394;

    // 0x1422c1803: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t395;
    *(uint8_t*)0x7fff001fedfe = t396;
    *(uint8_t*)0x7fff001fedfd = t397;
    *(uint8_t*)0x7fff001fedfc = t398;
    *(uint8_t*)0x7fff001fedfb = t335;
    *(uint8_t*)0x7fff001fedfa = t336;
    *(uint8_t*)0x7fff001fedf9 = t337;
    *(uint64_t*)0x7fff001fedf8 = v3056;

    // 0x1422c1817: mov qword ptr [rbp - 0x158], r11
    *(uint8_t*)0x7fff001fecdf = t399;
    *(uint8_t*)0x7fff001fecde = t400;
    *(uint8_t*)0x7fff001fecdd = t401;
    *(uint8_t*)0x7fff001fecdc = t402;
    *(uint8_t*)0x7fff001fecdb = t403;
    *(uint8_t*)0x7fff001fecda = t404;
    *(uint8_t*)0x7fff001fecd9 = t405;
    *(uint64_t*)0x7fff001fecd8 = v3071;

    // 0x1422c1826: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = t406;
    *(uint8_t*)0x7fff001fed9e = t407;
    *(uint8_t*)0x7fff001fed9d = t408;
    *(uint8_t*)0x7fff001fed9c = t409;
    *(uint8_t*)0x7fff001fed9b = t410;
    *(uint8_t*)0x7fff001fed9a = t411;
    *(uint8_t*)0x7fff001fed99 = t412;
    *(uint64_t*)0x7fff001fed98 = v3084;

    // 0x1422c1837: mov qword ptr [r11 + rdi], r10
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x60;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v2986;

    // 0x1422c1862: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xf0;
    *(uint64_t*)0x7fff001fed70 = v2944;

    // 0x1422c1876: mov dword ptr [r10 + rdi], ecx
    *(uint8_t*)0x7fff001fecd3 = t335;
    *(uint8_t*)0x7fff001fecd2 = t336;
    *(uint8_t*)0x7fff001fecd1 = t337;
    *(uint32_t*)0x7fff001fecd0 = v3055;

    // 0x1422c187d: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t413;
    *(uint8_t*)0x7fff001fed86 = t414;
    *(uint8_t*)0x7fff001fed85 = t415;
    *(uint8_t*)0x7fff001fed84 = t416;
    *(uint8_t*)0x7fff001fed83 = t417;
    *(uint8_t*)0x7fff001fed82 = t418;
    *(uint8_t*)0x7fff001fed81 = t419;
    *(uint64_t*)0x7fff001fed80 = v3069;

    // 0x1422c18dd: cmp r14, rax
    *(bytes<0>*)<sym> = 0x98a83141a3da0d;

    // 0x1422c18e0: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1422c18f0: cmp r14, r9
    *(bytes<0>*)<sym> = 0x98a83141a3da0e;

    // 0x1422c1923: mov qword ptr [rbp - 0x148], r11
    *(uint8_t*)0x7fff001fecef = 0xdf;
    *(uint8_t*)0x7fff001fecee = 0xa6;
    *(uint8_t*)0x7fff001feced = 0x63;
    *(uint8_t*)0x7fff001fecec = 0x21;
    *(uint8_t*)0x7fff001feceb = 0x17;
    *(uint8_t*)0x7fff001fecea = 0xae;
    *(uint8_t*)0x7fff001fece9 = 0xb1;
    *(uint64_t*)0x7fff001fece8 = v3364;

    // 0x1422c19bf: mov qword ptr [rbp - 0x140], r14
    *(uint8_t*)0x7fff001fecf7 = t420;
    *(uint8_t*)0x7fff001fecf6 = t421;
    *(uint8_t*)0x7fff001fecf5 = t422;
    *(uint8_t*)0x7fff001fecf4 = t423;
    *(uint8_t*)0x7fff001fecf3 = t424;
    *(uint8_t*)0x7fff001fecf2 = t425;
    *(uint8_t*)0x7fff001fecf1 = t426;
    *(uint64_t*)0x7fff001fecf0 = v3523;

    // 0x1422c1a77: mov qword ptr [rbp - 0x150], r13
    *(uint8_t*)0x7fff001fece7 = t427;
    *(uint8_t*)0x7fff001fece6 = t428;
    *(uint8_t*)0x7fff001fece5 = t429;
    *(uint8_t*)0x7fff001fece4 = t430;
    *(uint8_t*)0x7fff001fece3 = t431;
    *(uint8_t*)0x7fff001fece2 = t432;
    *(uint8_t*)0x7fff001fece1 = t433;
    *(uint64_t*)0x7fff001fece0 = v3740;

    // 0x1422c1acc: cmp r14, rcx
    *(bytes<0>*)<sym> = t434;

    // 0x1422c1afb: and r14d, ebx
    *(bytes<0>*)<sym> = t435;

    // 0x1422c1b01: mov qword ptr [rbp - 0x138], r14
    *(uint8_t*)0x7fff001fecff = t436;
    *(uint8_t*)0x7fff001fecfe = t437;
    *(uint8_t*)0x7fff001fecfd = t438;
    *(uint8_t*)0x7fff001fecfc = t439;
    *(uint8_t*)0x7fff001fecfb = t440;
    *(uint8_t*)0x7fff001fecfa = t441;
    *(uint8_t*)0x7fff001fecf9 = t442;
    *(uint64_t*)0x7fff001fecf8 = v3902;

    // 0x1422c1ba7: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4094;

    // 0x1422c1bf4: cmp r14, rcx
    *(bytes<0>*)<sym> = t443;

    // 0x1422c1c00: movzx ecx, bl
    *(bytes<0>*)<sym> = t444;
    *(bytes<0>*)<sym> = t445;

    // 0x1422c1c03: and esi, ecx
    *(bytes<0>*)<sym> = t446;

    // 0x1422c1c08: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t447;
    *(uint8_t*)0x7fff001fedae = t448;
    *(uint8_t*)0x7fff001fedad = t449;
    *(uint8_t*)0x7fff001fedac = t450;
    *(uint8_t*)0x7fff001fedab = t451;
    *(uint8_t*)0x7fff001fedaa = t452;
    *(uint8_t*)0x7fff001feda9 = t453;
    *(uint64_t*)0x7fff001feda8 = v4204;

    // 0x1422c1c3b: mov qword ptr [rbp - 0x130], rbx
    *(uint8_t*)0x7fff001fed07 = t454;
    *(uint8_t*)0x7fff001fed06 = t455;
    *(uint8_t*)0x7fff001fed05 = t456;
    *(uint8_t*)0x7fff001fed04 = t457;
    *(uint8_t*)0x7fff001fed03 = t458;
    *(uint8_t*)0x7fff001fed02 = t459;
    *(uint8_t*)0x7fff001fed01 = t460;
    *(uint64_t*)0x7fff001fed00 = v4273;

    // 0x1422c1d20: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4539;

    // 0x1422c1d6d: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x294ccea90cc97fd0;

    // 0x1422c1e6a: mov qword ptr [rbp - 0x128], r12
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4646;

    // 0x1422c1e8d: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4966;

    // 0x1422c1ed6: cmp r14, rax
    *(bytes<0>*)<sym> = 0x17121508004db3d8;

    // 0x1422c1ee9: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5073;

    // 0x1422c1f1c: mov qword ptr [rbp - 0x120], rbx
    *(uint8_t*)0x7fff001fed17 = 0x1c;
    *(uint8_t*)0x7fff001fed16 = 0x77;
    *(uint8_t*)0x7fff001fed15 = 0xec;
    *(uint8_t*)0x7fff001fed14 = 0xe6;
    *(uint8_t*)0x7fff001fed13 = 0x34;
    *(uint8_t*)0x7fff001fed12 = 0x53;
    *(uint8_t*)0x7fff001fed11 = 0x3d;
    *(uint64_t*)0x7fff001fed10 = v5144;

    // 0x1422c1f5d: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t461;
    *(uint8_t*)0x7fff001fed1e = t462;
    *(uint8_t*)0x7fff001fed1d = t463;
    *(uint8_t*)0x7fff001fed1c = t464;
    *(uint8_t*)0x7fff001fed1b = t465;
    *(uint8_t*)0x7fff001fed1a = t466;
    *(uint8_t*)0x7fff001fed19 = t467;
    *(uint64_t*)0x7fff001fed18 = v5236;

    // 0x1422c1f6e: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = 0xf8;
    *(uint8_t*)0x7fff001fedc6 = 0x2a;
    *(uint8_t*)0x7fff001fedc5 = 0x2c;
    *(uint8_t*)0x7fff001fedc4 = 0x27;
    *(uint8_t*)0x7fff001fedc3 = 0x2c;
    *(uint8_t*)0x7fff001fedc2 = 0x23;
    *(uint8_t*)0x7fff001fedc1 = 0x15;
    *(uint64_t*)0x7fff001fedc0 = v4075;

    // 0x1422c1fa5: mov qword ptr [rbp - 0x30], r12
    *(uint64_t*)0x7fff001fee00 = v5317;

    // 0x1422c1fb0: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = t468;
    *(uint8_t*)0x7fff001fed2e = t469;
    *(uint8_t*)0x7fff001fed2d = t470;
    *(uint8_t*)0x7fff001fed2c = t471;
    *(uint8_t*)0x7fff001fed2b = t472;
    *(uint8_t*)0x7fff001fed2a = t473;
    *(uint8_t*)0x7fff001fed29 = t474;
    *(uint64_t*)0x7fff001fed28 = v5335;

    // 0x1422c1fbe: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t475;
    *(uint8_t*)0x7fff001fee26 = t476;
    *(uint8_t*)0x7fff001fee25 = t477;
    *(uint8_t*)0x7fff001fee24 = t478;
    *(uint8_t*)0x7fff001fee23 = t479;
    *(uint8_t*)0x7fff001fee22 = t480;
    *(uint8_t*)0x7fff001fee21 = t481;
    *(uint64_t*)0x7fff001fee20 = v5357;

    // 0x1422c1ffa: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5429;

    // 0x1422c2021: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5485;

    // 0x1422c2037: mov dword ptr [rbp - 0xa4], eax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint32_t*)0x7fff001fed8c = 0x0;

    // 0x1422c204b: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5539;

    // 0x1422c2067: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v5585;

    // 0x1422c206e: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5454;

    // 0x1422c2079: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v5618;

    // 0x1422c2088: mov dword ptr [rbp - 0xa0], r9d
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0xc;
    *(uint8_t*)0x7fff001fed91 = 0x87;
    *(uint8_t*)0x7fff001fed90 = 0xa2;
    *(uint32_t*)0x7fff001fed90 = 0xc87a2;

    // 0x1422c2092: cmp r9d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422c2099: mov qword ptr [rbp - 0x20], r12
    *(uint64_t*)0x7fff001fee10 = v5680;

    // 0x1422c20a0: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422c20a3: mov qword ptr [rbp - 0xf0], rbx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0xc;
    *(uint8_t*)0x7fff001fed41 = 0x87;
    *(uint64_t*)0x7fff001fed40 = v5576;

    // 0x1422c20d8: cmp r9d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422c20e2: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422c2135: cmp qword ptr [rbp - 0xe8], r8
    *(bytes<0>*)<sym> = v5429;

    // 0x1422c213f: cmp rdi, r8
    *(bytes<0>*)<sym> = v5503;

    // 0x1422c2165: cmp r13d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422c2173: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422c21cd: cmp r9d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422c21da: test esi, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422c21f0: mov dword ptr [rbp - 0x9c], r15d
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint32_t*)0x7fff001fed94 = 0x0;

    // 0x1422c21fe: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422c2209: cmp r14d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422c225a: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t482;
    *(uint8_t*)0x7fff001fee26 = t483;
    *(uint8_t*)0x7fff001fee25 = t484;
    *(uint8_t*)0x7fff001fee24 = t485;
    *(uint8_t*)0x7fff001fee23 = t486;
    *(uint8_t*)0x7fff001fee22 = t487;
    *(uint8_t*)0x7fff001fee21 = t488;
    *(uint64_t*)0x7fff001fee20 = v6353;

    // 0x1422c2269: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6383;

    // 0x1422c229e: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0xd5;
    *(uint8_t*)0x7fff001fee06 = 0x8f;
    *(uint8_t*)0x7fff001fee05 = 0x54;
    *(uint8_t*)0x7fff001fee04 = 0xe5;
    *(uint8_t*)0x7fff001fee03 = 0x24;
    *(uint8_t*)0x7fff001fee02 = 0xf6;
    *(uint8_t*)0x7fff001fee01 = 0x56;
    *(uint64_t*)0x7fff001fee00 = v6444;

    // 0x1422c22b9: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xf0;
    *(uint64_t*)0x7fff001fedf0 = v6474;

    // 0x1422c22f6: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t489;
    *(uint8_t*)0x7fff001fee16 = t490;
    *(uint8_t*)0x7fff001fee15 = t491;
    *(uint8_t*)0x7fff001fee14 = t492;
    *(uint8_t*)0x7fff001fee13 = t493;
    *(uint8_t*)0x7fff001fee12 = t494;
    *(uint8_t*)0x7fff001fee11 = t495;
    *(uint64_t*)0x7fff001fee10 = v6559;

    // 0x1422c2313: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t496;
    *(uint8_t*)0x7fff001fede6 = t497;
    *(uint8_t*)0x7fff001fede5 = t498;
    *(uint8_t*)0x7fff001fede4 = t499;
    *(uint8_t*)0x7fff001fede3 = t500;
    *(uint8_t*)0x7fff001fede2 = t501;
    *(uint8_t*)0x7fff001fede1 = t502;
    *(uint64_t*)0x7fff001fede0 = v6590;

    // 0x1422c233e: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x7f;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x1f;
    *(uint8_t*)0x7fff001fede9 = 0xf0;
    *(uint64_t*)0x7fff001fede8 = v6635;

    // 0x1422c2345: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t503;
    *(uint8_t*)0x7fff001fee1e = t504;
    *(uint8_t*)0x7fff001fee1d = t505;
    *(uint8_t*)0x7fff001fee1c = t506;
    *(uint8_t*)0x7fff001fee1b = t507;
    *(uint8_t*)0x7fff001fee1a = t508;
    *(uint8_t*)0x7fff001fee19 = t509;
    *(uint64_t*)0x7fff001fee18 = v6654;

    // 0x1422c2352: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6675;

    // 0x1422c2360: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6695;

    // 0x1422c236a: cmp edx, dword ptr [rbp - 0xa4]
    *(bytes<0>*)<sym> = 0xc87a2;

    // 0x1422c2398: cmp eax, r13d
    *(bytes<0>*)<sym> = 0xffec87a2;

    // 0x1422c23b2: cmp r9d, eax
    *(bytes<0>*)<sym> = 0x1;

    // 0x1422c23f4: cmp ecx, 0x1ffb44
    *(bytes<0>*)<sym> = 0xffe004bd;

    // 0x1422c2406: cmp esi, 0x1f
    *(bytes<0>*)<sym> = 0x4bd;

    // 0x1422c2412: cmp ebx, r13d
    *(bytes<0>*)<sym> = 0xfffffb40;

    // 0x1422c2419: mov dword ptr [rbp - 0x38], r14d
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint32_t*)0x7fff001fedf8 = 0x1;

    // 0x1422c2424: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x1ffb40;

    // 0x1422c245a: cmp dword ptr [rbp - 0x58], r10d
    *(bytes<0>*)<sym> = 0xfffffb44;

    // 0x1422c2468: cmp r12d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422c2493: test r11d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422c249d: cmp ebx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422c24ac: cmp r10d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422c2510: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7339;

    // 0x1422c259d: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t510;
    *(uint8_t*)0x7fff001fed9e = t511;
    *(uint8_t*)0x7fff001fed9d = t512;
    *(uint8_t*)0x7fff001fed9c = t513;
    *(uint8_t*)0x7fff001fed9b = t514;
    *(uint8_t*)0x7fff001fed9a = t515;
    *(uint8_t*)0x7fff001fed99 = t516;
    *(uint64_t*)0x7fff001fed98 = v7489;

    // 0x1422c25a4: mov eax, r10d
    *(bytes<0>*)<sym> = t517;

    // 0x1422c25ac: and eax, esi
    *(bytes<0>*)<sym> = t518;

    // 0x1422c25b3: mov ecx, r10d
    *(bytes<0>*)<sym> = t517;

    // 0x1422c25b6: and ecx, edx
    *(bytes<0>*)<sym> = t519;

    // 0x1422c25b8: add ecx, ecx
    *(bytes<0>*)<sym> = t520;

    // 0x1422c25ba: add edx, r10d
    *(bytes<0>*)<sym> = t521;

    // 0x1422c25bd: and edx, esi
    *(bytes<0>*)<sym> = t522;

    // 0x1422c25bf: neg ecx
    *(bytes<0>*)<sym> = t523;

    // 0x1422c25c1: lea edi, [r10 + rcx]
    *(bytes<0>*)<sym> = t524;

    // 0x1422c25c5: add edi, 0x82b2a
    *(bytes<0>*)<sym> = t525;

    // 0x1422c25cb: and edi, esi
    *(bytes<0>*)<sym> = t526;

    // 0x1422c25d4: mov r14d, ecx
    *(bytes<0>*)<sym> = t527;

    // 0x1422c25d7: and r14d, esi
    *(bytes<0>*)<sym> = t528;

    // 0x1422c25e1: and r15d, 0x14d98a
    *(bytes<0>*)<sym> = t529;

    // 0x1422c25eb: cmp edi, edx
    *(bytes<0>*)<sym> = t530;

    // 0x1422c2609: mov qword ptr [r9 + rsi], r12
    *(uint8_t*)0x7fff001ff00f = t531;
    *(uint8_t*)0x7fff001ff00e = t532;
    *(uint8_t*)0x7fff001ff00d = t533;
    *(uint8_t*)0x7fff001ff00c = t534;
    *(uint8_t*)0x7fff001ff00b = t535;
    *(uint8_t*)0x7fff001ff00a = t536;
    *(uint8_t*)0x7fff001ff009 = t537;
    *(uint64_t*)0x7fff001ff008 = v7647;

    // 0x1422c260d: cmp edx, eax
    *(bytes<0>*)<sym> = t538;

    // 0x1422c260f: adc ecx, 0x1a6cc5
    *(bytes<0>*)<sym> = t539;

    // 0x1422c2617: sub eax, r15d
    *(bytes<0>*)<sym> = t540;

    // 0x1422c261a: sub eax, r8d
    *(bytes<0>*)<sym> = t541;

    // 0x1422c262b: and edx, eax
    *(bytes<0>*)<sym> = t542;

    // 0x1422c2634: mov r13d, r9d
    *(bytes<0>*)<sym> = t543;

    // 0x1422c2637: and r13d, eax
    *(bytes<0>*)<sym> = t544;

    // 0x1422c2641: and esi, 0x198dc5
    *(bytes<0>*)<sym> = t545;

    // 0x1422c2647: and ecx, eax
    *(bytes<0>*)<sym> = t546;

    // 0x1422c2649: or r15d, r8d
    *(bytes<0>*)<sym> = t547;

    // 0x1422c264c: neg r15d
    *(bytes<0>*)<sym> = t548;

    // 0x1422c2651: test r15d, 0x1fffff
    *(bytes<0>*)<sym> = t549;

    // 0x1422c265b: mov r12d, eax
    *(bytes<0>*)<sym> = t550;

    // 0x1422c265e: and r12d, r8d
    *(bytes<0>*)<sym> = t551;

    // 0x1422c2664: cmp edx, ecx
    *(bytes<0>*)<sym> = t552;

    // 0x1422c266a: or r12d, r15d
    *(bytes<0>*)<sym> = t553;

    // 0x1422c266d: cmp ecx, r14d
    *(bytes<0>*)<sym> = t554;

    // 0x1422c2670: adc r9d, 0x1cc6e2
    *(bytes<0>*)<sym> = t555;

    // 0x1422c2687: sub edx, esi
    *(bytes<0>*)<sym> = t556;

    // 0x1422c2689: sub edx, r12d
    *(bytes<0>*)<sym> = t557;

    // 0x1422c26a0: xor r10d, edx
    *(bytes<0>*)<sym> = t558;

    // 0x1422c26ac: and ecx, edx
    *(bytes<0>*)<sym> = t559;

    // 0x1422c26ae: and r9d, edx
    *(bytes<0>*)<sym> = t560;

    // 0x1422c26b1: cmp r13d, r9d
    *(bytes<0>*)<sym> = t561;

    // 0x1422c26c0: add r12d, esi
    *(bytes<0>*)<sym> = t562;

    // 0x1422c26c3: neg r12d
    *(bytes<0>*)<sym> = t563;

    // 0x1422c26c6: test r12d, 0x1fffff
    *(bytes<0>*)<sym> = t564;

    // 0x1422c26d3: cmp ecx, r9d
    *(bytes<0>*)<sym> = t565;

    // 0x1422c26e4: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = t566;
    *(uint8_t*)0x7fff001fee46 = t567;
    *(uint8_t*)0x7fff001fee45 = t568;
    *(uint8_t*)0x7fff001fee44 = t569;
    *(uint8_t*)0x7fff001fee43 = t570;
    *(uint8_t*)0x7fff001fee42 = t571;
    *(uint8_t*)0x7fff001fee41 = t572;
    *(uint64_t*)0x7fff001fee40 = v8021;

    // 0x1422c26ec: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t573;
    *(uint8_t*)0x7fff001fee4e = t574;
    *(uint8_t*)0x7fff001fee4d = t575;
    *(uint8_t*)0x7fff001fee4c = t576;
    *(uint8_t*)0x7fff001fee4b = t577;
    *(uint8_t*)0x7fff001fee4a = t578;
    *(uint8_t*)0x7fff001fee49 = t579;
    *(uint64_t*)0x7fff001fee48 = v8036;

    // 0x1422c26f5: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t580;
    *(uint8_t*)0x7fff001fee76 = t581;
    *(uint8_t*)0x7fff001fee75 = t582;
    *(uint8_t*)0x7fff001fee74 = t583;
    *(uint8_t*)0x7fff001fee73 = t584;
    *(uint8_t*)0x7fff001fee72 = t585;
    *(uint8_t*)0x7fff001fee71 = t586;
    *(uint64_t*)0x7fff001fee70 = v8049;

    // 0x1422c26fe: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t587;
    *(uint8_t*)0x7fff001feece = t588;
    *(uint8_t*)0x7fff001feecd = t589;
    *(uint8_t*)0x7fff001feecc = t590;
    *(uint8_t*)0x7fff001feecb = t591;
    *(uint8_t*)0x7fff001feeca = t592;
    *(uint8_t*)0x7fff001feec9 = t593;
    *(uint64_t*)0x7fff001feec8 = v8062;

    // 0x1422c270a: mov qword ptr [r12 + 0xa8], rcx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v8075;

    // 0x1422c2712: mov qword ptr [r12 + 0xe8], r11
    *(uint8_t*)0x7fff001fef2f = t594;
    *(uint8_t*)0x7fff001fef2e = t595;
    *(uint8_t*)0x7fff001fef2d = t596;
    *(uint8_t*)0x7fff001fef2c = t597;
    *(uint8_t*)0x7fff001fef2b = t598;
    *(uint8_t*)0x7fff001fef2a = t599;
    *(uint8_t*)0x7fff001fef29 = t600;
    *(uint64_t*)0x7fff001fef28 = v7319;

    // 0x1422c271e: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8099;

    // 0x1422c2726: mov qword ptr [r12 + 0x150], rbx
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x7f;
    *(uint8_t*)0x7fff001fef94 = 0xff;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x1f;
    *(uint8_t*)0x7fff001fef91 = 0xf0;
    *(uint64_t*)0x7fff001fef90 = v7417;

    // 0x1422c2735: movzx eax, cl
    *(bytes<0>*)<sym> = t601;
    *(bytes<0>*)<sym> = t602;

    // 0x1422c2778: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t603;
    *(uint8_t*)0x7fff001fefb6 = t604;
    *(uint8_t*)0x7fff001fefb5 = t605;
    *(uint8_t*)0x7fff001fefb4 = t606;
    *(uint8_t*)0x7fff001fefb3 = t607;
    *(uint8_t*)0x7fff001fefb2 = t608;
    *(uint8_t*)0x7fff001fefb1 = t609;
    *(uint64_t*)0x7fff001fefb0 = v8212;

    // 0x1422c27ff: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t610;
    *(uint8_t*)0x7fff001fefde = t611;
    *(uint8_t*)0x7fff001fefdd = t612;
    *(uint8_t*)0x7fff001fefdc = t613;
    *(uint8_t*)0x7fff001fefdb = t614;
    *(uint8_t*)0x7fff001fefda = t615;
    *(uint8_t*)0x7fff001fefd9 = t616;
    *(uint64_t*)0x7fff001fefd8 = v8343;

    // 0x14043ec43: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0xec;
    *(uint64_t*)0x7fff001fee38 = 0x14043ec48;

    // 0x14043ec50: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0xec;
    *(uint64_t*)0x7fff001feff8 = 0x14043ec54;

    // 0x14000b5aa: push r14
    *(uint8_t*)0x7fff001feff7 = t617;
    *(uint8_t*)0x7fff001feff6 = t618;
    *(uint8_t*)0x7fff001feff5 = t619;
    *(uint8_t*)0x7fff001feff4 = t620;
    *(uint8_t*)0x7fff001feff3 = t621;
    *(uint8_t*)0x7fff001feff2 = t622;
    *(uint8_t*)0x7fff001feff1 = t623;
    *(uint64_t*)0x7fff001feff0 = v8610;

    // 0x14000b5ac: push rsi
    *(uint8_t*)0x7fff001fefef = t624;
    *(uint8_t*)0x7fff001fefee = t625;
    *(uint8_t*)0x7fff001fefed = t626;
    *(uint8_t*)0x7fff001fefec = t627;
    *(uint8_t*)0x7fff001fefeb = t628;
    *(uint8_t*)0x7fff001fefea = t629;
    *(uint8_t*)0x7fff001fefe9 = t630;
    *(uint64_t*)0x7fff001fefe8 = v8618;

    // 0x14000b5ad: push rdi
    *(uint8_t*)0x7fff001fefe7 = t631;
    *(uint8_t*)0x7fff001fefe6 = t632;
    *(uint8_t*)0x7fff001fefe5 = t633;
    *(uint8_t*)0x7fff001fefe4 = t634;
    *(uint8_t*)0x7fff001fefe3 = t635;
    *(uint8_t*)0x7fff001fefe2 = t636;
    *(uint8_t*)0x7fff001fefe1 = t637;
    *(uint64_t*)0x7fff001fefe0 = v8650;

    // 0x14000b5ae: push rbx
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x7f;
    *(uint8_t*)0x7fff001fefdc = 0xff;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x1f;
    *(uint8_t*)0x7fff001fefd9 = 0xf0;
    *(uint64_t*)0x7fff001fefd8 = v8648;

    // 0x14000b5f6: mov qword ptr [rsi], rax
    *(uint8_t*)0x7fff001ff03f = t638;
    *(uint8_t*)0x7fff001ff03e = t639;
    *(uint8_t*)0x7fff001ff03d = t640;
    *(uint8_t*)0x7fff001ff03c = t641;
    *(uint8_t*)0x7fff001ff03b = t642;
    *(uint8_t*)0x7fff001ff03a = t643;
    *(uint8_t*)0x7fff001ff039 = t644;
    *(uint64_t*)0x7fff001ff038 = v8796;

    // 0x14000b631: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0xb6;
    *(uint64_t*)0x7fff001fefa8 = 0x14000b633;

    // 0xaaa598fe38f33f90: add byte ptr [rax], al
    *(uint8_t*)0xaaa598fe38f33f90 = t645;
    *(uint8_t*)0xaaa598fe38f33f90 = t645;

    // 0xaaa598fe38f33f92: add byte ptr [rax], al
    *(uint8_t*)0xaaa598fe38f33f90 = t646;
    *(uint8_t*)0xaaa598fe38f33f90 = t646;

    // 0xaaa598fe38f33f94: add byte ptr [rax], al
    *(uint8_t*)0xaaa598fe38f33f90 = t647;
    *(uint8_t*)0xaaa598fe38f33f90 = t647;

    // 0xaaa598fe38f33f96: add byte ptr [rax], al
    *(uint8_t*)0xaaa598fe38f33f90 = t648;
    *(uint8_t*)0xaaa598fe38f33f90 = t648;

    // 0xaaa598fe38f33f98: add byte ptr [rax], al
    *(uint8_t*)0xaaa598fe38f33f90 = t649;
    *(uint8_t*)0xaaa598fe38f33f90 = t649;

    // 0xaaa598fe38f33f9a: add byte ptr [rax], al
    *(uint8_t*)0xaaa598fe38f33f90 = t650;
    *(uint8_t*)0xaaa598fe38f33f90 = t650;

    // 0xaaa598fe38f33f9c: add byte ptr [rax], al
    *(uint8_t*)0xaaa598fe38f33f90 = t651;
    *(uint8_t*)0xaaa598fe38f33f90 = t651;

    // 0xaaa598fe38f33f9e: add byte ptr [rax], al
    *(uint8_t*)0xaaa598fe38f33f90 = t652;
    *(uint8_t*)0xaaa598fe38f33f90 = t652;

    // 0xaaa598fe38f33fa0: add byte ptr [rax], al
    *(uint8_t*)0xaaa598fe38f33f90 = t653;
    *(uint8_t*)0xaaa598fe38f33f90 = t653;

    // 0xaaa598fe38f33fa2: add byte ptr [rax], al
    *(uint8_t*)0xaaa598fe38f33f90 = t654;
    *(uint8_t*)0xaaa598fe38f33f90 = t654;

    // 0xaaa598fe38f33fa4: add byte ptr [rax], al
    *(uint8_t*)0xaaa598fe38f33f90 = t655;
    *(uint8_t*)0xaaa598fe38f33f90 = t655;

    // 0xaaa598fe38f33fa6: add byte ptr [rax], al
    *(uint8_t*)0xaaa598fe38f33f90 = t656;
    *(uint8_t*)0xaaa598fe38f33f90 = t656;

    // 0xaaa598fe38f33fa8: add byte ptr [rax], al
    *(uint8_t*)0xaaa598fe38f33f90 = t657;
    *(uint8_t*)0xaaa598fe38f33f90 = t657;

    // 0xaaa598fe38f33faa: add byte ptr [rax], al
    *(uint8_t*)0xaaa598fe38f33f90 = t658;
    *(uint8_t*)0xaaa598fe38f33f90 = t658;

    // 0xaaa598fe38f33fac: add byte ptr [rax], al
    *(uint8_t*)0xaaa598fe38f33f90 = t659;
    *(uint8_t*)0xaaa598fe38f33f90 = t659;

    // 0xaaa598fe38f33fae: add byte ptr [rax], al
    *(uint8_t*)0xaaa598fe38f33f90 = t660;
    *(uint8_t*)0xaaa598fe38f33f90 = t660;

    // 0xaaa598fe38f33fb0: add byte ptr [rax], al
    *(uint8_t*)0xaaa598fe38f33f90 = t661;
    *(uint8_t*)0xaaa598fe38f33f90 = t661;

    // 0xaaa598fe38f33fb2: add byte ptr [rax], al
    *(uint8_t*)0xaaa598fe38f33f90 = t662;
    *(uint8_t*)0xaaa598fe38f33f90 = t662;

    // 0xaaa598fe38f33fb4: add byte ptr [rax], al
    *(uint8_t*)0xaaa598fe38f33f90 = t663;
    *(uint8_t*)0xaaa598fe38f33f90 = t663;

    // 0xaaa598fe38f33fb6: add byte ptr [rax], al
    *(uint8_t*)0xaaa598fe38f33f90 = t664;
    *(uint8_t*)0xaaa598fe38f33f90 = t664;

    // 0xaaa598fe38f33fb8: add byte ptr [rax], al
    *(uint8_t*)0xaaa598fe38f33f90 = t665;
    *(uint8_t*)0xaaa598fe38f33f90 = t665;

    // 0xaaa598fe38f33fba: add byte ptr [rax], al
    *(uint8_t*)0xaaa598fe38f33f90 = t666;
    *(uint8_t*)0xaaa598fe38f33f90 = t666;

    // 0xaaa598fe38f33fbc: add byte ptr [rax], al
    *(uint8_t*)0xaaa598fe38f33f90 = t667;
    *(uint8_t*)0xaaa598fe38f33f90 = t667;

    // 0xaaa598fe38f33fbe: add byte ptr [rax], al
    *(uint8_t*)0xaaa598fe38f33f90 = t668;
    *(uint8_t*)0xaaa598fe38f33f90 = t668;

    // 0xaaa598fe38f33fc0: add byte ptr [rax], al
    *(uint8_t*)0xaaa598fe38f33f90 = t669;
    *(uint8_t*)0xaaa598fe38f33f90 = t669;

    // 0xaaa598fe38f33fc2: add byte ptr [rax], al
    *(uint8_t*)0xaaa598fe38f33f90 = t670;
    *(uint8_t*)0xaaa598fe38f33f90 = t670;

    // 0xaaa598fe38f33fc4: add byte ptr [rax], al
    *(uint8_t*)0xaaa598fe38f33f90 = t671;
    *(uint8_t*)0xaaa598fe38f33f90 = t671;

    // 0xaaa598fe38f33fc6: add byte ptr [rax], al
    *(uint8_t*)0xaaa598fe38f33f90 = t672;
    *(uint8_t*)0xaaa598fe38f33f90 = t672;

    // 0xaaa598fe38f33fc8: add byte ptr [rax], al
    *(uint8_t*)0xaaa598fe38f33f90 = t673;
    *(uint8_t*)0xaaa598fe38f33f90 = t673;

    // 0xaaa598fe38f33fca: add byte ptr [rax], al
    *(uint8_t*)0xaaa598fe38f33f90 = t674;
    *(uint8_t*)0xaaa598fe38f33f90 = t674;

    // 0xaaa598fe38f33fcc: add byte ptr [rax], al
    *(uint8_t*)0xaaa598fe38f33f90 = t675;
    *(uint8_t*)0xaaa598fe38f33f90 = t675;

    // 0xaaa598fe38f33fce: add byte ptr [rax], al
    *(uint8_t*)0xaaa598fe38f33f90 = t676;
    *(uint8_t*)0xaaa598fe38f33f90 = t676;

    // 0xaaa598fe38f33fd0: add byte ptr [rax], al
    *(uint8_t*)0xaaa598fe38f33f90 = t677;
    *(uint8_t*)0xaaa598fe38f33f90 = t677;

    // 0xaaa598fe38f33fd2: add byte ptr [rax], al
    *(uint8_t*)0xaaa598fe38f33f90 = t678;
    *(uint8_t*)0xaaa598fe38f33f90 = t678;

    // 0xaaa598fe38f33fd4: add byte ptr [rax], al
    *(uint8_t*)0xaaa598fe38f33f90 = t679;
    *(uint8_t*)0xaaa598fe38f33f90 = t679;

    // 0xaaa598fe38f33fd6: add byte ptr [rax], al
    *(uint8_t*)0xaaa598fe38f33f90 = t680;
    *(uint8_t*)0xaaa598fe38f33f90 = t680;

    // 0xaaa598fe38f33fd8: add byte ptr [rax], al
    *(uint8_t*)0xaaa598fe38f33f90 = t681;
    *(uint8_t*)0xaaa598fe38f33f90 = t681;

    // 0xaaa598fe38f33fda: add byte ptr [rax], al
    *(uint8_t*)0xaaa598fe38f33f90 = t682;
    *(uint8_t*)0xaaa598fe38f33f90 = t682;

    // 0xaaa598fe38f33fdc: add byte ptr [rax], al
    *(uint8_t*)0xaaa598fe38f33f90 = t683;
    *(uint8_t*)0xaaa598fe38f33f90 = t683;

    // 0xaaa598fe38f33fde: add byte ptr [rax], al
    *(uint8_t*)0xaaa598fe38f33f90 = t684;
    *(uint8_t*)0xaaa598fe38f33f90 = t684;

    // 0xaaa598fe38f33fe0: add byte ptr [rax], al
    *(uint8_t*)0xaaa598fe38f33f90 = t685;
    *(uint8_t*)0xaaa598fe38f33f90 = t685;

    // 0xaaa598fe38f33fe2: add byte ptr [rax], al
    *(uint8_t*)0xaaa598fe38f33f90 = t686;
    *(uint8_t*)0xaaa598fe38f33f90 = t686;

    // 0xaaa598fe38f33fe4: add byte ptr [rax], al
    *(uint8_t*)0xaaa598fe38f33f90 = t687;
    *(uint8_t*)0xaaa598fe38f33f90 = t687;
```
