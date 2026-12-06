# Devirtualized pseudocode — chain bdll_1803af2d2

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803af2d2` |
| seed | `0x99660dac64d1a7cb` |
| insns_emulated | `3373` |
| expected_insns | `887` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x3bec1ad7e6e88878` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 855 |
| raw mem_writes | 6037 |
| stmts after lifting | 2186 |
| constant-only writes before fold | 1223 |
| constant-only writes after fold  | 1223 |
| byte-stores coalesced | 126 |
| stmts killed by DCE | 632 |
| CSE duplicate RHS avoided | 58 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.67 |

## Final register state (meta.final_regs)

```
   rax = 0x3d5a5425aeab7f5e
   rcx = 0x7fff001fefd0
   rdx = 0x3537fccfec4057f0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x3bec1ad7e6e8887a
```

## CSE common sub-expressions

```
    t1 = (v2932 - v3039)
    t2 = (v3218 ^ v3216)
    t3 = (v3222 * v3216)
    t4 = (v3233 >> 0x3c)
    t5 = (v3242 >> 0x20)
    t6 = (v3244 >> (zext<64>(extract<7:0>(v3235)) & 0x3f))
    t7 = (v3251 ^ v3229)
    t8 = (v3258 * v3216)
    t9 = (v3273 ^ v3271)
   t10 = (v3277 * v3271)
   t11 = (v3288 >> 0x3c)
   t12 = (v3297 >> 0x20)
   t13 = (v3299 >> (zext<64>(extract<7:0>(v3290)) & 0x3f))
   t14 = (v3306 ^ v3284)
   t15 = (v3313 * v3271)
   t16 = (v3344 + v3082)
   t17 = (v3320 ^ v3269)
   t18 = (v3367 ^ v3360)
   t19 = concat(0x0, ((v3381 == 0) ? 0x1 : 0x0))
   t20 = (v3420 ^ v3407)
   t21 = (v3422 * v3407)
   t22 = (v3433 >> 0x3c)
   t23 = (v3442 >> 0x20)
   t24 = (v3444 >> (zext<64>(extract<7:0>(v3435)) & 0x3f))
   t25 = (v3451 ^ v3429)
   t26 = (v3458 * v3407)
   t27 = (v3465 ^ v3269)
   t28 = (v3487 ^ v3480)
   t29 = concat(0x0, ((v3501 == 0) ? 0x1 : 0x0))
   t30 = (v3529 ^ v3527)
   t31 = (v3531 * v3527)
   t32 = (v3542 >> 0x3c)
   t33 = (v3551 >> 0x20)
   t34 = (v3553 >> (zext<64>(extract<7:0>(v3544)) & 0x3f))
   t35 = (v3560 ^ v3538)
   t36 = (v3567 * v3527)
   t37 = (v3574 ^ v3269)
   t38 = concat(0x0, ((v3607 == 1) ? 0x1 : 0x0))
   t39 = concat(0x0, ((v3607 == 0) ? 0x1 : 0x0))
   t40 = (v3658 ^ v3656)
   t41 = (v3660 * v3656)
   t42 = (v3671 >> 0x3c)
   t43 = (v3680 >> 0x20)
   t44 = (v3682 >> (zext<64>(extract<7:0>(v3673)) & 0x3f))
   t45 = (v3698 ^ v3696)
   t46 = (v3700 * v3696)
   t47 = (v3711 >> 0x3c)
   t48 = (v3720 >> 0x20)
   t49 = (v3722 >> (zext<64>(extract<7:0>(v3713)) & 0x3f))
   t50 = (v3689 ^ v3667)
   t51 = (v3736 * v3656)
   t52 = (v3729 ^ v3707)
   t53 = (v3747 * v3696)
   t54 = (v3754 ^ v3743)
   t55 = (v3765 ^ v3758)
   t56 = (v3787 ^ v3774)
   t57 = (v3789 * v3774)
   t58 = (v3800 >> 0x3c)
   t59 = (v3809 >> 0x20)
   t60 = (v3811 >> (zext<64>(extract<7:0>(v3802)) & 0x3f))
   t61 = (v3818 ^ v3796)
   t62 = (v3825 * v3774)
   t63 = (v3832 ^ v3743)
   t64 = (v3854 ^ v3836)
   t65 = (v3865 ^ v3863)
   t66 = (v3867 * v3863)
   t67 = (v3878 >> 0x3c)
   t68 = (v3887 >> 0x20)
   t69 = (v3889 >> (zext<64>(extract<7:0>(v3880)) & 0x3f))
   t70 = (v3856 | v3767)
   t71 = (v3896 ^ v3874)
   t72 = (v3910 * v3863)
   t73 = (v3917 ^ v3743)
   t74 = (v3928 ^ v3921)
   t75 = (v3930 | v3903)
   t76 = concat(0x0, ((v3958 == 1) ? 0x1 : 0x0))
   t77 = zext<?>(v3964)
   t78 = concat(extract<63:8>(v3903), 0x1)
   t79 = (v4609 | v3394)
   t80 = (v4618 | v4611)
   t81 = (v4680 | v4627)
   t82 = (v4620 | v4700)
   t83 = (v4720 | v4682)
   t84 = zext<?>(v4756)
   t85 = zext<?>(v4764)
   t86 = (v4779 * v4772)
   t87 = (v4785 + v4781)
   t88 = (v4787 * v2057)
   t89 = (v5334 ^ v4892)
   t90 = (v5561 ^ v5559)
   t91 = (v5563 * v5559)
   t92 = (v5574 >> 0x3c)
   t93 = (v5583 >> 0x20)
   t94 = (v5585 >> (zext<64>(extract<7:0>(v5576)) & 0x3f))
   t95 = (v5592 ^ v5570)
   t96 = (v5599 * v5559)
   t97 = (v5606 ^ v3269)
   t98 = (v5655 + v5610)
   t99 = (v5672 | v3376)
  t100 = concat(0x0, ((v5679 == 1) ? 0x1 : 0x0))
  t101 = zext<?>(v5685)
  t102 = (v5657 * v5686)
  t103 = (v5708 - v5704)
  t104 = (v5724 ^ v5722)
  t105 = (v5726 * v5722)
  t106 = (v5737 >> 0x3c)
  t107 = (v5746 >> 0x20)
  t108 = (v5748 >> (zext<64>(extract<7:0>(v5739)) & 0x3f))
  t109 = (v5755 ^ v5733)
  t110 = (v5762 * v5722)
  t111 = (v5769 ^ v3743)
  t112 = (v5718 + v5704)
  t113 = (v5799 - v5791)
  t114 = (v5809 + v5801)
  t115 = (v5811 * v3965)
  t116 = (v5819 + v5791)
  t117 = (v5903 - v5877)
  t118 = (v5917 - v5877)
  t119 = (v5919 - v5913)
  t120 = (v5935 + v5927)
  t121 = (v6009 + v5877)
  t122 = (v5996 - v5877)
  t123 = (v6019 - v5913)
  t124 = (v6052 - v6011)
  t125 = (v6054 + 0x711cc)
  t126 = (v6097 + v6089)
  t127 = (v6011 + v4812)
  t128 = (v6123 + v6115)
  t129 = (v6177 - v6184)
  t130 = (v6232 + v6234)
  t131 = concat(extract<63:8>(v6147), 0x0)
  t132 = concat(extract<63:8>(v6147), 0xf0)
  t133 = (v6352 ^ v4892)
  t134 = (v6367 - v6360)
  t135 = (v4980 - v6360)
  t136 = (v5097 - v6493)
  t137 = (v6815 + v5610)
  t138 = (v6817 * v6834)
  t139 = (v6840 + v6836)
  t140 = (v6827 - v6842)
  t141 = (v6852 + v6844)
  t142 = (v6854 * v6862)
  t143 = (v6836 + v6864)
  t144 = (v5896 - v6868)
  t145 = (v6884 + v6876)
  t146 = (v6908 - v6900)
  t147 = (v6864 + v6842)
  t148 = (v6934 + v6926)
  t149 = (v6967 + v5773)
  t150 = (v6969 * v3965)
  t151 = (v6995 + v6977)
  t152 = (v7022 * v7026)
  t153 = (v7032 + v7028)
  t154 = (v7034 * v6862)
  t155 = (v7028 - v7042)
  t156 = (v7054 + v7046)
  t157 = (v7046 - v7064)
  t158 = (v7076 + v7068)
  t159 = (v7024 * v7092)
  t160 = (v7092 + v7098)
  t161 = (v7126 + v7118)
  t162 = (v7094 + v6981)
  t163 = (v7140 + v7042)
  t164 = (v7148 + v7064)
  t165 = (v7188 + v7180)
  t166 = (v7190 + v6139)
  t167 = (v7250 * v7372)
  t168 = (v7378 >> 0x20)
  t169 = (v7387 >> 0x3c)
  t170 = (v7380 >> (zext<64>(extract<7:0>(v7389)) & 0x3f))
  t171 = (v7396 ^ v7374)
  t172 = (v7403 * v7372)
  t173 = (v7410 ^ v7368)
  t174 = (v7421 * v7414)
  t175 = (v7427 ^ v7368)
  t176 = (v7429 ^ v7423)
  t177 = (v7443 * v7414)
  t178 = (v7449 - v7445)
  t179 = extract<63:56>(v2059)
  t180 = extract<55:48>(v2059)
  t181 = extract<47:40>(v2059)
  t182 = extract<39:32>(v2059)
  t183 = extract<31:24>(v2059)
  t184 = extract<23:16>(v2059)
  t185 = extract<15:8>(v2059)
  t186 = extract<63:56>(v2050)
  t187 = extract<55:48>(v2050)
  t188 = extract<47:40>(v2050)
  t189 = extract<39:32>(v2050)
  t190 = extract<31:24>(v2050)
  t191 = extract<23:16>(v2050)
  t192 = extract<15:8>(v2050)
  t193 = extract<63:56>(v2056)
  t194 = extract<55:48>(v2056)
  t195 = extract<47:40>(v2056)
  t196 = extract<39:32>(v2056)
  t197 = extract<31:24>(v2056)
  t198 = extract<23:16>(v2056)
  t199 = extract<15:8>(v2056)
  t200 = extract<63:56>(v2048)
  t201 = extract<55:48>(v2048)
  t202 = extract<47:40>(v2048)
  t203 = extract<39:32>(v2048)
  t204 = extract<31:24>(v2048)
  t205 = extract<23:16>(v2048)
  t206 = extract<15:8>(v2048)
  t207 = extract<63:56>(v2049)
  t208 = extract<55:48>(v2049)
  t209 = extract<47:40>(v2049)
  t210 = extract<39:32>(v2049)
  t211 = extract<31:24>(v2049)
  t212 = extract<23:16>(v2049)
  t213 = extract<15:8>(v2049)
  t214 = extract<63:56>(v2055)
  t215 = extract<55:48>(v2055)
  t216 = extract<47:40>(v2055)
  t217 = extract<39:32>(v2055)
  t218 = extract<31:24>(v2055)
  t219 = extract<23:16>(v2055)
  t220 = extract<15:8>(v2055)
  t221 = extract<63:56>(v2054)
  t222 = extract<55:48>(v2054)
  t223 = extract<47:40>(v2054)
  t224 = extract<39:32>(v2054)
  t225 = extract<31:24>(v2054)
  t226 = extract<23:16>(v2054)
  t227 = extract<15:8>(v2054)
  t228 = extract<63:56>(v2051)
  t229 = extract<55:48>(v2051)
  t230 = extract<47:40>(v2051)
  t231 = extract<39:32>(v2051)
  t232 = extract<31:24>(v2051)
  t233 = extract<23:16>(v2051)
  t234 = extract<15:8>(v2051)
  t235 = extract<63:56>(v2247)
  t236 = extract<55:48>(v2247)
  t237 = extract<47:40>(v2247)
  t238 = extract<39:32>(v2247)
  t239 = extract<31:24>(v2247)
  t240 = extract<23:16>(v2247)
  t241 = extract<15:8>(v2247)
  t242 = extract<63:56>(v2058)
  t243 = extract<55:48>(v2058)
  t244 = extract<47:40>(v2058)
  t245 = extract<39:32>(v2058)
  t246 = extract<31:24>(v2058)
  t247 = extract<23:16>(v2058)
  t248 = extract<15:8>(v2058)
  t249 = extract<63:56>(v2053)
  t250 = extract<55:48>(v2053)
  t251 = extract<47:40>(v2053)
  t252 = extract<39:32>(v2053)
  t253 = extract<31:24>(v2053)
  t254 = extract<23:16>(v2053)
  t255 = extract<15:8>(v2053)
  t256 = extract<63:56>(v2057)
  t257 = extract<55:48>(v2057)
  t258 = extract<47:40>(v2057)
  t259 = extract<39:32>(v2057)
  t260 = extract<31:24>(v2057)
  t261 = extract<23:16>(v2057)
  t262 = extract<15:8>(v2057)
  t263 = extract<63:56>(v3376)
  t264 = extract<55:48>(v3376)
  t265 = extract<47:40>(v3376)
  t266 = extract<39:32>(v3376)
  t267 = extract<31:24>(v3376)
  t268 = extract<23:16>(v3376)
  t269 = extract<15:8>(v3376)
  t270 = extract<63:56>(v3275)
  t271 = extract<55:48>(v3275)
  t272 = extract<47:40>(v3275)
  t273 = extract<39:32>(v3275)
  t274 = extract<31:24>(v3275)
  t275 = extract<23:16>(v3275)
  t276 = extract<15:8>(v3275)
  t277 = extract<63:56>(v3269)
  t278 = extract<55:48>(v3269)
  t279 = extract<47:40>(v3269)
  t280 = extract<39:32>(v3269)
  t281 = extract<31:24>(v3269)
  t282 = extract<23:16>(v3269)
  t283 = extract<15:8>(v3269)
  t284 = extract<63:56>(v3496)
  t285 = extract<55:48>(v3496)
  t286 = extract<47:40>(v3496)
  t287 = extract<39:32>(v3496)
  t288 = extract<31:24>(v3496)
  t289 = extract<23:16>(v3496)
  t290 = extract<15:8>(v3496)
  t291 = (v3578 - v3585)
  t292 = extract<63:56>(v3654)
  t293 = extract<55:48>(v3654)
  t294 = extract<47:40>(v3654)
  t295 = extract<39:32>(v3654)
  t296 = extract<31:24>(v3654)
  t297 = extract<23:16>(v3654)
  t298 = extract<15:8>(v3654)
  t299 = extract<63:56>(v3743)
  t300 = extract<55:48>(v3743)
  t301 = extract<47:40>(v3743)
  t302 = extract<39:32>(v3743)
  t303 = extract<31:24>(v3743)
  t304 = extract<23:16>(v3743)
  t305 = extract<15:8>(v3743)
  t306 = (extract<31:0>(v3962) & 0x1)
  t307 = extract<63:56>(v3965)
  t308 = extract<55:48>(v3965)
  t309 = extract<47:40>(v3965)
  t310 = extract<39:32>(v3965)
  t311 = extract<31:24>(v3964)
  t312 = extract<23:16>(v3964)
  t313 = extract<15:8>(v3964)
  t314 = extract<63:56>(v4682)
  t315 = extract<55:48>(v4682)
  t316 = extract<47:40>(v4682)
  t317 = extract<39:32>(v4682)
  t318 = extract<31:24>(v4682)
  t319 = extract<23:16>(v4682)
  t320 = extract<15:8>(v4682)
  t321 = extract<63:56>(v4727)
  t322 = extract<55:48>(v4727)
  t323 = extract<47:40>(v4727)
  t324 = extract<39:32>(v4727)
  t325 = extract<31:24>(v4727)
  t326 = extract<23:16>(v4727)
  t327 = extract<15:8>(v4727)
  t328 = (0xf1 & extract<31:0>(v4727))
  t329 = (v4756 & 0x1)
  t330 = extract<63:56>(v4797)
  t331 = extract<55:48>(v4797)
  t332 = extract<47:40>(v4797)
  t333 = extract<39:32>(v4797)
  t334 = extract<31:24>(v4797)
  t335 = extract<23:16>(v4797)
  t336 = extract<15:8>(v4797)
  t337 = extract<63:56>(v4825)
  t338 = extract<55:48>(v4825)
  t339 = extract<47:40>(v4825)
  t340 = extract<39:32>(v4825)
  t341 = extract<31:24>(v4825)
  t342 = extract<23:16>(v4825)
  t343 = extract<15:8>(v4825)
  t344 = extract<63:56>(v4851)
  t345 = extract<55:48>(v4851)
  t346 = extract<47:40>(v4851)
  t347 = extract<39:32>(v4851)
  t348 = extract<31:24>(v4851)
  t349 = extract<23:16>(v4851)
  t350 = extract<15:8>(v4851)
  t351 = extract<63:56>(v4879)
  t352 = extract<55:48>(v4879)
  t353 = extract<47:40>(v4879)
  t354 = extract<39:32>(v4879)
  t355 = extract<31:24>(v4879)
  t356 = extract<23:16>(v4879)
  t357 = extract<15:8>(v4879)
  t358 = extract<63:56>(v4892)
  t359 = extract<55:48>(v4892)
  t360 = extract<47:40>(v4892)
  t361 = extract<39:32>(v4892)
  t362 = extract<31:24>(v4892)
  t363 = extract<23:16>(v4892)
  t364 = extract<15:8>(v4892)
  t365 = extract<63:56>(v4944)
  t366 = extract<55:48>(v4944)
  t367 = extract<47:40>(v4944)
  t368 = extract<39:32>(v4944)
  t369 = extract<31:24>(v4944)
  t370 = extract<23:16>(v4944)
  t371 = extract<15:8>(v4944)
  t372 = extract<63:56>(v5358)
  t373 = extract<55:48>(v5358)
  t374 = extract<47:40>(v5358)
  t375 = extract<39:32>(v5358)
  t376 = extract<31:24>(v5358)
  t377 = extract<23:16>(v5358)
  t378 = extract<15:8>(v5358)
  t379 = extract<63:56>((v4944 + v5619))
  t380 = extract<55:48>((v4944 + v5619))
  t381 = extract<47:40>((v4944 + v5619))
  t382 = extract<39:32>((v4944 + v5619))
  t383 = extract<31:24>((v4944 + v5619))
  t384 = extract<23:16>((v4944 + v5619))
  t385 = extract<15:8>((v4944 + v5619))
  t386 = (v4944 + v5619)
  t387 = (extract<31:0>(v5683) & extract<31:0>(v5681))
  t388 = extract<63:56>(v5686)
  t389 = extract<55:48>(v5686)
  t390 = extract<47:40>(v5686)
  t391 = extract<39:32>(v5686)
  t392 = extract<31:24>(v5685)
  t393 = extract<23:16>(v5685)
  t394 = extract<15:8>(v5685)
  t395 = extract<63:56>(v5773)
  t396 = extract<55:48>(v5773)
  t397 = extract<47:40>(v5773)
  t398 = extract<39:32>(v5773)
  t399 = extract<31:24>(v5773)
  t400 = extract<23:16>(v5773)
  t401 = extract<15:8>(v5773)
  t402 = extract<63:56>(v6139)
  t403 = extract<55:48>(v6139)
  t404 = extract<47:40>(v6139)
  t405 = extract<39:32>(v6139)
  t406 = extract<31:24>(v6139)
  t407 = extract<23:16>(v6139)
  t408 = extract<15:8>(v6139)
  t409 = extract<63:56>(v6147)
  t410 = extract<55:48>(v6147)
  t411 = extract<47:40>(v6147)
  t412 = extract<39:32>(v6147)
  t413 = extract<31:24>(v6147)
  t414 = extract<23:16>(v6147)
  t415 = extract<15:8>(v6147)
  t416 = extract<63:56>(v6198)
  t417 = extract<55:48>(v6198)
  t418 = extract<47:40>(v6198)
  t419 = extract<39:32>(v6198)
  t420 = extract<31:24>(v6198)
  t421 = extract<23:16>(v6198)
  t422 = extract<15:8>(v6198)
  t423 = extract<63:56>(v6409)
  t424 = extract<55:48>(v6409)
  t425 = extract<47:40>(v6409)
  t426 = extract<39:32>(v6409)
  t427 = extract<31:24>(v6409)
  t428 = extract<23:16>(v6409)
  t429 = extract<15:8>(v6409)
  t430 = extract<63:56>(v6507)
  t431 = extract<55:48>(v6507)
  t432 = extract<47:40>(v6507)
  t433 = extract<39:32>(v6507)
  t434 = extract<31:24>(v6507)
  t435 = extract<23:16>(v6507)
  t436 = extract<15:8>(v6507)
  t437 = extract<63:56>(v6745)
  t438 = extract<55:48>(v6745)
  t439 = extract<47:40>(v6745)
  t440 = extract<39:32>(v6745)
  t441 = extract<31:24>(v6745)
  t442 = extract<23:16>(v6745)
  t443 = extract<15:8>(v6745)
  t444 = extract<63:56>(v6948)
  t445 = extract<55:48>(v6948)
  t446 = extract<47:40>(v6948)
  t447 = extract<39:32>(v6948)
  t448 = extract<31:24>(v6948)
  t449 = extract<23:16>(v6948)
  t450 = extract<15:8>(v6948)
  t451 = extract<63:56>(v7003)
  t452 = extract<55:48>(v7003)
  t453 = extract<47:40>(v7003)
  t454 = extract<39:32>(v7003)
  t455 = extract<31:24>(v7003)
  t456 = extract<23:16>(v7003)
  t457 = extract<15:8>(v7003)
  t458 = extract<63:56>(v7260)
  t459 = extract<55:48>(v7260)
  t460 = extract<47:40>(v7260)
  t461 = extract<39:32>(v7260)
  t462 = extract<31:24>(v7260)
  t463 = extract<23:16>(v7260)
  t464 = extract<15:8>(v7260)
  t465 = extract<63:56>(v7276)
  t466 = extract<55:48>(v7276)
  t467 = extract<47:40>(v7276)
  t468 = extract<39:32>(v7276)
  t469 = extract<31:24>(v7276)
  t470 = extract<23:16>(v7276)
  t471 = extract<15:8>(v7276)
  t472 = extract<63:56>(v7234)
  t473 = extract<55:48>(v7234)
  t474 = extract<47:40>(v7234)
  t475 = extract<39:32>(v7234)
  t476 = extract<31:24>(v7234)
  t477 = extract<23:16>(v7234)
  t478 = extract<15:8>(v7234)
  t479 = extract<63:56>(v7268)
  t480 = extract<55:48>(v7268)
  t481 = extract<47:40>(v7268)
  t482 = extract<39:32>(v7268)
  t483 = extract<31:24>(v7268)
  t484 = extract<23:16>(v7268)
  t485 = extract<15:8>(v7268)
  t486 = extract<7:0>(v7445)
  t487 = (0x2 * extract<7:0>(v7445))
  t488 = (0x3 * extract<7:0>(v7445))
  t489 = (0x4 * extract<7:0>(v7445))
  t490 = (0x5 * extract<7:0>(v7445))
  t491 = (0x6 * extract<7:0>(v7445))
  t492 = (0x7 * extract<7:0>(v7445))
  t493 = (0x8 * extract<7:0>(v7445))
  t494 = (0x9 * extract<7:0>(v7445))
  t495 = (0xa * extract<7:0>(v7445))
  t496 = (0xb * extract<7:0>(v7445))
  t497 = (0xc * extract<7:0>(v7445))
  t498 = (0xd * extract<7:0>(v7445))
  t499 = (0xe * extract<7:0>(v7445))
  t500 = (0xf * extract<7:0>(v7445))
  t501 = (0x10 * extract<7:0>(v7445))
  t502 = (0x11 * extract<7:0>(v7445))
  t503 = (0x12 * extract<7:0>(v7445))
  t504 = (0x13 * extract<7:0>(v7445))
  t505 = (0x14 * extract<7:0>(v7445))
  t506 = (0x15 * extract<7:0>(v7445))
  t507 = (0x16 * extract<7:0>(v7445))
  t508 = (0x17 * extract<7:0>(v7445))
  t509 = (0x18 * extract<7:0>(v7445))
  t510 = (0x19 * extract<7:0>(v7445))
  t511 = (0x1a * extract<7:0>(v7445))
  t512 = (0x1b * extract<7:0>(v7445))
  t513 = (0x1c * extract<7:0>(v7445))
  t514 = (0x1d * extract<7:0>(v7445))
  t515 = (0x1e * extract<7:0>(v7445))
  t516 = (0x1f * extract<7:0>(v7445))
  t517 = (0x20 * extract<7:0>(v7445))
  t518 = (0x21 * extract<7:0>(v7445))
  t519 = (0x22 * extract<7:0>(v7445))
  t520 = (0x23 * extract<7:0>(v7445))
  t521 = (0x24 * extract<7:0>(v7445))
  t522 = (0x25 * extract<7:0>(v7445))
  t523 = (0x26 * extract<7:0>(v7445))
  t524 = (0x27 * extract<7:0>(v7445))
  t525 = (0x28 * extract<7:0>(v7445))
  t526 = (0x29 * extract<7:0>(v7445))
  t527 = (0x2a * extract<7:0>(v7445))
  t528 = (0x2b * extract<7:0>(v7445))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180d6d80f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180b4b996: mov rbp, rsp
    rbp = v2770;

    // 0x180b4b9a0: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2411;

    // 0x180b4b9ac: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x180b4b9d7: mov r15, rcx
    r15 = v2838;

    // 0x180b4b9ed: mov rdx, rcx
    rdx = v2853;

    // 0x180b4b9f0: mov r8, rcx
    r8 = v2853;

    // 0x180b4b9f3: xor rdx, rax
    rdx = v2855;

    // 0x180b4b9fa: mov rcx, rdx
    rcx = v2868;

    // 0x180b4ba01: mov r9, rdx
    r9 = v2868;

    // 0x180b4ba15: mov rdi, r8
    rdi = v2859;

    // 0x180b4ba18: mov r10, r8
    r10 = v2859;

    // 0x180b4ba1b: xor rdi, rsi
    rdi = v2897;

    // 0x180b4ba22: mov rcx, rdi
    rcx = v2910;

    // 0x180b4ba29: mov r8, rdi
    r8 = v2910;

    // 0x180b4ba30: mov r11, qword ptr [r12 + 0xb8]
    r11 = v2054;

    // 0x180b4ba67: mov rsi, r10
    rsi = v2901;

    // 0x180b4ba6a: xor rsi, rdx
    rsi = v2979;

    // 0x180b4ba71: mov rcx, rsi
    rcx = v3001;

    // 0x180b4ba78: mov rdi, rsi
    rdi = v3001;

    // 0x180b4baab: mov rdx, rsi
    rdx = v3039;

    // 0x180b4bab1: mov rbx, rdx
    rbx = v3074;

    // 0x180b4bab8: sub r11, rsi
    r11 = t1;

    // 0x180b4babd: or rcx, rax
    rcx = v2972;

    // 0x180b4bad2: mov rdx, r10
    rdx = v2901;

    // 0x180b4bad5: xor rdx, rax
    rdx = v3128;

    // 0x180b4badc: mov rcx, rdx
    rcx = v3139;

    // 0x180b4bae3: mov rsi, rdx
    rsi = v3139;

    // 0x180b4baea: shr rsi, cl
    rsi = v3154;

    // 0x180b4bb0f: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x180b4bb1e: mov rdx, rcx
    rdx = v3214;

    // 0x180b4bb21: mov rsi, rcx
    rsi = v3214;

    // 0x180b4bb24: xor rdx, rax
    rdx = t2;

    // 0x180b4bb27: imul rdx, rax
    rdx = t3;

    // 0x180b4bb2b: mov rcx, rdx
    rcx = v3229;

    // 0x180b4bb2e: shr rcx, 0x3c
    rcx = t4;

    // 0x180b4bb32: mov r9, rdx
    r9 = v3229;

    // 0x180b4bb35: shr r9, 0x20
    r9 = t5;

    // 0x180b4bb39: shr r9, cl
    r9 = t6;

    // 0x180b4bb3c: xor r9, rdx
    r9 = t7;

    // 0x180b4bb3f: imul r9, rax
    r9 = t8;

    // 0x180b4bb43: mov r10, r9
    r10 = v3265;

    // 0x180b4bb50: mov rdx, rsi
    rdx = v3220;

    // 0x180b4bb53: mov r9, rsi
    r9 = v3220;

    // 0x180b4bb56: xor rdx, rax
    rdx = t9;

    // 0x180b4bb59: imul rdx, rax
    rdx = t10;

    // 0x180b4bb5d: mov rcx, rdx
    rcx = v3284;

    // 0x180b4bb60: shr rcx, 0x3c
    rcx = t11;

    // 0x180b4bb64: mov rsi, rdx
    rsi = v3284;

    // 0x180b4bb67: shr rsi, 0x20
    rsi = t12;

    // 0x180b4bb6b: shr rsi, cl
    rsi = t13;

    // 0x180b4bb6e: xor rsi, rdx
    rsi = t14;

    // 0x180b4bb71: imul rsi, rax
    rsi = t15;

    // 0x180b4bb81: imul r11, rax
    r11 = v3095;

    // 0x180b4bb85: add r11, rbx
    r11 = t16;

    // 0x180b4bb8c: xor rsi, r10
    rsi = t17;

    // 0x180b4bb9b: xor rax, rsi
    rax = t18;

    // 0x180b4bba2: setne cl
    rcx = t19;

    // 0x180b4bbb7: mov rsi, r9
    rsi = v3275;

    // 0x180b4bbba: xor rsi, rdx
    rsi = t20;

    // 0x180b4bbbd: imul rsi, rdx
    rsi = t21;

    // 0x180b4bbc1: mov rcx, rsi
    rcx = v3429;

    // 0x180b4bbc4: shr rcx, 0x3c
    rcx = t22;

    // 0x180b4bbc8: mov rdi, rsi
    rdi = v3429;

    // 0x180b4bbcb: shr rdi, 0x20
    rdi = t23;

    // 0x180b4bbcf: shr rdi, cl
    rdi = t24;

    // 0x180b4bbd2: xor rdi, rsi
    rdi = t25;

    // 0x180b4bbd5: imul rdi, rdx
    rdi = t26;

    // 0x180b4bbe0: xor rdi, r10
    rdi = t27;

    // 0x180b4bbef: xor rcx, rdi
    rcx = t28;

    // 0x180b4bbf6: setne al
    rax = t29;

    // 0x180b4bc07: mov rsi, r9
    rsi = v3275;

    // 0x180b4bc0a: xor rsi, rdx
    rsi = t30;

    // 0x180b4bc0d: imul rsi, rdx
    rsi = t31;

    // 0x180b4bc11: mov rcx, rsi
    rcx = v3538;

    // 0x180b4bc14: shr rcx, 0x3c
    rcx = t32;

    // 0x180b4bc18: mov rdi, rsi
    rdi = v3538;

    // 0x180b4bc1b: shr rdi, 0x20
    rdi = t33;

    // 0x180b4bc1f: shr rdi, cl
    rdi = t34;

    // 0x180b4bc22: xor rdi, rsi
    rdi = t35;

    // 0x180b4bc25: imul rdi, rdx
    rdi = t36;

    // 0x180b4bc29: xor rdi, r10
    rdi = t37;

    // 0x180b4bc3d: sete al
    rax = t38;

    // 0x180b4bc44: setne dl
    rdx = t39;

    // 0x180b4bc5e: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180b4bc6d: mov r8, rax
    r8 = v3654;

    // 0x180b4bc70: xor r8, rsi
    r8 = t40;

    // 0x180b4bc73: imul r8, rsi
    r8 = t41;

    // 0x180b4bc77: mov rcx, r8
    rcx = v3667;

    // 0x180b4bc7a: shr rcx, 0x3c
    rcx = t42;

    // 0x180b4bc7e: mov rdx, r8
    rdx = v3667;

    // 0x180b4bc81: shr rdx, 0x20
    rdx = t43;

    // 0x180b4bc85: shr rdx, cl
    rdx = t44;

    // 0x180b4bc92: mov r10, rax
    r10 = v3654;

    // 0x180b4bc95: xor r10, r9
    r10 = t45;

    // 0x180b4bc98: imul r10, r9
    r10 = t46;

    // 0x180b4bc9c: mov rcx, r10
    rcx = v3707;

    // 0x180b4bc9f: shr rcx, 0x3c
    rcx = t47;

    // 0x180b4bca3: mov r15, r10
    r15 = v3707;

    // 0x180b4bca6: shr r15, 0x20
    r15 = t48;

    // 0x180b4bcaa: shr r15, cl
    r15 = t49;

    // 0x180b4bcad: xor rdx, r8
    rdx = t50;

    // 0x180b4bcb0: imul rdx, rsi
    rdx = t51;

    // 0x180b4bcb4: xor r15, r10
    r15 = t52;

    // 0x180b4bcb7: imul r15, r9
    r15 = t53;

    // 0x180b4bcbb: xor r15, rdx
    r15 = t54;

    // 0x180b4bcc8: xor rsi, r15
    rsi = t55;

    // 0x180b4bcdc: mov r9, rax
    r9 = v3654;

    // 0x180b4bcdf: xor r9, r8
    r9 = t56;

    // 0x180b4bce2: imul r9, r8
    r9 = t57;

    // 0x180b4bce6: mov rcx, r9
    rcx = v3796;

    // 0x180b4bce9: shr rcx, 0x3c
    rcx = t58;

    // 0x180b4bced: mov r10, r9
    r10 = v3796;

    // 0x180b4bcf0: shr r10, 0x20
    r10 = t59;

    // 0x180b4bcf4: shr r10, cl
    r10 = t60;

    // 0x180b4bcf7: xor r10, r9
    r10 = t61;

    // 0x180b4bcfa: imul r10, r8
    r10 = t62;

    // 0x180b4bcfe: xor r10, rdx
    r10 = t63;

    // 0x180b4bd12: xor r8, r10
    r8 = t64;

    // 0x180b4bd1f: mov r10, rax
    r10 = v3654;

    // 0x180b4bd22: xor r10, r9
    r10 = t65;

    // 0x180b4bd25: imul r10, r9
    r10 = t66;

    // 0x180b4bd29: mov rcx, r10
    rcx = v3874;

    // 0x180b4bd2c: shr rcx, 0x3c
    rcx = t67;

    // 0x180b4bd30: mov r15, r10
    r15 = v3874;

    // 0x180b4bd33: shr r15, 0x20
    r15 = t68;

    // 0x180b4bd37: shr r15, cl
    r15 = t69;

    // 0x180b4bd3a: or r8, rsi
    r8 = t70;

    // 0x180b4bd3d: xor r15, r10
    r15 = t71;

    // 0x180b4bd40: imul r15, r9
    r15 = t72;

    // 0x180b4bd44: xor r15, rdx
    r15 = t73;

    // 0x180b4bd51: xor rcx, r15
    rcx = t74;

    // 0x180b4bd5c: or rcx, r8
    rcx = t75;

    // 0x180b4bd64: sete al
    rax = t76;

    // 0x180b4bd67: and eax, edi
    rax = t77;

    // 0x180b4bd7a: seta r8b
    r8 = t78;

    // 0x180b4bd88: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2792;

    // 0x180b4bd8c: mov r10, rdx
    r10 = v3997;

    // 0x180b4bd8f: xor r10, r9
    r10 = v3995;

    // 0x180b4bd96: mov rcx, r10
    rcx = v4008;

    // 0x180b4bd9d: mov rdi, r10
    rdi = v4008;

    // 0x180b4bdb8: mov r10, rdx
    r10 = v3997;

    // 0x180b4bdbb: xor r10, r9
    r10 = v4048;

    // 0x180b4bdc2: mov rcx, r10
    rcx = v4059;

    // 0x180b4bdc9: mov r15, r10
    r15 = v4059;

    // 0x180b4bde7: mov r10, rdx
    r10 = v3997;

    // 0x180b4bdea: xor r10, r9
    r10 = v4106;

    // 0x180b4bdf1: mov rcx, r10
    rcx = v4117;

    // 0x180b4bdff: mov r12, r10
    r12 = v4117;

    // 0x180b4be4f: mov rax, rdx
    rax = v3997;

    // 0x180b4be52: xor rax, r10
    rax = v4224;

    // 0x180b4be59: mov rcx, rax
    rcx = v4235;

    // 0x180b4be60: mov r12, rax
    r12 = v4235;

    // 0x180b4be92: mov rbx, rcx
    rbx = v4305;

    // 0x180b4bea6: mov r12, rdx
    r12 = v3997;

    // 0x180b4bea9: xor r12, r10
    r12 = v4325;

    // 0x180b4beb0: mov rcx, r12
    rcx = v4336;

    // 0x180b4beb7: mov r9, r12
    r9 = v4336;

    // 0x180b4bebe: shr r9, cl
    r9 = v4351;

    // 0x180b4becb: mov r8, rdx
    r8 = v3997;

    // 0x180b4bece: xor r8, rsi
    r8 = v4365;

    // 0x180b4bed5: mov rcx, r8
    rcx = v4376;

    // 0x180b4bedc: mov rax, r8
    rax = v4376;

    // 0x180b4bf16: mov r8, rdx
    r8 = v3997;

    // 0x180b4bf19: mov r12, rdx
    r12 = v3997;

    // 0x180b4bf1c: xor r8, rsi
    r8 = v4450;

    // 0x180b4bf23: mov rcx, r8
    rcx = v4463;

    // 0x180b4bf2a: mov r9, r8
    r9 = v4463;

    // 0x180b4bf5d: mov r8, r12
    r8 = v4454;

    // 0x180b4bf60: xor r8, rdx
    r8 = v4526;

    // 0x180b4bf67: mov rcx, r8
    rcx = v4537;

    // 0x180b4bf6e: mov r9, r8
    r9 = v4537;

    // 0x180b4bf9a: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3622;

    // 0x180b4bf9e: or rdx, qword ptr [rbp - 0x28]
    rdx = t79;

    // 0x180b4bfa2: mov r8, qword ptr [rbp - 0x60]
    r8 = v3514;

    // 0x180b4bfa6: or r8, rdx
    r8 = t80;

    // 0x180b4bfba: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v3326;

    // 0x180b4bfc3: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v2838;

    // 0x180b4bfcc: mov r9, rax
    r9 = v4660;

    // 0x180b4bfd6: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3965;

    // 0x180b4bfda: or rcx, r10
    rcx = t81;

    // 0x180b4bfec: or r8, rax
    r8 = t82;

    // 0x180b4bfef: or r8, rbx
    r8 = v4713;

    // 0x180b4bff2: or r8, rcx
    r8 = t83;

    // 0x180b4c002: and eax, r8d
    rax = t84;

    // 0x180b4c005: and eax, 1
    rax = t85;

    // 0x180b4c008: or eax, r9d
    rax = t85;

    // 0x180b4c015: imul rcx, rax
    rcx = t86;

    // 0x180b4c023: add rax, rcx
    rax = t87;

    // 0x180b4c026: mov rdi, qword ptr [rbp - 0x90]
    rdi = v2673;

    // 0x180b4c02d: imul rax, qword ptr [rdi + 0x178]
    rax = t88;

    // 0x180b4c03c: mov rax, qword ptr [rdi]
    rax = v2710;

    // 0x180b4c043: mov rax, qword ptr [rdi + 0x38]
    rax = v2050;

    // 0x180b4c04e: mov rax, qword ptr [rdi + 0x50]
    rax = v2234;

    // 0x180b4c059: mov rax, qword ptr [rdi + 0x80]
    rax = v2049;

    // 0x180b4c075: mov rbx, qword ptr [rdi + 0xc0]
    rbx = v2398;

    // 0x180b4c07c: mov rax, qword ptr [rdi + 0xc8]
    rax = v2051;

    // 0x180b4c08a: mov rax, qword ptr [rdi + 0x120]
    rax = v2058;

    // 0x180b4c0bf: mov rax, qword ptr [rdi + 0xa0]
    rax = v2055;

    // 0x180b4c0f4: mov rcx, r10
    rcx = v4980;

    // 0x180b4c101: imul rcx, rsi
    rcx = v4992;

    // 0x180b4c105: mov r8, qword ptr [rbp - 0x30]
    r8 = v3074;

    // 0x180b4c110: mov rax, rdx
    rax = v4658;

    // 0x180b4c119: mov rdi, rbx
    rdi = v4877;

    // 0x180b4c12c: mov r9, r14
    r9 = v2805;

    // 0x180b4c15c: imul rdx, rsi
    rdx = v5070;

    // 0x180b4c170: mov r14, r12
    r14 = v5097;

    // 0x180b4c1c2: imul rdx, rsi
    rdx = v5188;

    // 0x180b4c21b: imul rdx, rsi
    rdx = v5315;

    // 0x180b4c226: xor r14, qword ptr [rbp - 0x18]
    r14 = t89;

    // 0x180b4c252: imul rdx, rsi
    rdx = v5406;

    // 0x180b4c28d: imul rdx, rsi
    rdx = v5473;

    // 0x180b4c2b2: mov r8, rax
    r8 = v5018;

    // 0x180b4c2c9: mov rsi, rax
    rsi = v5538;

    // 0x180b4c2da: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3275;

    // 0x180b4c2de: xor rdx, rax
    rdx = t90;

    // 0x180b4c2e1: imul rdx, rax
    rdx = t91;

    // 0x180b4c2e5: mov rcx, rdx
    rcx = v5570;

    // 0x180b4c2e8: shr rcx, 0x3c
    rcx = t92;

    // 0x180b4c2ec: mov r11, rdx
    r11 = v5570;

    // 0x180b4c2ef: shr r11, 0x20
    r11 = t93;

    // 0x180b4c2f3: shr r11, cl
    r11 = t94;

    // 0x180b4c2f6: xor r11, rdx
    r11 = t95;

    // 0x180b4c2f9: imul r11, rax
    r11 = t96;

    // 0x180b4c2fd: xor r11, qword ptr [rbp - 0x108]
    r11 = t97;

    // 0x180b4c323: add rdx, r11
    rdx = t98;

    // 0x180b4c328: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3496;

    // 0x180b4c32c: or rcx, qword ptr [rbp - 0x48]
    rcx = t99;

    // 0x180b4c330: sete al
    rax = t100;

    // 0x180b4c333: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3609;

    // 0x180b4c337: and ecx, eax
    rcx = t101;

    // 0x180b4c33d: imul rdx, rcx
    rdx = t102;

    // 0x180b4c34b: sub rax, rdx
    rax = t103;

    // 0x180b4c34e: imul rax, qword ptr [rbp - 0xb8]
    rax = v5710;

    // 0x180b4c360: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v3654;

    // 0x180b4c367: xor rbx, rsi
    rbx = t104;

    // 0x180b4c36a: imul rbx, rsi
    rbx = t105;

    // 0x180b4c36e: mov rcx, rbx
    rcx = v5733;

    // 0x180b4c371: shr rcx, 0x3c
    rcx = t106;

    // 0x180b4c375: mov rdi, rbx
    rdi = v5733;

    // 0x180b4c378: shr rdi, 0x20
    rdi = t107;

    // 0x180b4c37c: shr rdi, cl
    rdi = t108;

    // 0x180b4c37f: xor rdi, rbx
    rdi = t109;

    // 0x180b4c382: imul rdi, rsi
    rdi = t110;

    // 0x180b4c386: xor rdi, qword ptr [rbp - 0xb0]
    rdi = t111;

    // 0x180b4c391: add rax, rdx
    rax = t112;

    // 0x180b4c394: mov rcx, rdi
    rcx = v5773;

    // 0x180b4c397: sub rcx, rax
    rcx = t113;

    // 0x180b4c3a4: add rsi, rcx
    rsi = t114;

    // 0x180b4c3a7: imul rsi, qword ptr [rbp - 0x78]
    rsi = t115;

    // 0x180b4c3c7: mov rbx, qword ptr [rbp - 0x68]
    rbx = v2792;

    // 0x180b4c3cb: xor rbx, rdx
    rbx = v5837;

    // 0x180b4c3d2: mov rcx, rbx
    rcx = v5848;

    // 0x180b4c3d9: mov r13, rbx
    r13 = v5848;

    // 0x180b4c3e3: add rsi, rax
    rsi = t116;

    // 0x180b4c3fa: sub rdx, rsi
    rdx = t117;

    // 0x180b4c3fd: imul rdx, qword ptr [rbp - 0x28]
    rdx = v5905;

    // 0x180b4c402: mov rax, r13
    rax = v5896;

    // 0x180b4c405: sub rax, rsi
    rax = t118;

    // 0x180b4c408: sub rax, rdx
    rax = t119;

    // 0x180b4c415: add r15, rax
    r15 = t120;

    // 0x180b4c422: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2901;

    // 0x180b4c426: xor rdi, rbx
    rdi = v5945;

    // 0x180b4c42d: mov rcx, rdi
    rcx = v5956;

    // 0x180b4c434: mov rax, rdi
    rax = v5956;

    // 0x180b4c449: mov rbx, qword ptr [rbp - 0x88]
    rbx = v4305;

    // 0x180b4c454: lea rcx, [rdx + r15]
    rcx = v5913;

    // 0x180b4c458: add rcx, rsi
    rcx = t121;

    // 0x180b4c45b: sub rax, rsi
    rax = t122;

    // 0x180b4c45e: sub rax, rdx
    rax = t123;

    // 0x180b4c461: sub rax, r15
    rax = v6027;

    // 0x180b4c474: sub rsi, rcx
    rsi = t124;

    // 0x180b4c477: add rsi, 0x711cc
    rsi = t125;

    // 0x180b4c485: mov rdi, rdx
    rdi = v6070;

    // 0x180b4c48c: sub rax, rsi
    rax = v6035;

    // 0x180b4c499: add rdx, rax
    rdx = t126;

    // 0x180b4c49c: add rcx, qword ptr [rbp - 0x20]
    rcx = t127;

    // 0x180b4c4a0: add rcx, rsi
    rcx = v6107;

    // 0x180b4c4ad: add rax, rcx
    rax = t128;

    // 0x180b4c4b0: mov r15, qword ptr [rbp - 0x98]
    r15 = v4660;

    // 0x180b4c4bb: add rax, rdx
    rax = v6125;

    // 0x180b4c4be: mov rdx, rax
    rdx = v6139;

    // 0x180b4c4d5: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4825;

    // 0x180b4c4dc: sub rax, rcx
    rax = t129;

    // 0x180b4c4e3: add rax, rcx
    rax = v6184;

    // 0x180b4c4e6: mov r14, qword ptr [rbp - 0x90]
    r14 = v2673;

    // 0x180b4c4fb: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3654;

    // 0x180b4c502: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5619;

    // 0x180b4c506: add rsi, rcx
    rsi = t130;

    // 0x180b4c51a: mov dl, byte ptr [rbp - 0x40]
    rdx = t131;

    // 0x180b4c51d: or dl, byte ptr [rbp - 1]
    rdx = t132;

    // 0x180b4c52a: or rdi, rbx
    rdi = v6003;

    // 0x180b4c52d: mov rcx, rsi
    rcx = v6236;

    // 0x180b4c534: sub rax, rcx
    rax = v6244;

    // 0x180b4c53b: add rcx, r8
    rcx = v6254;

    // 0x180b4c53e: add rcx, rax
    rcx = v6314;

    // 0x180b4c55f: xor rcx, qword ptr [rbp - 0x18]
    rcx = t133;

    // 0x180b4c563: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v4851;

    // 0x180b4c56a: sub rsi, rcx
    rsi = t134;

    // 0x180b4c571: sub r10, rcx
    r10 = t135;

    // 0x180b4c574: sub r10, rsi
    r10 = v6381;

    // 0x180b4c57b: add r10, rsi
    r10 = v6377;

    // 0x180b4c57e: add r10, rcx
    r10 = v6360;

    // 0x180b4c588: mov rax, qword ptr [rbp - 0xf0]
    rax = v4864;

    // 0x180b4c58f: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v5255;

    // 0x180b4c596: sub rcx, rax
    rcx = v6430;

    // 0x180b4c59d: add rcx, rax
    rcx = v6428;

    // 0x180b4c5a7: or rdi, r15
    rdi = v6133;

    // 0x180b4c5af: add rdi, r8
    rdi = v6254;

    // 0x180b4c5b9: mov rax, qword ptr [rbp - 0x100]
    rax = v4879;

    // 0x180b4c5c0: sub r12, rax
    r12 = t136;

    // 0x180b4c5c7: add r12, rax
    r12 = v6493;

    // 0x180b4c5df: mov rdi, qword ptr [rbp - 0x68]
    rdi = v2792;

    // 0x180b4c5e7: mov r10, qword ptr [rbp - 0x60]
    r10 = v4727;

    // 0x180b4c601: add rax, rdx
    rax = v6532;

    // 0x180b4c60c: add r10, rdi
    r10 = v6558;

    // 0x180b4c629: add rsi, r10
    rsi = v6585;

    // 0x180b4c62c: add r10, qword ptr [rbp - 0xd0]
    r10 = v5358;

    // 0x180b4c633: mov rbx, qword ptr [rbp - 0x50]
    rbx = v6070;

    // 0x180b4c63b: sub r10, rsi
    r10 = v6601;

    // 0x180b4c63e: add rsi, rax
    rsi = v6550;

    // 0x180b4c645: add rsi, r10
    rsi = v6631;

    // 0x180b4c652: mov r10, qword ptr [rbp - 0x110]
    r10 = v4918;

    // 0x180b4c659: sub rdx, r10
    rdx = v6645;

    // 0x180b4c661: mov rdi, qword ptr [rbp - 0x118]
    rdi = v4905;

    // 0x180b4c668: sbb rax, rdi
    rax = v6657;

    // 0x180b4c698: add rdx, r10
    rdx = v6647;

    // 0x180b4c69e: mov rcx, qword ptr [rbp - 0x128]
    rcx = v4797;

    // 0x180b4c6ba: mov rax, qword ptr [rbp - 0x120]
    rax = v4931;

    // 0x180b4c6c1: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v5140;

    // 0x180b4c6c8: sub rcx, rax
    rcx = v6782;

    // 0x180b4c6cf: add rcx, rax
    rcx = v6780;

    // 0x180b4c6e3: add rax, r11
    rax = t137;

    // 0x180b4c6f3: mov r15, qword ptr [rbp - 0x70]
    r15 = v5686;

    // 0x180b4c6f7: imul rax, r15
    rax = t138;

    // 0x180b4c6fb: mov r12, qword ptr [rbp - 0x20]
    r12 = v4812;

    // 0x180b4c6ff: lea rdx, [r12 + rax]
    rdx = t139;

    // 0x180b4c703: sub rcx, rdx
    rcx = t140;

    // 0x180b4c710: add rsi, rcx
    rsi = t141;

    // 0x180b4c713: mov r9, qword ptr [rbp - 0x130]
    r9 = v4682;

    // 0x180b4c71a: imul rsi, r9
    rsi = t142;

    // 0x180b4c71e: add rax, rsi
    rax = t143;

    // 0x180b4c721: sub r13, rax
    r13 = t144;

    // 0x180b4c72e: add rcx, r13
    rcx = t145;

    // 0x180b4c731: mov r8, qword ptr [rbp - 0x88]
    r8 = v4305;

    // 0x180b4c73c: add rax, rcx
    rax = v6868;

    // 0x180b4c749: sub rdi, rax
    rdi = t146;

    // 0x180b4c74c: add rsi, rdx
    rsi = t147;

    // 0x180b4c74f: add rsi, rcx
    rsi = v6918;

    // 0x180b4c75c: add rax, rsi
    rax = t148;

    // 0x180b4c763: add rax, rdi
    rax = v6936;

    // 0x180b4c777: add rax, qword ptr [rbp - 0x48]
    rax = t149;

    // 0x180b4c77b: imul rax, qword ptr [rbp - 0x78]
    rax = t150;

    // 0x180b4c780: mov r10, qword ptr [rbp - 0x138]
    r10 = v4838;

    // 0x180b4c787: mov rdx, r12
    rdx = v6840;

    // 0x180b4c79a: add rcx, rax
    rcx = t151;

    // 0x180b4c7a4: mov rdi, r15
    rdi = v6834;

    // 0x180b4c7a7: mov rdx, r15
    rdx = v6834;

    // 0x180b4c7b4: imul rdi, rax
    rdi = t152;

    // 0x180b4c7c2: add rsi, rdi
    rsi = t153;

    // 0x180b4c7c5: imul rsi, r9
    rsi = t154;

    // 0x180b4c7c9: sub rdi, rsi
    rdi = t155;

    // 0x180b4c7d6: add rax, rdi
    rax = t156;

    // 0x180b4c7d9: imul rax, qword ptr [rbp - 0x28]
    rax = v7056;

    // 0x180b4c7de: sub rdi, rax
    rdi = t157;

    // 0x180b4c7eb: add rcx, rdi
    rcx = t158;

    // 0x180b4c7ee: mov r9, rdi
    r9 = v7068;

    // 0x180b4c7ff: imul rdx, rdi
    rdx = t159;

    // 0x180b4c803: sub r9, rcx
    r9 = v7086;

    // 0x180b4c806: add rdi, r9
    rdi = t160;

    // 0x180b4c80d: sub r9, rdi
    r9 = v7098;

    // 0x180b4c81a: add r8, r9
    r8 = t161;

    // 0x180b4c825: add rdx, r10
    rdx = t162;

    // 0x180b4c828: add rdx, rsi
    rdx = t163;

    // 0x180b4c82b: add rdx, rax
    rdx = t164;

    // 0x180b4c82e: add rdx, rcx
    rdx = v7156;

    // 0x180b4c831: add rdx, rdi
    rdx = v7164;

    // 0x180b4c834: add rdx, r8
    rdx = v7172;

    // 0x180b4c841: add rax, rdx
    rax = t165;

    // 0x180b4c844: add rax, qword ptr [rbp - 0x58]
    rax = t166;

    // 0x180b4c848: mov r12, r14
    r12 = v6206;

    // 0x180b4c852: pop rbp
    rbp = v2057;

    // 0x1803df08b: mov rsp, r12
    rsp = v7206;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6198;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6322;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6409;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v6444;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6474;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6507;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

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
    rax = v6635;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v6745;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v6796;

    // 0x180014911: mov rdi, rdx
    rdi = v7250;

    // 0x180014914: mov rsi, rcx
    rsi = v7248;

    // 0x180014921: imul rdx, rax
    rdx = t167;

    // 0x180014925: mov r14, rdx
    r14 = v7374;

    // 0x180014928: shr r14, 0x20
    r14 = t168;

    // 0x18001492c: mov rcx, rdx
    rcx = v7374;

    // 0x18001492f: shr rcx, 0x3c
    rcx = t169;

    // 0x180014933: shr r14, cl
    r14 = t170;

    // 0x180014936: xor r14, rdx
    r14 = t171;

    // 0x180014939: imul r14, rax
    r14 = t172;

    // 0x18001493d: xor r14, rdi
    r14 = t173;

    // 0x18001494a: imul rax, r14
    rax = t174;

    // 0x180014958: xor rdx, rdi
    rdx = t175;

    // 0x18001495b: xor rdx, rax
    rdx = t176;

    // 0x180014968: imul rax, r14
    rax = t177;

    // 0x180014973: sub r8, rax
    r8 = t178;

    // 0x180014976: lea rbx, [rsp + 0x20]
    rbx = 0x7fff001fefd0;

    // 0x18001497b: mov rcx, rbx
    rcx = v7459;

    // 0x18001497e: call r8
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t179;
    *(uint8_t*)0x7fff001fee4e = t180;
    *(uint8_t*)0x7fff001fee4d = t181;
    *(uint8_t*)0x7fff001fee4c = t182;
    *(uint8_t*)0x7fff001fee4b = t183;
    *(uint8_t*)0x7fff001fee4a = t184;
    *(uint8_t*)0x7fff001fee49 = t185;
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
    *(uint8_t*)0x7fff001fee7f = t186;
    *(uint8_t*)0x7fff001fee7e = t187;
    *(uint8_t*)0x7fff001fee7d = t188;
    *(uint8_t*)0x7fff001fee7c = t189;
    *(uint8_t*)0x7fff001fee7b = t190;
    *(uint8_t*)0x7fff001fee7a = t191;
    *(uint8_t*)0x7fff001fee79 = t192;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t193;
    *(uint8_t*)0x7fff001fee26 = t194;
    *(uint8_t*)0x7fff001fee25 = t195;
    *(uint8_t*)0x7fff001fee24 = t196;
    *(uint8_t*)0x7fff001fee23 = t197;
    *(uint8_t*)0x7fff001fee22 = t198;
    *(uint8_t*)0x7fff001fee21 = t199;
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
    *(uint8_t*)0x7fff001feebf = t200;
    *(uint8_t*)0x7fff001feebe = t201;
    *(uint8_t*)0x7fff001feebd = t202;
    *(uint8_t*)0x7fff001feebc = t203;
    *(uint8_t*)0x7fff001feebb = t204;
    *(uint8_t*)0x7fff001feeba = t205;
    *(uint8_t*)0x7fff001feeb9 = t206;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t207;
    *(uint8_t*)0x7fff001feec6 = t208;
    *(uint8_t*)0x7fff001feec5 = t209;
    *(uint8_t*)0x7fff001feec4 = t210;
    *(uint8_t*)0x7fff001feec3 = t211;
    *(uint8_t*)0x7fff001feec2 = t212;
    *(uint8_t*)0x7fff001feec1 = t213;
    *(uint64_t*)0x7fff001feec0 = v2049;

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
    *(uint8_t*)0x7fff001feee7 = t214;
    *(uint8_t*)0x7fff001feee6 = t215;
    *(uint8_t*)0x7fff001feee5 = t216;
    *(uint8_t*)0x7fff001feee4 = t217;
    *(uint8_t*)0x7fff001feee3 = t218;
    *(uint8_t*)0x7fff001feee2 = t219;
    *(uint8_t*)0x7fff001feee1 = t220;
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
    *(uint8_t*)0x7fff001feeff = t221;
    *(uint8_t*)0x7fff001feefe = t222;
    *(uint8_t*)0x7fff001feefd = t223;
    *(uint8_t*)0x7fff001feefc = t224;
    *(uint8_t*)0x7fff001feefb = t225;
    *(uint8_t*)0x7fff001feefa = t226;
    *(uint8_t*)0x7fff001feef9 = t227;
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
    *(uint8_t*)0x7fff001fef0f = t228;
    *(uint8_t*)0x7fff001fef0e = t229;
    *(uint8_t*)0x7fff001fef0d = t230;
    *(uint8_t*)0x7fff001fef0c = t231;
    *(uint8_t*)0x7fff001fef0b = t232;
    *(uint8_t*)0x7fff001fef0a = t233;
    *(uint8_t*)0x7fff001fef09 = t234;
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
    *(uint8_t*)0x7fff001fef37 = t235;
    *(uint8_t*)0x7fff001fef36 = t236;
    *(uint8_t*)0x7fff001fef35 = t237;
    *(uint8_t*)0x7fff001fef34 = t238;
    *(uint8_t*)0x7fff001fef33 = t239;
    *(uint8_t*)0x7fff001fef32 = t240;
    *(uint8_t*)0x7fff001fef31 = t241;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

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
    *(uint8_t*)0x7fff001fef67 = t242;
    *(uint8_t*)0x7fff001fef66 = t243;
    *(uint8_t*)0x7fff001fef65 = t244;
    *(uint8_t*)0x7fff001fef64 = t245;
    *(uint8_t*)0x7fff001fef63 = t246;
    *(uint8_t*)0x7fff001fef62 = t247;
    *(uint8_t*)0x7fff001fef61 = t248;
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
    *(uint8_t*)0x7fff001fef7f = t249;
    *(uint8_t*)0x7fff001fef7e = t250;
    *(uint8_t*)0x7fff001fef7d = t251;
    *(uint8_t*)0x7fff001fef7c = t252;
    *(uint8_t*)0x7fff001fef7b = t253;
    *(uint8_t*)0x7fff001fef7a = t254;
    *(uint8_t*)0x7fff001fef79 = t255;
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
    *(uint8_t*)0x7fff001fefbf = t256;
    *(uint8_t*)0x7fff001fefbe = t257;
    *(uint8_t*)0x7fff001fefbd = t258;
    *(uint8_t*)0x7fff001fefbc = t259;
    *(uint8_t*)0x7fff001fefbb = t260;
    *(uint8_t*)0x7fff001fefba = t261;
    *(uint8_t*)0x7fff001fefb9 = t262;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803af2e9: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180d6d820: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180d6d831: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180b4b995: push rbp
    *(uint8_t*)0x7fff001fee37 = t256;
    *(uint8_t*)0x7fff001fee36 = t257;
    *(uint8_t*)0x7fff001fee35 = t258;
    *(uint8_t*)0x7fff001fee34 = t259;
    *(uint8_t*)0x7fff001fee33 = t260;
    *(uint8_t*)0x7fff001fee32 = t261;
    *(uint8_t*)0x7fff001fee31 = t262;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180b4b9a8: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v2792;

    // 0x180b4b9be: cmp r14, rax
    *(bytes<0>*)<sym> = 0xe76c6237053c5959;

    // 0x180b4b9d1: cmp r14, rax
    *(bytes<0>*)<sym> = 0xe76c6237053c595a;

    // 0x180b4b9da: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v2838;

    // 0x180b4ba63: mov qword ptr [rbp - 0x58], r10
    *(uint64_t*)0x7fff001fedd8 = v2901;

    // 0x180b4ba9a: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v2948;

    // 0x180b4bab4: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3074;

    // 0x180b4bac5: mov dword ptr [rbp - 0x80], edx
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint8_t*)0x7fff001fedb0 = 0x1;
    *(uint32_t*)0x7fff001fedb0 = 0x1;

    // 0x180b4bb03: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b4bb0c: mov dword ptr [rbp - 0x7c], ecx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint32_t*)0x7fff001fedb4 = 0x1;

    // 0x180b4bb7a: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3326;

    // 0x180b4bb9e: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t263;
    *(uint8_t*)0x7fff001fedee = t264;
    *(uint8_t*)0x7fff001feded = t265;
    *(uint8_t*)0x7fff001fedec = t266;
    *(uint8_t*)0x7fff001fedeb = t267;
    *(uint8_t*)0x7fff001fedea = t268;
    *(uint8_t*)0x7fff001fede9 = t269;
    *(uint64_t*)0x7fff001fede8 = v3376;

    // 0x180b4bba5: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3394;

    // 0x180b4bbb3: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = t270;
    *(uint8_t*)0x7fff001fedfe = t271;
    *(uint8_t*)0x7fff001fedfd = t272;
    *(uint8_t*)0x7fff001fedfc = t273;
    *(uint8_t*)0x7fff001fedfb = t274;
    *(uint8_t*)0x7fff001fedfa = t275;
    *(uint8_t*)0x7fff001fedf9 = t276;
    *(uint64_t*)0x7fff001fedf8 = v3275;

    // 0x180b4bbd9: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = t277;
    *(uint8_t*)0x7fff001fed2e = t278;
    *(uint8_t*)0x7fff001fed2d = t279;
    *(uint8_t*)0x7fff001fed2c = t280;
    *(uint8_t*)0x7fff001fed2b = t281;
    *(uint8_t*)0x7fff001fed2a = t282;
    *(uint8_t*)0x7fff001fed29 = t283;
    *(uint64_t*)0x7fff001fed28 = v3269;

    // 0x180b4bbf2: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t284;
    *(uint8_t*)0x7fff001fedf6 = t285;
    *(uint8_t*)0x7fff001fedf5 = t286;
    *(uint8_t*)0x7fff001fedf4 = t287;
    *(uint8_t*)0x7fff001fedf3 = t288;
    *(uint8_t*)0x7fff001fedf2 = t289;
    *(uint8_t*)0x7fff001fedf1 = t290;
    *(uint64_t*)0x7fff001fedf0 = v3496;

    // 0x180b4bbf9: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3514;

    // 0x180b4bc3a: cmp rdi, rcx
    *(bytes<0>*)<sym> = t291;

    // 0x180b4bc40: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3609;

    // 0x180b4bc47: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3622;

    // 0x180b4bc57: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x2162f099d899e1a2;

    // 0x180b4bcd5: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t292;
    *(uint8_t*)0x7fff001fed8e = t293;
    *(uint8_t*)0x7fff001fed8d = t294;
    *(uint8_t*)0x7fff001fed8c = t295;
    *(uint8_t*)0x7fff001fed8b = t296;
    *(uint8_t*)0x7fff001fed8a = t297;
    *(uint8_t*)0x7fff001fed89 = t298;
    *(uint64_t*)0x7fff001fed88 = v3654;

    // 0x180b4bd01: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t299;
    *(uint8_t*)0x7fff001fed86 = t300;
    *(uint8_t*)0x7fff001fed85 = t301;
    *(uint8_t*)0x7fff001fed84 = t302;
    *(uint8_t*)0x7fff001fed83 = t303;
    *(uint8_t*)0x7fff001fed82 = t304;
    *(uint8_t*)0x7fff001fed81 = t305;
    *(uint64_t*)0x7fff001fed80 = v3743;

    // 0x180b4bd59: mov dword ptr [rbp - 0x10], eax
    *(uint32_t*)0x7fff001fee20 = 0x1;

    // 0x180b4bd67: and eax, edi
    *(bytes<0>*)<sym> = t306;

    // 0x180b4bd69: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t307;
    *(uint8_t*)0x7fff001fedbe = t308;
    *(uint8_t*)0x7fff001fedbd = t309;
    *(uint8_t*)0x7fff001fedbc = t310;
    *(uint8_t*)0x7fff001fedbb = t311;
    *(uint8_t*)0x7fff001fedba = t312;
    *(uint8_t*)0x7fff001fedb9 = t313;
    *(uint64_t*)0x7fff001fedb8 = v3965;

    // 0x180b4bd77: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xfe6ad4a6b873b82;

    // 0x180b4bdf8: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xee;
    *(uint64_t*)0x7fff001feda0 = v2673;

    // 0x180b4be34: mov byte ptr [rbp - 1], sil
    *(uint8_t*)0x7fff001fee2f = 0xf0;

    // 0x180b4be81: cmp r12, rax
    *(bytes<0>*)<sym> = 0xb8feafeb0843735c;

    // 0x180b4be95: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4305;

    // 0x180b4bf01: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x2cef1f9cc8850536;

    // 0x180b4bf08: mov byte ptr [rbp - 3], r10b
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x180b4bf48: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xc222e557b369582;

    // 0x180b4bf4f: mov byte ptr [rbp - 4], sil
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x180b4bf91: cmp r9, rax
    *(bytes<0>*)<sym> = 0xe4094d125596664b;

    // 0x180b4bf97: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x180b4bfae: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4627;

    // 0x180b4bfcf: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4660;

    // 0x180b4bfdd: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t314;
    *(uint8_t*)0x7fff001fed06 = t315;
    *(uint8_t*)0x7fff001fed05 = t316;
    *(uint8_t*)0x7fff001fed04 = t317;
    *(uint8_t*)0x7fff001fed03 = t318;
    *(uint8_t*)0x7fff001fed02 = t319;
    *(uint8_t*)0x7fff001fed01 = t320;
    *(uint64_t*)0x7fff001fed00 = v4682;

    // 0x180b4bfe8: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4700;

    // 0x180b4bff5: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t321;
    *(uint8_t*)0x7fff001fedd6 = t322;
    *(uint8_t*)0x7fff001fedd5 = t323;
    *(uint8_t*)0x7fff001fedd4 = t324;
    *(uint8_t*)0x7fff001fedd3 = t325;
    *(uint8_t*)0x7fff001fedd2 = t326;
    *(uint8_t*)0x7fff001fedd1 = t327;
    *(uint64_t*)0x7fff001fedd0 = v4727;

    // 0x180b4c002: and eax, r8d
    *(bytes<0>*)<sym> = t328;

    // 0x180b4c005: and eax, 1
    *(bytes<0>*)<sym> = t329;

    // 0x180b4c035: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t330;
    *(uint8_t*)0x7fff001fed0e = t331;
    *(uint8_t*)0x7fff001fed0d = t332;
    *(uint8_t*)0x7fff001fed0c = t333;
    *(uint8_t*)0x7fff001fed0b = t334;
    *(uint8_t*)0x7fff001fed0a = t335;
    *(uint8_t*)0x7fff001fed09 = t336;
    *(uint64_t*)0x7fff001fed08 = v4797;

    // 0x180b4c03f: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x74;
    *(uint8_t*)0x7fff001fee16 = 0x37;
    *(uint8_t*)0x7fff001fee15 = 0x94;
    *(uint8_t*)0x7fff001fee14 = 0xac;
    *(uint8_t*)0x7fff001fee13 = 0xed;
    *(uint8_t*)0x7fff001fee12 = 0x10;
    *(uint8_t*)0x7fff001fee11 = 0xc2;
    *(uint64_t*)0x7fff001fee10 = v4812;

    // 0x180b4c047: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t337;
    *(uint8_t*)0x7fff001fed5e = t338;
    *(uint8_t*)0x7fff001fed5d = t339;
    *(uint8_t*)0x7fff001fed5c = t340;
    *(uint8_t*)0x7fff001fed5b = t341;
    *(uint8_t*)0x7fff001fed5a = t342;
    *(uint8_t*)0x7fff001fed59 = t343;
    *(uint64_t*)0x7fff001fed58 = v4825;

    // 0x180b4c052: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint8_t*)0x7fff001fecfb = 0x7f;
    *(uint8_t*)0x7fff001fecfa = 0xff;
    *(uint8_t*)0x7fff001fecf9 = 0xb6;
    *(uint64_t*)0x7fff001fecf8 = v4838;

    // 0x180b4c060: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t344;
    *(uint8_t*)0x7fff001fed4e = t345;
    *(uint8_t*)0x7fff001fed4d = t346;
    *(uint8_t*)0x7fff001fed4c = t347;
    *(uint8_t*)0x7fff001fed4b = t348;
    *(uint8_t*)0x7fff001fed4a = t349;
    *(uint8_t*)0x7fff001fed49 = t350;
    *(uint64_t*)0x7fff001fed48 = v4851;

    // 0x180b4c06e: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4864;

    // 0x180b4c083: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t351;
    *(uint8_t*)0x7fff001fed36 = t352;
    *(uint8_t*)0x7fff001fed35 = t353;
    *(uint8_t*)0x7fff001fed34 = t354;
    *(uint8_t*)0x7fff001fed33 = t355;
    *(uint8_t*)0x7fff001fed32 = t356;
    *(uint8_t*)0x7fff001fed31 = t357;
    *(uint64_t*)0x7fff001fed30 = v4879;

    // 0x180b4c091: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t358;
    *(uint8_t*)0x7fff001fee1e = t359;
    *(uint8_t*)0x7fff001fee1d = t360;
    *(uint8_t*)0x7fff001fee1c = t361;
    *(uint8_t*)0x7fff001fee1b = t362;
    *(uint8_t*)0x7fff001fee1a = t363;
    *(uint8_t*)0x7fff001fee19 = t364;
    *(uint64_t*)0x7fff001fee18 = v4892;

    // 0x180b4c09c: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4905;

    // 0x180b4c0aa: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4918;

    // 0x180b4c0b8: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4931;

    // 0x180b4c0c6: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t365;
    *(uint8_t*)0x7fff001fee26 = t366;
    *(uint8_t*)0x7fff001fee25 = t367;
    *(uint8_t*)0x7fff001fee24 = t368;
    *(uint8_t*)0x7fff001fee23 = t369;
    *(uint8_t*)0x7fff001fee22 = t370;
    *(uint8_t*)0x7fff001fee21 = t371;
    *(uint64_t*)0x7fff001fee20 = v4944;

    // 0x180b4c113: movdqu xmmword ptr [rcx + r13], xmm0
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint8_t*)0x7fff001fecd8 = 0x0;
    *(uint128_t*)0x7fff001fecd0 = 0x0;

    // 0x180b4c176: mov qword ptr [rbp - 0xf8], r14
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x1;
    *(uint64_t*)0x7fff001fed38 = v5140;

    // 0x180b4c17d: mov qword ptr [rdx + r13], r14
    *(uint64_t*)0x7fff001fecd0 = v5140;

    // 0x180b4c1bb: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fed77 = 0x41;
    *(uint8_t*)0x7fff001fed76 = 0x43;
    *(uint8_t*)0x7fff001fed75 = 0xe1;
    *(uint8_t*)0x7fff001fed74 = 0xb3;
    *(uint8_t*)0x7fff001fed73 = 0x4d;
    *(uint8_t*)0x7fff001fed72 = 0xbe;
    *(uint8_t*)0x7fff001fed71 = 0xf9;
    *(uint64_t*)0x7fff001fed70 = v5215;

    // 0x180b4c1d2: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5255;

    // 0x180b4c1e0: mov qword ptr [rdx + r13], r14
    *(uint64_t*)0x7fff001fecd0 = v5255;

    // 0x180b4c22a: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = t372;
    *(uint8_t*)0x7fff001fed66 = t373;
    *(uint8_t*)0x7fff001fed65 = t374;
    *(uint8_t*)0x7fff001fed64 = t375;
    *(uint8_t*)0x7fff001fed63 = t376;
    *(uint8_t*)0x7fff001fed62 = t377;
    *(uint8_t*)0x7fff001fed61 = t378;
    *(uint64_t*)0x7fff001fed60 = v5358;

    // 0x180b4c231: mov qword ptr [rdx + r13], r14
    *(uint8_t*)0x7fff001fecd7 = t372;
    *(uint8_t*)0x7fff001fecd6 = t373;
    *(uint8_t*)0x7fff001fecd5 = t374;
    *(uint8_t*)0x7fff001fecd4 = t375;
    *(uint8_t*)0x7fff001fecd3 = t376;
    *(uint8_t*)0x7fff001fecd2 = t377;
    *(uint8_t*)0x7fff001fecd1 = t378;
    *(uint64_t*)0x7fff001fecd0 = v5358;

    // 0x180b4c26c: mov dword ptr [rdx + r13], ecx
    *(uint32_t*)0x7fff001fecd0 = 0x4d1ee7b7;

    // 0x180b4c2b5: mov qword ptr [rdx + r13], rsi
    *(uint8_t*)0x7fff001fecd7 = 0x3d;
    *(uint8_t*)0x7fff001fecd6 = 0xcc;
    *(uint8_t*)0x7fff001fecd5 = 0x9d;
    *(uint8_t*)0x7fff001fecd4 = 0xd4;
    *(uint8_t*)0x7fff001fecd3 = 0x71;
    *(uint8_t*)0x7fff001fecd2 = 0xa0;
    *(uint8_t*)0x7fff001fecd1 = 0xf9;
    *(uint64_t*)0x7fff001fecd0 = v5504;

    // 0x180b4c2cc: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0xc1;
    *(uint8_t*)0x7fff001fee06 = 0xd7;
    *(uint8_t*)0x7fff001fee05 = 0xcc;
    *(uint8_t*)0x7fff001fee04 = 0x69;
    *(uint8_t*)0x7fff001fee03 = 0x48;
    *(uint8_t*)0x7fff001fee02 = 0x94;
    *(uint8_t*)0x7fff001fee01 = 0xc2;
    *(uint64_t*)0x7fff001fee00 = v5538;

    // 0x180b4c311: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0xff;
    *(uint8_t*)0x7fff001fedfe = 0xff;
    *(uint8_t*)0x7fff001fedfd = 0x80;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0xff;
    *(uint8_t*)0x7fff001fedfa = 0xe0;
    *(uint8_t*)0x7fff001fedf9 = 0xe;
    *(uint64_t*)0x7fff001fedf8 = v5619;

    // 0x180b4c315: add qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t379;
    *(uint8_t*)0x7fff001fee26 = t380;
    *(uint8_t*)0x7fff001fee25 = t381;
    *(uint8_t*)0x7fff001fee24 = t382;
    *(uint8_t*)0x7fff001fee23 = t383;
    *(uint8_t*)0x7fff001fee22 = t384;
    *(uint8_t*)0x7fff001fee21 = t385;
    *(uint64_t*)0x7fff001fee20 = t386;

    // 0x180b4c337: and ecx, eax
    *(bytes<0>*)<sym> = t387;

    // 0x180b4c339: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t388;
    *(uint8_t*)0x7fff001fedc6 = t389;
    *(uint8_t*)0x7fff001fedc5 = t390;
    *(uint8_t*)0x7fff001fedc4 = t391;
    *(uint8_t*)0x7fff001fedc3 = t392;
    *(uint8_t*)0x7fff001fedc2 = t393;
    *(uint8_t*)0x7fff001fedc1 = t394;
    *(uint64_t*)0x7fff001fedc0 = v5686;

    // 0x180b4c38d: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t395;
    *(uint8_t*)0x7fff001fedee = t396;
    *(uint8_t*)0x7fff001feded = t397;
    *(uint8_t*)0x7fff001fedec = t398;
    *(uint8_t*)0x7fff001fedeb = t399;
    *(uint8_t*)0x7fff001fedea = t400;
    *(uint8_t*)0x7fff001fede9 = t401;
    *(uint64_t*)0x7fff001fede8 = v5773;

    // 0x180b4c3b6: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xfe6ad4a6b873b81;

    // 0x180b4c488: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6070;

    // 0x180b4c4c1: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t402;
    *(uint8_t*)0x7fff001fedde = t403;
    *(uint8_t*)0x7fff001feddd = t404;
    *(uint8_t*)0x7fff001feddc = t405;
    *(uint8_t*)0x7fff001feddb = t406;
    *(uint8_t*)0x7fff001fedda = t407;
    *(uint8_t*)0x7fff001fedd9 = t408;
    *(uint64_t*)0x7fff001fedd8 = v6139;

    // 0x180b4c4ed: mov qword ptr [r14], rdx
    *(uint8_t*)0x7fff001fee47 = t409;
    *(uint8_t*)0x7fff001fee46 = t410;
    *(uint8_t*)0x7fff001fee45 = t411;
    *(uint8_t*)0x7fff001fee44 = t412;
    *(uint8_t*)0x7fff001fee43 = t413;
    *(uint8_t*)0x7fff001fee42 = t414;
    *(uint8_t*)0x7fff001fee41 = t415;
    *(uint64_t*)0x7fff001fee40 = v6147;

    // 0x180b4c4f0: mov qword ptr [r14 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t416;
    *(uint8_t*)0x7fff001fee7e = t417;
    *(uint8_t*)0x7fff001fee7d = t418;
    *(uint8_t*)0x7fff001fee7c = t419;
    *(uint8_t*)0x7fff001fee7b = t420;
    *(uint8_t*)0x7fff001fee7a = t421;
    *(uint8_t*)0x7fff001fee79 = t422;
    *(uint64_t*)0x7fff001fee78 = v6198;

    // 0x180b4c541: mov qword ptr [r14 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x7f;
    *(uint8_t*)0x7fff001feebc = 0xff;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x1f;
    *(uint8_t*)0x7fff001feeb9 = 0xf1;
    *(uint64_t*)0x7fff001feeb8 = v6322;

    // 0x180b4c581: mov qword ptr [r14 + 0x80], r10
    *(uint8_t*)0x7fff001feec7 = t423;
    *(uint8_t*)0x7fff001feec6 = t424;
    *(uint8_t*)0x7fff001feec5 = t425;
    *(uint8_t*)0x7fff001feec4 = t426;
    *(uint8_t*)0x7fff001feec3 = t427;
    *(uint8_t*)0x7fff001feec2 = t428;
    *(uint8_t*)0x7fff001feec1 = t429;
    *(uint64_t*)0x7fff001feec0 = v6409;

    // 0x180b4c5a0: mov qword ptr [r14 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v6444;

    // 0x180b4c5b2: mov qword ptr [r14 + 0xa0], rdi
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x7f;
    *(uint8_t*)0x7fff001feee4 = 0xff;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x1f;
    *(uint8_t*)0x7fff001feee1 = 0xf1;
    *(uint64_t*)0x7fff001feee0 = v6474;

    // 0x180b4c5ca: mov qword ptr [r14 + 0xc8], r12
    *(uint8_t*)0x7fff001fef0f = t430;
    *(uint8_t*)0x7fff001fef0e = t431;
    *(uint8_t*)0x7fff001fef0d = t432;
    *(uint8_t*)0x7fff001fef0c = t433;
    *(uint8_t*)0x7fff001fef0b = t434;
    *(uint8_t*)0x7fff001fef0a = t435;
    *(uint8_t*)0x7fff001fef09 = t436;
    *(uint64_t*)0x7fff001fef08 = v6507;

    // 0x180b4c66b: mov qword ptr [r14 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6635;

    // 0x180b4c6a5: mov qword ptr [r14 + 0x178], rcx
    *(uint8_t*)0x7fff001fefbf = t437;
    *(uint8_t*)0x7fff001fefbe = t438;
    *(uint8_t*)0x7fff001fefbd = t439;
    *(uint8_t*)0x7fff001fefbc = t440;
    *(uint8_t*)0x7fff001fefbb = t441;
    *(uint8_t*)0x7fff001fefba = t442;
    *(uint8_t*)0x7fff001fefb9 = t443;
    *(uint64_t*)0x7fff001fefb8 = v6745;

    // 0x180b4c6ac: mov qword ptr [r14 + 0x188], rax
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v6737;

    // 0x180b4c6b3: mov qword ptr [r14 + 0x180], rdx
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v6729;

    // 0x180b4c6d2: mov qword ptr [r14 + 0x190], rcx
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v6796;

    // 0x180b4c766: mov qword ptr [r14 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t444;
    *(uint8_t*)0x7fff001fefde = t445;
    *(uint8_t*)0x7fff001fefdd = t446;
    *(uint8_t*)0x7fff001fefdc = t447;
    *(uint8_t*)0x7fff001fefdb = t448;
    *(uint8_t*)0x7fff001fefda = t449;
    *(uint8_t*)0x7fff001fefd9 = t450;
    *(uint64_t*)0x7fff001fefd8 = v6948;

    // 0x180b4c79d: mov qword ptr [r14 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t451;
    *(uint8_t*)0x7fff001fefe6 = t452;
    *(uint8_t*)0x7fff001fefe5 = t453;
    *(uint8_t*)0x7fff001fefe4 = t454;
    *(uint8_t*)0x7fff001fefe3 = t455;
    *(uint8_t*)0x7fff001fefe2 = t456;
    *(uint8_t*)0x7fff001fefe1 = t457;
    *(uint64_t*)0x7fff001fefe0 = v7003;

    // 0x1803df08e: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xf0;
    *(uint64_t*)0x7fff001fee38 = 0x1803df093;

    // 0x1803df09b: call 0x180014908
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xf0;
    *(uint64_t*)0x7fff001feff8 = 0x1803df0a0;

    // 0x180014908: push r14
    *(uint8_t*)0x7fff001feff7 = t458;
    *(uint8_t*)0x7fff001feff6 = t459;
    *(uint8_t*)0x7fff001feff5 = t460;
    *(uint8_t*)0x7fff001feff4 = t461;
    *(uint8_t*)0x7fff001feff3 = t462;
    *(uint8_t*)0x7fff001feff2 = t463;
    *(uint8_t*)0x7fff001feff1 = t464;
    *(uint64_t*)0x7fff001feff0 = v7260;

    // 0x18001490a: push rsi
    *(uint8_t*)0x7fff001fefef = t465;
    *(uint8_t*)0x7fff001fefee = t466;
    *(uint8_t*)0x7fff001fefed = t467;
    *(uint8_t*)0x7fff001fefec = t468;
    *(uint8_t*)0x7fff001fefeb = t469;
    *(uint8_t*)0x7fff001fefea = t470;
    *(uint8_t*)0x7fff001fefe9 = t471;
    *(uint64_t*)0x7fff001fefe8 = v7276;

    // 0x18001490b: push rdi
    *(uint8_t*)0x7fff001fefe7 = t472;
    *(uint8_t*)0x7fff001fefe6 = t473;
    *(uint8_t*)0x7fff001fefe5 = t474;
    *(uint8_t*)0x7fff001fefe4 = t475;
    *(uint8_t*)0x7fff001fefe3 = t476;
    *(uint8_t*)0x7fff001fefe2 = t477;
    *(uint8_t*)0x7fff001fefe1 = t478;
    *(uint64_t*)0x7fff001fefe0 = v7234;

    // 0x18001490c: push rbx
    *(uint8_t*)0x7fff001fefdf = t479;
    *(uint8_t*)0x7fff001fefde = t480;
    *(uint8_t*)0x7fff001fefdd = t481;
    *(uint8_t*)0x7fff001fefdc = t482;
    *(uint8_t*)0x7fff001fefdb = t483;
    *(uint8_t*)0x7fff001fefda = t484;
    *(uint8_t*)0x7fff001fefd9 = t485;
    *(uint64_t*)0x7fff001fefd8 = v7268;

    // 0x18001497e: call r8
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x1;
    *(uint8_t*)0x7fff001fefa9 = 0x49;
    *(uint64_t*)0x7fff001fefa8 = 0x180014981;

    // 0x3bec1ad7e6e875c2: add byte ptr [rax], al
    *(uint8_t*)0x3d5a5425aeab7f5e = t486;
    *(uint8_t*)0x3d5a5425aeab7f5e = t486;

    // 0x3bec1ad7e6e875c4: add byte ptr [rax], al
    *(uint8_t*)0x3d5a5425aeab7f5e = t487;
    *(uint8_t*)0x3d5a5425aeab7f5e = t487;

    // 0x3bec1ad7e6e875c6: add byte ptr [rax], al
    *(uint8_t*)0x3d5a5425aeab7f5e = t488;
    *(uint8_t*)0x3d5a5425aeab7f5e = t488;

    // 0x3bec1ad7e6e875c8: add byte ptr [rax], al
    *(uint8_t*)0x3d5a5425aeab7f5e = t489;
    *(uint8_t*)0x3d5a5425aeab7f5e = t489;

    // 0x3bec1ad7e6e875ca: add byte ptr [rax], al
    *(uint8_t*)0x3d5a5425aeab7f5e = t490;
    *(uint8_t*)0x3d5a5425aeab7f5e = t490;

    // 0x3bec1ad7e6e875cc: add byte ptr [rax], al
    *(uint8_t*)0x3d5a5425aeab7f5e = t491;
    *(uint8_t*)0x3d5a5425aeab7f5e = t491;

    // 0x3bec1ad7e6e875ce: add byte ptr [rax], al
    *(uint8_t*)0x3d5a5425aeab7f5e = t492;
    *(uint8_t*)0x3d5a5425aeab7f5e = t492;

    // 0x3bec1ad7e6e875d0: add byte ptr [rax], al
    *(uint8_t*)0x3d5a5425aeab7f5e = t493;
    *(uint8_t*)0x3d5a5425aeab7f5e = t493;

    // 0x3bec1ad7e6e875d2: add byte ptr [rax], al
    *(uint8_t*)0x3d5a5425aeab7f5e = t494;
    *(uint8_t*)0x3d5a5425aeab7f5e = t494;

    // 0x3bec1ad7e6e875d4: add byte ptr [rax], al
    *(uint8_t*)0x3d5a5425aeab7f5e = t495;
    *(uint8_t*)0x3d5a5425aeab7f5e = t495;

    // 0x3bec1ad7e6e875d6: add byte ptr [rax], al
    *(uint8_t*)0x3d5a5425aeab7f5e = t496;
    *(uint8_t*)0x3d5a5425aeab7f5e = t496;

    // 0x3bec1ad7e6e875d8: add byte ptr [rax], al
    *(uint8_t*)0x3d5a5425aeab7f5e = t497;
    *(uint8_t*)0x3d5a5425aeab7f5e = t497;

    // 0x3bec1ad7e6e875da: add byte ptr [rax], al
    *(uint8_t*)0x3d5a5425aeab7f5e = t498;
    *(uint8_t*)0x3d5a5425aeab7f5e = t498;

    // 0x3bec1ad7e6e875dc: add byte ptr [rax], al
    *(uint8_t*)0x3d5a5425aeab7f5e = t499;
    *(uint8_t*)0x3d5a5425aeab7f5e = t499;

    // 0x3bec1ad7e6e875de: add byte ptr [rax], al
    *(uint8_t*)0x3d5a5425aeab7f5e = t500;
    *(uint8_t*)0x3d5a5425aeab7f5e = t500;

    // 0x3bec1ad7e6e875e0: add byte ptr [rax], al
    *(uint8_t*)0x3d5a5425aeab7f5e = t501;
    *(uint8_t*)0x3d5a5425aeab7f5e = t501;

    // 0x3bec1ad7e6e875e2: add byte ptr [rax], al
    *(uint8_t*)0x3d5a5425aeab7f5e = t502;
    *(uint8_t*)0x3d5a5425aeab7f5e = t502;

    // 0x3bec1ad7e6e875e4: add byte ptr [rax], al
    *(uint8_t*)0x3d5a5425aeab7f5e = t503;
    *(uint8_t*)0x3d5a5425aeab7f5e = t503;

    // 0x3bec1ad7e6e875e6: add byte ptr [rax], al
    *(uint8_t*)0x3d5a5425aeab7f5e = t504;
    *(uint8_t*)0x3d5a5425aeab7f5e = t504;

    // 0x3bec1ad7e6e875e8: add byte ptr [rax], al
    *(uint8_t*)0x3d5a5425aeab7f5e = t505;
    *(uint8_t*)0x3d5a5425aeab7f5e = t505;

    // 0x3bec1ad7e6e875ea: add byte ptr [rax], al
    *(uint8_t*)0x3d5a5425aeab7f5e = t506;
    *(uint8_t*)0x3d5a5425aeab7f5e = t506;

    // 0x3bec1ad7e6e875ec: add byte ptr [rax], al
    *(uint8_t*)0x3d5a5425aeab7f5e = t507;
    *(uint8_t*)0x3d5a5425aeab7f5e = t507;

    // 0x3bec1ad7e6e875ee: add byte ptr [rax], al
    *(uint8_t*)0x3d5a5425aeab7f5e = t508;
    *(uint8_t*)0x3d5a5425aeab7f5e = t508;

    // 0x3bec1ad7e6e875f0: add byte ptr [rax], al
    *(uint8_t*)0x3d5a5425aeab7f5e = t509;
    *(uint8_t*)0x3d5a5425aeab7f5e = t509;

    // 0x3bec1ad7e6e875f2: add byte ptr [rax], al
    *(uint8_t*)0x3d5a5425aeab7f5e = t510;
    *(uint8_t*)0x3d5a5425aeab7f5e = t510;

    // 0x3bec1ad7e6e875f4: add byte ptr [rax], al
    *(uint8_t*)0x3d5a5425aeab7f5e = t511;
    *(uint8_t*)0x3d5a5425aeab7f5e = t511;

    // 0x3bec1ad7e6e875f6: add byte ptr [rax], al
    *(uint8_t*)0x3d5a5425aeab7f5e = t512;
    *(uint8_t*)0x3d5a5425aeab7f5e = t512;

    // 0x3bec1ad7e6e875f8: add byte ptr [rax], al
    *(uint8_t*)0x3d5a5425aeab7f5e = t513;
    *(uint8_t*)0x3d5a5425aeab7f5e = t513;

    // 0x3bec1ad7e6e875fa: add byte ptr [rax], al
    *(uint8_t*)0x3d5a5425aeab7f5e = t514;
    *(uint8_t*)0x3d5a5425aeab7f5e = t514;

    // 0x3bec1ad7e6e875fc: add byte ptr [rax], al
    *(uint8_t*)0x3d5a5425aeab7f5e = t515;
    *(uint8_t*)0x3d5a5425aeab7f5e = t515;

    // 0x3bec1ad7e6e875fe: add byte ptr [rax], al
    *(uint8_t*)0x3d5a5425aeab7f5e = t516;
    *(uint8_t*)0x3d5a5425aeab7f5e = t516;

    // 0x3bec1ad7e6e87600: add byte ptr [rax], al
    *(uint8_t*)0x3d5a5425aeab7f5e = t517;
    *(uint8_t*)0x3d5a5425aeab7f5e = t517;

    // 0x3bec1ad7e6e87602: add byte ptr [rax], al
    *(uint8_t*)0x3d5a5425aeab7f5e = t518;
    *(uint8_t*)0x3d5a5425aeab7f5e = t518;

    // 0x3bec1ad7e6e87604: add byte ptr [rax], al
    *(uint8_t*)0x3d5a5425aeab7f5e = t519;
    *(uint8_t*)0x3d5a5425aeab7f5e = t519;

    // 0x3bec1ad7e6e87606: add byte ptr [rax], al
    *(uint8_t*)0x3d5a5425aeab7f5e = t520;
    *(uint8_t*)0x3d5a5425aeab7f5e = t520;

    // 0x3bec1ad7e6e87608: add byte ptr [rax], al
    *(uint8_t*)0x3d5a5425aeab7f5e = t521;
    *(uint8_t*)0x3d5a5425aeab7f5e = t521;

    // 0x3bec1ad7e6e8760a: add byte ptr [rax], al
    *(uint8_t*)0x3d5a5425aeab7f5e = t522;
    *(uint8_t*)0x3d5a5425aeab7f5e = t522;

    // 0x3bec1ad7e6e8760c: add byte ptr [rax], al
    *(uint8_t*)0x3d5a5425aeab7f5e = t523;
    *(uint8_t*)0x3d5a5425aeab7f5e = t523;

    // 0x3bec1ad7e6e8760e: add byte ptr [rax], al
    *(uint8_t*)0x3d5a5425aeab7f5e = t524;
    *(uint8_t*)0x3d5a5425aeab7f5e = t524;

    // 0x3bec1ad7e6e87610: add byte ptr [rax], al
    *(uint8_t*)0x3d5a5425aeab7f5e = t525;
    *(uint8_t*)0x3d5a5425aeab7f5e = t525;

    // 0x3bec1ad7e6e87612: add byte ptr [rax], al
    *(uint8_t*)0x3d5a5425aeab7f5e = t526;
    *(uint8_t*)0x3d5a5425aeab7f5e = t526;

    // 0x3bec1ad7e6e87614: add byte ptr [rax], al
    *(uint8_t*)0x3d5a5425aeab7f5e = t527;
    *(uint8_t*)0x3d5a5425aeab7f5e = t527;

    // 0x3bec1ad7e6e87616: add byte ptr [rax], al
    *(uint8_t*)0x3d5a5425aeab7f5e = t528;
    *(uint8_t*)0x3d5a5425aeab7f5e = t528;
```
