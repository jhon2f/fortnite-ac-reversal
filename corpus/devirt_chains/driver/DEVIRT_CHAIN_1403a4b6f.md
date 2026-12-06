# Devirtualized pseudocode — chain driver_1403a4b6f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403a4b6f` |
| seed | `0x4958c083fd6ccf33` |
| insns_emulated | `3009` |
| expected_insns | `941` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x3f2f58633fec53f1` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 888 |
| raw mem_writes | 5126 |
| stmts after lifting | 2086 |
| constant-only writes before fold | 1075 |
| constant-only writes after fold  | 1075 |
| byte-stores coalesced | 105 |
| stmts killed by DCE | 531 |
| CSE duplicate RHS avoided | 74 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.56 |

## Final register state (meta.final_regs)

```
   rax = 0x3f2f58633fec4445
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x3f2f58633fec53f3
```

## CSE common sub-expressions

```
    t1 = (v2866 - v2831)
    t2 = (v2887 + v2868)
    t3 = (v2889 - v2839)
    t4 = (v2868 + v2928)
    t5 = (v2930 - v2839)
    t6 = (v2839 + v2831)
    t7 = (v2968 + v2954)
    t8 = (v3048 ^ v3046)
    t9 = (v3050 * v3046)
   t10 = (v3061 >> 0x3c)
   t11 = (v3070 >> 0x20)
   t12 = (v3072 >> (zext<64>(extract<7:0>(v3063)) & 0x3f))
   t13 = (v3088 ^ v3086)
   t14 = (v3092 * v3086)
   t15 = (v3103 >> 0x3c)
   t16 = (v3112 >> 0x20)
   t17 = (v3114 >> (zext<64>(extract<7:0>(v3105)) & 0x3f))
   t18 = (v3079 ^ v3057)
   t19 = (v3128 * v3046)
   t20 = (v3121 ^ v3099)
   t21 = (v3139 * v3086)
   t22 = (v3146 ^ v3135)
   t23 = (v3157 ^ v3150)
   t24 = (v3168 ^ v3166)
   t25 = (v3170 * v3166)
   t26 = (v3181 >> 0x3c)
   t27 = (v3190 >> 0x20)
   t28 = (v3192 >> (zext<64>(extract<7:0>(v3183)) & 0x3f))
   t29 = (v3199 ^ v3177)
   t30 = (v3206 * v3166)
   t31 = (v3213 ^ v3135)
   t32 = (v3235 ^ v3228)
   t33 = (v3237 | v3159)
   t34 = concat(extract<63:8>(v3159), ((v3269 == 1) ? 0x1 : 0x0))
   t35 = (v3275 ^ v3273)
   t36 = (v3277 * v3273)
   t37 = (v3288 >> 0x3c)
   t38 = (v3297 >> 0x20)
   t39 = (v3299 >> (zext<64>(extract<7:0>(v3290)) & 0x3f))
   t40 = (v3306 ^ v3284)
   t41 = (v3313 * v3273)
   t42 = concat(extract<63:8>(v3159), (((v3269 == 1) ? 0x1 : 0x0) & 0x1))
   t43 = (v3320 ^ v3135)
   t44 = concat(0x0, ((v3346 == 1) ? 0x1 : 0x0))
   t45 = zext<?>(v3353)
   t46 = zext<?>(v3356)
   t47 = (v3377 ^ v3375)
   t48 = (v3379 * v3375)
   t49 = (v3390 >> 0x3c)
   t50 = (v3399 >> 0x20)
   t51 = (v3401 >> (zext<64>(extract<7:0>(v3392)) & 0x3f))
   t52 = (v3417 ^ v3415)
   t53 = (v3419 * v3415)
   t54 = (v3430 >> 0x3c)
   t55 = (v3439 >> 0x20)
   t56 = (v3441 >> (zext<64>(extract<7:0>(v3432)) & 0x3f))
   t57 = (v3408 ^ v3386)
   t58 = (v3455 * v3375)
   t59 = (v3448 ^ v3426)
   t60 = (v3466 * v3415)
   t61 = (v3462 ^ v3473)
   t62 = (v3484 ^ v3477)
   t63 = (v3506 ^ v3493)
   t64 = (v3508 * v3493)
   t65 = (v3519 >> 0x3c)
   t66 = (v3528 >> 0x20)
   t67 = (v3530 >> (zext<64>(extract<7:0>(v3521)) & 0x3f))
   t68 = (v3537 ^ v3515)
   t69 = (v3544 * v3493)
   t70 = (v3551 ^ v3473)
   t71 = (v3575 ^ v3555)
   t72 = (v3577 | v3486)
   t73 = concat(extract<63:8>(v3604), ((v3609 == 1) ? 0x1 : 0x0))
   t74 = (v3615 ^ v3613)
   t75 = (v3617 * v3613)
   t76 = (v3628 >> 0x3c)
   t77 = (v3637 >> 0x20)
   t78 = (v3639 >> (zext<64>(extract<7:0>(v3630)) & 0x3f))
   t79 = (v3646 ^ v3624)
   t80 = (v3653 * v3613)
   t81 = concat(extract<63:8>(v3604), (((v3609 == 1) ? 0x1 : 0x0) & 0x1))
   t82 = (v3660 ^ v3562)
   t83 = concat(0x0, ((v3686 == 1) ? 0x1 : 0x0))
   t84 = zext<?>(v3693)
   t85 = zext<?>(v3696)
   t86 = (v4128 | v3357)
   t87 = (v4135 | v4064)
   t88 = (v4167 * v4149)
   t89 = (v4173 + v4169)
   t90 = (v4183 * v2058)
   t91 = (v5666 ^ v5662)
   t92 = (v5668 * v5662)
   t93 = (v5679 >> 0x3c)
   t94 = (v5688 >> 0x20)
   t95 = (v5690 >> (zext<64>(extract<7:0>(v5681)) & 0x3f))
   t96 = (v5697 ^ v5675)
   t97 = (v5717 * v5662)
   t98 = (v5730 ^ v5728)
   t99 = (v5732 * v5728)
  t100 = (v5743 >> 0x3c)
  t101 = (v5752 >> 0x20)
  t102 = (v5754 >> (zext<64>(extract<7:0>(v5745)) & 0x3f))
  t103 = (v5724 ^ v3135)
  t104 = (v5761 ^ v5739)
  t105 = (v5786 * v5728)
  t106 = (v5793 ^ v3473)
  t107 = (v5836 + v5768)
  t108 = (v5844 * v3357)
  t109 = (v5826 - v5852)
  t110 = (v5864 + v5856)
  t111 = (v5797 + v5856)
  t112 = (v5878 - v5874)
  t113 = (v5894 + v5886)
  t114 = (v5896 * v3697)
  t115 = (v5874 + v5904)
  t116 = (v5910 - v5908)
  t117 = (v5920 + v5912)
  t118 = (v5856 + v5981)
  t119 = (v5999 - v5874)
  t120 = (v6007 - v5904)
  t121 = (v6035 + v6027)
  t122 = (v6071 + v5852)
  t123 = (v6079 + v5908)
  t124 = (v6103 + v6095)
  t125 = (v6166 - v6206)
  t126 = (v6224 - v6202)
  t127 = (v6248 * v6250)
  t128 = (v6232 + v6252)
  t129 = (v6240 - v6252)
  t130 = (v6214 - v6252)
  t131 = (v6256 + v6282)
  t132 = (v6272 - v6282)
  t133 = (v6311 | v6250)
  t134 = (v6318 | v6325)
  t135 = (v6294 * v6334)
  t136 = (v6341 + v6286)
  t137 = (v6379 - v6377)
  t138 = (v6381 * v6389)
  t139 = (v6396 + v6377)
  t140 = (v6432 * v6434)
  t141 = (v6440 + v6436)
  t142 = (v6442 * v4392)
  t143 = (v6490 & v6488)
  t144 = (v6478 & v6488)
  t145 = (v6467 >> 0x2a)
  t146 = zext<?>(v6522)
  t147 = zext<?>(v6538)
  t148 = zext<?>(v6562)
  t149 = (v6563 << 0x2a)
  t150 = (v6585 - v6578)
  t151 = (v6587 * v6389)
  t152 = (v6595 + v6578)
  t153 = (v6700 * v6702)
  t154 = (v6676 + v6704)
  t155 = (v6692 - v6704)
  t156 = (v6684 - v6704)
  t157 = (v6708 + v6732)
  t158 = (v6724 - v6732)
  t159 = (v6744 * v6334)
  t160 = (v6752 + v6736)
  t161 = concat(extract<63:8>(v6736), 0x0)
  t162 = zext<?>(v6777)
  t163 = concat(extract<63:8>(v6778), 0x0)
  t164 = zext<?>(v6787)
  t165 = concat(extract<63:8>(v6788), 0x0)
  t166 = concat(extract<63:8>(v6736), 0xff)
  t167 = concat(extract<63:8>(v6736), 0x7)
  t168 = concat(extract<63:8>(v6704), 0x0)
  t169 = zext<?>(v6839)
  t170 = concat(extract<63:8>(v6840), 0x0)
  t171 = zext<?>(v6850)
  t172 = concat(extract<63:8>(v6851), 0x0)
  t173 = concat(extract<63:8>(v6778), 0x1)
  t174 = concat(extract<63:8>(v6788), 0xff)
  t175 = concat(extract<63:8>(v6788), 0x7)
  t176 = (v7050 - v7043)
  t177 = (v7052 * v6389)
  t178 = (v7060 + v7043)
  t179 = zext<?>(v7094)
  t180 = zext<?>(v7103)
  t181 = (v7112 * v7104)
  t182 = (v7118 * v7104)
  t183 = (v7120 + v7092)
  t184 = (v7124 * v6434)
  t185 = (v7132 + v7114)
  t186 = (v7155 * v6434)
  t187 = (v7161 + v7157)
  t188 = (v7163 * v2831)
  t189 = (v7186 * v6434)
  t190 = (v7192 + v7188)
  t191 = (v7194 * v5508)
  t192 = (v7221 * v6389)
  t193 = (v7252 + v5768)
  t194 = (v7254 * v6702)
  t195 = (v7266 - v7262)
  t196 = (v7282 - v7262)
  t197 = (v7294 - v7292)
  t198 = (v7310 + v7302)
  t199 = (v7262 + v7292)
  t200 = (v7336 + v7328)
  t201 = (v7458 * v6702)
  t202 = (v7448 - v7466)
  t203 = (v7478 + v7470)
  t204 = (v7470 - v7488)
  t205 = (v7500 + v7492)
  t206 = (v7502 * v3697)
  t207 = (v7492 - v7510)
  t208 = (v7522 + v7514)
  t209 = (v7546 + v7544)
  t210 = (v7570 + v7466)
  t211 = (v7578 + v7488)
  t212 = (v7586 + v7510)
  t213 = (v7618 + v7610)
  t214 = (v7620 + v6119)
  t215 = extract<63:56>(v2048)
  t216 = extract<55:48>(v2048)
  t217 = extract<47:40>(v2048)
  t218 = extract<39:32>(v2048)
  t219 = extract<31:24>(v2048)
  t220 = extract<23:16>(v2048)
  t221 = extract<15:8>(v2048)
  t222 = extract<63:56>(v2050)
  t223 = extract<55:48>(v2050)
  t224 = extract<47:40>(v2050)
  t225 = extract<39:32>(v2050)
  t226 = extract<31:24>(v2050)
  t227 = extract<23:16>(v2050)
  t228 = extract<15:8>(v2050)
  t229 = extract<63:56>(v2054)
  t230 = extract<55:48>(v2054)
  t231 = extract<47:40>(v2054)
  t232 = extract<39:32>(v2054)
  t233 = extract<31:24>(v2054)
  t234 = extract<23:16>(v2054)
  t235 = extract<15:8>(v2054)
  t236 = extract<63:56>(v2058)
  t237 = extract<55:48>(v2058)
  t238 = extract<47:40>(v2058)
  t239 = extract<39:32>(v2058)
  t240 = extract<31:24>(v2058)
  t241 = extract<23:16>(v2058)
  t242 = extract<15:8>(v2058)
  t243 = extract<63:56>(v2056)
  t244 = extract<55:48>(v2056)
  t245 = extract<47:40>(v2056)
  t246 = extract<39:32>(v2056)
  t247 = extract<31:24>(v2056)
  t248 = extract<23:16>(v2056)
  t249 = extract<15:8>(v2056)
  t250 = extract<63:56>(v2051)
  t251 = extract<55:48>(v2051)
  t252 = extract<47:40>(v2051)
  t253 = extract<39:32>(v2051)
  t254 = extract<31:24>(v2051)
  t255 = extract<23:16>(v2051)
  t256 = extract<15:8>(v2051)
  t257 = extract<63:56>(v2053)
  t258 = extract<55:48>(v2053)
  t259 = extract<47:40>(v2053)
  t260 = extract<39:32>(v2053)
  t261 = extract<31:24>(v2053)
  t262 = extract<23:16>(v2053)
  t263 = extract<15:8>(v2053)
  t264 = extract<63:56>(v2055)
  t265 = extract<55:48>(v2055)
  t266 = extract<47:40>(v2055)
  t267 = extract<39:32>(v2055)
  t268 = extract<31:24>(v2055)
  t269 = extract<23:16>(v2055)
  t270 = extract<15:8>(v2055)
  t271 = extract<63:56>(v2057)
  t272 = extract<55:48>(v2057)
  t273 = extract<47:40>(v2057)
  t274 = extract<39:32>(v2057)
  t275 = extract<31:24>(v2057)
  t276 = extract<23:16>(v2057)
  t277 = extract<15:8>(v2057)
  t278 = extract<63:56>(v2403)
  t279 = extract<55:48>(v2403)
  t280 = extract<47:40>(v2403)
  t281 = extract<39:32>(v2403)
  t282 = extract<31:24>(v2403)
  t283 = extract<23:16>(v2403)
  t284 = extract<15:8>(v2403)
  t285 = extract<63:56>(v2059)
  t286 = extract<55:48>(v2059)
  t287 = extract<47:40>(v2059)
  t288 = extract<39:32>(v2059)
  t289 = extract<31:24>(v2059)
  t290 = extract<23:16>(v2059)
  t291 = extract<15:8>(v2059)
  t292 = extract<63:56>(v2049)
  t293 = extract<55:48>(v2049)
  t294 = extract<47:40>(v2049)
  t295 = extract<39:32>(v2049)
  t296 = extract<31:24>(v2049)
  t297 = extract<23:16>(v2049)
  t298 = extract<15:8>(v2049)
  t299 = extract<63:56>(v2831)
  t300 = extract<55:48>(v2831)
  t301 = extract<47:40>(v2831)
  t302 = extract<39:32>(v2831)
  t303 = extract<31:24>(v2831)
  t304 = extract<23:16>(v2831)
  t305 = extract<15:8>(v2831)
  t306 = extract<63:56>(v2976)
  t307 = extract<55:48>(v2976)
  t308 = extract<47:40>(v2976)
  t309 = extract<39:32>(v2976)
  t310 = extract<31:24>(v2976)
  t311 = extract<23:16>(v2976)
  t312 = extract<15:8>(v2976)
  t313 = extract<63:56>(v3135)
  t314 = extract<55:48>(v3135)
  t315 = extract<47:40>(v3135)
  t316 = extract<39:32>(v3135)
  t317 = extract<31:24>(v3135)
  t318 = extract<23:16>(v3135)
  t319 = extract<15:8>(v3135)
  t320 = (v3331 - v3338)
  t321 = (((v3269 == 1) ? 0x1 : 0x0) & 0x1)
  t322 = zext<?>(v3352)
  t323 = (extract<31:0>(v3350) & v3353)
  t324 = extract<63:56>(v3357)
  t325 = extract<55:48>(v3357)
  t326 = extract<47:40>(v3357)
  t327 = extract<39:32>(v3357)
  t328 = extract<31:24>(v3356)
  t329 = extract<23:16>(v3356)
  t330 = extract<15:8>(v3356)
  t331 = extract<63:56>(v3090)
  t332 = extract<55:48>(v3090)
  t333 = extract<47:40>(v3090)
  t334 = extract<39:32>(v3090)
  t335 = extract<31:24>(v3090)
  t336 = extract<23:16>(v3090)
  t337 = extract<15:8>(v3090)
  t338 = extract<63:56>(v3473)
  t339 = extract<55:48>(v3473)
  t340 = extract<47:40>(v3473)
  t341 = extract<39:32>(v3473)
  t342 = extract<31:24>(v3473)
  t343 = extract<23:16>(v3473)
  t344 = extract<15:8>(v3473)
  t345 = (v3671 - v3678)
  t346 = (((v3609 == 1) ? 0x1 : 0x0) & 0x1)
  t347 = zext<?>(v3692)
  t348 = (extract<31:0>(v3690) & v3693)
  t349 = extract<63:56>(v3697)
  t350 = extract<55:48>(v3697)
  t351 = extract<47:40>(v3697)
  t352 = extract<39:32>(v3697)
  t353 = extract<31:24>(v3696)
  t354 = extract<23:16>(v3696)
  t355 = extract<15:8>(v3696)
  t356 = extract<63:56>(v4064)
  t357 = extract<55:48>(v4064)
  t358 = extract<47:40>(v4064)
  t359 = extract<39:32>(v4064)
  t360 = extract<63:56>(v4149)
  t361 = extract<55:48>(v4149)
  t362 = extract<47:40>(v4149)
  t363 = extract<39:32>(v4149)
  t364 = extract<31:24>(v4149)
  t365 = extract<23:16>(v4149)
  t366 = extract<15:8>(v4149)
  t367 = extract<63:56>(v4634)
  t368 = extract<55:48>(v4634)
  t369 = extract<47:40>(v4634)
  t370 = extract<39:32>(v4634)
  t371 = extract<31:24>(v4634)
  t372 = extract<23:16>(v4634)
  t373 = extract<15:8>(v4634)
  t374 = extract<63:56>(v5443)
  t375 = extract<55:48>(v5443)
  t376 = extract<47:40>(v5443)
  t377 = extract<39:32>(v5443)
  t378 = extract<31:24>(v5443)
  t379 = extract<23:16>(v5443)
  t380 = extract<15:8>(v5443)
  t381 = extract<63:56>(v5456)
  t382 = extract<55:48>(v5456)
  t383 = extract<47:40>(v5456)
  t384 = extract<39:32>(v5456)
  t385 = extract<31:24>(v5456)
  t386 = extract<23:16>(v5456)
  t387 = extract<15:8>(v5456)
  t388 = extract<63:56>(v5469)
  t389 = extract<55:48>(v5469)
  t390 = extract<47:40>(v5469)
  t391 = extract<39:32>(v5469)
  t392 = extract<31:24>(v5469)
  t393 = extract<23:16>(v5469)
  t394 = extract<15:8>(v5469)
  t395 = extract<63:56>(v5482)
  t396 = extract<55:48>(v5482)
  t397 = extract<47:40>(v5482)
  t398 = extract<39:32>(v5482)
  t399 = extract<31:24>(v5482)
  t400 = extract<23:16>(v5482)
  t401 = extract<15:8>(v5482)
  t402 = extract<63:56>(v5495)
  t403 = extract<55:48>(v5495)
  t404 = extract<47:40>(v5495)
  t405 = extract<39:32>(v5495)
  t406 = extract<31:24>(v5495)
  t407 = extract<23:16>(v5495)
  t408 = extract<15:8>(v5495)
  t409 = extract<63:56>(v5508)
  t410 = extract<55:48>(v5508)
  t411 = extract<47:40>(v5508)
  t412 = extract<39:32>(v5508)
  t413 = extract<31:24>(v5508)
  t414 = extract<23:16>(v5508)
  t415 = extract<15:8>(v5508)
  t416 = extract<63:56>(v5521)
  t417 = extract<55:48>(v5521)
  t418 = extract<47:40>(v5521)
  t419 = extract<39:32>(v5521)
  t420 = extract<31:24>(v5521)
  t421 = extract<23:16>(v5521)
  t422 = extract<15:8>(v5521)
  t423 = extract<63:56>(v5768)
  t424 = extract<55:48>(v5768)
  t425 = extract<47:40>(v5768)
  t426 = extract<39:32>(v5768)
  t427 = extract<31:24>(v5768)
  t428 = extract<23:16>(v5768)
  t429 = extract<15:8>(v5768)
  t430 = extract<63:56>(v6119)
  t431 = extract<55:48>(v6119)
  t432 = extract<47:40>(v6119)
  t433 = extract<39:32>(v6119)
  t434 = extract<31:24>(v6119)
  t435 = extract<23:16>(v6119)
  t436 = extract<15:8>(v6119)
  t437 = extract<63:56>(v6345)
  t438 = extract<55:48>(v6345)
  t439 = extract<47:40>(v6345)
  t440 = extract<39:32>(v6345)
  t441 = extract<31:24>(v6345)
  t442 = extract<23:16>(v6345)
  t443 = extract<15:8>(v6345)
  t444 = extract<63:56>(v6400)
  t445 = extract<55:48>(v6400)
  t446 = extract<47:40>(v6400)
  t447 = extract<39:32>(v6400)
  t448 = extract<31:24>(v6400)
  t449 = extract<23:16>(v6400)
  t450 = extract<15:8>(v6400)
  t451 = extract<63:56>(v6419)
  t452 = extract<55:48>(v6419)
  t453 = extract<47:40>(v6419)
  t454 = extract<39:32>(v6419)
  t455 = extract<31:24>(v6419)
  t456 = extract<23:16>(v6419)
  t457 = extract<15:8>(v6419)
  t458 = extract<63:56>(v6450)
  t459 = extract<55:48>(v6450)
  t460 = extract<47:40>(v6450)
  t461 = extract<39:32>(v6450)
  t462 = extract<31:24>(v6450)
  t463 = extract<23:16>(v6450)
  t464 = extract<15:8>(v6450)
  t465 = extract<31:0>(v6506)
  t466 = (v6499 - v6492)
  t467 = (extract<31:0>(v6506) + zext<?>(v6532))
  t468 = (v6538 - (v6522 + zext<?>(v6556)))
  t469 = extract<63:56>(v6599)
  t470 = extract<55:48>(v6599)
  t471 = extract<47:40>(v6599)
  t472 = extract<39:32>(v6599)
  t473 = extract<31:24>(v6599)
  t474 = extract<23:16>(v6599)
  t475 = extract<15:8>(v6599)
  t476 = extract<63:56>(v6756)
  t477 = extract<55:48>(v6756)
  t478 = extract<47:40>(v6756)
  t479 = extract<39:32>(v6756)
  t480 = extract<31:24>(v6756)
  t481 = extract<23:16>(v6756)
  t482 = extract<15:8>(v6756)
  t483 = extract<31:0>(v6775)
  t484 = extract<31:0>(v6821)
  t485 = extract<31:0>(v6842)
  t486 = extract<63:56>(v7064)
  t487 = extract<55:48>(v7064)
  t488 = extract<47:40>(v7064)
  t489 = extract<39:32>(v7064)
  t490 = extract<31:24>(v7064)
  t491 = extract<23:16>(v7064)
  t492 = extract<15:8>(v7064)
  t493 = (0x2abcec01 + extract<31:0>(v7092))
  t494 = (v7094 + 0x47cc0398)
  t495 = extract<63:56>(v7136)
  t496 = extract<55:48>(v7136)
  t497 = extract<47:40>(v7136)
  t498 = extract<39:32>(v7136)
  t499 = extract<31:24>(v7136)
  t500 = extract<23:16>(v7136)
  t501 = extract<15:8>(v7136)
  t502 = extract<63:56>(v7171)
  t503 = extract<55:48>(v7171)
  t504 = extract<47:40>(v7171)
  t505 = extract<39:32>(v7171)
  t506 = extract<31:24>(v7171)
  t507 = extract<23:16>(v7171)
  t508 = extract<15:8>(v7171)
  t509 = extract<63:56>(v7202)
  t510 = extract<55:48>(v7202)
  t511 = extract<47:40>(v7202)
  t512 = extract<39:32>(v7202)
  t513 = extract<31:24>(v7202)
  t514 = extract<23:16>(v7202)
  t515 = extract<15:8>(v7202)
  t516 = extract<63:56>(v7233)
  t517 = extract<55:48>(v7233)
  t518 = extract<47:40>(v7233)
  t519 = extract<39:32>(v7233)
  t520 = extract<31:24>(v7233)
  t521 = extract<23:16>(v7233)
  t522 = extract<15:8>(v7233)
  t523 = extract<63:56>(v7352)
  t524 = extract<55:48>(v7352)
  t525 = extract<47:40>(v7352)
  t526 = extract<39:32>(v7352)
  t527 = extract<31:24>(v7352)
  t528 = extract<23:16>(v7352)
  t529 = extract<15:8>(v7352)
  t530 = extract<7:0>(v7694)
  t531 = (0x2 * extract<7:0>(v7694))
  t532 = (0x3 * extract<7:0>(v7694))
  t533 = (0x4 * extract<7:0>(v7694))
  t534 = (0x5 * extract<7:0>(v7694))
  t535 = (0x6 * extract<7:0>(v7694))
  t536 = (0x7 * extract<7:0>(v7694))
  t537 = (0x8 * extract<7:0>(v7694))
  t538 = (0x9 * extract<7:0>(v7694))
  t539 = (0xa * extract<7:0>(v7694))
  t540 = (0xb * extract<7:0>(v7694))
  t541 = (0xc * extract<7:0>(v7694))
  t542 = (0xd * extract<7:0>(v7694))
  t543 = (0xe * extract<7:0>(v7694))
  t544 = (0xf * extract<7:0>(v7694))
  t545 = (0x10 * extract<7:0>(v7694))
  t546 = (0x11 * extract<7:0>(v7694))
  t547 = (0x12 * extract<7:0>(v7694))
  t548 = (0x13 * extract<7:0>(v7694))
  t549 = (0x14 * extract<7:0>(v7694))
  t550 = (0x15 * extract<7:0>(v7694))
  t551 = (0x16 * extract<7:0>(v7694))
  t552 = (0x17 * extract<7:0>(v7694))
  t553 = (0x18 * extract<7:0>(v7694))
  t554 = (0x19 * extract<7:0>(v7694))
  t555 = (0x1a * extract<7:0>(v7694))
  t556 = (0x1b * extract<7:0>(v7694))
  t557 = (0x1c * extract<7:0>(v7694))
  t558 = (0x1d * extract<7:0>(v7694))
  t559 = (0x1e * extract<7:0>(v7694))
  t560 = (0x1f * extract<7:0>(v7694))
  t561 = (0x20 * extract<7:0>(v7694))
  t562 = (0x21 * extract<7:0>(v7694))
  t563 = (0x22 * extract<7:0>(v7694))
  t564 = (0x23 * extract<7:0>(v7694))
  t565 = (0x24 * extract<7:0>(v7694))
  t566 = (0x25 * extract<7:0>(v7694))
  t567 = (0x26 * extract<7:0>(v7694))
  t568 = (0x27 * extract<7:0>(v7694))
  t569 = (0x28 * extract<7:0>(v7694))
  t570 = (0x29 * extract<7:0>(v7694))
  t571 = (0x2a * extract<7:0>(v7694))
  t572 = (0x2b * extract<7:0>(v7694))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14270e651: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1428b0b9d: mov rbp, rsp
    rbp = v2796;

    // 0x1428b0ba7: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1428b0bb3: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2057;

    // 0x1428b0bbb: mov r10, qword ptr [r12 + 0x158]
    r10 = v2059;

    // 0x1428b0bc3: mov r13, qword ptr [r12 + 0x1a8]
    r13 = v2757;

    // 0x1428b0bdb: mov rdx, rax
    rdx = v2846;

    // 0x1428b0bec: sub rax, rsi
    rax = t1;

    // 0x1428b0bfd: add rcx, rax
    rcx = t2;

    // 0x1428b0c00: sub rcx, r8
    rcx = t3;

    // 0x1428b0c22: add rax, rdx
    rax = t4;

    // 0x1428b0c25: sub rax, r8
    rax = t5;

    // 0x1428b0c28: sub rax, rcx
    rax = v2938;

    // 0x1428b0c2b: imul rax, r9
    rax = v2946;

    // 0x1428b0c2f: mov rdx, r9
    rdx = v2926;

    // 0x1428b0c32: add r8, rsi
    r8 = t6;

    // 0x1428b0c35: add r8, rcx
    r8 = v2960;

    // 0x1428b0c38: add r8, rax
    r8 = t7;

    // 0x1428b0c51: mov r14, rcx
    r14 = v3012;

    // 0x1428b0c74: mov rdi, r10
    rdi = v2833;

    // 0x1428b0c77: xor rdi, rax
    rdi = t8;

    // 0x1428b0c7a: imul rdi, rax
    rdi = t9;

    // 0x1428b0c7e: mov rcx, rdi
    rcx = v3057;

    // 0x1428b0c81: shr rcx, 0x3c
    rcx = t10;

    // 0x1428b0c85: mov rbx, rdi
    rbx = v3057;

    // 0x1428b0c88: shr rbx, 0x20
    rbx = t11;

    // 0x1428b0c8c: shr rbx, cl
    rbx = t12;

    // 0x1428b0c99: mov r9, r10
    r9 = v2833;

    // 0x1428b0c9c: mov r11, r10
    r11 = v2833;

    // 0x1428b0c9f: xor r9, r8
    r9 = t13;

    // 0x1428b0ca2: imul r9, r8
    r9 = t14;

    // 0x1428b0ca6: mov rcx, r9
    rcx = v3099;

    // 0x1428b0ca9: shr rcx, 0x3c
    rcx = t15;

    // 0x1428b0cad: mov r10, r9
    r10 = v3099;

    // 0x1428b0cb0: shr r10, 0x20
    r10 = t16;

    // 0x1428b0cb4: shr r10, cl
    r10 = t17;

    // 0x1428b0cb7: xor rbx, rdi
    rbx = t18;

    // 0x1428b0cba: imul rbx, rax
    rbx = t19;

    // 0x1428b0cbe: xor r10, r9
    r10 = t20;

    // 0x1428b0cc1: imul r10, r8
    r10 = t21;

    // 0x1428b0cc5: xor r10, rbx
    r10 = t22;

    // 0x1428b0cd2: xor rax, r10
    rax = t23;

    // 0x1428b0cdf: mov r8, r11
    r8 = v3090;

    // 0x1428b0ce2: xor r8, rdi
    r8 = t24;

    // 0x1428b0ce5: imul r8, rdi
    r8 = t25;

    // 0x1428b0ce9: mov rcx, r8
    rcx = v3177;

    // 0x1428b0cec: shr rcx, 0x3c
    rcx = t26;

    // 0x1428b0cf0: mov r9, r8
    r9 = v3177;

    // 0x1428b0cf3: shr r9, 0x20
    r9 = t27;

    // 0x1428b0cf7: shr r9, cl
    r9 = t28;

    // 0x1428b0cfa: xor r9, r8
    r9 = t29;

    // 0x1428b0cfd: imul r9, rdi
    r9 = t30;

    // 0x1428b0d05: xor r9, rbx
    r9 = t31;

    // 0x1428b0d12: xor rcx, r9
    rcx = t32;

    // 0x1428b0d1f: or rcx, rax
    rcx = t33;

    // 0x1428b0d22: sete al
    rax = t34;

    // 0x1428b0d2f: mov r8, r11
    r8 = v3090;

    // 0x1428b0d32: xor r8, rdi
    r8 = t35;

    // 0x1428b0d35: imul r8, rdi
    r8 = t36;

    // 0x1428b0d39: mov rcx, r8
    rcx = v3284;

    // 0x1428b0d3c: shr rcx, 0x3c
    rcx = t37;

    // 0x1428b0d40: mov r9, r8
    r9 = v3284;

    // 0x1428b0d43: shr r9, 0x20
    r9 = t38;

    // 0x1428b0d47: shr r9, cl
    r9 = t39;

    // 0x1428b0d4a: xor r9, r8
    r9 = t40;

    // 0x1428b0d4d: imul r9, rdi
    r9 = t41;

    // 0x1428b0d51: and al, dl
    rax = t42;

    // 0x1428b0d53: xor r9, rbx
    r9 = t43;

    // 0x1428b0d68: sete cl
    rcx = t44;

    // 0x1428b0d6b: movzx eax, al
    rax = t45;

    // 0x1428b0d6e: and ecx, eax
    rcx = t46;

    // 0x1428b0d7e: mov r8, r11
    r8 = v3090;

    // 0x1428b0d81: xor r8, rdi
    r8 = t47;

    // 0x1428b0d84: imul r8, rdi
    r8 = t48;

    // 0x1428b0d88: mov rcx, r8
    rcx = v3386;

    // 0x1428b0d8b: shr rcx, 0x3c
    rcx = t49;

    // 0x1428b0d8f: mov rax, r8
    rax = v3386;

    // 0x1428b0d92: shr rax, 0x20
    rax = t50;

    // 0x1428b0d96: shr rax, cl
    rax = t51;

    // 0x1428b0da3: mov rdx, r11
    rdx = v3090;

    // 0x1428b0da6: xor rdx, r9
    rdx = t52;

    // 0x1428b0da9: imul rdx, r9
    rdx = t53;

    // 0x1428b0dad: mov rcx, rdx
    rcx = v3426;

    // 0x1428b0db0: shr rcx, 0x3c
    rcx = t54;

    // 0x1428b0db4: mov r10, rdx
    r10 = v3426;

    // 0x1428b0db7: shr r10, 0x20
    r10 = t55;

    // 0x1428b0dbb: shr r10, cl
    r10 = t56;

    // 0x1428b0dbe: xor rax, r8
    rax = t57;

    // 0x1428b0dc1: imul rax, rdi
    rax = t58;

    // 0x1428b0dc5: xor r10, rdx
    r10 = t59;

    // 0x1428b0dc8: imul r10, r9
    r10 = t60;

    // 0x1428b0dcc: xor rax, r10
    rax = t61;

    // 0x1428b0dd9: xor r8, rax
    r8 = t62;

    // 0x1428b0dea: mov rdi, r11
    rdi = v3090;

    // 0x1428b0ded: xor rdi, rax
    rdi = t63;

    // 0x1428b0df0: imul rdi, rax
    rdi = t64;

    // 0x1428b0df4: mov rcx, rdi
    rcx = v3515;

    // 0x1428b0df7: shr rcx, 0x3c
    rcx = t65;

    // 0x1428b0dfb: mov r9, rdi
    r9 = v3515;

    // 0x1428b0dfe: shr r9, 0x20
    r9 = t66;

    // 0x1428b0e02: shr r9, cl
    r9 = t67;

    // 0x1428b0e05: xor r9, rdi
    r9 = t68;

    // 0x1428b0e08: imul r9, rax
    r9 = t69;

    // 0x1428b0e0c: xor r9, r10
    r9 = t70;

    // 0x1428b0e0f: mov rdx, r10
    rdx = v3473;

    // 0x1428b0e20: xor rax, r9
    rax = t71;

    // 0x1428b0e2d: or rax, r8
    rax = t72;

    // 0x1428b0e30: sete al
    rax = t73;

    // 0x1428b0e3d: mov r9, r11
    r9 = v3090;

    // 0x1428b0e40: xor r9, r8
    r9 = t74;

    // 0x1428b0e43: imul r9, r8
    r9 = t75;

    // 0x1428b0e47: mov rcx, r9
    rcx = v3624;

    // 0x1428b0e4a: shr rcx, 0x3c
    rcx = t76;

    // 0x1428b0e4e: mov r10, r9
    r10 = v3624;

    // 0x1428b0e51: shr r10, 0x20
    r10 = t77;

    // 0x1428b0e55: shr r10, cl
    r10 = t78;

    // 0x1428b0e58: xor r10, r9
    r10 = t79;

    // 0x1428b0e5b: imul r10, r8
    r10 = t80;

    // 0x1428b0e5f: and al, r14b
    rax = t81;

    // 0x1428b0e62: xor r10, rdx
    r10 = t82;

    // 0x1428b0e77: sete cl
    rcx = t83;

    // 0x1428b0e7a: movzx eax, al
    rax = t84;

    // 0x1428b0e7d: and ecx, eax
    rcx = t85;

    // 0x1428b0e7f: mov r14, rcx
    r14 = v3697;

    // 0x1428b0e89: mov rsi, qword ptr [r12 + 0x1a0]
    rsi = v2742;

    // 0x1428b0e9b: mov r9, rsi
    r9 = v3717;

    // 0x1428b0ea5: mov rcx, r9
    rcx = v3730;

    // 0x1428b0eac: mov rax, r9
    rax = v3730;

    // 0x1428b0ec0: mov r11, rsi
    r11 = v3717;

    // 0x1428b0eca: mov rcx, r11
    rcx = v3770;

    // 0x1428b0ed1: mov rdx, r11
    rdx = v3770;

    // 0x1428b0eec: mov r11, rdx
    r11 = v3817;

    // 0x1428b0f06: mov rdx, rsi
    rdx = v3717;

    // 0x1428b0f10: mov r9, rsi
    r9 = v3717;

    // 0x1428b0f1a: mov rcx, r9
    rcx = v3863;

    // 0x1428b0f21: mov r10, r9
    r10 = v3863;

    // 0x1428b0f35: mov rsi, r11
    rsi = v3828;

    // 0x1428b0f4c: mov rax, qword ptr [rbp - 0x10]
    rax = v3033;

    // 0x1428b0f66: mov r10, rdx
    r10 = v3841;

    // 0x1428b0f70: mov rcx, r10
    rcx = v3963;

    // 0x1428b0f77: mov r11, r10
    r11 = v3963;

    // 0x1428b0fba: or r14, rax
    r14 = v3704;

    // 0x1428b0fc4: mov r11, qword ptr [rbp - 0x28]
    r11 = v2846;

    // 0x1428b0fd8: or rcx, rdx
    rcx = v4106;

    // 0x1428b0fe9: or rcx, qword ptr [rbp - 0x30]
    rcx = t86;

    // 0x1428b0fed: or rcx, r14
    rcx = t87;

    // 0x1428b0ff0: or rcx, r9
    rcx = v4142;

    // 0x1428b1004: imul rax, rcx
    rax = t88;

    // 0x1428b1012: add rcx, rax
    rcx = t89;

    // 0x1428b1015: mov rsi, rcx
    rsi = v4175;

    // 0x1428b1025: mov r10, r12
    r10 = v2673;

    // 0x1428b1028: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x1428b1037: mov rax, r14
    rax = v4198;

    // 0x1428b1059: mov r8, rbx
    r8 = v4226;

    // 0x1428b1062: sub rcx, rdi
    rcx = v4238;

    // 0x1428b106f: add r15, rdi
    r15 = v4254;

    // 0x1428b1072: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2958;

    // 0x1428b1076: imul rcx, rdx
    rcx = v4246;

    // 0x1428b10a8: sub rcx, rax
    rcx = v4333;

    // 0x1428b10ae: add r12, rax
    r12 = v4353;

    // 0x1428b10b1: imul rcx, rdx
    rcx = v4345;

    // 0x1428b10b5: mov r8, rdx
    r8 = v4281;

    // 0x1428b10c8: mov rdx, qword ptr [r10 + 0xa8]
    rdx = v2315;

    // 0x1428b10f1: add r14, rcx
    r14 = v4385;

    // 0x1428b1111: imul rcx, r8
    rcx = v4473;

    // 0x1428b1122: mov r11, r13
    r11 = v2835;

    // 0x1428b113c: mov rdi, rbx
    rdi = v4226;

    // 0x1428b1145: imul r8, qword ptr [rbp - 0x20]
    r8 = v4525;

    // 0x1428b115e: add r14, rdi
    r14 = v4591;

    // 0x1428b1166: mov rax, qword ptr [rbp - 0x58]
    rax = v2818;

    // 0x1428b116a: mov r13, rax
    r13 = v4609;

    // 0x1428b1177: imul rsi, qword ptr [r10 + 0x88]
    rsi = t90;

    // 0x1428b118d: mov rcx, r9
    rcx = v4649;

    // 0x1428b119b: mov rsi, r15
    rsi = v4662;

    // 0x1428b11a9: add rsi, r10
    rsi = v4675;

    // 0x1428b11ac: mov rdi, rsi
    rdi = v4679;

    // 0x1428b11af: add rsi, rcx
    rsi = v4655;

    // 0x1428b1213: add r13, rax
    r13 = v4826;

    // 0x1428b121a: add r15, r13
    r15 = v4834;

    // 0x1428b121d: mov r13, qword ptr [rbp - 0x58]
    r13 = v2818;

    // 0x1428b1221: mov rax, r13
    rax = v4857;

    // 0x1428b1233: add r9, rax
    r9 = v4868;

    // 0x1428b1236: add r9, r15
    r9 = v4849;

    // 0x1428b1239: mov rax, rdx
    rax = v4726;

    // 0x1428b12d0: mov r10, qword ptr [rbp - 0x10]
    r10 = v4699;

    // 0x1428b12ec: imul r8, qword ptr [rbp - 0x18]
    r8 = v5204;

    // 0x1428b12f1: mov rsi, r13
    rsi = v4857;

    // 0x1428b1302: mov rax, rsi
    rax = v5212;

    // 0x1428b1308: mov r9, rax
    r9 = v5223;

    // 0x1428b131d: mov rdx, r13
    rdx = v4857;

    // 0x1428b1325: mov rdi, r13
    rdi = v4857;

    // 0x1428b133c: add rax, r9
    rax = v5228;

    // 0x1428b134b: lea rcx, [rax + rdi]
    rcx = v5303;

    // 0x1428b1352: add rdi, rdi
    rdi = v5307;

    // 0x1428b1355: mov rsi, rcx
    rsi = v5305;

    // 0x1428b1358: sub rcx, rdi
    rcx = v5305;

    // 0x1428b135e: mov rbx, rax
    rbx = v5287;

    // 0x1428b1371: mov rdi, rax
    rdi = v5287;

    // 0x1428b1393: mov rax, qword ptr [rbp - 0x60]
    rax = v4194;

    // 0x1428b1397: mov rsi, qword ptr [rax]
    rsi = v2710;

    // 0x1428b139e: mov r9, qword ptr [rax + 8]
    r9 = v2048;

    // 0x1428b13a2: mov rsi, qword ptr [rax + 0x30]
    rsi = v2050;

    // 0x1428b13ad: mov rsi, qword ptr [rax + 0x50]
    rsi = v2054;

    // 0x1428b13b8: mov rsi, qword ptr [rax + 0xe8]
    rsi = v2051;

    // 0x1428b13c6: mov rsi, qword ptr [rax + 0xf8]
    rsi = v2053;

    // 0x1428b13d1: mov rsi, qword ptr [rax + 0x100]
    rsi = v2055;

    // 0x1428b13df: mov rsi, qword ptr [rax + 0x150]
    rsi = v2403;

    // 0x1428b13ea: mov rsi, qword ptr [rax + 0x170]
    rsi = v2049;

    // 0x1428b13f8: mov rsi, qword ptr [rax + 0x198]
    rsi = v2729;

    // 0x1428b1410: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2976;

    // 0x1428b1424: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v4287;

    // 0x1428b1459: imul r15, qword ptr [rbp - 0x20]
    r15 = v5624;

    // 0x1428b147b: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3090;

    // 0x1428b147f: mov rsi, rdi
    rsi = v5664;

    // 0x1428b1482: xor rsi, rdx
    rsi = t91;

    // 0x1428b1485: imul rsi, rdx
    rsi = t92;

    // 0x1428b1489: mov rcx, rsi
    rcx = v5675;

    // 0x1428b148c: shr rcx, 0x3c
    rcx = t93;

    // 0x1428b1490: mov r10, rsi
    r10 = v5675;

    // 0x1428b1493: shr r10, 0x20
    r10 = t94;

    // 0x1428b1497: shr r10, cl
    r10 = t95;

    // 0x1428b14a8: xor r10, rsi
    r10 = t96;

    // 0x1428b14ab: imul r10, rdx
    r10 = t97;

    // 0x1428b14b9: mov rdx, rdi
    rdx = v5664;

    // 0x1428b14bc: xor rdx, rax
    rdx = t98;

    // 0x1428b14bf: imul rdx, rax
    rdx = t99;

    // 0x1428b14c3: mov rcx, rdx
    rcx = v5739;

    // 0x1428b14c6: shr rcx, 0x3c
    rcx = t100;

    // 0x1428b14ca: mov rsi, rdx
    rsi = v5739;

    // 0x1428b14cd: shr rsi, 0x20
    rsi = t101;

    // 0x1428b14d1: shr rsi, cl
    rsi = t102;

    // 0x1428b14d4: xor r10, qword ptr [rbp - 0x48]
    r10 = t103;

    // 0x1428b14dc: xor rsi, rdx
    rsi = t104;

    // 0x1428b14df: imul rsi, rax
    rsi = t105;

    // 0x1428b14e3: xor rsi, qword ptr [rbp - 0x40]
    rsi = t106;

    // 0x1428b14f1: mov r12, qword ptr [rbp - 0x28]
    r12 = v2846;

    // 0x1428b1503: add r8, r12
    r8 = v5812;

    // 0x1428b1506: imul r8, qword ptr [rbp - 0x88]
    r8 = v5814;

    // 0x1428b151e: add r15, r10
    r15 = t107;

    // 0x1428b1521: imul r15, qword ptr [rbp - 0x30]
    r15 = t108;

    // 0x1428b1526: sub r12, r15
    r12 = t109;

    // 0x1428b1533: add rax, r12
    rax = t110;

    // 0x1428b1536: imul rax, qword ptr [rbp - 0x38]
    rax = v5866;

    // 0x1428b153b: add rsi, r12
    rsi = t111;

    // 0x1428b153e: sub rsi, rax
    rsi = t112;

    // 0x1428b154b: add rdx, rsi
    rdx = t113;

    // 0x1428b154e: imul rdx, qword ptr [rbp - 0xa0]
    rdx = t114;

    // 0x1428b1556: lea r13, [rax + rdx]
    r13 = t115;

    // 0x1428b155a: mov rcx, r12
    rcx = v5856;

    // 0x1428b155d: sub rcx, r13
    rcx = t116;

    // 0x1428b156a: add rsi, rcx
    rsi = t117;

    // 0x1428b1577: mov rdi, qword ptr [rbp - 0x100]
    rdi = v3717;

    // 0x1428b1585: mov rcx, rdi
    rcx = v5941;

    // 0x1428b158c: mov r14, rdi
    r14 = v5941;

    // 0x1428b15a8: add r12, r14
    r12 = t118;

    // 0x1428b15ab: sub r12, rax
    r12 = t119;

    // 0x1428b15ae: sub r12, rdx
    r12 = t120;

    // 0x1428b15b9: sub r12, rsi
    r12 = v6015;

    // 0x1428b15c6: add rax, r12
    rax = t121;

    // 0x1428b15db: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2846;

    // 0x1428b15e3: add rcx, qword ptr [rbp - 0x10]
    rcx = v5428;

    // 0x1428b15ea: add rcx, r15
    rcx = t122;

    // 0x1428b15ed: add rcx, r13
    rcx = t123;

    // 0x1428b15f0: add rcx, rsi
    rcx = v6087;

    // 0x1428b15fd: add rsi, rcx
    rsi = t124;

    // 0x1428b1600: mov r13, qword ptr [rbp - 0x70]
    r13 = v4033;

    // 0x1428b1608: add rsi, rax
    rsi = v6105;

    // 0x1428b160f: mov rax, qword ptr [rbp - 0x80]
    rax = v2835;

    // 0x1428b161b: mov rax, r11
    rax = v5561;

    // 0x1428b1621: sub r9, rax
    r9 = v5441;

    // 0x1428b1624: mov rcx, r9
    rcx = v6166;

    // 0x1428b162b: mov r8, rdx
    r8 = v6057;

    // 0x1428b162e: add rax, rcx
    rax = v6176;

    // 0x1428b1631: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3090;

    // 0x1428b1635: sub rdx, rax
    rdx = v6190;

    // 0x1428b1638: mov r14, qword ptr [rbp - 0x88]
    r14 = v4115;

    // 0x1428b163f: imul rdx, r14
    rdx = v6192;

    // 0x1428b1643: add rcx, rdx
    rcx = v6202;

    // 0x1428b1646: sub r9, rcx
    r9 = t125;

    // 0x1428b1649: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5482;

    // 0x1428b164d: sub rcx, rax
    rcx = v6222;

    // 0x1428b1650: add rax, rdx
    rax = v6202;

    // 0x1428b1653: sub rcx, rdx
    rcx = t126;

    // 0x1428b1656: mov rdx, r9
    rdx = v6214;

    // 0x1428b1659: mov r12, qword ptr [rbp - 0x30]
    r12 = v3357;

    // 0x1428b165d: imul rdx, r12
    rdx = t127;

    // 0x1428b1661: add rax, rdx
    rax = t128;

    // 0x1428b1664: sub rcx, rdx
    rcx = t129;

    // 0x1428b1667: sub r9, rdx
    r9 = t130;

    // 0x1428b166a: mov rdx, qword ptr [rbp - 0x38]
    rdx = v4093;

    // 0x1428b166e: imul rcx, rdx
    rcx = v6264;

    // 0x1428b1672: add rax, rcx
    rax = t131;

    // 0x1428b1675: sub r9, rcx
    r9 = t132;

    // 0x1428b1678: mov r15, r8
    r15 = v6180;

    // 0x1428b167b: or r15, rdx
    r15 = v6280;

    // 0x1428b1681: or r15, r12
    r15 = t133;

    // 0x1428b1684: mov rcx, qword ptr [rbp - 0x108]
    rcx = v4064;

    // 0x1428b168b: or r15, rcx
    r15 = t134;

    // 0x1428b168e: or rcx, r13
    rcx = v6325;

    // 0x1428b1691: imul r9, rcx
    r9 = t135;

    // 0x1428b1695: add r9, rax
    r9 = t136;

    // 0x1428b1698: mov r12, qword ptr [rbp - 0x60]
    r12 = v4194;

    // 0x1428b16a5: mov rax, qword ptr [rbp - 0x68]
    rax = v5508;

    // 0x1428b16a9: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v5443;

    // 0x1428b16b0: sub rdx, rax
    rdx = t137;

    // 0x1428b16b3: or r15, r13
    r15 = v6327;

    // 0x1428b16b6: imul rdx, r15
    rdx = t138;

    // 0x1428b16ba: add rdx, rax
    rdx = t139;

    // 0x1428b16c2: mov rax, qword ptr [rbp - 0xe8]
    rax = v4634;

    // 0x1428b16db: mov r13, qword ptr [rbp - 0x110]
    r13 = v4149;

    // 0x1428b16e2: imul rax, r13
    rax = t140;

    // 0x1428b16f0: add rdx, rax
    rdx = t141;

    // 0x1428b16f3: imul rdx, qword ptr [rbp - 0xf0]
    rdx = t142;

    // 0x1428b1703: mov rax, r11
    rax = v5561;

    // 0x1428b1706: mov r9, qword ptr [rbp - 0xb0]
    r9 = v5456;

    // 0x1428b170d: or rax, r9
    rax = v6467;

    // 0x1428b1710: lea rsi, [r11 + r9]
    rsi = v6467;

    // 0x1428b1714: mov rdi, rsi
    rdi = v6476;

    // 0x1428b1724: mov rax, r9
    rax = v6467;

    // 0x1428b1727: and rax, rdx
    rax = t143;

    // 0x1428b172a: and rdi, rdx
    rdi = t144;

    // 0x1428b172d: shr r9, 0x2a
    r9 = t145;

    // 0x1428b1738: or r10d, r9d
    r10 = t146;

    // 0x1428b173e: adc r11d, r9d
    r11 = t147;

    // 0x1428b1747: sbb r11d, r10d
    r11 = t148;

    // 0x1428b174a: shl r11, 0x2a
    r11 = t149;

    // 0x1428b174e: or r11, rsi
    r11 = v6571;

    // 0x1428b1751: mov rax, qword ptr [rbp - 0xb8]
    rax = v5469;

    // 0x1428b1758: sub rax, r11
    rax = t150;

    // 0x1428b175b: imul rax, r15
    rax = t151;

    // 0x1428b175f: add rax, r11
    rax = t152;

    // 0x1428b176a: mov r9, qword ptr [rbp - 0x58]
    r9 = v2818;

    // 0x1428b178e: add rax, r9
    rax = v6618;

    // 0x1428b1791: mov rdi, rsi
    rdi = v6632;

    // 0x1428b1794: sub rdi, r9
    rdi = v6644;

    // 0x1428b1797: mov r9, qword ptr [rbp - 0xc8]
    r9 = v5166;

    // 0x1428b179e: add r9, rdi
    r9 = v6654;

    // 0x1428b17a1: add rdi, rbx
    rdi = v5609;

    // 0x1428b17a4: imul r9, r14
    r9 = v6656;

    // 0x1428b17a8: add rax, r9
    rax = v6672;

    // 0x1428b17b1: mov r9, rsi
    r9 = v6684;

    // 0x1428b17b4: mov r8, qword ptr [rbp - 0x30]
    r8 = v3357;

    // 0x1428b17b8: imul r9, r8
    r9 = t153;

    // 0x1428b17bc: add rax, r9
    rax = t154;

    // 0x1428b17bf: sub rdi, r9
    rdi = t155;

    // 0x1428b17c2: sub rsi, r9
    rsi = t156;

    // 0x1428b17c5: imul rdi, qword ptr [rbp - 0x38]
    rdi = v6716;

    // 0x1428b17ca: add rax, rdi
    rax = t157;

    // 0x1428b17cd: sub rsi, rdi
    rsi = t158;

    // 0x1428b17d0: imul rsi, rcx
    rsi = t159;

    // 0x1428b17d4: add rsi, rax
    rsi = t160;

    // 0x1428b17df: mov al, byte ptr [rbp - 1]
    rax = t161;

    // 0x1428b17e2: mov edi, eax
    rdi = t162;

    // 0x1428b17e4: and dil, 7
    rdi = t163;

    // 0x1428b17e8: mov esi, eax
    rsi = t164;

    // 0x1428b17ea: shr sil, 3
    rsi = t165;

    // 0x1428b17ee: dec al
    rax = t166;

    // 0x1428b17f0: and al, 7
    rax = t167;

    // 0x1428b17f4: setne r9b
    r9 = t168;

    // 0x1428b17f8: add sil, r9b
    rsi = t165;

    // 0x1428b17fe: seta al
    rax = t161;

    // 0x1428b1801: mov ecx, esi
    rcx = t169;

    // 0x1428b1803: sub cl, al
    rcx = t170;

    // 0x1428b1805: mov r10d, ecx
    r10 = t171;

    // 0x1428b1808: shl cl, 3
    rcx = t170;

    // 0x1428b180b: or cl, dil
    rcx = t170;

    // 0x1428b180e: and r10b, 7
    r10 = t172;

    // 0x1428b1816: sete dil
    rdi = t173;

    // 0x1428b181a: and dil, r9b
    rdi = t163;

    // 0x1428b181d: dec sil
    rsi = t174;

    // 0x1428b1820: and sil, 7
    rsi = t175;

    // 0x1428b1828: setne r9b
    r9 = t168;

    // 0x1428b182c: or r9b, dil
    r9 = t168;

    // 0x1428b1832: seta dil
    rdi = t163;

    // 0x1428b1840: mov r11, qword ptr [rbp - 0x80]
    r11 = v2835;

    // 0x1428b1854: or dil, al
    rdi = t163;

    // 0x1428b1857: sub r9b, dil
    r9 = t168;

    // 0x1428b185a: shl r9b, 6
    r9 = t168;

    // 0x1428b185e: and cl, 0x3f
    rcx = t170;

    // 0x1428b1861: or cl, r9b
    rcx = t170;

    // 0x1428b1864: shl rsi, cl
    rsi = v6944;

    // 0x1428b1869: mov rcx, rsi
    rcx = v6988;

    // 0x1428b1885: mov rax, qword ptr [rbp - 0x18]
    rax = v5482;

    // 0x1428b1889: sub rax, rcx
    rax = t176;

    // 0x1428b188c: imul rax, r15
    rax = t177;

    // 0x1428b1890: add rax, rcx
    rax = t178;

    // 0x1428b189b: mov rax, r11
    rax = v6933;

    // 0x1428b18a3: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v5495;

    // 0x1428b18aa: add eax, esi
    rax = t179;

    // 0x1428b18ac: add eax, 0x47cc0398
    rax = t180;

    // 0x1428b18bb: imul rcx, rax
    rcx = t181;

    // 0x1428b18c9: imul rdx, rax
    rdx = t182;

    // 0x1428b18cd: add rdx, rsi
    rdx = t183;

    // 0x1428b18d0: imul rdx, r13
    rdx = t184;

    // 0x1428b18d4: add rdx, rcx
    rdx = t185;

    // 0x1428b18e9: imul rax, r13
    rax = t186;

    // 0x1428b18f7: add rcx, rax
    rcx = t187;

    // 0x1428b18fa: imul rcx, qword ptr [rbp - 0x118]
    rcx = t188;

    // 0x1428b1914: imul rax, r13
    rax = t189;

    // 0x1428b1922: add rcx, rax
    rcx = t190;

    // 0x1428b1925: imul rcx, qword ptr [rbp - 0x68]
    rcx = t191;

    // 0x1428b1932: mov rax, qword ptr [rbp - 0xd8]
    rax = v5521;

    // 0x1428b1939: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5573;

    // 0x1428b193d: sub rax, rcx
    rax = v7217;

    // 0x1428b1940: imul rax, r15
    rax = t192;

    // 0x1428b1944: add rax, rcx
    rax = v7229;

    // 0x1428b1959: add rax, qword ptr [rbp - 0x20]
    rax = t193;

    // 0x1428b195d: imul rax, r8
    rax = t194;

    // 0x1428b196b: sub rcx, rax
    rcx = t195;

    // 0x1428b196e: mov r10, qword ptr [rbp - 0x98]
    r10 = v4051;

    // 0x1428b1979: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v5534;

    // 0x1428b1980: sub rdi, rax
    rdi = t196;

    // 0x1428b1983: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5428;

    // 0x1428b1987: sub rdi, rcx
    rdi = v7284;

    // 0x1428b198a: sub rdi, rsi
    rdi = t197;

    // 0x1428b1997: add rdx, rdi
    rdx = t198;

    // 0x1428b199a: add rax, rsi
    rax = t199;

    // 0x1428b199d: add rax, rcx
    rax = v7320;

    // 0x1428b19aa: add rcx, rax
    rcx = t200;

    // 0x1428b19ad: mov r15, qword ptr [rbp - 0x70]
    r15 = v4033;

    // 0x1428b19b5: add rcx, rdx
    rcx = v7338;

    // 0x1428b19c0: mov r11, qword ptr [rbp - 0x90]
    r11 = v4196;

    // 0x1428b19f5: mov r9, qword ptr [rbp - 0x28]
    r9 = v2846;

    // 0x1428b1a15: add rax, r9
    rax = v7434;

    // 0x1428b1a18: imul rax, r14
    rax = v7436;

    // 0x1428b1a2c: imul rcx, r8
    rcx = t201;

    // 0x1428b1a30: sub r9, rcx
    r9 = t202;

    // 0x1428b1a3d: add rdx, r9
    rdx = t203;

    // 0x1428b1a40: imul rdx, qword ptr [rbp - 0x38]
    rdx = v7480;

    // 0x1428b1a45: sub r9, rdx
    r9 = t204;

    // 0x1428b1a52: add rsi, r9
    rsi = t205;

    // 0x1428b1a55: imul rsi, qword ptr [rbp - 0xa0]
    rsi = t206;

    // 0x1428b1a5d: sub r9, rsi
    r9 = t207;

    // 0x1428b1a6a: add rdi, r9
    rdi = t208;

    // 0x1428b1a71: sub r9, rdi
    r9 = v7514;

    // 0x1428b1a74: mov r10, r9
    r10 = v7536;

    // 0x1428b1a81: add r9, r10
    r9 = t209;

    // 0x1428b1a88: mov r10, rbx
    r10 = v7424;

    // 0x1428b1a8b: add r10, r11
    r10 = v7371;

    // 0x1428b1a91: add r10, rcx
    r10 = t210;

    // 0x1428b1a94: add r10, rdx
    r10 = t211;

    // 0x1428b1a97: add r10, rsi
    r10 = t212;

    // 0x1428b1a9a: add r10, rdi
    r10 = v7594;

    // 0x1428b1a9d: add r10, r9
    r10 = v7602;

    // 0x1428b1aaa: add rax, r10
    rax = t213;

    // 0x1428b1aad: add rax, qword ptr [rbp - 0x40]
    rax = t214;

    // 0x1428b1ab8: pop rbp
    rbp = v2057;

    // 0x14040a5f7: mov rsp, r12
    rsp = v6353;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6345;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6400;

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
    rsi = v6419;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6599;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6756;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7064;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7136;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7171;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7202;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7233;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14040a607: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t215;
    *(uint8_t*)0x7fff001fee4e = t216;
    *(uint8_t*)0x7fff001fee4d = t217;
    *(uint8_t*)0x7fff001fee4c = t218;
    *(uint8_t*)0x7fff001fee4b = t219;
    *(uint8_t*)0x7fff001fee4a = t220;
    *(uint8_t*)0x7fff001fee49 = t221;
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
    *(uint8_t*)0x7fff001fee77 = t222;
    *(uint8_t*)0x7fff001fee76 = t223;
    *(uint8_t*)0x7fff001fee75 = t224;
    *(uint8_t*)0x7fff001fee74 = t225;
    *(uint8_t*)0x7fff001fee73 = t226;
    *(uint8_t*)0x7fff001fee72 = t227;
    *(uint8_t*)0x7fff001fee71 = t228;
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
    *(uint8_t*)0x7fff001fee97 = t229;
    *(uint8_t*)0x7fff001fee96 = t230;
    *(uint8_t*)0x7fff001fee95 = t231;
    *(uint8_t*)0x7fff001fee94 = t232;
    *(uint8_t*)0x7fff001fee93 = t233;
    *(uint8_t*)0x7fff001fee92 = t234;
    *(uint8_t*)0x7fff001fee91 = t235;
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
    *(uint8_t*)0x7fff001feecf = t236;
    *(uint8_t*)0x7fff001feece = t237;
    *(uint8_t*)0x7fff001feecd = t238;
    *(uint8_t*)0x7fff001feecc = t239;
    *(uint8_t*)0x7fff001feecb = t240;
    *(uint8_t*)0x7fff001feeca = t241;
    *(uint8_t*)0x7fff001feec9 = t242;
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
    *(uint8_t*)0x7fff001fee27 = t243;
    *(uint8_t*)0x7fff001fee26 = t244;
    *(uint8_t*)0x7fff001fee25 = t245;
    *(uint8_t*)0x7fff001fee24 = t246;
    *(uint8_t*)0x7fff001fee23 = t247;
    *(uint8_t*)0x7fff001fee22 = t248;
    *(uint8_t*)0x7fff001fee21 = t249;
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
    *(uint8_t*)0x7fff001fef2f = t250;
    *(uint8_t*)0x7fff001fef2e = t251;
    *(uint8_t*)0x7fff001fef2d = t252;
    *(uint8_t*)0x7fff001fef2c = t253;
    *(uint8_t*)0x7fff001fef2b = t254;
    *(uint8_t*)0x7fff001fef2a = t255;
    *(uint8_t*)0x7fff001fef29 = t256;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t257;
    *(uint8_t*)0x7fff001fef3e = t258;
    *(uint8_t*)0x7fff001fef3d = t259;
    *(uint8_t*)0x7fff001fef3c = t260;
    *(uint8_t*)0x7fff001fef3b = t261;
    *(uint8_t*)0x7fff001fef3a = t262;
    *(uint8_t*)0x7fff001fef39 = t263;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t264;
    *(uint8_t*)0x7fff001fef46 = t265;
    *(uint8_t*)0x7fff001fef45 = t266;
    *(uint8_t*)0x7fff001fef44 = t267;
    *(uint8_t*)0x7fff001fef43 = t268;
    *(uint8_t*)0x7fff001fef42 = t269;
    *(uint8_t*)0x7fff001fef41 = t270;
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
    *(uint8_t*)0x7fff001fef67 = t271;
    *(uint8_t*)0x7fff001fef66 = t272;
    *(uint8_t*)0x7fff001fef65 = t273;
    *(uint8_t*)0x7fff001fef64 = t274;
    *(uint8_t*)0x7fff001fef63 = t275;
    *(uint8_t*)0x7fff001fef62 = t276;
    *(uint8_t*)0x7fff001fef61 = t277;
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
    *(uint8_t*)0x7fff001fef97 = t278;
    *(uint8_t*)0x7fff001fef96 = t279;
    *(uint8_t*)0x7fff001fef95 = t280;
    *(uint8_t*)0x7fff001fef94 = t281;
    *(uint8_t*)0x7fff001fef93 = t282;
    *(uint8_t*)0x7fff001fef92 = t283;
    *(uint8_t*)0x7fff001fef91 = t284;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t285;
    *(uint8_t*)0x7fff001fef9e = t286;
    *(uint8_t*)0x7fff001fef9d = t287;
    *(uint8_t*)0x7fff001fef9c = t288;
    *(uint8_t*)0x7fff001fef9b = t289;
    *(uint8_t*)0x7fff001fef9a = t290;
    *(uint8_t*)0x7fff001fef99 = t291;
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
    *(uint8_t*)0x7fff001fefb7 = t292;
    *(uint8_t*)0x7fff001fefb6 = t293;
    *(uint8_t*)0x7fff001fefb5 = t294;
    *(uint8_t*)0x7fff001fefb4 = t295;
    *(uint8_t*)0x7fff001fefb3 = t296;
    *(uint8_t*)0x7fff001fefb2 = t297;
    *(uint8_t*)0x7fff001fefb1 = t298;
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

    // 0x1403a4b86: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14270e662: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14270e670: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14270e682: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x7f;
    *(uint8_t*)0x7fff001fefe6 = 0x71;
    *(uint8_t*)0x7fff001fefe5 = 0x6a;
    *(uint8_t*)0x7fff001fefe4 = 0x9;
    *(uint8_t*)0x7fff001fefe3 = 0xa9;
    *(uint8_t*)0x7fff001fefe2 = 0xfe;
    *(uint8_t*)0x7fff001fefe1 = 0x7b;
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x14270e697: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2757;

    // 0x1428b0b9c: push rbp
    *(uint8_t*)0x7fff001fee37 = t271;
    *(uint8_t*)0x7fff001fee36 = t272;
    *(uint8_t*)0x7fff001fee35 = t273;
    *(uint8_t*)0x7fff001fee34 = t274;
    *(uint8_t*)0x7fff001fee33 = t275;
    *(uint8_t*)0x7fff001fee32 = t276;
    *(uint8_t*)0x7fff001fee31 = t277;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1428b0baf: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v2818;

    // 0x1428b0bde: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v2846;

    // 0x1428b0bef: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t299;
    *(uint8_t*)0x7fff001fed1e = t300;
    *(uint8_t*)0x7fff001fed1d = t301;
    *(uint8_t*)0x7fff001fed1c = t302;
    *(uint8_t*)0x7fff001fed1b = t303;
    *(uint8_t*)0x7fff001fed1a = t304;
    *(uint8_t*)0x7fff001fed19 = t305;
    *(uint64_t*)0x7fff001fed18 = v2831;

    // 0x1428b0c14: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x5e61b59b3ccfe430;

    // 0x1428b0c3b: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t306;
    *(uint8_t*)0x7fff001fede6 = t307;
    *(uint8_t*)0x7fff001fede5 = t308;
    *(uint8_t*)0x7fff001fede4 = t309;
    *(uint8_t*)0x7fff001fede3 = t310;
    *(uint8_t*)0x7fff001fede2 = t311;
    *(uint8_t*)0x7fff001fede1 = t312;
    *(uint64_t*)0x7fff001fede0 = v2976;

    // 0x1428b0c4b: cmp r13, rax
    *(bytes<0>*)<sym> = 0x104f22167871f8d4;

    // 0x1428b0c60: cmp r13, rax
    *(bytes<0>*)<sym> = 0xfd3ccdad2cc725ac;

    // 0x1428b0c66: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3033;

    // 0x1428b0d01: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = t313;
    *(uint8_t*)0x7fff001fedee = t314;
    *(uint8_t*)0x7fff001feded = t315;
    *(uint8_t*)0x7fff001fedec = t316;
    *(uint8_t*)0x7fff001fedeb = t317;
    *(uint8_t*)0x7fff001fedea = t318;
    *(uint8_t*)0x7fff001fede9 = t319;
    *(uint64_t*)0x7fff001fede8 = v3135;

    // 0x1428b0d15: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2958;

    // 0x1428b0d60: cmp r9, rcx
    *(bytes<0>*)<sym> = t320;

    // 0x1428b0d6b: movzx eax, al
    *(bytes<0>*)<sym> = t321;
    *(bytes<0>*)<sym> = t322;

    // 0x1428b0d6e: and ecx, eax
    *(bytes<0>*)<sym> = t323;

    // 0x1428b0d70: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t324;
    *(uint8_t*)0x7fff001fee06 = t325;
    *(uint8_t*)0x7fff001fee05 = t326;
    *(uint8_t*)0x7fff001fee04 = t327;
    *(uint8_t*)0x7fff001fee03 = t328;
    *(uint8_t*)0x7fff001fee02 = t329;
    *(uint8_t*)0x7fff001fee01 = t330;
    *(uint64_t*)0x7fff001fee00 = v3357;

    // 0x1428b0de6: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = t331;
    *(uint8_t*)0x7fff001fedbe = t332;
    *(uint8_t*)0x7fff001fedbd = t333;
    *(uint8_t*)0x7fff001fedbc = t334;
    *(uint8_t*)0x7fff001fedbb = t335;
    *(uint8_t*)0x7fff001fedba = t336;
    *(uint8_t*)0x7fff001fedb9 = t337;
    *(uint64_t*)0x7fff001fedb8 = v3090;

    // 0x1428b0e12: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = t338;
    *(uint8_t*)0x7fff001fedf6 = t339;
    *(uint8_t*)0x7fff001fedf5 = t340;
    *(uint8_t*)0x7fff001fedf4 = t341;
    *(uint8_t*)0x7fff001fedf3 = t342;
    *(uint8_t*)0x7fff001fedf2 = t343;
    *(uint8_t*)0x7fff001fedf1 = t344;
    *(uint64_t*)0x7fff001fedf0 = v3473;

    // 0x1428b0e23: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v3014;

    // 0x1428b0e6f: cmp r10, rcx
    *(bytes<0>*)<sym> = t345;

    // 0x1428b0e7a: movzx eax, al
    *(bytes<0>*)<sym> = t346;
    *(bytes<0>*)<sym> = t347;

    // 0x1428b0e7d: and ecx, eax
    *(bytes<0>*)<sym> = t348;

    // 0x1428b0e82: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t349;
    *(uint8_t*)0x7fff001fed96 = t350;
    *(uint8_t*)0x7fff001fed95 = t351;
    *(uint8_t*)0x7fff001fed94 = t352;
    *(uint8_t*)0x7fff001fed93 = t353;
    *(uint8_t*)0x7fff001fed92 = t354;
    *(uint8_t*)0x7fff001fed91 = t355;
    *(uint64_t*)0x7fff001fed90 = v3697;

    // 0x1428b0f09: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x7f;
    *(uint8_t*)0x7fff001fed36 = 0x71;
    *(uint8_t*)0x7fff001fed35 = 0x6a;
    *(uint8_t*)0x7fff001fed34 = 0x9;
    *(uint8_t*)0x7fff001fed33 = 0xa9;
    *(uint8_t*)0x7fff001fed32 = 0xfe;
    *(uint8_t*)0x7fff001fed31 = 0x7b;
    *(uint64_t*)0x7fff001fed30 = v3717;

    // 0x1428b0f38: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = 0x70;
    *(uint8_t*)0x7fff001fed3e = 0xc2;
    *(uint8_t*)0x7fff001fed3d = 0x40;
    *(uint8_t*)0x7fff001fed3c = 0xd1;
    *(uint8_t*)0x7fff001fed3b = 0x7a;
    *(uint8_t*)0x7fff001fed3a = 0xf1;
    *(uint8_t*)0x7fff001fed39 = 0xae;
    *(uint64_t*)0x7fff001fed38 = v3828;

    // 0x1428b0f98: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x91a29e213876e32c;

    // 0x1428b0fac: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4033;

    // 0x1428b0fb3: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4051;

    // 0x1428b0fbd: mov qword ptr [rbp - 0x108], r14
    *(uint8_t*)0x7fff001fed2f = t356;
    *(uint8_t*)0x7fff001fed2e = t357;
    *(uint8_t*)0x7fff001fed2d = t358;
    *(uint8_t*)0x7fff001fed2c = t359;
    *(uint8_t*)0x7fff001fed2b = t353;
    *(uint8_t*)0x7fff001fed2a = t354;
    *(uint8_t*)0x7fff001fed29 = t355;
    *(uint64_t*)0x7fff001fed28 = v4064;

    // 0x1428b0fd1: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4093;

    // 0x1428b0fdf: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4115;

    // 0x1428b0ff3: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t360;
    *(uint8_t*)0x7fff001fed26 = t361;
    *(uint8_t*)0x7fff001fed25 = t362;
    *(uint8_t*)0x7fff001fed24 = t363;
    *(uint8_t*)0x7fff001fed23 = t364;
    *(uint8_t*)0x7fff001fed22 = t365;
    *(uint8_t*)0x7fff001fed21 = t366;
    *(uint64_t*)0x7fff001fed20 = v4149;

    // 0x1428b1068: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x40;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x3d;
    *(uint64_t*)0x7fff001feda0 = v4196;

    // 0x1428b107d: mov qword ptr [rbp - 0xc0], r15
    *(uint8_t*)0x7fff001fed77 = 0x62;
    *(uint8_t*)0x7fff001fed76 = 0xb;
    *(uint8_t*)0x7fff001fed75 = 0x20;
    *(uint8_t*)0x7fff001fed74 = 0x3e;
    *(uint8_t*)0x7fff001fed73 = 0xaa;
    *(uint8_t*)0x7fff001fed72 = 0x20;
    *(uint8_t*)0x7fff001fed71 = 0xca;
    *(uint64_t*)0x7fff001fed70 = v4287;

    // 0x1428b10cf: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xee;
    *(uint64_t*)0x7fff001fedd0 = v4194;

    // 0x1428b10e0: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xf0;
    *(uint64_t*)0x7fff001fed40 = v4392;

    // 0x1428b1125: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = 0xe2;
    *(uint8_t*)0x7fff001fedb6 = 0x6d;
    *(uint8_t*)0x7fff001fedb5 = 0x5e;
    *(uint8_t*)0x7fff001fedb4 = 0x38;
    *(uint8_t*)0x7fff001fedb3 = 0x86;
    *(uint8_t*)0x7fff001fedb2 = 0x92;
    *(uint8_t*)0x7fff001fedb1 = 0x44;
    *(uint64_t*)0x7fff001fedb0 = v2835;

    // 0x1428b117f: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t367;
    *(uint8_t*)0x7fff001fed4e = t368;
    *(uint8_t*)0x7fff001fed4d = t369;
    *(uint8_t*)0x7fff001fed4c = t370;
    *(uint8_t*)0x7fff001fed4b = t371;
    *(uint8_t*)0x7fff001fed4a = t372;
    *(uint8_t*)0x7fff001fed49 = t373;
    *(uint64_t*)0x7fff001fed48 = v4634;

    // 0x1428b11bf: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4699;

    // 0x1428b11ff: cmp ecx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428b1243: cmp r10, rdi
    *(bytes<0>*)<sym> = v4675;

    // 0x1428b124a: cmp rdx, rdi
    *(bytes<0>*)<sym> = v4726;

    // 0x1428b126e: cmp r11d, r8d
    *(bytes<0>*)<sym> = 0x21f5952;

    // 0x1428b129e: cmp esi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428b12a9: cmp r8d, edi
    *(bytes<0>*)<sym> = 0x3a4f212;

    // 0x1428b12c9: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x4;
    *(uint8_t*)0x7fff001fed6e = 0x74;
    *(uint8_t*)0x7fff001fed6d = 0x9e;
    *(uint8_t*)0x7fff001fed6c = 0x42;
    *(uint8_t*)0x7fff001fed6b = 0x42;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0x59;
    *(uint64_t*)0x7fff001fed68 = v5166;

    // 0x1428b1388: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428b1390: cmp rsi, rdi
    *(bytes<0>*)<sym> = v5366;

    // 0x1428b139a: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x6e;
    *(uint8_t*)0x7fff001fee26 = 0xc;
    *(uint8_t*)0x7fff001fee25 = 0x3c;
    *(uint8_t*)0x7fff001fee24 = 0x18;
    *(uint8_t*)0x7fff001fee23 = 0xad;
    *(uint8_t*)0x7fff001fee22 = 0x32;
    *(uint8_t*)0x7fff001fee21 = 0xe6;
    *(uint64_t*)0x7fff001fee20 = v5428;

    // 0x1428b13a6: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t374;
    *(uint8_t*)0x7fff001fed8e = t375;
    *(uint8_t*)0x7fff001fed8d = t376;
    *(uint8_t*)0x7fff001fed8c = t377;
    *(uint8_t*)0x7fff001fed8b = t378;
    *(uint8_t*)0x7fff001fed8a = t379;
    *(uint8_t*)0x7fff001fed89 = t380;
    *(uint64_t*)0x7fff001fed88 = v5443;

    // 0x1428b13b1: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t381;
    *(uint8_t*)0x7fff001fed86 = t382;
    *(uint8_t*)0x7fff001fed85 = t383;
    *(uint8_t*)0x7fff001fed84 = t384;
    *(uint8_t*)0x7fff001fed83 = t385;
    *(uint8_t*)0x7fff001fed82 = t386;
    *(uint8_t*)0x7fff001fed81 = t387;
    *(uint64_t*)0x7fff001fed80 = v5456;

    // 0x1428b13bf: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t388;
    *(uint8_t*)0x7fff001fed7e = t389;
    *(uint8_t*)0x7fff001fed7d = t390;
    *(uint8_t*)0x7fff001fed7c = t391;
    *(uint8_t*)0x7fff001fed7b = t392;
    *(uint8_t*)0x7fff001fed7a = t393;
    *(uint8_t*)0x7fff001fed79 = t394;
    *(uint64_t*)0x7fff001fed78 = v5469;

    // 0x1428b13cd: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t395;
    *(uint8_t*)0x7fff001fee1e = t396;
    *(uint8_t*)0x7fff001fee1d = t397;
    *(uint8_t*)0x7fff001fee1c = t398;
    *(uint8_t*)0x7fff001fee1b = t399;
    *(uint8_t*)0x7fff001fee1a = t400;
    *(uint8_t*)0x7fff001fee19 = t401;
    *(uint64_t*)0x7fff001fee18 = v5482;

    // 0x1428b13d8: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t402;
    *(uint8_t*)0x7fff001fed66 = t403;
    *(uint8_t*)0x7fff001fed65 = t404;
    *(uint8_t*)0x7fff001fed64 = t405;
    *(uint8_t*)0x7fff001fed63 = t406;
    *(uint8_t*)0x7fff001fed62 = t407;
    *(uint8_t*)0x7fff001fed61 = t408;
    *(uint64_t*)0x7fff001fed60 = v5495;

    // 0x1428b13e6: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t409;
    *(uint8_t*)0x7fff001fedce = t410;
    *(uint8_t*)0x7fff001fedcd = t411;
    *(uint8_t*)0x7fff001fedcc = t412;
    *(uint8_t*)0x7fff001fedcb = t413;
    *(uint8_t*)0x7fff001fedca = t414;
    *(uint8_t*)0x7fff001fedc9 = t415;
    *(uint64_t*)0x7fff001fedc8 = v5508;

    // 0x1428b13f1: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t416;
    *(uint8_t*)0x7fff001fed5e = t417;
    *(uint8_t*)0x7fff001fed5d = t418;
    *(uint8_t*)0x7fff001fed5c = t419;
    *(uint8_t*)0x7fff001fed5b = t420;
    *(uint8_t*)0x7fff001fed5a = t421;
    *(uint8_t*)0x7fff001fed59 = t422;
    *(uint64_t*)0x7fff001fed58 = v5521;

    // 0x1428b13ff: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x37;
    *(uint8_t*)0x7fff001fed56 = 0xd8;
    *(uint8_t*)0x7fff001fed55 = 0x41;
    *(uint8_t*)0x7fff001fed54 = 0xc1;
    *(uint8_t*)0x7fff001fed53 = 0x19;
    *(uint8_t*)0x7fff001fed52 = 0xac;
    *(uint8_t*)0x7fff001fed51 = 0x43;
    *(uint64_t*)0x7fff001fed50 = v5534;

    // 0x1428b1417: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1428b1440: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5573;

    // 0x1428b14a4: mov qword ptr [rcx + r14], rax
    *(uint8_t*)0x7fff001ff00f = 0x3f;
    *(uint8_t*)0x7fff001ff00e = 0x2f;
    *(uint8_t*)0x7fff001ff00d = 0x58;
    *(uint8_t*)0x7fff001ff00c = 0x63;
    *(uint8_t*)0x7fff001ff00b = 0x3f;
    *(uint8_t*)0x7fff001ff00a = 0xec;
    *(uint8_t*)0x7fff001ff009 = 0x44;
    *(uint64_t*)0x7fff001ff008 = v5654;

    // 0x1428b14d8: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = t423;
    *(uint8_t*)0x7fff001fee16 = t424;
    *(uint8_t*)0x7fff001fee15 = t425;
    *(uint8_t*)0x7fff001fee14 = t426;
    *(uint8_t*)0x7fff001fee13 = t427;
    *(uint8_t*)0x7fff001fee12 = t428;
    *(uint8_t*)0x7fff001fee11 = t429;
    *(uint64_t*)0x7fff001fee10 = v5768;

    // 0x1428b15a4: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = 0x18;
    *(uint8_t*)0x7fff001fedee = 0xab;
    *(uint8_t*)0x7fff001feded = 0x36;
    *(uint8_t*)0x7fff001fedec = 0xd5;
    *(uint8_t*)0x7fff001fedeb = 0x21;
    *(uint8_t*)0x7fff001fedea = 0xad;
    *(uint8_t*)0x7fff001fede9 = 0x73;
    *(uint64_t*)0x7fff001fede8 = v5981;

    // 0x1428b160b: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t430;
    *(uint8_t*)0x7fff001fedf6 = t431;
    *(uint8_t*)0x7fff001fedf5 = t432;
    *(uint8_t*)0x7fff001fedf4 = t433;
    *(uint8_t*)0x7fff001fedf3 = t434;
    *(uint8_t*)0x7fff001fedf2 = t435;
    *(uint8_t*)0x7fff001fedf1 = t436;
    *(uint64_t*)0x7fff001fedf0 = v6119;

    // 0x1428b169c: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fee47 = t430;
    *(uint8_t*)0x7fff001fee46 = t431;
    *(uint8_t*)0x7fff001fee45 = t432;
    *(uint8_t*)0x7fff001fee44 = t433;
    *(uint8_t*)0x7fff001fee43 = t434;
    *(uint8_t*)0x7fff001fee42 = t435;
    *(uint8_t*)0x7fff001fee41 = t436;
    *(uint64_t*)0x7fff001fee40 = v6119;

    // 0x1428b16a0: mov qword ptr [r12 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t437;
    *(uint8_t*)0x7fff001fee4e = t438;
    *(uint8_t*)0x7fff001fee4d = t439;
    *(uint8_t*)0x7fff001fee4c = t440;
    *(uint8_t*)0x7fff001fee4b = t441;
    *(uint8_t*)0x7fff001fee4a = t442;
    *(uint8_t*)0x7fff001fee49 = t443;
    *(uint64_t*)0x7fff001fee48 = v6345;

    // 0x1428b16bd: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t444;
    *(uint8_t*)0x7fff001fee76 = t445;
    *(uint8_t*)0x7fff001fee75 = t446;
    *(uint8_t*)0x7fff001fee74 = t447;
    *(uint8_t*)0x7fff001fee73 = t448;
    *(uint8_t*)0x7fff001fee72 = t449;
    *(uint8_t*)0x7fff001fee71 = t450;
    *(uint64_t*)0x7fff001fee70 = v6400;

    // 0x1428b16c9: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t451;
    *(uint8_t*)0x7fff001feece = t452;
    *(uint8_t*)0x7fff001feecd = t453;
    *(uint8_t*)0x7fff001feecc = t454;
    *(uint8_t*)0x7fff001feecb = t455;
    *(uint8_t*)0x7fff001feeca = t456;
    *(uint8_t*)0x7fff001feec9 = t457;
    *(uint64_t*)0x7fff001feec8 = v6419;

    // 0x1428b16fb: mov qword ptr [r12 + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = t458;
    *(uint8_t*)0x7fff001feeee = t459;
    *(uint8_t*)0x7fff001feeed = t460;
    *(uint8_t*)0x7fff001feeec = t461;
    *(uint8_t*)0x7fff001feeeb = t462;
    *(uint8_t*)0x7fff001feeea = t463;
    *(uint8_t*)0x7fff001feee9 = t464;
    *(uint64_t*)0x7fff001feee8 = v6450;

    // 0x1428b1738: or r10d, r9d
    *(bytes<0>*)<sym> = t465;

    // 0x1428b173b: cmp rdi, rax
    *(bytes<0>*)<sym> = t466;

    // 0x1428b173e: adc r11d, r9d
    *(bytes<0>*)<sym> = t467;

    // 0x1428b1744: cmp rdi, rsi
    *(bytes<0>*)<sym> = v6499;

    // 0x1428b1747: sbb r11d, r10d
    *(bytes<0>*)<sym> = t468;

    // 0x1428b1762: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t469;
    *(uint8_t*)0x7fff001fef2e = t470;
    *(uint8_t*)0x7fff001fef2d = t471;
    *(uint8_t*)0x7fff001fef2c = t472;
    *(uint8_t*)0x7fff001fef2b = t473;
    *(uint8_t*)0x7fff001fef2a = t474;
    *(uint8_t*)0x7fff001fef29 = t475;
    *(uint64_t*)0x7fff001fef28 = v6599;

    // 0x1428b17d7: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t476;
    *(uint8_t*)0x7fff001fef36 = t477;
    *(uint8_t*)0x7fff001fef35 = t478;
    *(uint8_t*)0x7fff001fef34 = t479;
    *(uint8_t*)0x7fff001fef33 = t480;
    *(uint8_t*)0x7fff001fef32 = t481;
    *(uint8_t*)0x7fff001fef31 = t482;
    *(uint64_t*)0x7fff001fef30 = v6756;

    // 0x1428b17e2: mov edi, eax
    *(bytes<0>*)<sym> = t483;

    // 0x1428b17e8: mov esi, eax
    *(bytes<0>*)<sym> = t483;

    // 0x1428b17f2: cmp al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428b17fb: cmp dil, al
    *(bytes<0>*)<sym> = 0xf9;

    // 0x1428b1801: mov ecx, esi
    *(bytes<0>*)<sym> = t484;

    // 0x1428b1805: mov r10d, ecx
    *(bytes<0>*)<sym> = t485;

    // 0x1428b1812: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428b1824: cmp sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428b182f: cmp r10b, sil
    *(bytes<0>*)<sym> = 0xf9;

    // 0x1428b1878: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x1628d600000;

    // 0x1428b1893: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t486;
    *(uint8_t*)0x7fff001fef3e = t487;
    *(uint8_t*)0x7fff001fef3d = t488;
    *(uint8_t*)0x7fff001fef3c = t489;
    *(uint8_t*)0x7fff001fef3b = t490;
    *(uint8_t*)0x7fff001fef3a = t491;
    *(uint8_t*)0x7fff001fef39 = t492;
    *(uint64_t*)0x7fff001fef38 = v7064;

    // 0x1428b18aa: add eax, esi
    *(bytes<0>*)<sym> = t493;

    // 0x1428b18ac: add eax, 0x47cc0398
    *(bytes<0>*)<sym> = t494;

    // 0x1428b18d7: mov qword ptr [r12 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t495;
    *(uint8_t*)0x7fff001fef46 = t496;
    *(uint8_t*)0x7fff001fef45 = t497;
    *(uint8_t*)0x7fff001fef44 = t498;
    *(uint8_t*)0x7fff001fef43 = t499;
    *(uint8_t*)0x7fff001fef42 = t500;
    *(uint8_t*)0x7fff001fef41 = t501;
    *(uint64_t*)0x7fff001fef40 = v7136;

    // 0x1428b1902: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t502;
    *(uint8_t*)0x7fff001fef66 = t503;
    *(uint8_t*)0x7fff001fef65 = t504;
    *(uint8_t*)0x7fff001fef64 = t505;
    *(uint8_t*)0x7fff001fef63 = t506;
    *(uint8_t*)0x7fff001fef62 = t507;
    *(uint8_t*)0x7fff001fef61 = t508;
    *(uint64_t*)0x7fff001fef60 = v7171;

    // 0x1428b192a: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t509;
    *(uint8_t*)0x7fff001fef96 = t510;
    *(uint8_t*)0x7fff001fef95 = t511;
    *(uint8_t*)0x7fff001fef94 = t512;
    *(uint8_t*)0x7fff001fef93 = t513;
    *(uint8_t*)0x7fff001fef92 = t514;
    *(uint8_t*)0x7fff001fef91 = t515;
    *(uint64_t*)0x7fff001fef90 = v7202;

    // 0x1428b1947: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t516;
    *(uint8_t*)0x7fff001fefb6 = t517;
    *(uint8_t*)0x7fff001fefb5 = t518;
    *(uint8_t*)0x7fff001fefb4 = t519;
    *(uint8_t*)0x7fff001fefb3 = t520;
    *(uint8_t*)0x7fff001fefb2 = t521;
    *(uint8_t*)0x7fff001fefb1 = t522;
    *(uint64_t*)0x7fff001fefb0 = v7233;

    // 0x1428b19b8: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t523;
    *(uint8_t*)0x7fff001fefde = t524;
    *(uint8_t*)0x7fff001fefdd = t525;
    *(uint8_t*)0x7fff001fefdc = t526;
    *(uint8_t*)0x7fff001fefdb = t527;
    *(uint8_t*)0x7fff001fefda = t528;
    *(uint8_t*)0x7fff001fefd9 = t529;
    *(uint64_t*)0x7fff001fefd8 = v7352;

    // 0x1428b19db: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0x4e;
    *(uint8_t*)0x7fff001fefee = 0xa5;
    *(uint8_t*)0x7fff001fefed = 0x8d;
    *(uint8_t*)0x7fff001fefec = 0xe9;
    *(uint8_t*)0x7fff001fefeb = 0x98;
    *(uint8_t*)0x7fff001fefea = 0x47;
    *(uint8_t*)0x7fff001fefe9 = 0xac;
    *(uint64_t*)0x7fff001fefe8 = v7391;

    // 0x14040a5fa: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0xa5;
    *(uint64_t*)0x7fff001fee38 = 0x14040a5ff;

    // 0x14040a607: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0xa6;
    *(uint64_t*)0x7fff001feff8 = 0x14040a60b;

    // 0x3f2f58633fec4445: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t530;
    *(uint8_t*)0x3f2f58633fec4445 = t530;

    // 0x3f2f58633fec4447: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t531;
    *(uint8_t*)0x3f2f58633fec4445 = t531;

    // 0x3f2f58633fec4449: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t532;
    *(uint8_t*)0x3f2f58633fec4445 = t532;

    // 0x3f2f58633fec444b: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t533;
    *(uint8_t*)0x3f2f58633fec4445 = t533;

    // 0x3f2f58633fec444d: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t534;
    *(uint8_t*)0x3f2f58633fec4445 = t534;

    // 0x3f2f58633fec444f: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t535;
    *(uint8_t*)0x3f2f58633fec4445 = t535;

    // 0x3f2f58633fec4451: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t536;
    *(uint8_t*)0x3f2f58633fec4445 = t536;

    // 0x3f2f58633fec4453: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t537;
    *(uint8_t*)0x3f2f58633fec4445 = t537;

    // 0x3f2f58633fec4455: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t538;
    *(uint8_t*)0x3f2f58633fec4445 = t538;

    // 0x3f2f58633fec4457: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t539;
    *(uint8_t*)0x3f2f58633fec4445 = t539;

    // 0x3f2f58633fec4459: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t540;
    *(uint8_t*)0x3f2f58633fec4445 = t540;

    // 0x3f2f58633fec445b: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t541;
    *(uint8_t*)0x3f2f58633fec4445 = t541;

    // 0x3f2f58633fec445d: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t542;
    *(uint8_t*)0x3f2f58633fec4445 = t542;

    // 0x3f2f58633fec445f: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t543;
    *(uint8_t*)0x3f2f58633fec4445 = t543;

    // 0x3f2f58633fec4461: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t544;
    *(uint8_t*)0x3f2f58633fec4445 = t544;

    // 0x3f2f58633fec4463: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t545;
    *(uint8_t*)0x3f2f58633fec4445 = t545;

    // 0x3f2f58633fec4465: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t546;
    *(uint8_t*)0x3f2f58633fec4445 = t546;

    // 0x3f2f58633fec4467: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t547;
    *(uint8_t*)0x3f2f58633fec4445 = t547;

    // 0x3f2f58633fec4469: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t548;
    *(uint8_t*)0x3f2f58633fec4445 = t548;

    // 0x3f2f58633fec446b: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t549;
    *(uint8_t*)0x3f2f58633fec4445 = t549;

    // 0x3f2f58633fec446d: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t550;
    *(uint8_t*)0x3f2f58633fec4445 = t550;

    // 0x3f2f58633fec446f: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t551;
    *(uint8_t*)0x3f2f58633fec4445 = t551;

    // 0x3f2f58633fec4471: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t552;
    *(uint8_t*)0x3f2f58633fec4445 = t552;

    // 0x3f2f58633fec4473: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t553;
    *(uint8_t*)0x3f2f58633fec4445 = t553;

    // 0x3f2f58633fec4475: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t554;
    *(uint8_t*)0x3f2f58633fec4445 = t554;

    // 0x3f2f58633fec4477: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t555;
    *(uint8_t*)0x3f2f58633fec4445 = t555;

    // 0x3f2f58633fec4479: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t556;
    *(uint8_t*)0x3f2f58633fec4445 = t556;

    // 0x3f2f58633fec447b: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t557;
    *(uint8_t*)0x3f2f58633fec4445 = t557;

    // 0x3f2f58633fec447d: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t558;
    *(uint8_t*)0x3f2f58633fec4445 = t558;

    // 0x3f2f58633fec447f: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t559;
    *(uint8_t*)0x3f2f58633fec4445 = t559;

    // 0x3f2f58633fec4481: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t560;
    *(uint8_t*)0x3f2f58633fec4445 = t560;

    // 0x3f2f58633fec4483: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t561;
    *(uint8_t*)0x3f2f58633fec4445 = t561;

    // 0x3f2f58633fec4485: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t562;
    *(uint8_t*)0x3f2f58633fec4445 = t562;

    // 0x3f2f58633fec4487: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t563;
    *(uint8_t*)0x3f2f58633fec4445 = t563;

    // 0x3f2f58633fec4489: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t564;
    *(uint8_t*)0x3f2f58633fec4445 = t564;

    // 0x3f2f58633fec448b: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t565;
    *(uint8_t*)0x3f2f58633fec4445 = t565;

    // 0x3f2f58633fec448d: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t566;
    *(uint8_t*)0x3f2f58633fec4445 = t566;

    // 0x3f2f58633fec448f: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t567;
    *(uint8_t*)0x3f2f58633fec4445 = t567;

    // 0x3f2f58633fec4491: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t568;
    *(uint8_t*)0x3f2f58633fec4445 = t568;

    // 0x3f2f58633fec4493: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t569;
    *(uint8_t*)0x3f2f58633fec4445 = t569;

    // 0x3f2f58633fec4495: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t570;
    *(uint8_t*)0x3f2f58633fec4445 = t570;

    // 0x3f2f58633fec4497: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t571;
    *(uint8_t*)0x3f2f58633fec4445 = t571;

    // 0x3f2f58633fec4499: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t572;
    *(uint8_t*)0x3f2f58633fec4445 = t572;
```
