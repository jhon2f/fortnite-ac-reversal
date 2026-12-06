# Devirtualized pseudocode — chain bdll_1803d5817

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803d5817` |
| seed | `0xd05ee1cf3ffee5cc` |
| insns_emulated | `4000` |
| expected_insns | `1668` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x9c6eeb98ca329615` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1575 |
| raw mem_writes | 6030 |
| stmts after lifting | 3245 |
| constant-only writes before fold | 1925 |
| constant-only writes after fold  | 1925 |
| byte-stores coalesced | 152 |
| stmts killed by DCE | 1260 |
| CSE duplicate RHS avoided | 56 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.14 |

## Final register state (meta.final_regs)

```
   rax = 0xf2dc37f253cc3c3
   rcx = 0x3131d8c9986733a4
   rdx = 0x20
   r12 = 0x3131d8c9986733a4
   r13 = 0x9c6eeb98ca3284bd
   rsp = 0x7fff001fef58
   rip = 0x9c6eeb98ca329617
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3007)
    t2 = zext<?>(v3010)
    t3 = zext<?>(v3018)
    t4 = zext<?>(v3023)
    t5 = zext<?>(v3034)
    t6 = zext<?>(v3037)
    t7 = zext<?>(v3045)
    t8 = zext<?>(v3053)
    t9 = (v2969 >> 0x18)
   t10 = (v3068 >> 0x18)
   t11 = zext<?>(v3088)
   t12 = zext<?>(v3091)
   t13 = zext<?>(v3099)
   t14 = zext<?>(v3102)
   t15 = concat(0x0, (((~(v3119) & ~(v3123)) == 1) ? 0x1 : 0x0))
   t16 = concat(0x0, (((~(v3138) & ~(v3142)) == 1) ? 0x1 : 0x0))
   t17 = zext<?>(v3146)
   t18 = zext<?>(v3157)
   t19 = zext<?>(v3166)
   t20 = (v3167 << 0x18)
   t21 = (v3134 | v3177)
   t22 = zext<?>(v3202)
   t23 = zext<?>(v3210)
   t24 = (v3005 >> 0x30)
   t25 = (v3225 >> 0x30)
   t26 = zext<?>(v3245)
   t27 = zext<?>(v3248)
   t28 = concat(0x0, (((~(v3265) & ~(v3269)) == 1) ? 0x1 : 0x0))
   t29 = zext<?>(v3273)
   t30 = concat(0x0, ((v3294 == 1) ? 0x1 : 0x0))
   t31 = zext<?>(v3298)
   t32 = zext<?>(v3306)
   t33 = concat(0x0, (((~(v3323) & ~(v3327)) == 1) ? 0x1 : 0x0))
   t34 = zext<?>(v3331)
   t35 = zext<?>(v3340)
   t36 = concat(0x0, ((v3361 == 1) ? 0x1 : 0x0))
   t37 = zext<?>(v3365)
   t38 = zext<?>(v3373)
   t39 = zext<?>(v3381)
   t40 = zext<?>(v3390)
   t41 = zext<?>(v3399)
   t42 = zext<?>(v3408)
   t43 = (v3409 << 0x30)
   t44 = (v3426 & v3424)
   t45 = (v3428 | v3417)
   t46 = zext<?>(v3578)
   t47 = zext<?>(v3586)
   t48 = zext<?>(v3591)
   t49 = zext<?>(v3636)
   t50 = zext<?>(v3644)
   t51 = (v3652 >> 0x18)
   t52 = zext<?>(v3690)
   t53 = zext<?>(v3693)
   t54 = concat(0x0, (((~(v3710) & ~(v3714)) == 1) ? 0x1 : 0x0))
   t55 = concat(0x0, (((~(v3727) & ~(v3731)) == 1) ? 0x1 : 0x0))
   t56 = zext<?>(v3735)
   t57 = zext<?>(v3746)
   t58 = zext<?>(v3754)
   t59 = zext<?>(v3763)
   t60 = zext<?>(v3772)
   t61 = (v3764 << 0x18)
   t62 = (v3645 | v3780)
   t63 = (v3574 >> 0x30)
   t64 = zext<?>(v3812)
   t65 = concat(0x0, (((~(v3836) & ~(v3840)) == 1) ? 0x1 : 0x0))
   t66 = zext<?>(v3967)
   t67 = concat(0x0, ((v3988 == 1) ? 0x1 : 0x0))
   t68 = zext<?>(v3992)
   t69 = zext<?>(v4000)
   t70 = concat(0x0, (((~(v4017) & ~(v4021)) == 1) ? 0x1 : 0x0))
   t71 = zext<?>(v4025)
   t72 = zext<?>(v4034)
   t73 = concat(0x0, ((v4055 == 1) ? 0x1 : 0x0))
   t74 = zext<?>(v4059)
   t75 = zext<?>(v4067)
   t76 = zext<?>(v4075)
   t77 = zext<?>(v4084)
   t78 = zext<?>(v4093)
   t79 = zext<?>(v4102)
   t80 = (v3787 & v4111)
   t81 = (v4103 << 0x30)
   t82 = (v4113 | v4120)
   t83 = (v4147 - v4149)
   t84 = (v8560 ^ v8556)
   t85 = (v8562 * v8556)
   t86 = (v8573 >> 0x3c)
   t87 = (v8582 >> 0x20)
   t88 = (v8584 >> (zext<64>(extract<7:0>(v8575)) & 0x3f))
   t89 = (v8591 ^ v8569)
   t90 = (v8618 * v8556)
   t91 = (v8633 ^ v8631)
   t92 = (v8637 * v8631)
   t93 = (v8648 >> 0x3c)
   t94 = (v8657 >> 0x20)
   t95 = (v8659 >> (zext<64>(extract<7:0>(v8650)) & 0x3f))
   t96 = (v8666 ^ v8644)
   t97 = (v8682 ^ v8680)
   t98 = (v8684 * v8680)
   t99 = (v8695 >> 0x3c)
  t100 = (v8704 >> 0x20)
  t101 = (v8706 >> (zext<64>(extract<7:0>(v8697)) & 0x3f))
  t102 = (v8673 * v8631)
  t103 = (v8713 ^ v8691)
  t104 = (v8724 * v8680)
  t105 = (v8731 ^ v8720)
  t106 = (v8744 ^ v8742)
  t107 = (v8748 * v8742)
  t108 = (v8759 >> 0x3c)
  t109 = (v8768 >> 0x20)
  t110 = (v8770 >> (zext<64>(extract<7:0>(v8761)) & 0x3f))
  t111 = (v8784 ^ v8735)
  t112 = (v8777 ^ v8755)
  t113 = (v8793 * v8742)
  t114 = (v8800 ^ v8720)
  t115 = (v8811 ^ v8804)
  t116 = (v8629 ^ v8720)
  t117 = (v8866 + v8846)
  t118 = (v8813 | v8786)
  t119 = concat(0x0, ((v8894 == 1) ? 0x1 : 0x0))
  t120 = (v8900 ^ v8898)
  t121 = (v8902 * v8898)
  t122 = (v8913 >> 0x3c)
  t123 = (v8922 >> 0x20)
  t124 = (v8924 >> (zext<64>(extract<7:0>(v8915)) & 0x3f))
  t125 = (v8931 ^ v8909)
  t126 = (v8947 * v8898)
  t127 = (v8954 ^ v8720)
  t128 = concat(0x0, ((v8980 == 1) ? 0x1 : 0x0))
  t129 = zext<?>(v9028)
  t130 = (v8874 * v9029)
  t131 = -(v9109)
  t132 = (v9146 + v9154)
  t133 = (v9542 + v9534)
  t134 = (v9544 + v9462)
  t135 = (v9572 + v9564)
  t136 = (v9574 + v9491)
  t137 = (v9617 + v9609)
  t138 = (v9564 + v9698)
  t139 = (v9737 + v9729)
  t140 = (v9747 + v9109)
  t141 = (v9795 + v9787)
  t142 = (v9856 - v9849)
  t143 = (v9875 * v9868)
  t144 = (v9849 + v9877)
  t145 = -(v9881)
  t146 = (v9858 - v9913)
  t147 = (v10063 - v10065)
  t148 = (v10067 * v9868)
  t149 = (v10075 + v10065)
  t150 = (v10089 - v10079)
  t151 = (v10113 * v10087)
  t152 = (v10115 - v10105)
  t153 = -(v10105)
  t154 = (v10061 * v10198)
  t155 = (v10208 + v10147)
  t156 = (v10204 + v10147)
  t157 = (v10298 ^ v3898)
  t158 = (v10309 - v10300)
  t159 = (v10319 * v10311)
  t160 = concat(extract<63:8>(v10047), 0x0)
  t161 = (v10497 * v10491)
  t162 = (v10321 + v10300)
  t163 = (v10493 - v10503)
  t164 = (v10499 - v10503)
  t165 = (v10311 - v10561)
  t166 = (v10632 - v10300)
  t167 = (v10634 * v10669)
  t168 = (v10676 + v10300)
  t169 = -(v10701)
  t170 = (v10743 * v10745)
  t171 = (v10745 >> 0x33)
  t172 = (v10770 * v10772)
  t173 = (v10772 - v10763)
  t174 = (v10778 * v10786)
  t175 = (v10774 - v10763)
  t176 = (v10763 + v10793)
  t177 = (v10797 - v10793)
  t178 = (v10857 - v10855)
  t179 = (v10859 * v10669)
  t180 = (v10867 + v10855)
  t181 = (v10855 + v10892)
  t182 = (v10900 * v10786)
  t183 = (v10918 - v10908)
  t184 = (v10908 + v3564)
  t185 = -(v10967)
  t186 = (v9868 * v10969)
  t187 = (v10967 + v10977)
  t188 = (v10989 - v10981)
  t189 = (v10969 - v11011)
  t190 = -(v10999)
  t191 = (v11118 + v8846)
  t192 = (v11120 * v11128)
  t193 = (v11134 - v11130)
  t194 = (v11156 - v11148)
  t195 = (v11166 + v11158)
  t196 = (v11188 - v11180)
  t197 = (v11198 + v11190)
  t198 = (v11212 - v11180)
  t199 = (v9698 - v11180)
  t200 = (v11258 + v11250)
  t201 = (v11180 + v3846)
  t202 = (v11296 + v11288)
  t203 = (v11343 * v11128)
  t204 = -(v11351)
  t205 = (v11379 + v11371)
  t206 = (v11401 + v11393)
  t207 = (v11351 + v3608)
  t208 = (v11439 + v11431)
  t209 = (v11441 + v9809)
  t210 = (v11499 * v11669)
  t211 = (v11675 >> 0x20)
  t212 = (v11684 >> 0x3c)
  t213 = (v11677 >> (zext<64>(extract<7:0>(v11686)) & 0x3f))
  t214 = (v11693 ^ v11671)
  t215 = (v11711 * v11669)
  t216 = (v11718 ^ v11665)
  t217 = (v11511 << 0x33)
  t218 = (v11729 | v3952)
  t219 = concat(extract<63:8>(v11539), 0x1)
  t220 = (v11782 * v11722)
  t221 = (v11788 ^ v11665)
  t222 = (v11790 ^ v11784)
  t223 = zext<?>(v11804)
  t224 = (v11809 * v11722)
  t225 = (v11815 - v11811)
  t226 = (v11831 & v11780)
  t227 = (v11829 >> 0x27)
  t228 = extract<63:56>(v2059)
  t229 = extract<55:48>(v2059)
  t230 = extract<47:40>(v2059)
  t231 = extract<39:32>(v2059)
  t232 = extract<31:24>(v2059)
  t233 = extract<23:16>(v2059)
  t234 = extract<15:8>(v2059)
  t235 = extract<63:56>(v2050)
  t236 = extract<55:48>(v2050)
  t237 = extract<47:40>(v2050)
  t238 = extract<39:32>(v2050)
  t239 = extract<31:24>(v2050)
  t240 = extract<23:16>(v2050)
  t241 = extract<15:8>(v2050)
  t242 = extract<63:56>(v2056)
  t243 = extract<55:48>(v2056)
  t244 = extract<47:40>(v2056)
  t245 = extract<39:32>(v2056)
  t246 = extract<31:24>(v2056)
  t247 = extract<23:16>(v2056)
  t248 = extract<15:8>(v2056)
  t249 = extract<63:56>(v2048)
  t250 = extract<55:48>(v2048)
  t251 = extract<47:40>(v2048)
  t252 = extract<39:32>(v2048)
  t253 = extract<31:24>(v2048)
  t254 = extract<23:16>(v2048)
  t255 = extract<15:8>(v2048)
  t256 = extract<63:56>(v2049)
  t257 = extract<55:48>(v2049)
  t258 = extract<47:40>(v2049)
  t259 = extract<39:32>(v2049)
  t260 = extract<31:24>(v2049)
  t261 = extract<23:16>(v2049)
  t262 = extract<15:8>(v2049)
  t263 = extract<63:56>(v2055)
  t264 = extract<55:48>(v2055)
  t265 = extract<47:40>(v2055)
  t266 = extract<39:32>(v2055)
  t267 = extract<31:24>(v2055)
  t268 = extract<23:16>(v2055)
  t269 = extract<15:8>(v2055)
  t270 = extract<63:56>(v2054)
  t271 = extract<55:48>(v2054)
  t272 = extract<47:40>(v2054)
  t273 = extract<39:32>(v2054)
  t274 = extract<31:24>(v2054)
  t275 = extract<23:16>(v2054)
  t276 = extract<15:8>(v2054)
  t277 = extract<63:56>(v2051)
  t278 = extract<55:48>(v2051)
  t279 = extract<47:40>(v2051)
  t280 = extract<39:32>(v2051)
  t281 = extract<31:24>(v2051)
  t282 = extract<23:16>(v2051)
  t283 = extract<15:8>(v2051)
  t284 = extract<63:56>(v2247)
  t285 = extract<55:48>(v2247)
  t286 = extract<47:40>(v2247)
  t287 = extract<39:32>(v2247)
  t288 = extract<31:24>(v2247)
  t289 = extract<23:16>(v2247)
  t290 = extract<15:8>(v2247)
  t291 = extract<63:56>(v2058)
  t292 = extract<55:48>(v2058)
  t293 = extract<47:40>(v2058)
  t294 = extract<39:32>(v2058)
  t295 = extract<31:24>(v2058)
  t296 = extract<23:16>(v2058)
  t297 = extract<15:8>(v2058)
  t298 = extract<63:56>(v2053)
  t299 = extract<55:48>(v2053)
  t300 = extract<47:40>(v2053)
  t301 = extract<39:32>(v2053)
  t302 = extract<31:24>(v2053)
  t303 = extract<23:16>(v2053)
  t304 = extract<15:8>(v2053)
  t305 = extract<63:56>(v2057)
  t306 = extract<55:48>(v2057)
  t307 = extract<47:40>(v2057)
  t308 = extract<39:32>(v2057)
  t309 = extract<31:24>(v2057)
  t310 = extract<23:16>(v2057)
  t311 = extract<15:8>(v2057)
  t312 = extract<63:56>(v2969)
  t313 = extract<55:48>(v2969)
  t314 = extract<47:40>(v2969)
  t315 = extract<39:32>(v2969)
  t316 = extract<31:24>(v2969)
  t317 = extract<23:16>(v2969)
  t318 = extract<15:8>(v2969)
  t319 = extract<31:0>(v3005)
  t320 = (v3007 | extract<31:0>(v2969))
  t321 = extract<31:0>((v3005 + v2969))
  t322 = (v3018 - v3010)
  t323 = (v3034 & 0xffffff)
  t324 = (v3018 & 0xffffff)
  t325 = (v3023 & 0xffffff)
  t326 = extract<63:56>(v3005)
  t327 = extract<55:48>(v3005)
  t328 = extract<47:40>(v3005)
  t329 = extract<39:32>(v3005)
  t330 = extract<31:24>(v3005)
  t331 = extract<23:16>(v3005)
  t332 = extract<15:8>(v3005)
  t333 = extract<31:0>(v3081)
  t334 = (v3088 & 0xffffff)
  t335 = extract<31:0>((v3081 + v3061))
  t336 = (extract<31:0>(v3081) | extract<31:0>(v3061))
  t337 = (v3037 - v3045)
  t338 = (v3053 - v3045)
  t339 = (v3099 + extract<31:0>(v3125))
  t340 = (v3146 - v3102)
  t341 = (v3157 - extract<31:0>(v3144))
  t342 = extract<63:56>(v3184)
  t343 = extract<55:48>(v3184)
  t344 = extract<47:40>(v3184)
  t345 = extract<39:32>(v3184)
  t346 = extract<31:24>(v3184)
  t347 = extract<23:16>(v3184)
  t348 = extract<15:8>(v3184)
  t349 = (v3146 & 0xffffff)
  t350 = (v3166 & 0xffffff)
  t351 = extract<31:0>(v3218)
  t352 = (v3245 | extract<31:0>(v3227))
  t353 = (v3091 - v3202)
  t354 = (extract<31:0>(v3061) + extract<31:0>(v3125))
  t355 = (v3273 & 0xffffff)
  t356 = (extract<31:0>(v3296) & extract<31:0>(v3125))
  t357 = (v3298 | extract<31:0>(v3271))
  t358 = (v3210 - v3202)
  t359 = (v3102 + extract<31:0>(v3144))
  t360 = -(v3331)
  t361 = (v3340 & 0xffffff)
  t362 = (extract<31:0>(v3363) & extract<31:0>(v3144))
  t363 = (v3365 | extract<31:0>(v3329))
  t364 = (v3373 + v3248)
  t365 = (extract<31:0>(v3218) + extract<31:0>(v3227))
  t366 = (v3390 + v3306)
  t367 = (v3399 - v3381)
  t368 = extract<63:56>(v3435)
  t369 = extract<55:48>(v3435)
  t370 = extract<47:40>(v3435)
  t371 = extract<39:32>(v3435)
  t372 = extract<31:24>(v3435)
  t373 = extract<23:16>(v3435)
  t374 = extract<15:8>(v3435)
  t375 = (0x1ff040 | extract<31:0>(v3574))
  t376 = extract<31:0>((v3564 + v3574))
  t377 = (v3586 - v3578)
  t378 = (v3586 & 0xffffff)
  t379 = (v3591 & 0xffffff)
  t380 = extract<31:0>((v3674 + v3654))
  t381 = (0x7fff00 | extract<31:0>(v3654))
  t382 = (0x1ff040 - v3636)
  t383 = (v3644 - v3636)
  t384 = (v3690 + extract<31:0>(v3716))
  t385 = (v3735 & 0xffffff)
  t386 = (v3735 - v3693)
  t387 = (v3754 - extract<31:0>(v3733))
  t388 = (0xffffff & v3763)
  t389 = extract<31:0>(v3794)
  t390 = extract<31:24>(v3794)
  t391 = extract<23:16>(v3794)
  t392 = extract<15:8>(v3794)
  t393 = (0x7fff00 - v3746)
  t394 = extract<63:56>(v3859)
  t395 = extract<55:48>(v3859)
  t396 = extract<47:40>(v3859)
  t397 = extract<39:32>(v3859)
  t398 = extract<31:24>(v3859)
  t399 = extract<23:16>(v3859)
  t400 = extract<15:8>(v3859)
  t401 = extract<63:56>(v3872)
  t402 = extract<55:48>(v3872)
  t403 = extract<47:40>(v3872)
  t404 = extract<39:32>(v3872)
  t405 = extract<31:24>(v3872)
  t406 = extract<23:16>(v3872)
  t407 = extract<15:8>(v3872)
  t408 = extract<63:56>(v3885)
  t409 = extract<55:48>(v3885)
  t410 = extract<47:40>(v3885)
  t411 = extract<39:32>(v3885)
  t412 = extract<31:24>(v3885)
  t413 = extract<23:16>(v3885)
  t414 = extract<15:8>(v3885)
  t415 = extract<63:56>(v3898)
  t416 = extract<55:48>(v3898)
  t417 = extract<47:40>(v3898)
  t418 = extract<39:32>(v3898)
  t419 = extract<31:24>(v3898)
  t420 = extract<23:16>(v3898)
  t421 = extract<15:8>(v3898)
  t422 = extract<63:56>(v3911)
  t423 = extract<55:48>(v3911)
  t424 = extract<47:40>(v3911)
  t425 = extract<39:32>(v3911)
  t426 = extract<31:24>(v3911)
  t427 = extract<23:16>(v3911)
  t428 = extract<15:8>(v3911)
  t429 = extract<63:56>(v3924)
  t430 = extract<55:48>(v3924)
  t431 = extract<47:40>(v3924)
  t432 = extract<39:32>(v3924)
  t433 = extract<31:24>(v3924)
  t434 = extract<23:16>(v3924)
  t435 = extract<15:8>(v3924)
  t436 = extract<63:56>(v3952)
  t437 = extract<55:48>(v3952)
  t438 = extract<47:40>(v3952)
  t439 = extract<39:32>(v3952)
  t440 = extract<31:24>(v3952)
  t441 = extract<23:16>(v3952)
  t442 = extract<15:8>(v3952)
  t443 = (extract<31:0>(v3654) + extract<31:0>(v3716))
  t444 = (v3967 & 0xffffff)
  t445 = (extract<31:0>(v3990) & extract<31:0>(v3716))
  t446 = (v3992 | extract<31:0>(v3842))
  t447 = (v3772 - v3746)
  t448 = (v3693 + extract<31:0>(v3733))
  t449 = -(v4025)
  t450 = (v4034 & 0xffffff)
  t451 = (extract<31:0>(v4057) & extract<31:0>(v3733))
  t452 = (v4059 | extract<31:0>(v4023))
  t453 = (v4067 + v3812)
  t454 = (v4084 + v4000)
  t455 = (v4093 - v4075)
  t456 = extract<63:56>(v4127)
  t457 = extract<55:48>(v4127)
  t458 = extract<47:40>(v4127)
  t459 = extract<39:32>(v4127)
  t460 = extract<31:24>(v4127)
  t461 = extract<23:16>(v4127)
  t462 = extract<15:8>(v4127)
  t463 = extract<63:56>(v8846)
  t464 = extract<55:48>(v8846)
  t465 = extract<47:40>(v8846)
  t466 = extract<39:32>(v8846)
  t467 = extract<31:24>(v8846)
  t468 = extract<23:16>(v8846)
  t469 = extract<15:8>(v8846)
  t470 = (v8958 - v8965)
  t471 = (extract<31:0>(v8984) & extract<31:0>(v8896))
  t472 = extract<63:56>(v9029)
  t473 = extract<55:48>(v9029)
  t474 = extract<47:40>(v9029)
  t475 = extract<39:32>(v9029)
  t476 = extract<31:24>(v9028)
  t477 = extract<23:16>(v9028)
  t478 = extract<15:8>(v9028)
  t479 = extract<63:56>(v9109)
  t480 = extract<55:48>(v9109)
  t481 = extract<47:40>(v9109)
  t482 = extract<39:32>(v9109)
  t483 = extract<31:24>(v9109)
  t484 = extract<23:16>(v9109)
  t485 = extract<15:8>(v9109)
  t486 = extract<63:56>(v9809)
  t487 = extract<55:48>(v9809)
  t488 = extract<47:40>(v9809)
  t489 = extract<39:32>(v9809)
  t490 = extract<31:24>(v9809)
  t491 = extract<23:16>(v9809)
  t492 = extract<15:8>(v9809)
  t493 = extract<63:56>(v10398)
  t494 = extract<55:48>(v10398)
  t495 = extract<47:40>(v10398)
  t496 = extract<39:32>(v10398)
  t497 = extract<31:24>(v10398)
  t498 = extract<23:16>(v10398)
  t499 = extract<15:8>(v10398)
  t500 = extract<63:56>(v10047)
  t501 = extract<55:48>(v10047)
  t502 = extract<47:40>(v10047)
  t503 = extract<39:32>(v10047)
  t504 = extract<31:24>(v10047)
  t505 = extract<23:16>(v10047)
  t506 = extract<15:8>(v10047)
  t507 = extract<63:56>(v10296)
  t508 = extract<55:48>(v10296)
  t509 = extract<47:40>(v10296)
  t510 = extract<39:32>(v10296)
  t511 = extract<31:24>(v10296)
  t512 = extract<23:16>(v10296)
  t513 = extract<15:8>(v10296)
  t514 = extract<63:56>(v10613)
  t515 = extract<55:48>(v10613)
  t516 = extract<47:40>(v10613)
  t517 = extract<39:32>(v10613)
  t518 = extract<31:24>(v10613)
  t519 = extract<23:16>(v10613)
  t520 = extract<15:8>(v10613)
  t521 = extract<63:56>(v10680)
  t522 = extract<55:48>(v10680)
  t523 = extract<47:40>(v10680)
  t524 = extract<39:32>(v10680)
  t525 = extract<31:24>(v10680)
  t526 = extract<23:16>(v10680)
  t527 = extract<15:8>(v10680)
  t528 = extract<63:56>(v10715)
  t529 = extract<55:48>(v10715)
  t530 = extract<47:40>(v10715)
  t531 = extract<39:32>(v10715)
  t532 = extract<31:24>(v10715)
  t533 = extract<23:16>(v10715)
  t534 = extract<15:8>(v10715)
  t535 = extract<63:56>(v10825)
  t536 = extract<55:48>(v10825)
  t537 = extract<47:40>(v10825)
  t538 = extract<39:32>(v10825)
  t539 = extract<31:24>(v10825)
  t540 = extract<23:16>(v10825)
  t541 = extract<15:8>(v10825)
  t542 = extract<63:56>(v10755)
  t543 = extract<55:48>(v10755)
  t544 = extract<47:40>(v10755)
  t545 = extract<39:32>(v10755)
  t546 = extract<31:24>(v10755)
  t547 = extract<23:16>(v10755)
  t548 = extract<15:8>(v10755)
  t549 = extract<63:56>(v10871)
  t550 = extract<55:48>(v10871)
  t551 = extract<47:40>(v10871)
  t552 = extract<39:32>(v10871)
  t553 = extract<31:24>(v10871)
  t554 = extract<23:16>(v10871)
  t555 = extract<15:8>(v10871)
  t556 = extract<63:56>(v10946)
  t557 = extract<55:48>(v10946)
  t558 = extract<47:40>(v10946)
  t559 = extract<39:32>(v10946)
  t560 = extract<31:24>(v10946)
  t561 = extract<23:16>(v10946)
  t562 = extract<15:8>(v10946)
  t563 = extract<63:56>(v11099)
  t564 = extract<55:48>(v11099)
  t565 = extract<47:40>(v11099)
  t566 = extract<39:32>(v11099)
  t567 = extract<31:24>(v11099)
  t568 = extract<23:16>(v11099)
  t569 = extract<15:8>(v11099)
  t570 = extract<63:56>(v11306)
  t571 = extract<55:48>(v11306)
  t572 = extract<47:40>(v11306)
  t573 = extract<39:32>(v11306)
  t574 = extract<31:24>(v11306)
  t575 = extract<23:16>(v11306)
  t576 = extract<15:8>(v11306)
  t577 = extract<63:56>(v11505)
  t578 = extract<55:48>(v11505)
  t579 = extract<47:40>(v11505)
  t580 = extract<39:32>(v11505)
  t581 = extract<31:24>(v11505)
  t582 = extract<23:16>(v11505)
  t583 = extract<15:8>(v11505)
  t584 = extract<63:56>(v11509)
  t585 = extract<55:48>(v11509)
  t586 = extract<47:40>(v11509)
  t587 = extract<39:32>(v11509)
  t588 = extract<31:24>(v11509)
  t589 = extract<23:16>(v11509)
  t590 = extract<15:8>(v11509)
  t591 = extract<63:56>(v11529)
  t592 = extract<55:48>(v11529)
  t593 = extract<47:40>(v11529)
  t594 = extract<39:32>(v11529)
  t595 = extract<31:24>(v11529)
  t596 = extract<23:16>(v11529)
  t597 = extract<15:8>(v11529)
  t598 = extract<63:56>(v11519)
  t599 = extract<55:48>(v11519)
  t600 = extract<47:40>(v11519)
  t601 = extract<39:32>(v11519)
  t602 = extract<31:24>(v11519)
  t603 = extract<23:16>(v11519)
  t604 = extract<15:8>(v11519)
  t605 = extract<63:56>(v11525)
  t606 = extract<55:48>(v11525)
  t607 = extract<47:40>(v11525)
  t608 = extract<39:32>(v11525)
  t609 = extract<31:24>(v11525)
  t610 = extract<23:16>(v11525)
  t611 = extract<15:8>(v11525)
  t612 = extract<63:56>(v11483)
  t613 = extract<55:48>(v11483)
  t614 = extract<47:40>(v11483)
  t615 = extract<39:32>(v11483)
  t616 = extract<31:24>(v11483)
  t617 = extract<23:16>(v11483)
  t618 = extract<15:8>(v11483)
  t619 = extract<63:56>(v11539)
  t620 = extract<55:48>(v11539)
  t621 = extract<47:40>(v11539)
  t622 = extract<39:32>(v11539)
  t623 = extract<31:24>(v11539)
  t624 = extract<23:16>(v11539)
  t625 = extract<15:8>(v11539)
  t626 = extract<63:56>(v11517)
  t627 = extract<55:48>(v11517)
  t628 = extract<47:40>(v11517)
  t629 = extract<39:32>(v11517)
  t630 = extract<31:24>(v11517)
  t631 = extract<23:16>(v11517)
  t632 = extract<15:8>(v11517)
  t633 = extract<63:56>(v11489)
  t634 = extract<55:48>(v11489)
  t635 = extract<47:40>(v11489)
  t636 = extract<39:32>(v11489)
  t637 = extract<31:24>(v11489)
  t638 = extract<23:16>(v11489)
  t639 = extract<15:8>(v11489)
  t640 = extract<63:56>(v11736)
  t641 = extract<55:48>(v11736)
  t642 = extract<47:40>(v11736)
  t643 = extract<39:32>(v11736)
  t644 = extract<31:24>(v11736)
  t645 = extract<23:16>(v11736)
  t646 = extract<15:8>(v11736)
  t647 = extract<63:56>(v11665)
  t648 = extract<55:48>(v11665)
  t649 = extract<47:40>(v11665)
  t650 = extract<39:32>(v11665)
  t651 = extract<31:24>(v11665)
  t652 = extract<23:16>(v11665)
  t653 = extract<15:8>(v11665)
  t654 = (extract<31:0>(v11722) * 0xb7752ab)
  t655 = extract<7:0>(v11811)
  t656 = (0x2 * extract<7:0>(v11811))
  t657 = (0x3 * extract<7:0>(v11811))
  t658 = (0x4 * extract<7:0>(v11811))
  t659 = (0x5 * extract<7:0>(v11811))
  t660 = (0x6 * extract<7:0>(v11811))
  t661 = (0x7 * extract<7:0>(v11811))
  t662 = (0x8 * extract<7:0>(v11811))
  t663 = (0x9 * extract<7:0>(v11811))
  t664 = (0xa * extract<7:0>(v11811))
  t665 = (0xb * extract<7:0>(v11811))
  t666 = (0xc * extract<7:0>(v11811))
  t667 = (0xd * extract<7:0>(v11811))
  t668 = (0xe * extract<7:0>(v11811))
  t669 = (0xf * extract<7:0>(v11811))
  t670 = (0x10 * extract<7:0>(v11811))
  t671 = (0x11 * extract<7:0>(v11811))
  t672 = (0x12 * extract<7:0>(v11811))
  t673 = (0x13 * extract<7:0>(v11811))
  t674 = (0x14 * extract<7:0>(v11811))
  t675 = (0x15 * extract<7:0>(v11811))
  t676 = (0x16 * extract<7:0>(v11811))
  t677 = (0x17 * extract<7:0>(v11811))
  t678 = (0x18 * extract<7:0>(v11811))
  t679 = (0x19 * extract<7:0>(v11811))
  t680 = (0x1a * extract<7:0>(v11811))
  t681 = (0x1b * extract<7:0>(v11811))
  t682 = (0x1c * extract<7:0>(v11811))
  t683 = (0x1d * extract<7:0>(v11811))
  t684 = (0x1e * extract<7:0>(v11811))
  t685 = (0x1f * extract<7:0>(v11811))
  t686 = (0x20 * extract<7:0>(v11811))
  t687 = (0x21 * extract<7:0>(v11811))
  t688 = (0x22 * extract<7:0>(v11811))
  t689 = (0x23 * extract<7:0>(v11811))
  t690 = (0x24 * extract<7:0>(v11811))
  t691 = (0x25 * extract<7:0>(v11811))
  t692 = (0x26 * extract<7:0>(v11811))
  t693 = (0x27 * extract<7:0>(v11811))
  t694 = (0x28 * extract<7:0>(v11811))
  t695 = (0x29 * extract<7:0>(v11811))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1800f4aa1: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180800c69: mov rbp, rsp
    rbp = v2770;

    // 0x180800c73: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2398;

    // 0x180800c7f: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x180800c8e: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x180800caa: mov rcx, rax
    rcx = v2840;

    // 0x180800cf1: sub rax, rdx
    rax = v2937;

    // 0x180800cf7: add r9, rdx
    r9 = v2953;

    // 0x180800cfa: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2247;

    // 0x180800d0d: add r9, rax
    r9 = v2961;

    // 0x180800d14: mov r10, qword ptr [r12 + 0x120]
    r10 = v2058;

    // 0x180800d1c: mov eax, r10d
    rax = t1;

    // 0x180800d1f: or eax, r8d
    rax = t2;

    // 0x180800d22: lea ecx, [r10 + r8]
    rcx = t3;

    // 0x180800d26: mov r9d, ecx
    r9 = t3;

    // 0x180800d29: sub ecx, eax
    rcx = t4;

    // 0x180800d30: mov eax, r10d
    rax = t5;

    // 0x180800d33: and eax, edx
    rax = t6;

    // 0x180800d35: and r9d, edx
    r9 = t7;

    // 0x180800d38: and ecx, edx
    rcx = t8;

    // 0x180800d3a: shr r8, 0x18
    r8 = t9;

    // 0x180800d3e: mov rsi, r10
    rsi = v3005;

    // 0x180800d48: shr rsi, 0x18
    rsi = t10;

    // 0x180800d4c: mov r14d, esi
    r14 = t11;

    // 0x180800d4f: and r14d, edx
    r14 = t12;

    // 0x180800d52: lea r15d, [rsi + r8]
    r15 = t13;

    // 0x180800d56: or esi, r8d
    rsi = t14;

    // 0x180800d5f: seta r11b
    r11 = t15;

    // 0x180800d65: mov rax, rcx
    rax = v3054;

    // 0x180800d6b: seta bl
    rbx = t16;

    // 0x180800d6e: add r15d, r11d
    r15 = t17;

    // 0x180800d71: mov ecx, r15d
    rcx = t17;

    // 0x180800d74: sub r15d, esi
    r15 = t18;

    // 0x180800d77: sub r15d, ebx
    r15 = t19;

    // 0x180800d7a: mov r13d, r15d
    r13 = t19;

    // 0x180800d7d: shl r15, 0x18
    r15 = t20;

    // 0x180800d81: or rax, r15
    rax = t21;

    // 0x180800d88: and ecx, edx
    rcx = t22;

    // 0x180800d8a: and r13d, edx
    r13 = t23;

    // 0x180800d8d: shr r10, 0x30
    r10 = t24;

    // 0x180800d91: mov r15, qword ptr [rbp - 0xd0]
    r15 = v2969;

    // 0x180800d98: shr r15, 0x30
    r15 = t25;

    // 0x180800da3: mov r12d, r10d
    r12 = t26;

    // 0x180800da6: or r12d, r15d
    r12 = t27;

    // 0x180800dae: seta al
    rax = t28;

    // 0x180800db1: add r8d, r11d
    r8 = t29;

    // 0x180800dbe: sete r14b
    r14 = t30;

    // 0x180800dc2: and r14d, r11d
    r14 = t31;

    // 0x180800dc5: or r14d, eax
    r14 = t32;

    // 0x180800dcd: seta al
    rax = t33;

    // 0x180800dd0: add esi, ebx
    rsi = t34;

    // 0x180800dd2: neg esi
    rsi = t35;

    // 0x180800ddc: sete cl
    rcx = t36;

    // 0x180800ddf: and ecx, ebx
    rcx = t37;

    // 0x180800de1: or ecx, eax
    rcx = t38;

    // 0x180800de3: add ecx, r12d
    rcx = t39;

    // 0x180800de6: add r10d, r15d
    r10 = t40;

    // 0x180800de9: add r10d, r14d
    r10 = t41;

    // 0x180800dec: sub r10d, ecx
    r10 = t42;

    // 0x180800def: shl r10, 0x30
    r10 = t43;

    // 0x180800dfd: mov rax, qword ptr [rbp - 0x78]
    rax = v3184;

    // 0x180800e01: and rax, rcx
    rax = t44;

    // 0x180800e04: or rax, r10
    rax = t45;

    // 0x180800e15: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2818;

    // 0x180800e30: mov r10, qword ptr [rbp - 0x70]
    r10 = v2840;

    // 0x180800e38: sub rax, rdi
    rax = v3482;

    // 0x180800e3b: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2792;

    // 0x180800e42: add r9, rdi
    r9 = v3506;

    // 0x180800e4a: add r9, rax
    r9 = v3514;

    // 0x180800e71: mov r11, qword ptr [rbp - 0xc8]
    r11 = v2673;

    // 0x180800e78: mov rdi, qword ptr [r11 + 8]
    rdi = v2059;

    // 0x180800e7f: or eax, edi
    rax = t46;

    // 0x180800e81: lea esi, [r8 + rdi]
    rsi = t47;

    // 0x180800e85: mov r14d, esi
    r14 = t47;

    // 0x180800e88: sub esi, eax
    rsi = t48;

    // 0x180800e94: mov rax, r10
    rax = v3490;

    // 0x180800e9b: add rax, qword ptr [r11 + 0x50]
    rax = v2234;

    // 0x180800eab: and r14d, edx
    r14 = t49;

    // 0x180800eae: and esi, edx
    rsi = t50;

    // 0x180800eb0: mov r11, rdi
    r11 = v3574;

    // 0x180800eb3: shr r11, 0x18
    r11 = t51;

    // 0x180800eb7: mov r10, r8
    r10 = v3564;

    // 0x180800eca: lea r13d, [r10 + r11]
    r13 = t52;

    // 0x180800ece: or r10d, r11d
    r10 = t53;

    // 0x180800ed7: seta r15b
    r15 = t54;

    // 0x180800ee0: seta bl
    rbx = t55;

    // 0x180800ee3: add r13d, r15d
    r13 = t56;

    // 0x180800ee6: mov r12d, r13d
    r12 = t56;

    // 0x180800ee9: and r12d, edx
    r12 = t57;

    // 0x180800eec: sub r13d, r10d
    r13 = t58;

    // 0x180800eef: sub r13d, ebx
    r13 = t59;

    // 0x180800ef2: and edx, r13d
    rdx = t60;

    // 0x180800ef5: shl r13, 0x18
    r13 = t61;

    // 0x180800ef9: or rsi, r13
    rsi = t62;

    // 0x180800efc: shr rdi, 0x30
    rdi = t63;

    // 0x180800f00: mov r14, r8
    r14 = v3564;

    // 0x180800f0a: or ecx, edi
    rcx = t64;

    // 0x180800f14: seta cl
    rcx = t65;

    // 0x180800f17: mov rax, qword ptr [rbp - 0xc8]
    rax = v2673;

    // 0x180800f1e: mov r8, qword ptr [rax]
    r8 = v2710;

    // 0x180800f28: mov r8, qword ptr [rax + 0x38]
    r8 = v2050;

    // 0x180800f33: mov r8, qword ptr [rax + 0x78]
    r8 = v2048;

    // 0x180800f3e: mov r8, qword ptr [rax + 0x80]
    r8 = v2049;

    // 0x180800f4c: mov r8, qword ptr [rax + 0xa0]
    r8 = v2055;

    // 0x180800f5a: mov r8, qword ptr [rax + 0xb8]
    r8 = v2054;

    // 0x180800f65: mov r8, qword ptr [rax + 0xc8]
    r8 = v2051;

    // 0x180800f8b: mov r8, qword ptr [rbp - 0x78]
    r8 = v3435;

    // 0x180800f8f: mov r13, qword ptr [rbp - 0x18]
    r13 = v2986;

    // 0x180800f97: add r11d, r15d
    r11 = t66;

    // 0x180800fa3: sete al
    rax = t67;

    // 0x180800fa6: and eax, r15d
    rax = t68;

    // 0x180800fa9: or eax, ecx
    rax = t69;

    // 0x180800fb0: seta cl
    rcx = t70;

    // 0x180800fb3: add r10d, ebx
    r10 = t71;

    // 0x180800fb6: neg r10d
    r10 = t72;

    // 0x180800fc2: sete dl
    rdx = t73;

    // 0x180800fc5: and edx, ebx
    rdx = t74;

    // 0x180800fc7: or edx, ecx
    rdx = t75;

    // 0x180800fc9: add edx, dword ptr [rbp - 0x20]
    rdx = t76;

    // 0x180800fcc: add r14d, edi
    r14 = t77;

    // 0x180800fcf: add r14d, eax
    r14 = t78;

    // 0x180800fd2: sub r14d, edx
    r14 = t79;

    // 0x180800fdf: and rsi, rax
    rsi = t80;

    // 0x180800fe2: shl r14, 0x30
    r14 = t81;

    // 0x180800fe6: or rsi, r14
    rsi = t82;

    // 0x180800ff7: mov rax, qword ptr [rbp - 0xd0]
    rax = v2969;

    // 0x180801002: sub rax, r14
    rax = t83;

    // 0x180801005: mov r15, qword ptr [rbp - 8]
    r15 = v2903;

    // 0x180801022: mov rdx, rcx
    rdx = v4165;

    // 0x180801025: mov r8, rcx
    r8 = v4165;

    // 0x180801044: or rax, rcx
    rax = v4180;

    // 0x18080104a: mov rcx, r8
    rcx = v4189;

    // 0x18080104d: mov r9, r8
    r9 = v4189;

    // 0x18080107a: add rax, r8
    rax = v4308;

    // 0x180801094: or r8, rdx
    r8 = v4330;

    // 0x1808010a9: or r8, rcx
    r8 = v4401;

    // 0x1808010be: mov rsi, r14
    rsi = v4149;

    // 0x1808010c1: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2792;

    // 0x1808010cb: mov rcx, rdx
    rcx = v4447;

    // 0x1808010df: mov rax, r8
    rax = v4408;

    // 0x180801114: mov r11, rax
    r11 = v4494;

    // 0x180801117: mov r10, rax
    r10 = v4494;

    // 0x180801149: mov rcx, rax
    rcx = v4494;

    // 0x18080117e: mov rbx, r10
    rbx = v4544;

    // 0x18080118d: mov r8, r9
    r8 = v4467;

    // 0x180801195: mov rsi, rbx
    rsi = v4705;

    // 0x1808011a0: mov r12, r9
    r12 = v4467;

    // 0x1808011d3: or rax, r10
    rax = v4828;

    // 0x1808011d9: mov r10, r12
    r10 = v4747;

    // 0x180801230: or rax, rcx
    rax = v4959;

    // 0x18080123d: mov r10, rax
    r10 = v4975;

    // 0x180801240: xor r10, r9
    r10 = v4982;

    // 0x180801247: mov rcx, r10
    rcx = v4993;

    // 0x18080124e: mov r8, r10
    r8 = v4993;

    // 0x180801269: mov r10, rax
    r10 = v4975;

    // 0x18080126c: mov rbx, rax
    rbx = v4975;

    // 0x18080126f: xor r10, r9
    r10 = v5033;

    // 0x180801276: mov rcx, r10
    rcx = v5046;

    // 0x18080127d: mov rax, r10
    rax = v5046;

    // 0x180801291: mov r14, rax
    r14 = v5082;

    // 0x1808012ab: mov rax, rbx
    rax = v5037;

    // 0x1808012b5: mov r10, rbx
    r10 = v5037;

    // 0x1808012b8: xor r10, r8
    r10 = v5104;

    // 0x1808012bf: mov rcx, r10
    rcx = v5128;

    // 0x1808012c6: mov rbx, r10
    rbx = v5128;

    // 0x1808012f0: or rcx, r9
    rcx = v5097;

    // 0x180801300: mov r9, rax
    r9 = v5106;

    // 0x180801303: xor r9, r8
    r9 = v5211;

    // 0x18080130a: mov rcx, r9
    rcx = v5222;

    // 0x180801311: mov r10, r9
    r10 = v5222;

    // 0x18080133c: imul r13, rcx
    r13 = v4689;

    // 0x180801340: mov r10, rcx
    r10 = v5283;

    // 0x180801346: mov r14, qword ptr [rbp - 8]
    r14 = v2903;

    // 0x180801353: mov r9, rsi
    r9 = v4736;

    // 0x1808013ad: mov rcx, rbx
    rcx = v5440;

    // 0x1808013be: imul rcx, r10
    rcx = v5444;

    // 0x1808013c5: mov rax, qword ptr [rbp - 0x20]
    rax = v4496;

    // 0x1808013d1: mov r12, r14
    r12 = v5304;

    // 0x1808013db: mov rdx, rax
    rdx = v5487;

    // 0x1808013f5: mov r8, rdx
    r8 = v5541;

    // 0x1808013fc: or r14, r8
    r14 = v5497;

    // 0x1808013ff: mov r8, rax
    r8 = v5487;

    // 0x18080142a: or r14, rdx
    r14 = v5609;

    // 0x18080142d: mov rax, rbx
    rax = v5440;

    // 0x180801442: mov rdx, r10
    rdx = v5294;

    // 0x180801445: imul rdx, rax
    rdx = v5625;

    // 0x1808014bd: mov rax, rsi
    rax = v5804;

    // 0x1808014c8: mov rdx, rcx
    rdx = v5802;

    // 0x1808014cf: mov rax, rcx
    rax = v5802;

    // 0x1808014dd: mov rax, rsi
    rax = v5804;

    // 0x1808014e0: mov r15, rsi
    r15 = v5804;

    // 0x1808014f6: mov r11, rcx
    r11 = v5921;

    // 0x1808015b3: mov r13, qword ptr [rbp - 0x20]
    r13 = v5800;

    // 0x1808015fb: mov r8, qword ptr [rbp - 0xa8]
    r8 = v5881;

    // 0x180801614: mov r14, qword ptr [rbp - 0xa0]
    r14 = v5804;

    // 0x18080161f: mov rax, r13
    rax = v6240;

    // 0x18080163c: mov rdx, qword ptr [rbp - 0x98]
    rdx = v5921;

    // 0x180801668: or r15, rsi
    r15 = v6525;

    // 0x180801680: or r15, rdx
    r15 = v6541;

    // 0x180801693: mov rsi, r15
    rsi = v6557;

    // 0x180801696: xor rsi, rdx
    rsi = v6578;

    // 0x18080169d: mov rcx, rsi
    rcx = v6589;

    // 0x1808016a4: mov rax, rsi
    rax = v6589;

    // 0x1808016cb: mov rsi, r15
    rsi = v6557;

    // 0x1808016ce: xor rsi, rdx
    rsi = v6646;

    // 0x1808016d5: mov rcx, rsi
    rcx = v6657;

    // 0x1808016dc: mov rdi, rsi
    rdi = v6657;

    // 0x180801707: mov rdi, r15
    rdi = v6557;

    // 0x18080170a: xor rdi, rdx
    rdi = v6713;

    // 0x180801711: mov rcx, rdi
    rcx = v6724;

    // 0x180801718: mov r8, rdi
    r8 = v6724;

    // 0x180801743: xor r15, rdx
    r15 = v6780;

    // 0x18080174a: mov rcx, r15
    rcx = v6789;

    // 0x180801751: mov r8, r15
    r8 = v6789;

    // 0x18080175b: or rdi, rsi
    rdi = v6706;

    // 0x18080177e: mov rsi, r14
    rsi = v6420;

    // 0x18080178c: or rax, rdi
    rax = v6818;

    // 0x1808017aa: or rax, qword ptr [rbp - 0x28]
    rax = v5294;

    // 0x1808017ae: mov r8, qword ptr [rbp - 0xb0]
    r8 = v5808;

    // 0x1808017b5: imul r8, rax
    r8 = v6959;

    // 0x1808017b9: mov r15, rax
    r15 = v6952;

    // 0x1808017c0: mov r11, qword ptr [rbp - 8]
    r11 = v2903;

    // 0x180801814: mov rax, r9
    rax = v7106;

    // 0x18080181b: imul rax, r15
    rax = v7110;

    // 0x180801836: mov rax, rcx
    rax = v7134;

    // 0x180801839: mov r8, rcx
    r8 = v7134;

    // 0x18080184e: mov rcx, rdi
    rcx = v7177;

    // 0x180801858: mov rcx, r8
    rcx = v7149;

    // 0x18080188e: mov rsi, rbx
    rsi = v7188;

    // 0x180801897: mov rdi, r9
    rdi = v7106;

    // 0x18080189a: mov rbx, r9
    rbx = v7106;

    // 0x1808018ab: mov rdx, r15
    rdx = v6965;

    // 0x1808018ae: imul rdx, rdi
    rdx = v7294;

    // 0x1808018d5: mov r9, r8
    r9 = v7386;

    // 0x18080190c: mov rax, rbx
    rax = v7292;

    // 0x18080191c: imul rax, r15
    rax = v7471;

    // 0x180801923: mov rcx, rax
    rcx = v7502;

    // 0x180801926: mov rdi, qword ptr [rbp - 0x60]
    rdi = v5625;

    // 0x18080192a: imul rdi, r15
    rdi = v7512;

    // 0x180801978: mov r14, r15
    r14 = v7538;

    // 0x18080197f: mov rcx, r13
    rcx = v7532;

    // 0x180801992: mov rbx, rcx
    rbx = v7652;

    // 0x1808019a2: mov r8, rcx
    r8 = v7684;

    // 0x180801a8f: mov rsi, r10
    rsi = v8084;

    // 0x180801a99: mov rcx, rsi
    rcx = v8102;

    // 0x180801aa0: mov rax, rsi
    rax = v8102;

    // 0x180801ab4: mov r8, r10
    r8 = v8084;

    // 0x180801abe: mov rcx, r8
    rcx = v8142;

    // 0x180801ac5: mov r12, r8
    r12 = v8142;

    // 0x180801b06: mov rdx, r10
    rdx = v8084;

    // 0x180801b10: mov rcx, rdx
    rcx = v8250;

    // 0x180801b17: mov rsi, rdx
    rsi = v8250;

    // 0x180801b1e: shr rsi, cl
    rsi = v8265;

    // 0x180801b52: mov rsi, r10
    rsi = v8084;

    // 0x180801b5c: mov rcx, rsi
    rcx = v8343;

    // 0x180801b63: mov r8, rsi
    r8 = v8343;

    // 0x180801b6a: shr r8, cl
    r8 = v8358;

    // 0x180801b95: or rdx, rax
    rdx = v8423;

    // 0x180801ba2: imul rdi, qword ptr [rbp - 0x10]
    rdi = v7294;

    // 0x180801bab: mov rsi, qword ptr [rbp - 0x68]
    rsi = v7526;

    // 0x180801be0: mov r11, rdx
    r11 = v8540;

    // 0x180801bf0: mov r8, qword ptr [rbp - 0x50]
    r8 = v3911;

    // 0x180801bf4: mov rsi, r8
    rsi = v8558;

    // 0x180801bf7: xor rsi, rdx
    rsi = t84;

    // 0x180801bfa: imul rsi, rdx
    rsi = t85;

    // 0x180801bfe: mov rcx, rsi
    rcx = v8569;

    // 0x180801c01: shr rcx, 0x3c
    rcx = t86;

    // 0x180801c05: mov r9, rsi
    r9 = v8569;

    // 0x180801c08: shr r9, 0x20
    r9 = t87;

    // 0x180801c0c: shr r9, cl
    r9 = t88;

    // 0x180801c12: mov r15, r11
    r15 = v8598;

    // 0x180801c1c: xor r9, rsi
    r9 = t89;

    // 0x180801c1f: imul r9, rdx
    r9 = t90;

    // 0x180801c23: mov rbx, r9
    rbx = v8625;

    // 0x180801c30: mov rdx, r8
    rdx = v8558;

    // 0x180801c33: mov r11, r8
    r11 = v8558;

    // 0x180801c36: xor rdx, rax
    rdx = t91;

    // 0x180801c39: imul rdx, rax
    rdx = t92;

    // 0x180801c3d: mov rcx, rdx
    rcx = v8644;

    // 0x180801c40: shr rcx, 0x3c
    rcx = t93;

    // 0x180801c44: mov r8, rdx
    r8 = v8644;

    // 0x180801c47: shr r8, 0x20
    r8 = t94;

    // 0x180801c4b: shr r8, cl
    r8 = t95;

    // 0x180801c4e: xor r8, rdx
    r8 = t96;

    // 0x180801c5b: mov r9, r11
    r9 = v8635;

    // 0x180801c5e: xor r9, rsi
    r9 = t97;

    // 0x180801c61: imul r9, rsi
    r9 = t98;

    // 0x180801c65: mov rcx, r9
    rcx = v8691;

    // 0x180801c68: shr rcx, 0x3c
    rcx = t99;

    // 0x180801c6c: mov rdx, r9
    rdx = v8691;

    // 0x180801c6f: shr rdx, 0x20
    rdx = t100;

    // 0x180801c73: shr rdx, cl
    rdx = t101;

    // 0x180801c76: imul r8, rax
    r8 = t102;

    // 0x180801c7a: xor rdx, r9
    rdx = t103;

    // 0x180801c7d: imul rdx, rsi
    rdx = t104;

    // 0x180801c81: xor rdx, r8
    rdx = t105;

    // 0x180801c8e: mov rsi, r11
    rsi = v8635;

    // 0x180801c91: mov r14, r11
    r14 = v8635;

    // 0x180801c94: xor rsi, rax
    rsi = t106;

    // 0x180801c97: imul rsi, rax
    rsi = t107;

    // 0x180801c9b: mov rcx, rsi
    rcx = v8755;

    // 0x180801c9e: shr rcx, 0x3c
    rcx = t108;

    // 0x180801ca2: mov r9, rsi
    r9 = v8755;

    // 0x180801ca5: shr r9, 0x20
    r9 = t109;

    // 0x180801ca9: shr r9, cl
    r9 = t110;

    // 0x180801cb6: xor rcx, rdx
    rcx = t111;

    // 0x180801cb9: xor r9, rsi
    r9 = t112;

    // 0x180801cbc: imul r9, rax
    r9 = t113;

    // 0x180801cc0: xor r9, r8
    r9 = t114;

    // 0x180801ccd: xor r11, r9
    r11 = t115;

    // 0x180801cda: mov rsi, qword ptr [rbp - 0x70]
    rsi = v2840;

    // 0x180801cde: mov rdx, rsi
    rdx = v8822;

    // 0x180801cfc: xor rbx, r8
    rbx = t116;

    // 0x180801d10: add r13, rax
    r13 = v8864;

    // 0x180801d13: add r13, rbx
    r13 = t117;

    // 0x180801d19: or r11, rcx
    r11 = t118;

    // 0x180801d1c: sete r9b
    r9 = t119;

    // 0x180801d2a: mov rbx, r14
    rbx = v8746;

    // 0x180801d2d: xor rbx, r11
    rbx = t120;

    // 0x180801d30: imul rbx, r11
    rbx = t121;

    // 0x180801d34: mov rcx, rbx
    rcx = v8909;

    // 0x180801d37: shr rcx, 0x3c
    rcx = t122;

    // 0x180801d3b: mov r14, rbx
    r14 = v8909;

    // 0x180801d3e: shr r14, 0x20
    r14 = t123;

    // 0x180801d42: shr r14, cl
    r14 = t124;

    // 0x180801d4d: xor r14, rbx
    r14 = t125;

    // 0x180801d50: imul r14, r11
    r14 = t126;

    // 0x180801d54: xor r14, r8
    r14 = t127;

    // 0x180801d66: sete sil
    rsi = t128;

    // 0x180801d6a: mov r11, rsi
    r11 = v8982;

    // 0x180801d77: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5802;

    // 0x180801d7b: mov r8, rsi
    r8 = v8988;

    // 0x180801d7e: xor r8, rdi
    r8 = v8986;

    // 0x180801d85: mov rcx, r8
    rcx = v8999;

    // 0x180801d8c: mov r15, r8
    r15 = v8999;

    // 0x180801d96: and r11d, r9d
    r11 = t129;

    // 0x180801dae: mov r8, rsi
    r8 = v8988;

    // 0x180801db1: xor r8, rdi
    r8 = v9058;

    // 0x180801db8: mov rcx, r8
    rcx = v9069;

    // 0x180801dbf: mov r9, r8
    r9 = v9069;

    // 0x180801dc6: shr r9, cl
    r9 = v9084;

    // 0x180801dd0: imul r13, r11
    r13 = t130;

    // 0x180801ddb: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2818;

    // 0x180801ddf: mov r14, qword ptr [rbp - 8]
    r14 = v2903;

    // 0x180801dea: sub rax, r13
    rax = t131;

    // 0x180801df7: lea r8, [rax + rdi]
    r8 = t132;

    // 0x180801e1f: mov r11, rsi
    r11 = v8988;

    // 0x180801e22: xor r11, r9
    r11 = v9188;

    // 0x180801e29: mov rcx, r11
    rcx = v9199;

    // 0x180801e30: mov rbx, r11
    rbx = v9199;

    // 0x180801e44: mov r13, r14
    r13 = v9126;

    // 0x180801e68: mov rbx, rsi
    rbx = v8988;

    // 0x180801e6b: xor rbx, r11
    rbx = v9274;

    // 0x180801e72: mov rcx, rbx
    rcx = v9285;

    // 0x180801e79: mov r14, rbx
    r14 = v9285;

    // 0x180801ea7: mov r9, rcx
    r9 = v9353;

    // 0x180801eb8: mov rdi, rsi
    rdi = v8988;

    // 0x180801ebb: xor rdi, r11
    rdi = v9373;

    // 0x180801ec2: mov rcx, rdi
    rcx = v9384;

    // 0x180801ec9: mov rsi, rdi
    rsi = v9384;

    // 0x180801ee7: mov rcx, r10
    rcx = v9429;

    // 0x180801eee: mov rdi, r10
    rdi = v9429;

    // 0x180801f14: mov rcx, qword ptr [rbp - 0x18]
    rcx = v8224;

    // 0x180801f29: sub rax, r8
    rax = v9146;

    // 0x180801f36: add r10, rax
    r10 = t133;

    // 0x180801f39: add r10, rsi
    r10 = t134;

    // 0x180801f40: sub rax, r10
    rax = v9534;

    // 0x180801f4d: add r14, rax
    r14 = t135;

    // 0x180801f50: add r14, rdi
    r14 = t136;

    // 0x180801f57: mov r12, rcx
    r12 = v9527;

    // 0x180801f5e: mov rcx, rax
    rcx = v9564;

    // 0x180801f61: sub rcx, r14
    rcx = v9607;

    // 0x180801f6e: add r11, rcx
    r11 = t137;

    // 0x180801f71: mov rsi, qword ptr [rbp - 0x90]
    rsi = v6939;

    // 0x180801f78: mov rcx, r13
    rcx = v9246;

    // 0x180801f7e: mov rdi, qword ptr [rbp - 0x28]
    rdi = v5294;

    // 0x180801f8e: mov r9, qword ptr [rbp - 0xb8]
    r9 = v5037;

    // 0x180801f95: xor r9, rbx
    r9 = v9647;

    // 0x180801f9c: mov rcx, r9
    rcx = v9658;

    // 0x180801fa3: mov r15, r9
    r15 = v9658;

    // 0x180801fc3: mov r9, rcx
    r9 = v9705;

    // 0x180801fc6: add rax, r15
    rax = t138;

    // 0x180801fc9: sub rax, r14
    rax = v9713;

    // 0x180801fcc: sub rax, r11
    rax = v9721;

    // 0x180801fd9: add rcx, rax
    rcx = t139;

    // 0x180801fdc: add rdx, qword ptr [rbp - 0xf8]
    rdx = v3846;

    // 0x180801fe3: add rdx, qword ptr [rbp - 0x100]
    rdx = t140;

    // 0x180801fea: add rdx, r8
    rdx = v9755;

    // 0x180801fed: add rdx, r10
    rdx = v9763;

    // 0x180801ff0: add rdx, r14
    rdx = v9771;

    // 0x180801ff3: add rdx, r11
    rdx = v9779;

    // 0x180802000: add rax, rdx
    rax = t141;

    // 0x180802007: add rax, rcx
    rax = v9797;

    // 0x18080200e: mov rax, qword ptr [rbp - 0x58]
    rax = v2818;

    // 0x18080201a: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3564;

    // 0x180802024: mov rax, qword ptr [rbp - 0xc0]
    rax = v3859;

    // 0x18080202b: sub rax, rdx
    rax = t142;

    // 0x18080202e: mov r13, qword ptr [rbp - 0x30]
    r13 = v9029;

    // 0x180802032: or r13, qword ptr [rbp - 0x70]
    r13 = v9866;

    // 0x180802036: mov rsi, rax
    rsi = v9858;

    // 0x180802039: imul rsi, r13
    rsi = t143;

    // 0x18080203d: add rdx, rsi
    rdx = t144;

    // 0x18080204a: mov r8, qword ptr [rbp - 0x130]
    r8 = v5487;

    // 0x180802055: sub r8, rdx
    r8 = t145;

    // 0x180802058: mov r10, r8
    r10 = v9897;

    // 0x18080205b: mov rbx, qword ptr [rbp - 0x60]
    rbx = v9128;

    // 0x180802063: add rsi, r10
    rsi = v9877;

    // 0x180802066: sub rax, rsi
    rax = t146;

    // 0x180802069: mov r14, qword ptr [rbp - 0x10]
    r14 = v9353;

    // 0x180802075: sub r8, rsi
    r8 = v9897;

    // 0x180802078: add rsi, rdx
    rsi = v9881;

    // 0x18080207b: sub rcx, rdx
    rcx = t145;

    // 0x18080207e: sub rcx, r10
    rcx = v9953;

    // 0x180802081: sub rcx, rax
    rcx = v9961;

    // 0x180802088: add rsi, r8
    rsi = v9945;

    // 0x18080208b: sub rcx, r8
    rcx = v9969;

    // 0x18080208e: mov rax, r9
    rax = v9711;

    // 0x180802091: mov r12, r9
    r12 = v9711;

    // 0x18080209b: or rax, rdi
    rax = v9640;

    // 0x1808020a5: mov r10, rdi
    r10 = v9640;

    // 0x1808020b0: add rcx, rsi
    rcx = v9981;

    // 0x1808020b3: mov rax, qword ptr [rbp - 0x118]
    rax = v7532;

    // 0x1808020ba: mov rsi, qword ptr [rbp - 0x68]
    rsi = v7526;

    // 0x1808020c1: mov rax, qword ptr [rbp - 0x148]
    rax = v3872;

    // 0x1808020c8: mov r8, rax
    r8 = v10061;

    // 0x1808020cb: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3911;

    // 0x1808020cf: sub r8, rdi
    r8 = t147;

    // 0x1808020d2: imul r8, r13
    r8 = t148;

    // 0x1808020d6: add r8, rdi
    r8 = t149;

    // 0x1808020e3: imul rsi, r11
    rsi = v10087;

    // 0x1808020e7: sub rsi, r8
    rsi = t150;

    // 0x1808020ee: add rsi, r8
    rsi = v10079;

    // 0x1808020f1: mov r8, rax
    r8 = v10061;

    // 0x1808020f4: imul r8, r11
    r8 = t151;

    // 0x1808020f8: mov r9, qword ptr [rbp - 0x108]
    r9 = v8598;

    // 0x180802103: sub r8, rsi
    r8 = t152;

    // 0x18080210a: lea r11, [rsi + r8]
    r11 = v10105;

    // 0x18080210e: neg rsi
    rsi = t153;

    // 0x180802111: sub rsi, r8
    rsi = v10139;

    // 0x180802114: mov rdi, qword ptr [rbp - 0x48]
    rdi = v6484;

    // 0x18080211c: mov rbx, qword ptr [rbp - 0x20]
    rbx = v6439;

    // 0x180802120: or rbx, rdi
    rbx = v10157;

    // 0x18080213c: or rbx, r8
    rbx = v10175;

    // 0x18080214d: imul rax, r8
    rax = t154;

    // 0x180802151: mov r8, r9
    r8 = v10121;

    // 0x180802154: add r8, rsi
    r8 = t155;

    // 0x180802157: add rbx, rsi
    rbx = v10147;

    // 0x18080215a: add rax, rsi
    rax = t156;

    // 0x18080215d: mov rdi, rax
    rdi = v10226;

    // 0x180802165: add r11, r8
    r11 = v10137;

    // 0x180802168: sub rbx, r8
    rbx = v10218;

    // 0x18080216b: sub rdi, r8
    rdi = v10234;

    // 0x180802172: add r11, rbx
    r11 = v10240;

    // 0x180802175: sub rdi, rbx
    rdi = v10256;

    // 0x18080217c: add rdi, r11
    rdi = v10268;

    // 0x18080217f: mov r10, rdi
    r10 = v10288;

    // 0x180802182: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v3937;

    // 0x180802189: xor rsi, qword ptr [rbp - 0xe0]
    rsi = t157;

    // 0x180802190: mov r9, qword ptr [rbp - 0x158]
    r9 = v3885;

    // 0x180802197: mov r8, r9
    r8 = v10307;

    // 0x18080219a: sub r8, rsi
    r8 = t158;

    // 0x18080219d: mov r11, r13
    r11 = v9868;

    // 0x1808021a0: imul r11, r8
    r11 = t159;

    // 0x1808021b6: mov rdi, qword ptr [rbp - 0x128]
    rdi = v7652;

    // 0x1808021bf: mov rax, qword ptr [rbp - 0x98]
    rax = v7684;

    // 0x1808021d7: or rdx, r14
    rdx = v10327;

    // 0x1808021dd: mov r12, qword ptr [rbp - 0xc8]
    r12 = v2673;

    // 0x1808021e4: mov rax, qword ptr [rbp - 8]
    rax = v9809;

    // 0x1808021f1: seta cl
    rcx = t160;

    // 0x180802222: or rdx, rcx
    rdx = v10468;

    // 0x180802233: mov rax, r9
    rax = v10307;

    // 0x180802236: imul rax, rcx
    rax = t161;

    // 0x18080223a: lea rcx, [r11 + rsi]
    rcx = t162;

    // 0x18080223e: sub rdx, rcx
    rdx = t163;

    // 0x180802241: mov rbx, rdx
    rbx = v10505;

    // 0x180802244: mov rdi, qword ptr [rbp - 0x60]
    rdi = v9128;

    // 0x18080224c: sub rax, rcx
    rax = t164;

    // 0x18080224f: sub rax, rbx
    rax = v10521;

    // 0x180802252: mov r10, qword ptr [rbp - 0x10]
    r10 = v9353;

    // 0x18080225e: add rcx, r14
    rcx = v10503;

    // 0x180802261: sub rdx, r14
    rdx = v10505;

    // 0x180802264: add rbx, r11
    rbx = v10321;

    // 0x180802267: sub r8, rbx
    r8 = t165;

    // 0x18080226a: sub r8, rax
    r8 = v10569;

    // 0x18080226d: mov r14, qword ptr [rbp - 0x18]
    r14 = v9527;

    // 0x180802275: add rcx, rdx
    rcx = v10545;

    // 0x180802278: sub r8, rdx
    r8 = v10577;

    // 0x18080227b: mov rax, qword ptr [rbp - 0xc0]
    rax = v10012;

    // 0x180802286: add r8, rcx
    r8 = v10591;

    // 0x180802291: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3898;

    // 0x180802298: sub rcx, rsi
    rcx = t166;

    // 0x18080229b: mov rdx, r13
    rdx = v9868;

    // 0x18080229e: or rdx, rdi
    rdx = v10642;

    // 0x1808022a1: or rdx, r10
    rdx = v10644;

    // 0x1808022a4: mov r8, rax
    r8 = v10607;

    // 0x1808022a7: mov r9, rax
    r9 = v10607;

    // 0x1808022aa: or r8, rdx
    r8 = v10651;

    // 0x1808022ad: or r8, r14
    r8 = v10662;

    // 0x1808022b0: imul rcx, r8
    rcx = t167;

    // 0x1808022b4: add rcx, rsi
    rcx = t168;

    // 0x1808022bf: mov rax, qword ptr [rbp - 0x140]
    rax = v4736;

    // 0x1808022c6: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3911;

    // 0x1808022ca: sub rax, rcx
    rax = t169;

    // 0x1808022d1: add rax, rcx
    rax = v10701;

    // 0x1808022dc: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2818;

    // 0x1808022ed: mov r11, qword ptr [rbp - 0xd0]
    r11 = v2969;

    // 0x1808022f4: imul rsi, r11
    rsi = t170;

    // 0x1808022fc: add rsi, r11
    rsi = v10745;

    // 0x1808022ff: shr r11, cl
    r11 = t171;

    // 0x18080230c: mov rbx, qword ptr [rbp - 0x168]
    rbx = v3924;

    // 0x180802313: imul rcx, rbx
    rcx = t172;

    // 0x180802317: sub rbx, r11
    rbx = t173;

    // 0x18080231a: or rdx, r14
    rdx = v10651;

    // 0x18080231d: imul rbx, rdx
    rbx = t174;

    // 0x180802321: sub rcx, r11
    rcx = t175;

    // 0x180802324: add r11, rbx
    r11 = t176;

    // 0x180802327: sub rcx, rbx
    rcx = t177;

    // 0x18080232e: add rcx, r11
    rcx = v10805;

    // 0x180802341: mov rsi, qword ptr [rbp - 0x178]
    rsi = v3005;

    // 0x180802348: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3937;

    // 0x18080234f: sub rcx, rsi
    rcx = t178;

    // 0x180802352: imul rcx, r8
    rcx = t179;

    // 0x180802356: add rcx, rsi
    rcx = t180;

    // 0x180802372: add rsi, rcx
    rsi = t181;

    // 0x180802375: imul rsi, rdx
    rsi = t182;

    // 0x18080238b: add rdx, rcx
    rdx = v10892;

    // 0x18080238e: sub rdx, rsi
    rdx = t183;

    // 0x180802391: add rsi, qword ptr [rbp - 0xf0]
    rsi = t184;

    // 0x18080239c: add rsi, rdx
    rsi = v10934;

    // 0x1808023a7: mov rdx, qword ptr [rbp - 0x188]
    rdx = v2805;

    // 0x1808023ae: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3435;

    // 0x1808023b2: sub rdx, rcx
    rdx = t185;

    // 0x1808023b5: imul r13, rdx
    r13 = t186;

    // 0x1808023b9: add rcx, r13
    rcx = t187;

    // 0x1808023bc: mov rax, qword ptr [rbp - 0xb0]
    rax = v7149;

    // 0x1808023c3: sub rax, rcx
    rax = t188;

    // 0x1808023c6: mov rsi, rcx
    rsi = v10981;

    // 0x1808023c9: mov rcx, rax
    rcx = v10991;

    // 0x1808023cc: mov r8, rax
    r8 = v10991;

    // 0x1808023cf: mov r11, rdi
    r11 = v10515;

    // 0x1808023d6: add r13, rcx
    r13 = v10977;

    // 0x1808023d9: sub rdx, r13
    rdx = t189;

    // 0x1808023e4: sub r8, rax
    r8 = v11003;

    // 0x1808023e7: add rax, rsi
    rax = v10999;

    // 0x1808023ea: mov rdi, qword ptr [rbp - 0x150]
    rdi = v4467;

    // 0x1808023f1: sub rdi, rsi
    rdi = t190;

    // 0x1808023f4: sub rdi, rcx
    rdi = v11051;

    // 0x1808023f7: sub rdi, rdx
    rdi = v11059;

    // 0x1808023fe: add rax, r8
    rax = v11041;

    // 0x180802401: sub rdi, r8
    rdi = v11067;

    // 0x180802408: add rdi, rax
    rdi = v11079;

    // 0x18080241d: add rax, qword ptr [rbp - 0x88]
    rax = t191;

    // 0x180802424: mov rdi, qword ptr [rbp - 0x30]
    rdi = v9029;

    // 0x180802428: imul rax, rdi
    rax = t192;

    // 0x180802436: sub rcx, rax
    rcx = t193;

    // 0x18080243d: add rcx, rax
    rcx = v11130;

    // 0x180802440: mov rdx, qword ptr [rbp - 0x110]
    rdx = v9462;

    // 0x180802447: sub rdx, rcx
    rdx = t194;

    // 0x180802454: add rax, rdx
    rax = t195;

    // 0x18080245b: add rax, rcx
    rax = v11148;

    // 0x18080245e: mov rdx, qword ptr [rbp - 0x38]
    rdx = v9491;

    // 0x180802462: sub rdx, rax
    rdx = t196;

    // 0x18080246f: add rcx, rdx
    rcx = t197;

    // 0x180802480: sub rsi, rax
    rsi = t198;

    // 0x180802483: sub rsi, rcx
    rsi = v11214;

    // 0x18080248e: sub r15, rax
    r15 = t199;

    // 0x180802491: sub r15, rcx
    r15 = v11234;

    // 0x180802494: sub r15, rsi
    r15 = v11242;

    // 0x1808024a1: add rdx, r15
    rdx = t200;

    // 0x1808024a9: add rax, qword ptr [rbp - 0xf8]
    rax = t201;

    // 0x1808024b0: add rax, rcx
    rax = v11272;

    // 0x1808024b3: add rax, rsi
    rax = v11280;

    // 0x1808024c0: add rcx, rax
    rcx = t202;

    // 0x1808024c3: add rcx, rdx
    rcx = v11298;

    // 0x1808024ef: add rax, rdx
    rax = v11341;

    // 0x1808024f2: imul rax, rdi
    rax = t203;

    // 0x1808024f6: mov rsi, r10
    rsi = v10537;

    // 0x1808024f9: or rsi, r11
    rsi = v11005;

    // 0x1808024fc: or rsi, r14
    rsi = v10585;

    // 0x1808024ff: sub rdx, rax
    rdx = t204;

    // 0x18080250c: add rcx, rdx
    rcx = t205;

    // 0x180802513: sub rdx, rsi
    rdx = v11371;

    // 0x180802520: add rcx, rdx
    rcx = t206;

    // 0x180802527: add rax, qword ptr [rbp - 0x180]
    rax = t207;

    // 0x18080252e: add rax, rsi
    rax = v11415;

    // 0x180802531: add rax, rcx
    rax = v11423;

    // 0x18080253e: add rcx, rax
    rcx = t208;

    // 0x180802541: add rcx, qword ptr [rbp - 8]
    rcx = t209;

    // 0x18080254c: pop rbp
    rbp = v2057;

    // 0x1803ff121: mov rsp, r12
    rsp = v10396;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v10047;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v10296;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v10613;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v10680;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v10715;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v10825;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v10755;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v10871;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v10946;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v11099;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x18005d0ce: mov r13, rdx
    r13 = v11499;

    // 0x18005d0d1: mov r15, rcx
    r15 = v11497;

    // 0x18005d0de: imul rdx, rax
    rdx = t210;

    // 0x18005d0e2: mov rsi, rdx
    rsi = v11671;

    // 0x18005d0e5: shr rsi, 0x20
    rsi = t211;

    // 0x18005d0e9: mov rcx, rdx
    rcx = v11671;

    // 0x18005d0ec: shr rcx, 0x3c
    rcx = t212;

    // 0x18005d0f0: shr rsi, cl
    rsi = t213;

    // 0x18005d0f8: xor rsi, rdx
    rsi = t214;

    // 0x18005d0fb: imul rsi, rax
    rsi = t215;

    // 0x18005d0ff: xor rsi, r13
    rsi = t216;

    // 0x18005d102: shl r9, 0x33
    r9 = t217;

    // 0x18005d106: or r9, qword ptr [rsp + 0xc8]
    r9 = t218;

    // 0x18005d113: mov rbx, qword ptr [r9]
    rbx = 0x0;

    // 0x18005d11a: mov bpl, 1
    rbp = t219;

    // 0x18005d130: movabs rdi, 0x7fffffffff
    rdi = 0x7fffffffff;

    // 0x18005d144: imul rax, rsi
    rax = t220;

    // 0x18005d152: xor r12, r13
    r12 = t221;

    // 0x18005d155: xor r12, rax
    r12 = t222;

    // 0x18005d158: imul ebp, esi, 0xb7752ab
    rbp = t223;

    // 0x18005d168: imul rax, rsi
    rax = t224;

    // 0x18005d173: sub r13, rax
    r13 = t225;

    // 0x18005d176: mov r14, rcx
    r14 = v11756;

    // 0x18005d179: lea rdx, [rcx + 0x20]
    rdx = 0x20;

    // 0x18005d17d: mov r8, r15
    r8 = v11667;

    // 0x18005d180: mov r9, r8
    r9 = v11829;

    // 0x18005d183: and r9, rdi
    r9 = t226;

    // 0x18005d186: shr r8, 0x27
    r8 = t227;

    // 0x18005d18a: mov rcx, r12
    rcx = v11797;

    // 0x18005d18d: call r13
    rsp = 0x7fff001fef58;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t228;
    *(uint8_t*)0x7fff001fee4e = t229;
    *(uint8_t*)0x7fff001fee4d = t230;
    *(uint8_t*)0x7fff001fee4c = t231;
    *(uint8_t*)0x7fff001fee4b = t232;
    *(uint8_t*)0x7fff001fee4a = t233;
    *(uint8_t*)0x7fff001fee49 = t234;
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
    *(uint8_t*)0x7fff001fee7f = t235;
    *(uint8_t*)0x7fff001fee7e = t236;
    *(uint8_t*)0x7fff001fee7d = t237;
    *(uint8_t*)0x7fff001fee7c = t238;
    *(uint8_t*)0x7fff001fee7b = t239;
    *(uint8_t*)0x7fff001fee7a = t240;
    *(uint8_t*)0x7fff001fee79 = t241;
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
    *(uint8_t*)0x7fff001fee27 = t242;
    *(uint8_t*)0x7fff001fee26 = t243;
    *(uint8_t*)0x7fff001fee25 = t244;
    *(uint8_t*)0x7fff001fee24 = t245;
    *(uint8_t*)0x7fff001fee23 = t246;
    *(uint8_t*)0x7fff001fee22 = t247;
    *(uint8_t*)0x7fff001fee21 = t248;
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
    *(uint8_t*)0x7fff001feebf = t249;
    *(uint8_t*)0x7fff001feebe = t250;
    *(uint8_t*)0x7fff001feebd = t251;
    *(uint8_t*)0x7fff001feebc = t252;
    *(uint8_t*)0x7fff001feebb = t253;
    *(uint8_t*)0x7fff001feeba = t254;
    *(uint8_t*)0x7fff001feeb9 = t255;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t256;
    *(uint8_t*)0x7fff001feec6 = t257;
    *(uint8_t*)0x7fff001feec5 = t258;
    *(uint8_t*)0x7fff001feec4 = t259;
    *(uint8_t*)0x7fff001feec3 = t260;
    *(uint8_t*)0x7fff001feec2 = t261;
    *(uint8_t*)0x7fff001feec1 = t262;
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
    *(uint8_t*)0x7fff001feee7 = t263;
    *(uint8_t*)0x7fff001feee6 = t264;
    *(uint8_t*)0x7fff001feee5 = t265;
    *(uint8_t*)0x7fff001feee4 = t266;
    *(uint8_t*)0x7fff001feee3 = t267;
    *(uint8_t*)0x7fff001feee2 = t268;
    *(uint8_t*)0x7fff001feee1 = t269;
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
    *(uint8_t*)0x7fff001feeff = t270;
    *(uint8_t*)0x7fff001feefe = t271;
    *(uint8_t*)0x7fff001feefd = t272;
    *(uint8_t*)0x7fff001feefc = t273;
    *(uint8_t*)0x7fff001feefb = t274;
    *(uint8_t*)0x7fff001feefa = t275;
    *(uint8_t*)0x7fff001feef9 = t276;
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
    *(uint8_t*)0x7fff001fef0f = t277;
    *(uint8_t*)0x7fff001fef0e = t278;
    *(uint8_t*)0x7fff001fef0d = t279;
    *(uint8_t*)0x7fff001fef0c = t280;
    *(uint8_t*)0x7fff001fef0b = t281;
    *(uint8_t*)0x7fff001fef0a = t282;
    *(uint8_t*)0x7fff001fef09 = t283;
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
    *(uint8_t*)0x7fff001fef37 = t284;
    *(uint8_t*)0x7fff001fef36 = t285;
    *(uint8_t*)0x7fff001fef35 = t286;
    *(uint8_t*)0x7fff001fef34 = t287;
    *(uint8_t*)0x7fff001fef33 = t288;
    *(uint8_t*)0x7fff001fef32 = t289;
    *(uint8_t*)0x7fff001fef31 = t290;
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
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t291;
    *(uint8_t*)0x7fff001fef66 = t292;
    *(uint8_t*)0x7fff001fef65 = t293;
    *(uint8_t*)0x7fff001fef64 = t294;
    *(uint8_t*)0x7fff001fef63 = t295;
    *(uint8_t*)0x7fff001fef62 = t296;
    *(uint8_t*)0x7fff001fef61 = t297;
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
    *(uint8_t*)0x7fff001fef7f = t298;
    *(uint8_t*)0x7fff001fef7e = t299;
    *(uint8_t*)0x7fff001fef7d = t300;
    *(uint8_t*)0x7fff001fef7c = t301;
    *(uint8_t*)0x7fff001fef7b = t302;
    *(uint8_t*)0x7fff001fef7a = t303;
    *(uint8_t*)0x7fff001fef79 = t304;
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
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t305;
    *(uint8_t*)0x7fff001fefbe = t306;
    *(uint8_t*)0x7fff001fefbd = t307;
    *(uint8_t*)0x7fff001fefbc = t308;
    *(uint8_t*)0x7fff001fefbb = t309;
    *(uint8_t*)0x7fff001fefba = t310;
    *(uint8_t*)0x7fff001fefb9 = t311;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803d582e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1800f4ab2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1800f4ac3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180800c68: push rbp
    *(uint8_t*)0x7fff001fee37 = t305;
    *(uint8_t*)0x7fff001fee36 = t306;
    *(uint8_t*)0x7fff001fee35 = t307;
    *(uint8_t*)0x7fff001fee34 = t308;
    *(uint8_t*)0x7fff001fee33 = t309;
    *(uint8_t*)0x7fff001fee32 = t310;
    *(uint8_t*)0x7fff001fee31 = t311;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180800c7b: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v2792;

    // 0x180800c87: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v2805;

    // 0x180800ca3: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = 0x69;
    *(uint8_t*)0x7fff001fedde = 0x9c;
    *(uint8_t*)0x7fff001feddd = 0x1b;
    *(uint8_t*)0x7fff001feddc = 0x46;
    *(uint8_t*)0x7fff001feddb = 0x4f;
    *(uint8_t*)0x7fff001fedda = 0xc5;
    *(uint8_t*)0x7fff001fedd9 = 0x5e;
    *(uint64_t*)0x7fff001fedd8 = v2818;

    // 0x180800cad: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v2840;

    // 0x180800cd9: cmp r10, rsi
    *(bytes<0>*)<sym> = 0xedf59f216a050b46;

    // 0x180800cdf: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v2903;

    // 0x180800cea: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v2918;

    // 0x180800d02: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = t312;
    *(uint8_t*)0x7fff001fed66 = t313;
    *(uint8_t*)0x7fff001fed65 = t314;
    *(uint8_t*)0x7fff001fed64 = t315;
    *(uint8_t*)0x7fff001fed63 = t316;
    *(uint8_t*)0x7fff001fed62 = t317;
    *(uint8_t*)0x7fff001fed61 = t318;
    *(uint64_t*)0x7fff001fed60 = v2969;

    // 0x180800d10: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v2986;

    // 0x180800d1c: mov eax, r10d
    *(bytes<0>*)<sym> = t319;

    // 0x180800d1f: or eax, r8d
    *(bytes<0>*)<sym> = t320;

    // 0x180800d22: lea ecx, [r10 + r8]
    *(bytes<0>*)<sym> = t321;

    // 0x180800d29: sub ecx, eax
    *(bytes<0>*)<sym> = t322;

    // 0x180800d30: mov eax, r10d
    *(bytes<0>*)<sym> = t319;

    // 0x180800d33: and eax, edx
    *(bytes<0>*)<sym> = t323;

    // 0x180800d35: and r9d, edx
    *(bytes<0>*)<sym> = t324;

    // 0x180800d38: and ecx, edx
    *(bytes<0>*)<sym> = t325;

    // 0x180800d41: mov qword ptr [rbp - 0x178], r10
    *(uint8_t*)0x7fff001fecbf = t326;
    *(uint8_t*)0x7fff001fecbe = t327;
    *(uint8_t*)0x7fff001fecbd = t328;
    *(uint8_t*)0x7fff001fecbc = t329;
    *(uint8_t*)0x7fff001fecbb = t330;
    *(uint8_t*)0x7fff001fecba = t331;
    *(uint8_t*)0x7fff001fecb9 = t332;
    *(uint64_t*)0x7fff001fecb8 = v3005;

    // 0x180800d4c: mov r14d, esi
    *(bytes<0>*)<sym> = t333;

    // 0x180800d4f: and r14d, edx
    *(bytes<0>*)<sym> = t334;

    // 0x180800d52: lea r15d, [rsi + r8]
    *(bytes<0>*)<sym> = t335;

    // 0x180800d56: or esi, r8d
    *(bytes<0>*)<sym> = t336;

    // 0x180800d5c: cmp eax, r9d
    *(bytes<0>*)<sym> = t337;

    // 0x180800d68: cmp eax, r9d
    *(bytes<0>*)<sym> = t338;

    // 0x180800d6e: add r15d, r11d
    *(bytes<0>*)<sym> = t339;

    // 0x180800d74: sub r15d, esi
    *(bytes<0>*)<sym> = t340;

    // 0x180800d77: sub r15d, ebx
    *(bytes<0>*)<sym> = t341;

    // 0x180800d84: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t342;
    *(uint8_t*)0x7fff001fedbe = t343;
    *(uint8_t*)0x7fff001fedbd = t344;
    *(uint8_t*)0x7fff001fedbc = t345;
    *(uint8_t*)0x7fff001fedbb = t346;
    *(uint8_t*)0x7fff001fedba = t347;
    *(uint8_t*)0x7fff001fedb9 = t348;
    *(uint64_t*)0x7fff001fedb8 = v3184;

    // 0x180800d88: and ecx, edx
    *(bytes<0>*)<sym> = t349;

    // 0x180800d8a: and r13d, edx
    *(bytes<0>*)<sym> = t350;

    // 0x180800d9c: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v2673;

    // 0x180800da3: mov r12d, r10d
    *(bytes<0>*)<sym> = t351;

    // 0x180800da6: or r12d, r15d
    *(bytes<0>*)<sym> = t352;

    // 0x180800dab: cmp r14d, ecx
    *(bytes<0>*)<sym> = t353;

    // 0x180800db1: add r8d, r11d
    *(bytes<0>*)<sym> = t354;

    // 0x180800db7: test r8d, 0xffffff
    *(bytes<0>*)<sym> = t355;

    // 0x180800dc2: and r14d, r11d
    *(bytes<0>*)<sym> = t356;

    // 0x180800dc5: or r14d, eax
    *(bytes<0>*)<sym> = t357;

    // 0x180800dca: cmp r13d, ecx
    *(bytes<0>*)<sym> = t358;

    // 0x180800dd0: add esi, ebx
    *(bytes<0>*)<sym> = t359;

    // 0x180800dd2: neg esi
    *(bytes<0>*)<sym> = t360;

    // 0x180800dd6: test esi, 0xffffff
    *(bytes<0>*)<sym> = t361;

    // 0x180800ddf: and ecx, ebx
    *(bytes<0>*)<sym> = t362;

    // 0x180800de1: or ecx, eax
    *(bytes<0>*)<sym> = t363;

    // 0x180800de3: add ecx, r12d
    *(bytes<0>*)<sym> = t364;

    // 0x180800de6: add r10d, r15d
    *(bytes<0>*)<sym> = t365;

    // 0x180800de9: add r10d, r14d
    *(bytes<0>*)<sym> = t366;

    // 0x180800dec: sub r10d, ecx
    *(bytes<0>*)<sym> = t367;

    // 0x180800e07: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t368;
    *(uint8_t*)0x7fff001fedbe = t369;
    *(uint8_t*)0x7fff001fedbd = t370;
    *(uint8_t*)0x7fff001fedbc = t371;
    *(uint8_t*)0x7fff001fedbb = t372;
    *(uint8_t*)0x7fff001fedba = t373;
    *(uint8_t*)0x7fff001fedb9 = t374;
    *(uint64_t*)0x7fff001fedb8 = v3435;

    // 0x180800e5d: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x80;
    *(uint8_t*)0x7fff001fecc6 = 0xbb;
    *(uint8_t*)0x7fff001fecc5 = 0x88;
    *(uint8_t*)0x7fff001fecc4 = 0xa5;
    *(uint8_t*)0x7fff001fecc3 = 0xda;
    *(uint8_t*)0x7fff001fecc2 = 0x44;
    *(uint8_t*)0x7fff001fecc1 = 0x70;
    *(uint64_t*)0x7fff001fecc0 = v3543;

    // 0x180800e7f: or eax, edi
    *(bytes<0>*)<sym> = t375;

    // 0x180800e81: lea esi, [r8 + rdi]
    *(bytes<0>*)<sym> = t376;

    // 0x180800e88: sub esi, eax
    *(bytes<0>*)<sym> = t377;

    // 0x180800e9f: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x1;
    *(uint8_t*)0x7fff001fecb3 = 0x7f;
    *(uint8_t*)0x7fff001fecb2 = 0xff;
    *(uint8_t*)0x7fff001fecb1 = 0xb6;
    *(uint64_t*)0x7fff001fecb0 = v3608;

    // 0x180800eab: and r14d, edx
    *(bytes<0>*)<sym> = t378;

    // 0x180800eae: and esi, edx
    *(bytes<0>*)<sym> = t379;

    // 0x180800eba: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xf0;
    *(uint64_t*)0x7fff001fed40 = v3564;

    // 0x180800eca: lea r13d, [r10 + r11]
    *(bytes<0>*)<sym> = t380;

    // 0x180800ece: or r10d, r11d
    *(bytes<0>*)<sym> = t381;

    // 0x180800ed4: cmp ecx, r14d
    *(bytes<0>*)<sym> = t382;

    // 0x180800edd: cmp esi, r14d
    *(bytes<0>*)<sym> = t383;

    // 0x180800ee3: add r13d, r15d
    *(bytes<0>*)<sym> = t384;

    // 0x180800ee9: and r12d, edx
    *(bytes<0>*)<sym> = t385;

    // 0x180800eec: sub r13d, r10d
    *(bytes<0>*)<sym> = t386;

    // 0x180800eef: sub r13d, ebx
    *(bytes<0>*)<sym> = t387;

    // 0x180800ef2: and edx, r13d
    *(bytes<0>*)<sym> = t388;

    // 0x180800f0a: or ecx, edi
    *(bytes<0>*)<sym> = t389;

    // 0x180800f0c: mov dword ptr [rbp - 0x20], ecx
    *(uint8_t*)0x7fff001fee13 = t390;
    *(uint8_t*)0x7fff001fee12 = t391;
    *(uint8_t*)0x7fff001fee11 = t392;
    *(uint32_t*)0x7fff001fee10 = v3812;

    // 0x180800f11: cmp eax, r12d
    *(bytes<0>*)<sym> = t393;

    // 0x180800f21: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0xc7;
    *(uint8_t*)0x7fff001fed3e = 0x88;
    *(uint8_t*)0x7fff001fed3d = 0x53;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x61;
    *(uint8_t*)0x7fff001fed3a = 0x6d;
    *(uint8_t*)0x7fff001fed39 = 0x7e;
    *(uint64_t*)0x7fff001fed38 = v3846;

    // 0x180800f2c: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = t394;
    *(uint8_t*)0x7fff001fed76 = t395;
    *(uint8_t*)0x7fff001fed75 = t396;
    *(uint8_t*)0x7fff001fed74 = t397;
    *(uint8_t*)0x7fff001fed73 = t398;
    *(uint8_t*)0x7fff001fed72 = t399;
    *(uint8_t*)0x7fff001fed71 = t400;
    *(uint64_t*)0x7fff001fed70 = v3859;

    // 0x180800f37: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = t401;
    *(uint8_t*)0x7fff001fecee = t402;
    *(uint8_t*)0x7fff001feced = t403;
    *(uint8_t*)0x7fff001fecec = t404;
    *(uint8_t*)0x7fff001feceb = t405;
    *(uint8_t*)0x7fff001fecea = t406;
    *(uint8_t*)0x7fff001fece9 = t407;
    *(uint64_t*)0x7fff001fece8 = v3872;

    // 0x180800f45: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = t408;
    *(uint8_t*)0x7fff001fecde = t409;
    *(uint8_t*)0x7fff001fecdd = t410;
    *(uint8_t*)0x7fff001fecdc = t411;
    *(uint8_t*)0x7fff001fecdb = t412;
    *(uint8_t*)0x7fff001fecda = t413;
    *(uint8_t*)0x7fff001fecd9 = t414;
    *(uint64_t*)0x7fff001fecd8 = v3885;

    // 0x180800f53: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = t415;
    *(uint8_t*)0x7fff001fed56 = t416;
    *(uint8_t*)0x7fff001fed55 = t417;
    *(uint8_t*)0x7fff001fed54 = t418;
    *(uint8_t*)0x7fff001fed53 = t419;
    *(uint8_t*)0x7fff001fed52 = t420;
    *(uint8_t*)0x7fff001fed51 = t421;
    *(uint64_t*)0x7fff001fed50 = v3898;

    // 0x180800f61: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t422;
    *(uint8_t*)0x7fff001fede6 = t423;
    *(uint8_t*)0x7fff001fede5 = t424;
    *(uint8_t*)0x7fff001fede4 = t425;
    *(uint8_t*)0x7fff001fede3 = t426;
    *(uint8_t*)0x7fff001fede2 = t427;
    *(uint8_t*)0x7fff001fede1 = t428;
    *(uint64_t*)0x7fff001fede0 = v3911;

    // 0x180800f6c: mov qword ptr [rbp - 0x168], r8
    *(uint8_t*)0x7fff001feccf = t429;
    *(uint8_t*)0x7fff001fecce = t430;
    *(uint8_t*)0x7fff001feccd = t431;
    *(uint8_t*)0x7fff001feccc = t432;
    *(uint8_t*)0x7fff001feccb = t433;
    *(uint8_t*)0x7fff001fecca = t434;
    *(uint8_t*)0x7fff001fecc9 = t435;
    *(uint64_t*)0x7fff001fecc8 = v3924;

    // 0x180800f7a: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x60;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x4;
    *(uint64_t*)0x7fff001fed48 = v3937;

    // 0x180800f93: mov qword ptr [rax + r13], r8
    *(uint8_t*)0x7fff001ff02f = t436;
    *(uint8_t*)0x7fff001ff02e = t437;
    *(uint8_t*)0x7fff001ff02d = t438;
    *(uint8_t*)0x7fff001ff02c = t439;
    *(uint8_t*)0x7fff001ff02b = t440;
    *(uint8_t*)0x7fff001ff02a = t441;
    *(uint8_t*)0x7fff001ff029 = t442;
    *(uint64_t*)0x7fff001ff028 = v3952;

    // 0x180800f97: add r11d, r15d
    *(bytes<0>*)<sym> = t443;

    // 0x180800f9c: test r11d, 0xffffff
    *(bytes<0>*)<sym> = t444;

    // 0x180800fa6: and eax, r15d
    *(bytes<0>*)<sym> = t445;

    // 0x180800fa9: or eax, ecx
    *(bytes<0>*)<sym> = t446;

    // 0x180800fad: cmp edx, r12d
    *(bytes<0>*)<sym> = t447;

    // 0x180800fb3: add r10d, ebx
    *(bytes<0>*)<sym> = t448;

    // 0x180800fb6: neg r10d
    *(bytes<0>*)<sym> = t449;

    // 0x180800fbb: test r10d, 0xffffff
    *(bytes<0>*)<sym> = t450;

    // 0x180800fc5: and edx, ebx
    *(bytes<0>*)<sym> = t451;

    // 0x180800fc7: or edx, ecx
    *(bytes<0>*)<sym> = t452;

    // 0x180800fc9: add edx, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t453;

    // 0x180800fcc: add r14d, edi
    *(bytes<0>*)<sym> = t389;

    // 0x180800fcf: add r14d, eax
    *(bytes<0>*)<sym> = t454;

    // 0x180800fd2: sub r14d, edx
    *(bytes<0>*)<sym> = t455;

    // 0x180800ff3: mov qword ptr [rax + r9], rsi
    *(uint8_t*)0x7fff001ff027 = t456;
    *(uint8_t*)0x7fff001ff026 = t457;
    *(uint8_t*)0x7fff001ff025 = t458;
    *(uint8_t*)0x7fff001ff024 = t459;
    *(uint8_t*)0x7fff001ff023 = t460;
    *(uint8_t*)0x7fff001ff022 = t461;
    *(uint8_t*)0x7fff001ff021 = t462;
    *(uint64_t*)0x7fff001ff020 = v4127;

    // 0x180801037: cmp eax, edi
    *(bytes<0>*)<sym> = 0x48;

    // 0x180801050: mov qword ptr [rbp - 0x160], r8
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v4189;

    // 0x18080105b: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180801088: cmp r8d, edi
    *(bytes<0>*)<sym> = 0x50;

    // 0x18080109a: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808010ac: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v4408;

    // 0x1808010e5: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4471;

    // 0x1808010f5: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v4496;

    // 0x180801106: mov dword ptr [rbp - 0x38], ecx
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x18080112d: cmp edx, edi
    *(bytes<0>*)<sym> = 0xc0000010;

    // 0x180801150: cmp r15d, ebx
    *(bytes<0>*)<sym> = 0xc0000001;

    // 0x180801153: mov dword ptr [rbp - 0x48], r15d
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x180801160: mov dword ptr [rbp - 0x10], eax
    *(uint32_t*)0x7fff001fee20 = 0xf;

    // 0x1808011a3: mov qword ptr [rbp - 0x150], r9
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v4467;

    // 0x1808011b0: cmp r10d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808011b9: test r10d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808011ea: cmp r12d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808011f1: test r9d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180801202: test r12d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808012ae: mov qword ptr [rbp - 0xb8], rbx
    *(uint64_t*)0x7fff001fed78 = v5037;

    // 0x1808012da: mov qword ptr [rbp - 0x138], r14
    *(uint8_t*)0x7fff001fecff = 0xc6;
    *(uint8_t*)0x7fff001fecfe = 0x2f;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x61;
    *(uint8_t*)0x7fff001fecfb = 0x6c;
    *(uint8_t*)0x7fff001fecfa = 0x15;
    *(uint8_t*)0x7fff001fecf9 = 0x2b;
    *(uint64_t*)0x7fff001fecf8 = v5093;

    // 0x18080132f: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180801356: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v4736;

    // 0x18080136c: cmp esi, edi
    *(bytes<0>*)<sym> = 0xc0000008;

    // 0x18080138d: cmp r15d, ebx
    *(bytes<0>*)<sym> = 0xc0000001;

    // 0x1808013ba: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v5294;

    // 0x1808013de: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v5487;

    // 0x1808013eb: cmp r14d, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x180801406: test edx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180801433: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v5625;

    // 0x18080143e: mov qword ptr [rbp - 0x68], r14
    *(uint64_t*)0x7fff001fedc8 = v5646;

    // 0x180801461: cmp esi, r9d
    *(bytes<0>*)<sym> = 0xc000000c;

    // 0x18080147d: cmp dword ptr [rbp - 0x48], ebx
    *(bytes<0>*)<sym> = 0xc0000001;

    // 0x1808014af: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v5808;

    // 0x1808014b9: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v5827;

    // 0x1808014c4: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v5848;

    // 0x1808014cb: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v5802;

    // 0x1808014d6: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5881;

    // 0x1808014e3: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5804;

    // 0x1808014f9: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v5921;

    // 0x18080151e: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180801527: test ecx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180801540: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180801548: test eax, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180801559: test edi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18080156a: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v5800;

    // 0x18080157f: mov dword ptr [rbp - 0x90], edx
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x1808015a5: test eax, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808015c4: cmp edx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808015e0: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808015e7: test ebx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18080162c: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6439;

    // 0x180801632: cmp dword ptr [rbp - 0x90], eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180801649: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6484;

    // 0x180801655: cmp r12d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18080165b: test edx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808016b4: mov dword ptr [rbp - 0xa8], edi
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x1808017a3: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6939;

    // 0x1808017f3: test ecx, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180801842: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x1;

    // 0x18080185b: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v7149;

    // 0x180801868: test edi, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180801872: test esi, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808018a0: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v7294;

    // 0x1808018a7: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v7313;

    // 0x1808018c8: cmp esi, r9d
    *(bytes<0>*)<sym> = 0x1;

    // 0x1808018e2: test r8d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808018ed: test eax, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180801915: mov qword ptr [rbp - 0x88], r15
    *(uint64_t*)0x7fff001feda8 = v6965;

    // 0x180801950: mov dword ptr [rbp - 0xa0], eax
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint32_t*)0x7fff001fed90 = 0x1;

    // 0x180801959: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7526;

    // 0x180801982: mov qword ptr [rbp - 0x118], r13
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v7532;

    // 0x180801995: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v7652;

    // 0x1808019a5: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7684;

    // 0x1808019ae: cmp esi, r12d
    *(bytes<0>*)<sym> = 0x3fffffff;

    // 0x1808019b6: test esi, esi
    *(bytes<0>*)<sym> = 0x3fffffff;

    // 0x1808019be: test eax, 0x3fffffff
    *(bytes<0>*)<sym> = 0x3fffffff;

    // 0x1808019ca: cmp r12d, r10d
    *(bytes<0>*)<sym> = 0xc0000001;

    // 0x1808019fb: mov qword ptr [rbp - 0x120], r13
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v7838;

    // 0x180801a16: cmp eax, edx
    *(bytes<0>*)<sym> = 0x3fffffff;

    // 0x180801a1e: test r14d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x1;

    // 0x180801a40: test eax, eax
    *(bytes<0>*)<sym> = 0x3fffffff;

    // 0x180801a4e: cmp r9d, r12d
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x180801a57: cmp edx, r8d
    *(bytes<0>*)<sym> = 0xc0000001;

    // 0x180801aee: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x7fdb679b89c10a34;

    // 0x180801af4: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v8224;

    // 0x180801b39: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xe73c68a2a524b9cb;

    // 0x180801b3f: mov dword ptr [rbp - 0xd8], edx
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint8_t*)0x7fff001fed58 = 0x0;
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x180801b85: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x2eb9979188d1a57c;

    // 0x180801b8c: mov dword ptr [rbp - 0xd4], esi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint32_t*)0x7fff001fed5c = 0x0;

    // 0x180801bd1: cmp cx, 2
    *(bytes<0>*)<sym> = 0x0;

    // 0x180801c15: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x10;
    *(uint64_t*)0x7fff001fed28 = v8598;

    // 0x180801cff: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = t463;
    *(uint8_t*)0x7fff001fedae = t464;
    *(uint8_t*)0x7fff001fedad = t465;
    *(uint8_t*)0x7fff001fedac = t466;
    *(uint8_t*)0x7fff001fedab = t467;
    *(uint8_t*)0x7fff001fedaa = t468;
    *(uint8_t*)0x7fff001feda9 = t469;
    *(uint64_t*)0x7fff001feda8 = v8846;

    // 0x180801d49: mov dword ptr [rdi + rcx], r15d
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x10;
    *(uint8_t*)0x7fff001fedf0 = 0x1;
    *(uint32_t*)0x7fff001fedf0 = 0x1001;

    // 0x180801d63: cmp r14, rcx
    *(bytes<0>*)<sym> = t470;

    // 0x180801d96: and r11d, r9d
    *(bytes<0>*)<sym> = t471;

    // 0x180801d99: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = t472;
    *(uint8_t*)0x7fff001fee06 = t473;
    *(uint8_t*)0x7fff001fee05 = t474;
    *(uint8_t*)0x7fff001fee04 = t475;
    *(uint8_t*)0x7fff001fee03 = t476;
    *(uint8_t*)0x7fff001fee02 = t477;
    *(uint8_t*)0x7fff001fee01 = t478;
    *(uint64_t*)0x7fff001fee00 = v9029;

    // 0x180801dd4: mov qword ptr [rbp - 0x100], r13
    *(uint8_t*)0x7fff001fed37 = t479;
    *(uint8_t*)0x7fff001fed36 = t480;
    *(uint8_t*)0x7fff001fed35 = t481;
    *(uint8_t*)0x7fff001fed34 = t482;
    *(uint8_t*)0x7fff001fed33 = t483;
    *(uint8_t*)0x7fff001fed32 = t484;
    *(uint8_t*)0x7fff001fed31 = t485;
    *(uint64_t*)0x7fff001fed30 = v9109;

    // 0x180801de6: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v9128;

    // 0x180801e0e: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xf96e028c8d2e0f9b;

    // 0x180801e57: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xead7fc5fb46f9dd7;

    // 0x180801e97: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x9bf8666c4c91cec0;

    // 0x180801eaa: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v9353;

    // 0x180801eff: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x46;
    *(uint8_t*)0x7fff001fed26 = 0x5;
    *(uint8_t*)0x7fff001fed25 = 0x2a;
    *(uint8_t*)0x7fff001fed24 = 0xb8;
    *(uint8_t*)0x7fff001fed23 = 0xff;
    *(uint8_t*)0x7fff001fed22 = 0xdc;
    *(uint8_t*)0x7fff001fed21 = 0x34;
    *(uint64_t*)0x7fff001fed20 = v9462;

    // 0x180801f10: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x96;
    *(uint8_t*)0x7fff001fedfe = 0xd7;
    *(uint8_t*)0x7fff001fedfd = 0x8a;
    *(uint8_t*)0x7fff001fedfc = 0xe5;
    *(uint8_t*)0x7fff001fedfb = 0xf4;
    *(uint8_t*)0x7fff001fedfa = 0x88;
    *(uint8_t*)0x7fff001fedf9 = 0x9;
    *(uint64_t*)0x7fff001fedf8 = v9491;

    // 0x180801f5a: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v9527;

    // 0x18080200a: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t486;
    *(uint8_t*)0x7fff001fee2e = t487;
    *(uint8_t*)0x7fff001fee2d = t488;
    *(uint8_t*)0x7fff001fee2c = t489;
    *(uint8_t*)0x7fff001fee2b = t490;
    *(uint8_t*)0x7fff001fee2a = t491;
    *(uint8_t*)0x7fff001fee29 = t492;
    *(uint64_t*)0x7fff001fee28 = v9809;

    // 0x180802094: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v9711;

    // 0x18080209e: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v10012;

    // 0x1808020a8: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v9640;

    // 0x1808021ad: cmp dword ptr [rbp - 0xa0], edx
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x1808021da: cmp eax, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808021e8: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t493;
    *(uint8_t*)0x7fff001fee46 = t494;
    *(uint8_t*)0x7fff001fee45 = t495;
    *(uint8_t*)0x7fff001fee44 = t496;
    *(uint8_t*)0x7fff001fee43 = t497;
    *(uint8_t*)0x7fff001fee42 = t498;
    *(uint8_t*)0x7fff001fee41 = t499;
    *(uint64_t*)0x7fff001fee40 = v10398;

    // 0x1808021ec: mov qword ptr [r12 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t500;
    *(uint8_t*)0x7fff001fee7e = t501;
    *(uint8_t*)0x7fff001fee7d = t502;
    *(uint8_t*)0x7fff001fee7c = t503;
    *(uint8_t*)0x7fff001fee7b = t504;
    *(uint8_t*)0x7fff001fee7a = t505;
    *(uint8_t*)0x7fff001fee79 = t506;
    *(uint64_t*)0x7fff001fee78 = v10047;

    // 0x1808021f4: mov qword ptr [r12 + 0x78], r10
    *(uint8_t*)0x7fff001feebf = t507;
    *(uint8_t*)0x7fff001feebe = t508;
    *(uint8_t*)0x7fff001feebd = t509;
    *(uint8_t*)0x7fff001feebc = t510;
    *(uint8_t*)0x7fff001feebb = t511;
    *(uint8_t*)0x7fff001feeba = t512;
    *(uint8_t*)0x7fff001feeb9 = t513;
    *(uint64_t*)0x7fff001feeb8 = v10296;

    // 0x1808021f9: test edi, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180802289: mov qword ptr [r12 + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = t514;
    *(uint8_t*)0x7fff001feec6 = t515;
    *(uint8_t*)0x7fff001feec5 = t516;
    *(uint8_t*)0x7fff001feec4 = t517;
    *(uint8_t*)0x7fff001feec3 = t518;
    *(uint8_t*)0x7fff001feec2 = t519;
    *(uint8_t*)0x7fff001feec1 = t520;
    *(uint64_t*)0x7fff001feec0 = v10613;

    // 0x1808022b7: mov qword ptr [r12 + 0xa0], rcx
    *(uint8_t*)0x7fff001feee7 = t521;
    *(uint8_t*)0x7fff001feee6 = t522;
    *(uint8_t*)0x7fff001feee5 = t523;
    *(uint8_t*)0x7fff001feee4 = t524;
    *(uint8_t*)0x7fff001feee3 = t525;
    *(uint8_t*)0x7fff001feee2 = t526;
    *(uint8_t*)0x7fff001feee1 = t527;
    *(uint64_t*)0x7fff001feee0 = v10680;

    // 0x1808022d4: mov qword ptr [r12 + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = t528;
    *(uint8_t*)0x7fff001feefe = t529;
    *(uint8_t*)0x7fff001feefd = t530;
    *(uint8_t*)0x7fff001feefc = t531;
    *(uint8_t*)0x7fff001feefb = t532;
    *(uint8_t*)0x7fff001feefa = t533;
    *(uint8_t*)0x7fff001feef9 = t534;
    *(uint64_t*)0x7fff001feef8 = v10715;

    // 0x180802331: mov qword ptr [r12 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t535;
    *(uint8_t*)0x7fff001fef0e = t536;
    *(uint8_t*)0x7fff001fef0d = t537;
    *(uint8_t*)0x7fff001fef0c = t538;
    *(uint8_t*)0x7fff001fef0b = t539;
    *(uint8_t*)0x7fff001fef0a = t540;
    *(uint8_t*)0x7fff001fef09 = t541;
    *(uint64_t*)0x7fff001fef08 = v10825;

    // 0x180802339: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t542;
    *(uint8_t*)0x7fff001fef36 = t543;
    *(uint8_t*)0x7fff001fef35 = t544;
    *(uint8_t*)0x7fff001fef34 = t545;
    *(uint8_t*)0x7fff001fef33 = t546;
    *(uint8_t*)0x7fff001fef32 = t547;
    *(uint8_t*)0x7fff001fef31 = t548;
    *(uint64_t*)0x7fff001fef30 = v10755;

    // 0x180802359: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t549;
    *(uint8_t*)0x7fff001fef3e = t550;
    *(uint8_t*)0x7fff001fef3d = t551;
    *(uint8_t*)0x7fff001fef3c = t552;
    *(uint8_t*)0x7fff001fef3b = t553;
    *(uint8_t*)0x7fff001fef3a = t554;
    *(uint8_t*)0x7fff001fef39 = t555;
    *(uint64_t*)0x7fff001fef38 = v10871;

    // 0x18080239f: mov qword ptr [r12 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t556;
    *(uint8_t*)0x7fff001fef66 = t557;
    *(uint8_t*)0x7fff001fef65 = t558;
    *(uint8_t*)0x7fff001fef64 = t559;
    *(uint8_t*)0x7fff001fef63 = t560;
    *(uint8_t*)0x7fff001fef62 = t561;
    *(uint8_t*)0x7fff001fef61 = t562;
    *(uint64_t*)0x7fff001fef60 = v10946;

    // 0x18080240b: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t563;
    *(uint8_t*)0x7fff001fefb6 = t564;
    *(uint8_t*)0x7fff001fefb5 = t565;
    *(uint8_t*)0x7fff001fefb4 = t566;
    *(uint8_t*)0x7fff001fefb3 = t567;
    *(uint8_t*)0x7fff001fefb2 = t568;
    *(uint8_t*)0x7fff001fefb1 = t569;
    *(uint64_t*)0x7fff001fefb0 = v11099;

    // 0x1808024c6: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t570;
    *(uint8_t*)0x7fff001fefde = t571;
    *(uint8_t*)0x7fff001fefdd = t572;
    *(uint8_t*)0x7fff001fefdc = t573;
    *(uint8_t*)0x7fff001fefdb = t574;
    *(uint8_t*)0x7fff001fefda = t575;
    *(uint8_t*)0x7fff001fefd9 = t576;
    *(uint64_t*)0x7fff001fefd8 = v11306;

    // 0x1803ff124: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xf1;
    *(uint64_t*)0x7fff001fee38 = 0x1803ff129;

    // 0x1803ff131: call 0x18005d0be
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0xf1;
    *(uint64_t*)0x7fff001feff8 = 0x1803ff136;

    // 0x18005d0be: push r15
    *(uint8_t*)0x7fff001feff7 = t577;
    *(uint8_t*)0x7fff001feff6 = t578;
    *(uint8_t*)0x7fff001feff5 = t579;
    *(uint8_t*)0x7fff001feff4 = t580;
    *(uint8_t*)0x7fff001feff3 = t581;
    *(uint8_t*)0x7fff001feff2 = t582;
    *(uint8_t*)0x7fff001feff1 = t583;
    *(uint64_t*)0x7fff001feff0 = v11505;

    // 0x18005d0c0: push r14
    *(uint8_t*)0x7fff001fefef = t584;
    *(uint8_t*)0x7fff001fefee = t585;
    *(uint8_t*)0x7fff001fefed = t586;
    *(uint8_t*)0x7fff001fefec = t587;
    *(uint8_t*)0x7fff001fefeb = t588;
    *(uint8_t*)0x7fff001fefea = t589;
    *(uint8_t*)0x7fff001fefe9 = t590;
    *(uint64_t*)0x7fff001fefe8 = v11509;

    // 0x18005d0c2: push r13
    *(uint8_t*)0x7fff001fefe7 = t591;
    *(uint8_t*)0x7fff001fefe6 = t592;
    *(uint8_t*)0x7fff001fefe5 = t593;
    *(uint8_t*)0x7fff001fefe4 = t594;
    *(uint8_t*)0x7fff001fefe3 = t595;
    *(uint8_t*)0x7fff001fefe2 = t596;
    *(uint8_t*)0x7fff001fefe1 = t597;
    *(uint64_t*)0x7fff001fefe0 = v11529;

    // 0x18005d0c4: push r12
    *(uint8_t*)0x7fff001fefdf = t598;
    *(uint8_t*)0x7fff001fefde = t599;
    *(uint8_t*)0x7fff001fefdd = t600;
    *(uint8_t*)0x7fff001fefdc = t601;
    *(uint8_t*)0x7fff001fefdb = t602;
    *(uint8_t*)0x7fff001fefda = t603;
    *(uint8_t*)0x7fff001fefd9 = t604;
    *(uint64_t*)0x7fff001fefd8 = v11519;

    // 0x18005d0c6: push rsi
    *(uint8_t*)0x7fff001fefd7 = t605;
    *(uint8_t*)0x7fff001fefd6 = t606;
    *(uint8_t*)0x7fff001fefd5 = t607;
    *(uint8_t*)0x7fff001fefd4 = t608;
    *(uint8_t*)0x7fff001fefd3 = t609;
    *(uint8_t*)0x7fff001fefd2 = t610;
    *(uint8_t*)0x7fff001fefd1 = t611;
    *(uint64_t*)0x7fff001fefd0 = v11525;

    // 0x18005d0c7: push rdi
    *(uint8_t*)0x7fff001fefcf = t612;
    *(uint8_t*)0x7fff001fefce = t613;
    *(uint8_t*)0x7fff001fefcd = t614;
    *(uint8_t*)0x7fff001fefcc = t615;
    *(uint8_t*)0x7fff001fefcb = t616;
    *(uint8_t*)0x7fff001fefca = t617;
    *(uint8_t*)0x7fff001fefc9 = t618;
    *(uint64_t*)0x7fff001fefc8 = v11483;

    // 0x18005d0c8: push rbp
    *(uint8_t*)0x7fff001fefc7 = t619;
    *(uint8_t*)0x7fff001fefc6 = t620;
    *(uint8_t*)0x7fff001fefc5 = t621;
    *(uint8_t*)0x7fff001fefc4 = t622;
    *(uint8_t*)0x7fff001fefc3 = t623;
    *(uint8_t*)0x7fff001fefc2 = t624;
    *(uint8_t*)0x7fff001fefc1 = t625;
    *(uint64_t*)0x7fff001fefc0 = v11539;

    // 0x18005d0c9: push rbx
    *(uint8_t*)0x7fff001fefbf = t626;
    *(uint8_t*)0x7fff001fefbe = t627;
    *(uint8_t*)0x7fff001fefbd = t628;
    *(uint8_t*)0x7fff001fefbc = t629;
    *(uint8_t*)0x7fff001fefbb = t630;
    *(uint8_t*)0x7fff001fefba = t631;
    *(uint8_t*)0x7fff001fefb9 = t632;
    *(uint64_t*)0x7fff001fefb8 = v11517;

    // 0x18005d0f3: mov qword ptr [rsp + 0x50], r8
    *(uint8_t*)0x7fff001fefb7 = t633;
    *(uint8_t*)0x7fff001fefb6 = t634;
    *(uint8_t*)0x7fff001fefb5 = t635;
    *(uint8_t*)0x7fff001fefb4 = t636;
    *(uint8_t*)0x7fff001fefb3 = t637;
    *(uint8_t*)0x7fff001fefb2 = t638;
    *(uint8_t*)0x7fff001fefb1 = t639;
    *(uint64_t*)0x7fff001fefb0 = v11489;

    // 0x18005d10e: mov qword ptr [rsp + 0x30], r9
    *(uint8_t*)0x7fff001fef97 = t640;
    *(uint8_t*)0x7fff001fef96 = t641;
    *(uint8_t*)0x7fff001fef95 = t642;
    *(uint8_t*)0x7fff001fef94 = t643;
    *(uint8_t*)0x7fff001fef93 = t644;
    *(uint8_t*)0x7fff001fef92 = t645;
    *(uint8_t*)0x7fff001fef91 = t646;
    *(uint64_t*)0x7fff001fef90 = v11736;

    // 0x18005d11d: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x18005d121: mov qword ptr [rsp + 0x38], r13
    *(uint8_t*)0x7fff001fef9f = t647;
    *(uint8_t*)0x7fff001fef9e = t648;
    *(uint8_t*)0x7fff001fef9d = t649;
    *(uint8_t*)0x7fff001fef9c = t650;
    *(uint8_t*)0x7fff001fef9b = t651;
    *(uint8_t*)0x7fff001fef9a = t652;
    *(uint8_t*)0x7fff001fef99 = t653;
    *(uint64_t*)0x7fff001fef98 = v11665;

    // 0x18005d158: imul ebp, esi, 0xb7752ab
    *(bytes<0>*)<sym> = t654;

    // 0x18005d18d: call r13
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x1;
    *(uint8_t*)0x7fff001fef5b = 0x80;
    *(uint8_t*)0x7fff001fef5a = 0x5;
    *(uint8_t*)0x7fff001fef59 = 0xd1;
    *(uint64_t*)0x7fff001fef58 = 0x18005d190;

    // 0x9c6eeb98ca3284bd: add byte ptr [rax], al
    *(uint8_t*)0xf2dc37f253cc3c3 = t655;
    *(uint8_t*)0xf2dc37f253cc3c3 = t655;

    // 0x9c6eeb98ca3284bf: add byte ptr [rax], al
    *(uint8_t*)0xf2dc37f253cc3c3 = t656;
    *(uint8_t*)0xf2dc37f253cc3c3 = t656;

    // 0x9c6eeb98ca3284c1: add byte ptr [rax], al
    *(uint8_t*)0xf2dc37f253cc3c3 = t657;
    *(uint8_t*)0xf2dc37f253cc3c3 = t657;

    // 0x9c6eeb98ca3284c3: add byte ptr [rax], al
    *(uint8_t*)0xf2dc37f253cc3c3 = t658;
    *(uint8_t*)0xf2dc37f253cc3c3 = t658;

    // 0x9c6eeb98ca3284c5: add byte ptr [rax], al
    *(uint8_t*)0xf2dc37f253cc3c3 = t659;
    *(uint8_t*)0xf2dc37f253cc3c3 = t659;

    // 0x9c6eeb98ca3284c7: add byte ptr [rax], al
    *(uint8_t*)0xf2dc37f253cc3c3 = t660;
    *(uint8_t*)0xf2dc37f253cc3c3 = t660;

    // 0x9c6eeb98ca3284c9: add byte ptr [rax], al
    *(uint8_t*)0xf2dc37f253cc3c3 = t661;
    *(uint8_t*)0xf2dc37f253cc3c3 = t661;

    // 0x9c6eeb98ca3284cb: add byte ptr [rax], al
    *(uint8_t*)0xf2dc37f253cc3c3 = t662;
    *(uint8_t*)0xf2dc37f253cc3c3 = t662;

    // 0x9c6eeb98ca3284cd: add byte ptr [rax], al
    *(uint8_t*)0xf2dc37f253cc3c3 = t663;
    *(uint8_t*)0xf2dc37f253cc3c3 = t663;

    // 0x9c6eeb98ca3284cf: add byte ptr [rax], al
    *(uint8_t*)0xf2dc37f253cc3c3 = t664;
    *(uint8_t*)0xf2dc37f253cc3c3 = t664;

    // 0x9c6eeb98ca3284d1: add byte ptr [rax], al
    *(uint8_t*)0xf2dc37f253cc3c3 = t665;
    *(uint8_t*)0xf2dc37f253cc3c3 = t665;

    // 0x9c6eeb98ca3284d3: add byte ptr [rax], al
    *(uint8_t*)0xf2dc37f253cc3c3 = t666;
    *(uint8_t*)0xf2dc37f253cc3c3 = t666;

    // 0x9c6eeb98ca3284d5: add byte ptr [rax], al
    *(uint8_t*)0xf2dc37f253cc3c3 = t667;
    *(uint8_t*)0xf2dc37f253cc3c3 = t667;

    // 0x9c6eeb98ca3284d7: add byte ptr [rax], al
    *(uint8_t*)0xf2dc37f253cc3c3 = t668;
    *(uint8_t*)0xf2dc37f253cc3c3 = t668;

    // 0x9c6eeb98ca3284d9: add byte ptr [rax], al
    *(uint8_t*)0xf2dc37f253cc3c3 = t669;
    *(uint8_t*)0xf2dc37f253cc3c3 = t669;

    // 0x9c6eeb98ca3284db: add byte ptr [rax], al
    *(uint8_t*)0xf2dc37f253cc3c3 = t670;
    *(uint8_t*)0xf2dc37f253cc3c3 = t670;

    // 0x9c6eeb98ca3284dd: add byte ptr [rax], al
    *(uint8_t*)0xf2dc37f253cc3c3 = t671;
    *(uint8_t*)0xf2dc37f253cc3c3 = t671;

    // 0x9c6eeb98ca3284df: add byte ptr [rax], al
    *(uint8_t*)0xf2dc37f253cc3c3 = t672;
    *(uint8_t*)0xf2dc37f253cc3c3 = t672;

    // 0x9c6eeb98ca3284e1: add byte ptr [rax], al
    *(uint8_t*)0xf2dc37f253cc3c3 = t673;
    *(uint8_t*)0xf2dc37f253cc3c3 = t673;

    // 0x9c6eeb98ca3284e3: add byte ptr [rax], al
    *(uint8_t*)0xf2dc37f253cc3c3 = t674;
    *(uint8_t*)0xf2dc37f253cc3c3 = t674;

    // 0x9c6eeb98ca3284e5: add byte ptr [rax], al
    *(uint8_t*)0xf2dc37f253cc3c3 = t675;
    *(uint8_t*)0xf2dc37f253cc3c3 = t675;

    // 0x9c6eeb98ca3284e7: add byte ptr [rax], al
    *(uint8_t*)0xf2dc37f253cc3c3 = t676;
    *(uint8_t*)0xf2dc37f253cc3c3 = t676;

    // 0x9c6eeb98ca3284e9: add byte ptr [rax], al
    *(uint8_t*)0xf2dc37f253cc3c3 = t677;
    *(uint8_t*)0xf2dc37f253cc3c3 = t677;

    // 0x9c6eeb98ca3284eb: add byte ptr [rax], al
    *(uint8_t*)0xf2dc37f253cc3c3 = t678;
    *(uint8_t*)0xf2dc37f253cc3c3 = t678;

    // 0x9c6eeb98ca3284ed: add byte ptr [rax], al
    *(uint8_t*)0xf2dc37f253cc3c3 = t679;
    *(uint8_t*)0xf2dc37f253cc3c3 = t679;

    // 0x9c6eeb98ca3284ef: add byte ptr [rax], al
    *(uint8_t*)0xf2dc37f253cc3c3 = t680;
    *(uint8_t*)0xf2dc37f253cc3c3 = t680;

    // 0x9c6eeb98ca3284f1: add byte ptr [rax], al
    *(uint8_t*)0xf2dc37f253cc3c3 = t681;
    *(uint8_t*)0xf2dc37f253cc3c3 = t681;

    // 0x9c6eeb98ca3284f3: add byte ptr [rax], al
    *(uint8_t*)0xf2dc37f253cc3c3 = t682;
    *(uint8_t*)0xf2dc37f253cc3c3 = t682;

    // 0x9c6eeb98ca3284f5: add byte ptr [rax], al
    *(uint8_t*)0xf2dc37f253cc3c3 = t683;
    *(uint8_t*)0xf2dc37f253cc3c3 = t683;

    // 0x9c6eeb98ca3284f7: add byte ptr [rax], al
    *(uint8_t*)0xf2dc37f253cc3c3 = t684;
    *(uint8_t*)0xf2dc37f253cc3c3 = t684;

    // 0x9c6eeb98ca3284f9: add byte ptr [rax], al
    *(uint8_t*)0xf2dc37f253cc3c3 = t685;
    *(uint8_t*)0xf2dc37f253cc3c3 = t685;

    // 0x9c6eeb98ca3284fb: add byte ptr [rax], al
    *(uint8_t*)0xf2dc37f253cc3c3 = t686;
    *(uint8_t*)0xf2dc37f253cc3c3 = t686;

    // 0x9c6eeb98ca3284fd: add byte ptr [rax], al
    *(uint8_t*)0xf2dc37f253cc3c3 = t687;
    *(uint8_t*)0xf2dc37f253cc3c3 = t687;

    // 0x9c6eeb98ca3284ff: add byte ptr [rax], al
    *(uint8_t*)0xf2dc37f253cc3c3 = t688;
    *(uint8_t*)0xf2dc37f253cc3c3 = t688;

    // 0x9c6eeb98ca328501: add byte ptr [rax], al
    *(uint8_t*)0xf2dc37f253cc3c3 = t689;
    *(uint8_t*)0xf2dc37f253cc3c3 = t689;

    // 0x9c6eeb98ca328503: add byte ptr [rax], al
    *(uint8_t*)0xf2dc37f253cc3c3 = t690;
    *(uint8_t*)0xf2dc37f253cc3c3 = t690;

    // 0x9c6eeb98ca328505: add byte ptr [rax], al
    *(uint8_t*)0xf2dc37f253cc3c3 = t691;
    *(uint8_t*)0xf2dc37f253cc3c3 = t691;

    // 0x9c6eeb98ca328507: add byte ptr [rax], al
    *(uint8_t*)0xf2dc37f253cc3c3 = t692;
    *(uint8_t*)0xf2dc37f253cc3c3 = t692;

    // 0x9c6eeb98ca328509: add byte ptr [rax], al
    *(uint8_t*)0xf2dc37f253cc3c3 = t693;
    *(uint8_t*)0xf2dc37f253cc3c3 = t693;

    // 0x9c6eeb98ca32850b: add byte ptr [rax], al
    *(uint8_t*)0xf2dc37f253cc3c3 = t694;
    *(uint8_t*)0xf2dc37f253cc3c3 = t694;

    // 0x9c6eeb98ca32850d: add byte ptr [rax], al
    *(uint8_t*)0xf2dc37f253cc3c3 = t695;
    *(uint8_t*)0xf2dc37f253cc3c3 = t695;
```
