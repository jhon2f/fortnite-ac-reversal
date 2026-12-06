# Devirtualized pseudocode — chain driver_1403cd7e8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403cd7e8` |
| seed | `0x52d622762f72bc90` |
| insns_emulated | `4000` |
| expected_insns | `1365` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xcdd337c23154ca46` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1249 |
| raw mem_writes | 6634 |
| stmts after lifting | 7883 |
| constant-only writes before fold | 6855 |
| constant-only writes after fold  | 6855 |
| byte-stores coalesced | 163 |
| stmts killed by DCE | 6154 |
| CSE duplicate RHS avoided | 12 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.20 |

## Final register state (meta.final_regs)

```
   rax = 0xcdd337c23154b62c
   rcx = 0x10
   rdx = 0x7fff001ffe50
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xcdd337c23154ca48
```

## CSE common sub-expressions

```
    t1 = (v3362 ^ v3360)
    t2 = (v3364 * v3360)
    t3 = (v3375 >> 0x3c)
    t4 = (v3384 >> 0x20)
    t5 = (v3386 >> (zext<64>(extract<7:0>(v3377)) & 0x3f))
    t6 = (v3393 ^ v3371)
    t7 = (v3418 * v3360)
    t8 = (v3431 ^ v3429)
    t9 = (v3433 * v3429)
   t10 = (v3444 >> 0x3c)
   t11 = (v3453 >> 0x20)
   t12 = (v3455 >> (zext<64>(extract<7:0>(v3446)) & 0x3f))
   t13 = (v3462 ^ v3440)
   t14 = (v3469 * v3429)
   t15 = (v3476 ^ v3425)
   t16 = (v3511 ^ v3504)
   t17 = concat(extract<63:8>(v2055), ((v3518 == 1) ? 0x1 : 0x0))
   t18 = (v3539 ^ v3537)
   t19 = (v3552 * v3537)
   t20 = (v3563 >> 0x3c)
   t21 = (v3572 >> 0x20)
   t22 = (v3574 >> (zext<64>(extract<7:0>(v3565)) & 0x3f))
   t23 = (v3581 ^ v3559)
   t24 = (v3588 * v3537)
   t25 = (v3595 ^ v3425)
   t26 = (v3617 ^ v3599)
   t27 = concat(extract<63:8>(v2053), ((v3624 == 1) ? 0x1 : 0x0))
   t28 = (v3645 ^ v3643)
   t29 = (v3647 * v3643)
   t30 = (v3658 >> 0x3c)
   t31 = (v3667 >> 0x20)
   t32 = (v3669 >> (zext<64>(extract<7:0>(v3660)) & 0x3f))
   t33 = (v3676 ^ v3654)
   t34 = (v3683 * v3643)
   t35 = (v3690 ^ v3425)
   t36 = (v3701 ^ v3694)
   t37 = concat(extract<63:8>(v3358), ((v3708 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v3829)
   t39 = concat(extract<63:8>(v3830), (((v3624 == 1) ? 0x1 : 0x0) & ((v3518 == 1) ? 0x1 : 0x0)))
   t40 = concat(extract<63:8>(v3830), ((((v3624 == 1) ? 0x1 : 0x0) & ((v3518 == 1) ? 0x1 : 0x0)) & ((v3708 == 1) ? 0x1 : 0x0)))
   t41 = zext<?>(v3847)
   t42 = zext<?>(v3850)
   t43 = concat(extract<63:8>(v2403), 0x0)
   t44 = concat(extract<63:8>(v3425), 0x0)
   t45 = (v4428 * v4458)
   t46 = concat(0x0, ((v3708 == 1) ? 0x1 : 0x0))
   t47 = concat(0x0, (((v3708 == 1) ? 0x1 : 0x0) & ((v3624 == 1) ? 0x1 : 0x0)))
   t48 = concat(0x0, ((((v3708 == 1) ? 0x1 : 0x0) & ((v3624 == 1) ? 0x1 : 0x0)) & ((v3518 == 1) ? 0x1 : 0x0)))
   t49 = zext<?>(v4606)
   t50 = zext<?>(v4609)
   t51 = (v4582 | v4610)
   t52 = (v4674 * v4667)
   t53 = (v4682 * v4680)
   t54 = extract<127:64>((zext<?>(v4682) * 0xb9fa58e218f39ce0))
   t55 = (v4691 + v4676)
   t56 = (v4701 * v4667)
   t57 = (v4709 * v4707)
   t58 = extract<127:64>((zext<?>(v4709) * 0x21775c40bb79b9d8))
   t59 = (v4712 + v4703)
   t60 = (v4724 + v4478)
   t61 = (v4711 + v4745)
   t62 = ((v4768 + v4716) + zext<?>(v4749))
   t63 = (v4789 + v4689)
   t64 = ((v4812 + v4693) + zext<?>(v4793))
   t65 = (v4952 | v3851)
   t66 = (v4973 * v4966)
   t67 = (v4979 + v4975)
   t68 = (v4981 * v2050)
   t69 = -(v5069)
   t70 = (v5101 + v5298)
   t71 = (v7860 ^ v7858)
   t72 = (v7862 * v7858)
   t73 = (v7873 >> 0x3c)
   t74 = (v7882 >> 0x20)
   t75 = (v7884 >> (zext<64>(extract<7:0>(v7875)) & 0x3f))
   t76 = (v7891 ^ v7869)
   t77 = (v7898 * v7858)
   t78 = (v7905 ^ v3425)
   t79 = (v7916 - v7959)
   t80 = (v7975 + v7967)
   t81 = (v7977 * v8023)
   t82 = (v8025 + v7959)
   t83 = (v8055 - v8029)
   t84 = (v8048 - v8029)
   t85 = (v8071 - v8067)
   t86 = (v8087 + v8079)
   t87 = (v8163 + v8029)
   t88 = (v8173 - v8029)
   t89 = (v8175 - v8067)
   t90 = (v8199 - v8165)
   t91 = (v8191 - v8211)
   t92 = (v8223 + v8215)
   t93 = (v8165 + v5004)
   t94 = (v8233 + v8211)
   t95 = (v8249 + v8241)
   t96 = (v8290 * v4428)
   t97 = (v8304 | v7953)
   t98 = (v8330 + v8337)
   t99 = (v8337 + v8347)
  t100 = (v8349 * v8315)
  t101 = (v8296 + v8357)
  t102 = (v8369 - v8357)
  t103 = (v8339 - v8357)
  t104 = (v8379 - v8409)
  t105 = (v8421 + v8413)
  t106 = (v8361 + v8409)
  t107 = (v8431 + v8449)
  t108 = -(v8449)
  t109 = -(v8538)
  t110 = (v8671 + v8661)
  t111 = (v8661 + v8646)
  t112 = (v8550 + v8691)
  t113 = (v8683 - v8691)
  t114 = -(v8691)
  t115 = (v8703 * v8719)
  t116 = (v8695 + v8721)
  t117 = (v8711 - v8721)
  t118 = (v8763 + v8725)
  t119 = (v8810 | v8719)
  t120 = (v8828 * v4428)
  t121 = (v8835 * v8819)
  t122 = (v8839 + v8292)
  t123 = concat(extract<63:8>(v8819), 0x0)
  t124 = concat(extract<63:8>(v8819), 0x20)
  t125 = (v8913 | v3513)
  t126 = (v8915 | v3703)
  t127 = concat(0x0, ((v8946 == 0) ? 0x1 : 0x0))
  t128 = concat(0x0, (((v8946 == 0) ? 0x1 : 0x0) & 0x20))
  t129 = zext<?>(v9087)
  t130 = (v9088 | v9090)
  t131 = (v9092 * v8924)
  t132 = (v9126 - v9130)
  t133 = (v9140 + v9132)
  t134 = (v9124 - v9130)
  t135 = (v9167 + v6898)
  t136 = (v9175 - v9185)
  t137 = (v9197 + v9189)
  t138 = (v9199 * v9207)
  t139 = (v9209 + v9185)
  t140 = (v9221 + v9213)
  t141 = -(v9213)
  t142 = (v9239 + v9223)
  t143 = (v9278 * v9276)
  t144 = (v9159 + v9284)
  t145 = (v9284 - v9280)
  t146 = (v9294 + v7774)
  t147 = (v9286 - v9280)
  t148 = (v9280 + v9310)
  t149 = (v9314 - v9310)
  t150 = (v9338 + v9330)
  t151 = (v9268 + v9322)
  t152 = (v9356 - v9322)
  t153 = (v9348 + v9368)
  t154 = (v9358 - v9368)
  t155 = (v9437 - v9429)
  t156 = (v9447 + v9439)
  t157 = (v9449 * v9207)
  t158 = (v9465 - v9457)
  t159 = (v9487 - v9457)
  t160 = (v9495 - v9483)
  t161 = (v9511 + v9503)
  t162 = (v9521 + v9457)
  t163 = (v9529 + v9483)
  t164 = (v9545 + v9537)
  t165 = (v9616 * v9461)
  t166 = (v9606 - v9624)
  t167 = (v9636 + v9628)
  t168 = (v9628 - v9646)
  t169 = (v9658 + v9650)
  t170 = (v9680 + v9672)
  t171 = (v9672 - v9690)
  t172 = (v9702 + v9694)
  t173 = (v9724 + v9624)
  t174 = (v9732 + v9646)
  t175 = (v9748 + v9690)
  t176 = (v9772 + v9764)
  t177 = (v9774 + v8265)
  t178 = extract<63:56>(v2048)
  t179 = extract<55:48>(v2048)
  t180 = extract<47:40>(v2048)
  t181 = extract<39:32>(v2048)
  t182 = extract<31:24>(v2048)
  t183 = extract<23:16>(v2048)
  t184 = extract<15:8>(v2048)
  t185 = extract<63:56>(v2050)
  t186 = extract<55:48>(v2050)
  t187 = extract<47:40>(v2050)
  t188 = extract<39:32>(v2050)
  t189 = extract<31:24>(v2050)
  t190 = extract<23:16>(v2050)
  t191 = extract<15:8>(v2050)
  t192 = extract<63:56>(v2054)
  t193 = extract<55:48>(v2054)
  t194 = extract<47:40>(v2054)
  t195 = extract<39:32>(v2054)
  t196 = extract<31:24>(v2054)
  t197 = extract<23:16>(v2054)
  t198 = extract<15:8>(v2054)
  t199 = extract<63:56>(v2058)
  t200 = extract<55:48>(v2058)
  t201 = extract<47:40>(v2058)
  t202 = extract<39:32>(v2058)
  t203 = extract<31:24>(v2058)
  t204 = extract<23:16>(v2058)
  t205 = extract<15:8>(v2058)
  t206 = extract<63:56>(v2056)
  t207 = extract<55:48>(v2056)
  t208 = extract<47:40>(v2056)
  t209 = extract<39:32>(v2056)
  t210 = extract<31:24>(v2056)
  t211 = extract<23:16>(v2056)
  t212 = extract<15:8>(v2056)
  t213 = extract<63:56>(v2051)
  t214 = extract<55:48>(v2051)
  t215 = extract<47:40>(v2051)
  t216 = extract<39:32>(v2051)
  t217 = extract<31:24>(v2051)
  t218 = extract<23:16>(v2051)
  t219 = extract<15:8>(v2051)
  t220 = extract<63:56>(v2053)
  t221 = extract<55:48>(v2053)
  t222 = extract<47:40>(v2053)
  t223 = extract<39:32>(v2053)
  t224 = extract<31:24>(v2053)
  t225 = extract<23:16>(v2053)
  t226 = extract<15:8>(v2053)
  t227 = extract<63:56>(v2055)
  t228 = extract<55:48>(v2055)
  t229 = extract<47:40>(v2055)
  t230 = extract<39:32>(v2055)
  t231 = extract<31:24>(v2055)
  t232 = extract<23:16>(v2055)
  t233 = extract<15:8>(v2055)
  t234 = extract<63:56>(v2057)
  t235 = extract<55:48>(v2057)
  t236 = extract<47:40>(v2057)
  t237 = extract<39:32>(v2057)
  t238 = extract<31:24>(v2057)
  t239 = extract<23:16>(v2057)
  t240 = extract<15:8>(v2057)
  t241 = extract<63:56>(v2403)
  t242 = extract<55:48>(v2403)
  t243 = extract<47:40>(v2403)
  t244 = extract<39:32>(v2403)
  t245 = extract<31:24>(v2403)
  t246 = extract<23:16>(v2403)
  t247 = extract<15:8>(v2403)
  t248 = extract<63:56>(v2059)
  t249 = extract<55:48>(v2059)
  t250 = extract<47:40>(v2059)
  t251 = extract<39:32>(v2059)
  t252 = extract<31:24>(v2059)
  t253 = extract<23:16>(v2059)
  t254 = extract<15:8>(v2059)
  t255 = extract<63:56>(v2049)
  t256 = extract<55:48>(v2049)
  t257 = extract<47:40>(v2049)
  t258 = extract<39:32>(v2049)
  t259 = extract<31:24>(v2049)
  t260 = extract<23:16>(v2049)
  t261 = extract<15:8>(v2049)
  t262 = extract<63:56>(v3513)
  t263 = extract<55:48>(v3513)
  t264 = extract<47:40>(v3513)
  t265 = extract<39:32>(v3513)
  t266 = extract<31:24>(v3513)
  t267 = extract<23:16>(v3513)
  t268 = extract<15:8>(v3513)
  t269 = extract<63:56>(v3358)
  t270 = extract<55:48>(v3358)
  t271 = extract<47:40>(v3358)
  t272 = extract<39:32>(v3358)
  t273 = extract<31:24>(v3358)
  t274 = extract<23:16>(v3358)
  t275 = extract<15:8>(v3358)
  t276 = extract<63:56>(v3425)
  t277 = extract<55:48>(v3425)
  t278 = extract<47:40>(v3425)
  t279 = extract<39:32>(v3425)
  t280 = extract<31:24>(v3425)
  t281 = extract<23:16>(v3425)
  t282 = extract<15:8>(v3425)
  t283 = extract<63:56>(v3619)
  t284 = extract<55:48>(v3619)
  t285 = extract<47:40>(v3619)
  t286 = extract<39:32>(v3619)
  t287 = extract<31:24>(v3619)
  t288 = extract<23:16>(v3619)
  t289 = extract<15:8>(v3619)
  t290 = extract<63:56>(v3703)
  t291 = extract<55:48>(v3703)
  t292 = extract<47:40>(v3703)
  t293 = extract<39:32>(v3703)
  t294 = extract<31:24>(v3703)
  t295 = extract<23:16>(v3703)
  t296 = extract<15:8>(v3703)
  t297 = extract<31:0>(v3637)
  t298 = ((((v3624 == 1) ? 0x1 : 0x0) & ((v3518 == 1) ? 0x1 : 0x0)) & ((v3708 == 1) ? 0x1 : 0x0))
  t299 = zext<?>(v3846)
  t300 = (v3847 & 0x1)
  t301 = extract<63:56>(v3851)
  t302 = extract<55:48>(v3851)
  t303 = extract<47:40>(v3851)
  t304 = extract<39:32>(v3851)
  t305 = extract<31:24>(v3850)
  t306 = extract<23:16>(v3850)
  t307 = extract<15:8>(v3850)
  t308 = extract<63:56>(v4428)
  t309 = extract<55:48>(v4428)
  t310 = extract<47:40>(v4428)
  t311 = extract<39:32>(v4428)
  t312 = extract<31:24>(v4428)
  t313 = extract<23:16>(v4428)
  t314 = extract<15:8>(v4428)
  t315 = extract<63:56>(v4470)
  t316 = extract<55:48>(v4470)
  t317 = extract<47:40>(v4470)
  t318 = extract<39:32>(v4470)
  t319 = extract<31:24>(v4470)
  t320 = extract<23:16>(v4470)
  t321 = extract<15:8>(v4470)
  t322 = ((((v3708 == 1) ? 0x1 : 0x0) & ((v3624 == 1) ? 0x1 : 0x0)) & ((v3518 == 1) ? 0x1 : 0x0))
  t323 = zext<?>(v4605)
  t324 = (v4606 & 0x1)
  t325 = extract<63:56>(v4726)
  t326 = extract<55:48>(v4726)
  t327 = extract<47:40>(v4726)
  t328 = extract<39:32>(v4726)
  t329 = extract<31:24>(v4726)
  t330 = extract<23:16>(v4726)
  t331 = extract<15:8>(v4726)
  t332 = extract<63:56>(v4747)
  t333 = extract<55:48>(v4747)
  t334 = extract<47:40>(v4747)
  t335 = extract<39:32>(v4747)
  t336 = extract<31:24>(v4747)
  t337 = extract<23:16>(v4747)
  t338 = extract<15:8>(v4747)
  t339 = extract<63:56>(v4770)
  t340 = extract<55:48>(v4770)
  t341 = extract<47:40>(v4770)
  t342 = extract<39:32>(v4770)
  t343 = extract<31:24>(v4770)
  t344 = extract<23:16>(v4770)
  t345 = extract<15:8>(v4770)
  t346 = extract<63:56>(v4791)
  t347 = extract<55:48>(v4791)
  t348 = extract<47:40>(v4791)
  t349 = extract<39:32>(v4791)
  t350 = extract<31:24>(v4791)
  t351 = extract<23:16>(v4791)
  t352 = extract<15:8>(v4791)
  t353 = extract<63:56>(v4814)
  t354 = extract<55:48>(v4814)
  t355 = extract<47:40>(v4814)
  t356 = extract<39:32>(v4814)
  t357 = extract<31:24>(v4814)
  t358 = extract<23:16>(v4814)
  t359 = extract<15:8>(v4814)
  t360 = extract<63:56>(v4989)
  t361 = extract<55:48>(v4989)
  t362 = extract<47:40>(v4989)
  t363 = extract<39:32>(v4989)
  t364 = extract<31:24>(v4989)
  t365 = extract<23:16>(v4989)
  t366 = extract<15:8>(v4989)
  t367 = extract<63:56>(v5056)
  t368 = extract<55:48>(v5056)
  t369 = extract<47:40>(v5056)
  t370 = extract<39:32>(v5056)
  t371 = extract<31:24>(v5056)
  t372 = extract<23:16>(v5056)
  t373 = extract<15:8>(v5056)
  t374 = extract<63:56>(v5071)
  t375 = extract<55:48>(v5071)
  t376 = extract<47:40>(v5071)
  t377 = extract<39:32>(v5071)
  t378 = extract<31:24>(v5071)
  t379 = extract<23:16>(v5071)
  t380 = extract<15:8>(v5071)
  t381 = extract<63:56>(v5105)
  t382 = extract<55:48>(v5105)
  t383 = extract<47:40>(v5105)
  t384 = extract<39:32>(v5105)
  t385 = extract<31:24>(v5105)
  t386 = extract<23:16>(v5105)
  t387 = extract<15:8>(v5105)
  t388 = extract<63:56>(v5084)
  t389 = extract<55:48>(v5084)
  t390 = extract<47:40>(v5084)
  t391 = extract<39:32>(v5084)
  t392 = extract<31:24>(v5084)
  t393 = extract<23:16>(v5084)
  t394 = extract<15:8>(v5084)
  t395 = extract<63:56>(v5069)
  t396 = extract<55:48>(v5069)
  t397 = extract<47:40>(v5069)
  t398 = extract<39:32>(v5069)
  t399 = extract<31:24>(v5069)
  t400 = extract<23:16>(v5069)
  t401 = extract<15:8>(v5069)
  t402 = extract<63:56>(v5298)
  t403 = extract<55:48>(v5298)
  t404 = extract<47:40>(v5298)
  t405 = extract<39:32>(v5298)
  t406 = extract<31:24>(v5298)
  t407 = extract<23:16>(v5298)
  t408 = extract<15:8>(v5298)
  t409 = extract<63:56>(v5317)
  t410 = extract<55:48>(v5317)
  t411 = extract<47:40>(v5317)
  t412 = extract<39:32>(v5317)
  t413 = extract<31:24>(v5317)
  t414 = extract<23:16>(v5317)
  t415 = extract<15:8>(v5317)
  t416 = extract<63:56>(v7909)
  t417 = extract<55:48>(v7909)
  t418 = extract<47:40>(v7909)
  t419 = extract<39:32>(v7909)
  t420 = extract<31:24>(v7909)
  t421 = extract<23:16>(v7909)
  t422 = extract<15:8>(v7909)
  t423 = extract<63:56>(v8265)
  t424 = extract<55:48>(v8265)
  t425 = extract<47:40>(v8265)
  t426 = extract<39:32>(v8265)
  t427 = extract<31:24>(v8265)
  t428 = extract<23:16>(v8265)
  t429 = extract<15:8>(v8265)
  t430 = extract<63:56>(v8308)
  t431 = extract<55:48>(v8308)
  t432 = extract<47:40>(v8308)
  t433 = extract<39:32>(v8308)
  t434 = extract<31:24>(v8308)
  t435 = extract<23:16>(v8308)
  t436 = extract<15:8>(v8308)
  t437 = extract<63:56>(v8473)
  t438 = extract<55:48>(v8473)
  t439 = extract<47:40>(v8473)
  t440 = extract<39:32>(v8473)
  t441 = extract<31:24>(v8473)
  t442 = extract<23:16>(v8473)
  t443 = extract<15:8>(v8473)
  t444 = extract<63:56>(v8950)
  t445 = extract<55:48>(v8950)
  t446 = extract<47:40>(v8950)
  t447 = extract<39:32>(v8950)
  t448 = extract<31:24>(v8950)
  t449 = extract<23:16>(v8950)
  t450 = extract<15:8>(v8950)
  t451 = extract<63:56>(v8963)
  t452 = extract<55:48>(v8963)
  t453 = extract<47:40>(v8963)
  t454 = extract<39:32>(v8963)
  t455 = extract<31:24>(v8963)
  t456 = extract<23:16>(v8963)
  t457 = extract<15:8>(v8963)
  t458 = extract<63:56>(v9000)
  t459 = extract<55:48>(v9000)
  t460 = extract<47:40>(v9000)
  t461 = extract<39:32>(v9000)
  t462 = extract<31:24>(v9000)
  t463 = extract<23:16>(v9000)
  t464 = extract<15:8>(v9000)
  t465 = extract<63:56>(v8767)
  t466 = extract<55:48>(v8767)
  t467 = extract<47:40>(v8767)
  t468 = extract<39:32>(v8767)
  t469 = extract<31:24>(v8767)
  t470 = extract<23:16>(v8767)
  t471 = extract<15:8>(v8767)
  t472 = extract<63:56>(v8843)
  t473 = extract<55:48>(v8843)
  t474 = extract<47:40>(v8843)
  t475 = extract<39:32>(v8843)
  t476 = extract<31:24>(v8843)
  t477 = extract<23:16>(v8843)
  t478 = extract<15:8>(v8843)
  t479 = (((v8946 == 0) ? 0x1 : 0x0) & 0x20)
  t480 = zext<?>(v9086)
  t481 = extract<63:56>(v9103)
  t482 = extract<55:48>(v9103)
  t483 = extract<47:40>(v9103)
  t484 = extract<39:32>(v9103)
  t485 = extract<31:24>(v9103)
  t486 = extract<23:16>(v9103)
  t487 = extract<15:8>(v9103)
  t488 = extract<63:56>(v9243)
  t489 = extract<55:48>(v9243)
  t490 = extract<47:40>(v9243)
  t491 = extract<39:32>(v9243)
  t492 = extract<31:24>(v9243)
  t493 = extract<23:16>(v9243)
  t494 = extract<15:8>(v9243)
  t495 = extract<63:56>(v9394)
  t496 = extract<55:48>(v9394)
  t497 = extract<47:40>(v9394)
  t498 = extract<39:32>(v9394)
  t499 = extract<31:24>(v9394)
  t500 = extract<23:16>(v9394)
  t501 = extract<15:8>(v9394)
  t502 = extract<63:56>(v9559)
  t503 = extract<55:48>(v9559)
  t504 = extract<47:40>(v9559)
  t505 = extract<39:32>(v9559)
  t506 = extract<31:24>(v9559)
  t507 = extract<23:16>(v9559)
  t508 = extract<15:8>(v9559)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141ceae00: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1423cb8d3: mov rbp, rsp
    rbp = v2770;

    // 0x1423cb8dd: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x1423cb8e5: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x1423cb90f: mov rax, rsi
    rax = v2807;

    // 0x1423cb96f: imul rcx, rax
    rcx = v2849;

    // 0x1423cb9a0: mov rdx, r10
    rdx = v2906;

    // 0x1423cb9aa: mov rcx, rdx
    rcx = v3016;

    // 0x1423cb9b1: mov rsi, rdx
    rsi = v3016;

    // 0x1423cb9be: mov r8, rsi
    r8 = v3045;

    // 0x1423cb9cb: mov rsi, r10
    rsi = v2906;

    // 0x1423cb9d5: mov rcx, rsi
    rcx = v3065;

    // 0x1423cb9dc: mov rdi, rsi
    rdi = v3065;

    // 0x1423cba14: mov rsi, r10
    rsi = v2906;

    // 0x1423cba1e: mov rcx, rsi
    rcx = v3156;

    // 0x1423cba25: mov rdi, rsi
    rdi = v3156;

    // 0x1423cba68: mov rsi, r10
    rsi = v2906;

    // 0x1423cba72: mov rcx, rsi
    rcx = v3270;

    // 0x1423cba79: mov rdi, rsi
    rdi = v3270;

    // 0x1423cbaa9: mov rdi, rdx
    rdi = v3354;

    // 0x1423cbaac: mov r8, qword ptr [r12 + 0x50]
    r8 = v2054;

    // 0x1423cbabb: mov rsi, r8
    rsi = v3358;

    // 0x1423cbabe: xor rsi, rdx
    rsi = t1;

    // 0x1423cbac1: imul rsi, rdx
    rsi = t2;

    // 0x1423cbac5: mov rcx, rsi
    rcx = v3371;

    // 0x1423cbac8: shr rcx, 0x3c
    rcx = t3;

    // 0x1423cbacc: mov r9, rsi
    r9 = v3371;

    // 0x1423cbacf: shr r9, 0x20
    r9 = t4;

    // 0x1423cbad3: shr r9, cl
    r9 = t5;

    // 0x1423cbadc: xor r9, rsi
    r9 = t6;

    // 0x1423cbadf: imul r9, rdx
    r9 = t7;

    // 0x1423cbaed: mov rdx, r8
    rdx = v3358;

    // 0x1423cbaf0: xor rdx, rax
    rdx = t8;

    // 0x1423cbaf3: imul rdx, rax
    rdx = t9;

    // 0x1423cbaf7: mov rcx, rdx
    rcx = v3440;

    // 0x1423cbafa: shr rcx, 0x3c
    rcx = t10;

    // 0x1423cbafe: mov rsi, rdx
    rsi = v3440;

    // 0x1423cbb01: shr rsi, 0x20
    rsi = t11;

    // 0x1423cbb05: shr rsi, cl
    rsi = t12;

    // 0x1423cbb08: xor rsi, rdx
    rsi = t13;

    // 0x1423cbb0b: imul rsi, rax
    rsi = t14;

    // 0x1423cbb1c: xor rsi, r9
    rsi = t15;

    // 0x1423cbb29: xor rax, rsi
    rax = t16;

    // 0x1423cbb33: sete r15b
    r15 = t17;

    // 0x1423cbb45: mov rdx, r8
    rdx = v3358;

    // 0x1423cbb4f: xor rdx, rax
    rdx = t18;

    // 0x1423cbb52: imul rdx, rax
    rdx = t19;

    // 0x1423cbb56: mov rcx, rdx
    rcx = v3559;

    // 0x1423cbb59: shr rcx, 0x3c
    rcx = t20;

    // 0x1423cbb5d: mov rsi, rdx
    rsi = v3559;

    // 0x1423cbb60: shr rsi, 0x20
    rsi = t21;

    // 0x1423cbb64: shr rsi, cl
    rsi = t22;

    // 0x1423cbb67: xor rsi, rdx
    rsi = t23;

    // 0x1423cbb6a: imul rsi, rax
    rsi = t24;

    // 0x1423cbb6e: xor rsi, r9
    rsi = t25;

    // 0x1423cbb82: xor rax, rsi
    rax = t26;

    // 0x1423cbb8c: sete r13b
    r13 = t27;

    // 0x1423cbb9e: mov rdx, r8
    rdx = v3358;

    // 0x1423cbba1: xor rdx, rax
    rdx = t28;

    // 0x1423cbba4: imul rdx, rax
    rdx = t29;

    // 0x1423cbba8: mov rcx, rdx
    rcx = v3654;

    // 0x1423cbbab: shr rcx, 0x3c
    rcx = t30;

    // 0x1423cbbaf: mov rsi, rdx
    rsi = v3654;

    // 0x1423cbbb2: shr rsi, 0x20
    rsi = t31;

    // 0x1423cbbb6: shr rsi, cl
    rsi = t32;

    // 0x1423cbbb9: xor rsi, rdx
    rsi = t33;

    // 0x1423cbbbc: imul rsi, rax
    rsi = t34;

    // 0x1423cbbc0: xor rsi, r9
    rsi = t35;

    // 0x1423cbbcd: xor rax, rsi
    rax = t36;

    // 0x1423cbbd7: sete r8b
    r8 = t37;

    // 0x1423cbbec: mov rdi, r10
    rdi = v2906;

    // 0x1423cbbf6: mov rcx, rdi
    rcx = v3738;

    // 0x1423cbbfd: mov rax, rdi
    rax = v3738;

    // 0x1423cbc18: mov rdi, r10
    rdi = v2906;

    // 0x1423cbc22: mov rcx, rdi
    rcx = v3789;

    // 0x1423cbc29: mov rsi, rdi
    rsi = v3789;

    // 0x1423cbc3a: mov ecx, r13d
    rcx = t38;

    // 0x1423cbc3d: and cl, r15b
    rcx = t39;

    // 0x1423cbc40: and cl, r8b
    rcx = t40;

    // 0x1423cbc43: movzx ecx, cl
    rcx = t41;

    // 0x1423cbc46: and ecx, r11d
    rcx = t42;

    // 0x1423cbc66: sete bl
    rbx = t43;

    // 0x1423cbc7a: mov rdx, r10
    rdx = v2906;

    // 0x1423cbc84: mov rcx, rdx
    rcx = v3923;

    // 0x1423cbc8b: mov rdi, rdx
    rdi = v3923;

    // 0x1423cbcb3: sete r9b
    r9 = t44;

    // 0x1423cbcc8: mov rdi, r10
    rdi = v2906;

    // 0x1423cbcd2: mov rcx, rdi
    rcx = v4008;

    // 0x1423cbcd9: mov r15, rdi
    r15 = v4008;

    // 0x1423cbd05: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1423cbd17: mov r10, r12
    r10 = v2673;

    // 0x1423cbd1a: mov r12, rax
    r12 = v4071;

    // 0x1423cbd1d: xor r12, r15
    r12 = v4073;

    // 0x1423cbd24: mov rcx, r12
    rcx = v4086;

    // 0x1423cbd2b: mov rdi, r12
    rdi = v4086;

    // 0x1423cbd42: mov r13, rax
    r13 = v4071;

    // 0x1423cbd45: xor r13, r12
    r13 = v4122;

    // 0x1423cbd4c: mov rcx, r13
    rcx = v4133;

    // 0x1423cbd53: mov r8, r13
    r8 = v4133;

    // 0x1423cbd75: mov r12, rax
    r12 = v4071;

    // 0x1423cbd78: mov r11, rax
    r11 = v4071;

    // 0x1423cbd82: xor r12, r15
    r12 = v4184;

    // 0x1423cbd89: mov rcx, r12
    rcx = v4208;

    // 0x1423cbd90: mov r13, r12
    r13 = v4208;

    // 0x1423cbdc5: and r9b, bl
    r9 = t44;

    // 0x1423cbdc8: and r9b, sil
    r9 = t44;

    // 0x1423cbdcf: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2874;

    // 0x1423cbddc: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2992;

    // 0x1423cbdfc: mov rax, r11
    rax = v4188;

    // 0x1423cbdff: xor rax, r15
    rax = v4344;

    // 0x1423cbe06: mov rcx, rax
    rcx = v4355;

    // 0x1423cbe0d: mov r12, rax
    r12 = v4355;

    // 0x1423cbe38: mov rax, qword ptr [r10 + 0x88]
    rax = v2058;

    // 0x1423cbe46: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3400;

    // 0x1423cbe5f: imul rax, rcx
    rax = t45;

    // 0x1423cbe71: add rcx, rax
    rcx = v4460;

    // 0x1423cbe74: mov rdi, rcx
    rdi = v4470;

    // 0x1423cbe7e: mov rcx, r14
    rcx = v2794;

    // 0x1423cbe89: mov r8, rdx
    r8 = v4300;

    // 0x1423cbe8f: mov r14, qword ptr [rbp - 0x28]
    r14 = v2904;

    // 0x1423cbe96: or r15, rax
    r15 = v4519;

    // 0x1423cbea2: mov rdx, r9
    rdx = v4426;

    // 0x1423cbea7: mov r15, qword ptr [rbp - 0x38]
    r15 = v3230;

    // 0x1423cbeae: mov r13, qword ptr [rbp - 0x58]
    r13 = v3341;

    // 0x1423cbeb5: mov r9, qword ptr [rbp - 0x20]
    r9 = v3132;

    // 0x1423cbebf: or rax, rcx
    rax = v4580;

    // 0x1423cbec2: mov cl, byte ptr [rbp - 0xb0]
    rcx = t46;

    // 0x1423cbec8: and cl, byte ptr [rbp - 0x48]
    rcx = t47;

    // 0x1423cbecb: and cl, byte ptr [rbp - 0x30]
    rcx = t48;

    // 0x1423cbece: movzx ecx, cl
    rcx = t49;

    // 0x1423cbed1: and ecx, r14d
    rcx = t50;

    // 0x1423cbed4: or rax, rcx
    rax = t51;

    // 0x1423cbed7: and bl, byte ptr [rbp - 0x98]
    rbx = t43;

    // 0x1423cbedd: and bl, byte ptr [rbp - 0xa0]
    rbx = t43;

    // 0x1423cbee9: or rsi, rdx
    rsi = v4551;

    // 0x1423cbeec: mov rbx, rdx
    rbx = v4551;

    // 0x1423cbef6: or rsi, rax
    rsi = v4617;

    // 0x1423cbf03: imul r11, rsi
    r11 = t52;

    // 0x1423cbf11: mov rax, rsi
    rax = v4667;

    // 0x1423cbf14: mul rcx
    rax = t53;
    rdx = t54;

    // 0x1423cbf17: mov r8, rax
    r8 = v4684;

    // 0x1423cbf1a: mov rcx, rdx
    rcx = v4685;

    // 0x1423cbf1d: add rcx, r11
    rcx = t55;

    // 0x1423cbf2a: imul r11, rsi
    r11 = t56;

    // 0x1423cbf38: mov rax, rsi
    rax = v4667;

    // 0x1423cbf3b: mul rdx
    rax = t57;
    rdx = t58;

    // 0x1423cbf3e: add rdx, r11
    rdx = t59;

    // 0x1423cbf41: mov rsi, qword ptr [r10 + 8]
    rsi = v2048;

    // 0x1423cbf45: add rsi, rdi
    rsi = t60;

    // 0x1423cbf56: add rax, rsi
    rax = t61;

    // 0x1423cbf59: mov r14, rax
    r14 = v4747;

    // 0x1423cbf6d: adc rax, rdx
    rax = t62;

    // 0x1423cbf81: add rax, r8
    rax = t63;

    // 0x1423cbf84: mov r12, rax
    r12 = v4791;

    // 0x1423cbf98: adc rax, rcx
    rax = t64;

    // 0x1423cbfa2: mov rax, r15
    rax = v4558;

    // 0x1423cbfa8: mov rsi, r13
    rsi = v4562;

    // 0x1423cbfc1: mov rdx, rcx
    rdx = v4851;

    // 0x1423cbfd3: mov rcx, rdx
    rcx = v4879;

    // 0x1423cbfe0: mov rax, rbx
    rax = v4654;

    // 0x1423cbfe3: or rax, qword ptr [rbp - 0xe8]
    rax = v4302;

    // 0x1423cbff1: mov rdx, rsi
    rdx = v4844;

    // 0x1423cbff7: or rdx, qword ptr [rbp - 0x78]
    rdx = t65;

    // 0x1423cbffb: or rdx, rax
    rdx = v4959;

    // 0x1423cc008: imul rax, rdx
    rax = t66;

    // 0x1423cc016: add rcx, rax
    rcx = t67;

    // 0x1423cc019: imul rcx, qword ptr [r10 + 0x30]
    rcx = t68;

    // 0x1423cc025: mov rax, qword ptr [r10]
    rax = v2710;

    // 0x1423cc042: mov rax, qword ptr [r10 + 0xc0]
    rax = v2390;

    // 0x1423cc04d: mov rax, qword ptr [r10 + 0xf8]
    rax = v2053;

    // 0x1423cc05b: mov r11, qword ptr [r10 + 0x100]
    r11 = v2055;

    // 0x1423cc062: mov rax, qword ptr [r10 + 0x120]
    rax = v2057;

    // 0x1423cc070: mov rax, qword ptr [r10 + 0x158]
    rax = v2059;

    // 0x1423cc086: mov r10, qword ptr [r10 + 0x170]
    r10 = v2049;

    // 0x1423cc097: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3358;

    // 0x1423cc09e: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v2956;

    // 0x1423cc0b3: mov r9, qword ptr [rbp - 0x70]
    r9 = v2794;

    // 0x1423cc0ba: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2807;

    // 0x1423cc0ce: mov r15, qword ptr [rbp - 0x80]
    r15 = v2931;

    // 0x1423cc0d2: imul rsi, r15
    rsi = v5143;

    // 0x1423cc10f: mov rax, r8
    rax = v5205;

    // 0x1423cc112: mov r13, qword ptr [rbp - 0xd0]
    r13 = v4071;

    // 0x1423cc119: sub rax, r13
    rax = v5207;

    // 0x1423cc11c: imul rax, r15
    rax = v5211;

    // 0x1423cc13a: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3400;

    // 0x1423cc15e: sub rax, r11
    rax = t69;

    // 0x1423cc168: add r10, rax
    r10 = t70;

    // 0x1423cc182: mov r10, r13
    r10 = v5209;

    // 0x1423cc19d: mov r14, r10
    r14 = v5358;

    // 0x1423cc1a9: or rax, rcx
    rax = v5349;

    // 0x1423cc1ae: mov rdi, r13
    rdi = v5209;

    // 0x1423cc1d2: or rax, rcx
    rax = v5463;

    // 0x1423cc1d5: mov r10, r8
    r10 = v5205;

    // 0x1423cc1d8: mov rcx, r8
    rcx = v5205;

    // 0x1423cc1de: imul rcx, r15
    rcx = v5481;

    // 0x1423cc215: or rax, rcx
    rax = v5521;

    // 0x1423cc222: mov rsi, rdi
    rsi = v5425;

    // 0x1423cc234: or rax, rcx
    rax = v5612;

    // 0x1423cc244: mov r8, r9
    r8 = v5122;

    // 0x1423cc251: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5043;

    // 0x1423cc25b: mov rcx, r10
    rcx = v5477;

    // 0x1423cc261: imul rcx, r15
    rcx = v5659;

    // 0x1423cc285: or rax, rcx
    rax = v5686;

    // 0x1423cc295: mov r9, rsi
    r9 = v5591;

    // 0x1423cc2a5: or rax, rcx
    rax = v5765;

    // 0x1423cc2c5: mov rcx, r10
    rcx = v5477;

    // 0x1423cc2cb: imul rcx, r15
    rcx = v5808;

    // 0x1423cc2e6: mov rax, rsi
    rax = v5857;

    // 0x1423cc2ed: or rax, rcx
    rax = v5833;

    // 0x1423cc308: or rax, rcx
    rax = v5908;

    // 0x1423cc328: mov rcx, r10
    rcx = v5477;

    // 0x1423cc32e: imul rcx, r15
    rcx = v5951;

    // 0x1423cc349: mov rax, rsi
    rax = v6000;

    // 0x1423cc350: or rax, rcx
    rax = v5976;

    // 0x1423cc36b: or rax, rcx
    rax = v6051;

    // 0x1423cc38b: mov rcx, r10
    rcx = v5477;

    // 0x1423cc391: imul rcx, r15
    rcx = v6094;

    // 0x1423cc3ac: mov rcx, rsi
    rcx = v6143;

    // 0x1423cc3b3: or rcx, rax
    rcx = v6119;

    // 0x1423cc3ce: or rcx, rax
    rcx = v6194;

    // 0x1423cc3ee: mov rdx, r10
    rdx = v5477;

    // 0x1423cc3f4: imul rdx, r15
    rdx = v6237;

    // 0x1423cc40f: mov rdi, rsi
    rdi = v6286;

    // 0x1423cc416: or rdi, rcx
    rdi = v6262;

    // 0x1423cc431: or rdi, rcx
    rdi = v6337;

    // 0x1423cc434: mov rcx, r10
    rcx = v5477;

    // 0x1423cc43a: imul rcx, r15
    rcx = v6353;

    // 0x1423cc455: mov rdi, rsi
    rdi = v6402;

    // 0x1423cc45c: or rdi, rcx
    rdi = v6378;

    // 0x1423cc477: or rdi, rcx
    rdi = v6453;

    // 0x1423cc47a: mov rcx, r10
    rcx = v5477;

    // 0x1423cc480: imul rcx, r15
    rcx = v6469;

    // 0x1423cc49b: mov rsi, rdx
    rsi = v6518;

    // 0x1423cc4a2: or rsi, rax
    rsi = v6494;

    // 0x1423cc4bd: or rsi, rax
    rsi = v6569;

    // 0x1423cc4c0: mov rax, r10
    rax = v5477;

    // 0x1423cc4c6: imul rax, r15
    rax = v6585;

    // 0x1423cc4f6: mov rax, rsi
    rax = v6647;

    // 0x1423cc4fd: or rax, rcx
    rax = v6623;

    // 0x1423cc50e: mov rbx, r9
    rbx = v5746;

    // 0x1423cc522: mov r9, r12
    r9 = v5461;

    // 0x1423cc525: or rax, rcx
    rax = v6722;

    // 0x1423cc542: mov rcx, r10
    rcx = v5477;

    // 0x1423cc548: imul rcx, r15
    rcx = v6759;

    // 0x1423cc563: mov rdi, rdx
    rdi = v6808;

    // 0x1423cc56a: or rdi, rax
    rdi = v6784;

    // 0x1423cc584: or rdi, rax
    rdi = v6859;

    // 0x1423cc587: mov rbx, r10
    rbx = v5477;

    // 0x1423cc58d: imul rbx, r15
    rbx = v6875;

    // 0x1423cc5bf: mov r9, qword ptr [rbp - 0x28]
    r9 = v2904;

    // 0x1423cc5c3: imul r14, r9
    r14 = v6926;

    // 0x1423cc5ca: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2807;

    // 0x1423cc5de: imul rax, qword ptr [rbp - 0x10]
    rax = v6960;

    // 0x1423cc61e: imul rdx, qword ptr [rbp - 0x18]
    rdx = v7013;

    // 0x1423cc65b: mov r8, r13
    r8 = v5209;

    // 0x1423cc66c: mov rax, r8
    rax = v7106;

    // 0x1423cc672: mov rcx, rax
    rcx = v7117;

    // 0x1423cc69f: mov r11, rax
    r11 = v7164;

    // 0x1423cc6a5: imul r15, r9
    r15 = v7096;

    // 0x1423cc6a9: add r11, rcx
    r11 = v7122;

    // 0x1423cc6d8: mov r9, r11
    r9 = v7183;

    // 0x1423cc6df: mov rcx, r11
    rcx = v7183;

    // 0x1423cc729: mov rax, r11
    rax = v7183;

    // 0x1423cc7c7: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2992;

    // 0x1423cc7cb: imul rcx, rsi
    rcx = v7615;

    // 0x1423cc7e0: mov rax, qword ptr [rbp - 0x20]
    rax = v5043;

    // 0x1423cc7f8: mov rdi, qword ptr [rbp - 0x70]
    rdi = v2794;

    // 0x1423cc80f: imul rdx, qword ptr [rbp - 0x28]
    rdx = v7693;

    // 0x1423cc834: imul rax, qword ptr [rbp - 0x10]
    rax = v7732;

    // 0x1423cc84a: imul rax, rsi
    rax = v7762;

    // 0x1423cc84e: mov rax, qword ptr [rax + rcx]
    rax = v6749;

    // 0x1423cc860: mov rdi, qword ptr [rbp - 0x170]
    rdi = v2906;

    // 0x1423cc867: mov rdx, rdi
    rdx = v7789;

    // 0x1423cc871: mov rcx, rdx
    rcx = v7800;

    // 0x1423cc878: mov rsi, rdx
    rsi = v7800;

    // 0x1423cc89e: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3358;

    // 0x1423cc8a5: xor rdx, rax
    rdx = t71;

    // 0x1423cc8a8: imul rdx, rax
    rdx = t72;

    // 0x1423cc8ac: mov rcx, rdx
    rcx = v7869;

    // 0x1423cc8af: shr rcx, 0x3c
    rcx = t73;

    // 0x1423cc8b3: mov r8, rdx
    r8 = v7869;

    // 0x1423cc8b6: shr r8, 0x20
    r8 = t74;

    // 0x1423cc8ba: shr r8, cl
    r8 = t75;

    // 0x1423cc8bd: xor r8, rdx
    r8 = t76;

    // 0x1423cc8c0: imul r8, rax
    r8 = t77;

    // 0x1423cc8c4: xor r8, qword ptr [rbp - 0xc0]
    r8 = t78;

    // 0x1423cc8cb: mov rcx, r8
    rcx = v7909;

    // 0x1423cc8f1: sub rdx, rax
    rdx = v7943;

    // 0x1423cc8f4: mov r12, qword ptr [rbp - 0x48]
    r12 = v4897;

    // 0x1423cc8f8: imul rdx, r12
    rdx = v7945;

    // 0x1423cc8fc: add rdx, rax
    rdx = v7955;

    // 0x1423cc8ff: sub rcx, rdx
    rcx = t79;

    // 0x1423cc90c: add rax, rcx
    rax = t80;

    // 0x1423cc920: mov rcx, rdi
    rcx = v7994;

    // 0x1423cc927: mov r8, rdi
    r8 = v7994;

    // 0x1423cc931: mov r11, qword ptr [rbp - 0x78]
    r11 = v3851;

    // 0x1423cc935: imul rax, r11
    rax = t81;

    // 0x1423cc939: add rax, rdx
    rax = t82;

    // 0x1423cc954: sub rdx, rax
    rdx = t83;

    // 0x1423cc957: mov r14, qword ptr [rbp - 0x50]
    r14 = v4851;

    // 0x1423cc95b: imul rdx, r14
    rdx = v8057;

    // 0x1423cc95f: sub r8, rax
    r8 = t84;

    // 0x1423cc962: sub r8, rdx
    r8 = t85;

    // 0x1423cc96f: add rdi, r8
    rdi = t86;

    // 0x1423cc97c: mov r13, qword ptr [rbp - 0xd0]
    r13 = v4071;

    // 0x1423cc983: mov r10, r13
    r10 = v8099;

    // 0x1423cc986: xor r10, r8
    r10 = v8097;

    // 0x1423cc98d: mov rcx, r10
    rcx = v8110;

    // 0x1423cc994: mov rbx, r10
    rbx = v8110;

    // 0x1423cc9ac: mov r15, qword ptr [rbp - 0xe8]
    r15 = v4302;

    // 0x1423cc9b7: lea rcx, [rdx + rdi]
    rcx = v8067;

    // 0x1423cc9bb: add rcx, rax
    rcx = t87;

    // 0x1423cc9be: mov r8, rbx
    r8 = v8150;

    // 0x1423cc9c1: sub r8, rax
    r8 = t88;

    // 0x1423cc9c4: sub r8, rdx
    r8 = t89;

    // 0x1423cc9c7: sub r8, rdi
    r8 = v8183;

    // 0x1423cc9d4: sub rax, rcx
    rax = t90;

    // 0x1423cc9d7: mov r9, qword ptr [rbp - 0x58]
    r9 = v4864;

    // 0x1423cc9db: imul rax, r9
    rax = v8201;

    // 0x1423cc9df: sub r8, rax
    r8 = t91;

    // 0x1423cc9ec: add rdx, r8
    rdx = t92;

    // 0x1423cc9ef: add rcx, qword ptr [rbp - 0x68]
    rcx = t93;

    // 0x1423cc9f3: add rcx, rax
    rcx = t94;

    // 0x1423cca00: add rax, rcx
    rax = t95;

    // 0x1423cca03: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v4551;

    // 0x1423cca0e: add rax, rdx
    rax = v8251;

    // 0x1423cca31: imul r10, qword ptr [rbp - 0x108]
    r10 = t96;

    // 0x1423cca39: add rax, r10
    rax = v8292;

    // 0x1423cca3c: mov rcx, r11
    rcx = v8023;

    // 0x1423cca3f: mov r11, r12
    r11 = v7953;

    // 0x1423cca42: or rcx, r12
    rcx = t97;

    // 0x1423cca45: mov r8, rcx
    r8 = v8308;

    // 0x1423cca5d: mov rdx, qword ptr [rbp - 0x148]
    rdx = v4470;

    // 0x1423cca64: add rcx, rdx
    rcx = t98;

    // 0x1423cca67: mov rdi, qword ptr [rbp - 0x10]
    rdi = v7774;

    // 0x1423cca6b: add rdx, rdi
    rdx = t99;

    // 0x1423cca6e: imul rdx, r8
    rdx = t100;

    // 0x1423cca72: add rax, rdx
    rax = t101;

    // 0x1423cca75: mov rdi, qword ptr [rbp - 0x30]
    rdi = v4726;

    // 0x1423cca79: sub rdi, rdx
    rdi = t102;

    // 0x1423cca7c: sub rcx, rdx
    rcx = t103;

    // 0x1423cca7f: or r15, r14
    r15 = v8065;

    // 0x1423cca89: mov rdx, rdi
    rdx = v8371;

    // 0x1423cca8c: mov r14, rdi
    r14 = v8371;

    // 0x1423cca8f: imul rdx, r15
    rdx = v8405;

    // 0x1423cca93: sub rcx, rdx
    rcx = t104;

    // 0x1423ccaa0: add rdi, rcx
    rdi = t105;

    // 0x1423ccaa3: add rax, rdx
    rax = t106;

    // 0x1423ccaa6: mov rcx, r14
    rcx = v8407;

    // 0x1423ccaac: imul rdi, r9
    rdi = v8423;

    // 0x1423ccab0: add rax, rdi
    rax = t107;

    // 0x1423ccab3: sub rcx, rdi
    rcx = t108;

    // 0x1423ccaba: add rcx, rax
    rcx = v8453;

    // 0x1423ccac1: mov rcx, qword ptr [rbp - 0x158]
    rcx = v4814;

    // 0x1423ccac8: mov rdx, qword ptr [rbp - 0x140]
    rdx = v5017;

    // 0x1423ccad3: mov rax, qword ptr [rbp - 0x130]
    rax = v4791;

    // 0x1423ccae4: mov rdi, rdx
    rdi = v8503;

    // 0x1423ccae7: add rdi, rcx
    rdi = v8496;

    // 0x1423ccaea: add rdi, qword ptr [rbp - 0x138]
    rdi = v5234;

    // 0x1423ccaf1: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3400;

    // 0x1423ccaf5: mov r12, qword ptr [rbp - 0xf0]
    r12 = v3358;

    // 0x1423ccb0e: add rax, r12
    rax = v8538;

    // 0x1423ccb24: mov rsi, qword ptr [rbp - 0x128]
    rsi = v5390;

    // 0x1423ccb38: or rsi, rcx
    rsi = v8562;

    // 0x1423ccb42: mov rcx, qword ptr [rbp - 0x120]
    rcx = v5746;

    // 0x1423ccb60: or rsi, rcx
    rsi = v8630;

    // 0x1423ccb71: mov rdx, rcx
    rdx = v8655;

    // 0x1423ccb74: sub rdx, r12
    rdx = t109;

    // 0x1423ccb85: add r15, rdx
    r15 = t110;

    // 0x1423ccb88: add rdx, rsi
    rdx = t111;

    // 0x1423ccb8b: imul r15, r11
    r15 = v8675;

    // 0x1423ccb8f: add rax, r15
    rax = t112;

    // 0x1423ccb92: sub rdx, r15
    rdx = t113;

    // 0x1423ccb95: sub rcx, r15
    rcx = t114;

    // 0x1423ccb98: mov r8, qword ptr [rbp - 0x78]
    r8 = v3851;

    // 0x1423ccb9c: imul rdx, r8
    rdx = t115;

    // 0x1423ccba0: add rax, rdx
    rax = t116;

    // 0x1423ccba3: sub rcx, rdx
    rcx = t117;

    // 0x1423ccba6: mov rdx, qword ptr [rbp - 0x38]
    rdx = v4879;

    // 0x1423ccbaa: mov r9, qword ptr [rbp - 0x180]
    r9 = v4932;

    // 0x1423ccbb1: or rdx, r9
    rdx = v8741;

    // 0x1423ccbb8: imul rcx, rdx
    rcx = v8733;

    // 0x1423ccbbc: add rcx, rax
    rcx = t118;

    // 0x1423ccbbf: mov rsi, qword ptr [rbp - 0x1a0]
    rsi = v4770;

    // 0x1423ccbc6: mov rdx, qword ptr [rbp - 0x178]
    rdx = v5030;

    // 0x1423ccbd1: mov rax, qword ptr [rbp - 0x150]
    rax = v4747;

    // 0x1423ccbdb: mov r14, rax
    r14 = v8785;

    // 0x1423ccbde: mov rax, rdx
    rax = v8786;

    // 0x1423ccbe1: add rax, rsi
    rax = v8779;

    // 0x1423ccbe4: add rax, qword ptr [rbp - 0x160]
    rax = v5249;

    // 0x1423ccbeb: mov rdx, qword ptr [rbp - 0x188]
    rdx = v4912;

    // 0x1423ccbf2: or rdx, r8
    rdx = t119;

    // 0x1423ccbf5: or rdx, r9
    rdx = v8812;

    // 0x1423ccc05: imul r8, qword ptr [rbp - 0x108]
    r8 = t120;

    // 0x1423ccc0d: imul r8, rdx
    r8 = t121;

    // 0x1423ccc11: add r8, r10
    r8 = t122;

    // 0x1423ccc14: mov r13, qword ptr [rbp - 0x70]
    r13 = v2794;

    // 0x1423ccc1f: mov dl, byte ptr [rbp - 0x60]
    rdx = t123;

    // 0x1423ccc22: or dl, r10b
    rdx = t124;

    // 0x1423ccc2d: or r15, qword ptr [rbp - 0xe0]
    r15 = v4551;

    // 0x1423ccc34: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v4071;

    // 0x1423ccc3b: mov r12, rsi
    r12 = v8887;

    // 0x1423ccc3e: mov rdx, qword ptr [rbp - 0x118]
    rdx = v7579;

    // 0x1423ccc4c: add r12, rdx
    r12 = v8891;

    // 0x1423ccc4f: mov r15, qword ptr [rbp - 0x1b8]
    r15 = v3619;

    // 0x1423ccc56: or r15, qword ptr [rbp - 0x1c0]
    r15 = t125;

    // 0x1423ccc5d: mov rdx, qword ptr [rbp - 0x198]
    rdx = v5056;

    // 0x1423ccc64: sub rdx, rsi
    rdx = v8922;

    // 0x1423ccc6e: or r15, qword ptr [rbp - 0x1b0]
    r15 = t126;

    // 0x1423ccc75: mov r9, qword ptr [rbp - 0x190]
    r9 = v4075;

    // 0x1423ccc7c: mov r15, qword ptr [rbp - 0x18]
    r15 = v8265;

    // 0x1423ccc83: mov r15, qword ptr [rbp - 0x30]
    r15 = v8473;

    // 0x1423ccc8f: mov rdi, qword ptr [rbp - 0x88]
    rdi = v8502;

    // 0x1423ccc9a: mov rdi, qword ptr [rbp - 0x1a8]
    rdi = v4989;

    // 0x1423cccbf: mov r12, r9
    r12 = v8948;

    // 0x1423cccc2: setne al
    rax = t127;

    // 0x1423cccc5: or al, r11b
    rax = t127;

    // 0x1423cccc8: and al, r10b
    rax = t128;

    // 0x1423ccccb: movzx eax, al
    rax = t129;

    // 0x1423cccce: mov r10, qword ptr [rbp - 0x38]
    r10 = v8745;

    // 0x1423cccd2: or rax, r10
    rax = t130;

    // 0x1423cccd5: imul rax, rdx
    rax = t131;

    // 0x1423cccd9: add rax, rsi
    rax = v9099;

    // 0x1423ccced: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v2792;

    // 0x1423cccf8: mov r9, qword ptr [rbp - 0x98]
    r9 = v5071;

    // 0x1423cccff: sub rcx, r9
    rcx = t132;

    // 0x1423ccd0c: add rax, rcx
    rax = t133;

    // 0x1423ccd1f: sub rdx, r9
    rdx = t134;

    // 0x1423ccd22: add rdx, qword ptr [rbp - 0x80]
    rdx = t135;

    // 0x1423ccd26: mov rsi, qword ptr [rbp - 0x48]
    rsi = v4897;

    // 0x1423ccd2a: imul rax, rsi
    rax = v9142;

    // 0x1423ccd2e: sub rdx, rax
    rdx = t136;

    // 0x1423ccd3b: add rdi, rdx
    rdi = t137;

    // 0x1423ccd3e: mov r8, qword ptr [rbp - 0x78]
    r8 = v3851;

    // 0x1423ccd42: imul rdi, r8
    rdi = t138;

    // 0x1423ccd46: add rdi, rax
    rdi = t139;

    // 0x1423ccd49: mov rax, r9
    rax = v9130;

    // 0x1423ccd4c: add rax, rdi
    rax = t140;

    // 0x1423ccd4f: neg rdi
    rdi = t141;

    // 0x1423ccd52: imul rdi, r10
    rdi = v9231;

    // 0x1423ccd56: add rdi, rax
    rdi = t142;

    // 0x1423ccd73: add rax, qword ptr [rbp - 0xb0]
    rax = v5069;

    // 0x1423ccd7a: mov r9, qword ptr [rbp - 0xa0]
    r9 = v5317;

    // 0x1423ccd81: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v8308;

    // 0x1423ccd88: imul rdi, r9
    rdi = t143;

    // 0x1423ccd8c: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v5298;

    // 0x1423ccd93: add rcx, rdx
    rcx = t144;

    // 0x1423ccd96: sub rdx, rdi
    rdx = t145;

    // 0x1423ccd99: add rdx, qword ptr [rbp - 0x10]
    rdx = t146;

    // 0x1423ccd9d: imul rdx, qword ptr [rbp - 0x90]
    rdx = v9302;

    // 0x1423ccda5: sub rcx, rdi
    rcx = t147;

    // 0x1423ccda8: add rdi, rdx
    rdi = t148;

    // 0x1423ccdab: sub rcx, rdx
    rcx = t149;

    // 0x1423ccdb8: add rdx, rcx
    rdx = t150;

    // 0x1423ccdbb: add rax, rdi
    rax = t151;

    // 0x1423ccdbe: mov rcx, r9
    rcx = v9276;

    // 0x1423ccdc1: sub rcx, rdi
    rcx = t152;

    // 0x1423ccdc4: mov r10, qword ptr [rbp - 0x58]
    r10 = v4864;

    // 0x1423ccdc8: imul rdx, r10
    rdx = v9340;

    // 0x1423ccdcc: add rax, rdx
    rax = t153;

    // 0x1423ccdcf: sub rcx, rdx
    rcx = t154;

    // 0x1423ccdd2: mov r11, qword ptr [rbp - 0xe0]
    r11 = v4551;

    // 0x1423ccddd: add rcx, rax
    rcx = v9372;

    // 0x1423ccdf2: mov rcx, qword ptr [rbp - 0x28]
    rcx = v7840;

    // 0x1423ccdf9: imul rax, rsi
    rax = v9417;

    // 0x1423cce00: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v7909;

    // 0x1423cce07: sub rdx, rax
    rdx = t155;

    // 0x1423cce14: add rcx, rdx
    rcx = t156;

    // 0x1423cce17: imul rcx, r8
    rcx = t157;

    // 0x1423cce1b: mov r9, r8
    r9 = v9207;

    // 0x1423cce2b: sub rdi, rcx
    rdi = t158;

    // 0x1423cce2e: mov r8, qword ptr [rbp - 0x50]
    r8 = v4851;

    // 0x1423cce32: imul rdi, r8
    rdi = v9473;

    // 0x1423cce39: sub rbx, rcx
    rbx = t159;

    // 0x1423cce3c: sub rbx, rdi
    rbx = t160;

    // 0x1423cce49: add rdx, rbx
    rdx = t161;

    // 0x1423cce50: add rax, rcx
    rax = t162;

    // 0x1423cce53: add rax, rdi
    rax = t163;

    // 0x1423cce60: add rcx, rax
    rcx = t164;

    // 0x1423cce67: add rcx, rdx
    rcx = v9547;

    // 0x1423cce7c: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3400;

    // 0x1423cce9c: add rcx, rdx
    rcx = v9592;

    // 0x1423cce9f: imul rcx, rsi
    rcx = v9594;

    // 0x1423cceb3: imul rsi, r9
    rsi = t165;

    // 0x1423cceb7: sub rdx, rsi
    rdx = t166;

    // 0x1423ccec4: add rdi, rdx
    rdi = t167;

    // 0x1423ccec7: imul rdi, r8
    rdi = v9638;

    // 0x1423ccecb: sub rdx, rdi
    rdx = t168;

    // 0x1423cced8: add r8, rdx
    r8 = t169;

    // 0x1423ccee3: sub rdx, r8
    rdx = v9650;

    // 0x1423ccef0: add r9, rdx
    r9 = t170;

    // 0x1423ccef3: imul r9, r10
    r9 = v9682;

    // 0x1423ccef7: sub rdx, r9
    rdx = t171;

    // 0x1423ccf04: add r10, rdx
    r10 = t172;

    // 0x1423ccf0b: add rax, qword ptr [rbp - 0x20]
    rax = v5043;

    // 0x1423ccf12: add rax, rsi
    rax = t173;

    // 0x1423ccf15: add rax, rdi
    rax = t174;

    // 0x1423ccf18: add rax, r8
    rax = v9740;

    // 0x1423ccf1b: add rax, r9
    rax = t175;

    // 0x1423ccf1e: add rax, r10
    rax = v9756;

    // 0x1423ccf2b: add rcx, rax
    rcx = t176;

    // 0x1423ccf2e: add rcx, qword ptr [rbp - 0x18]
    rcx = t177;

    // 0x1423ccf39: pop rbp
    rbp = v2057;

    // 0x1403e9592: mov rsp, r12
    rsp = v9068;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8963;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9000;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8767;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8843;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8905;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v9103;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9243;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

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
    rdx = v9394;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403e95a2: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t178;
    *(uint8_t*)0x7fff001fee4e = t179;
    *(uint8_t*)0x7fff001fee4d = t180;
    *(uint8_t*)0x7fff001fee4c = t181;
    *(uint8_t*)0x7fff001fee4b = t182;
    *(uint8_t*)0x7fff001fee4a = t183;
    *(uint8_t*)0x7fff001fee49 = t184;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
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
    *(uint8_t*)0x7fff001fee77 = t185;
    *(uint8_t*)0x7fff001fee76 = t186;
    *(uint8_t*)0x7fff001fee75 = t187;
    *(uint8_t*)0x7fff001fee74 = t188;
    *(uint8_t*)0x7fff001fee73 = t189;
    *(uint8_t*)0x7fff001fee72 = t190;
    *(uint8_t*)0x7fff001fee71 = t191;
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
    *(uint8_t*)0x7fff001fee97 = t192;
    *(uint8_t*)0x7fff001fee96 = t193;
    *(uint8_t*)0x7fff001fee95 = t194;
    *(uint8_t*)0x7fff001fee94 = t195;
    *(uint8_t*)0x7fff001fee93 = t196;
    *(uint8_t*)0x7fff001fee92 = t197;
    *(uint8_t*)0x7fff001fee91 = t198;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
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
    *(uint8_t*)0x7fff001feecf = t199;
    *(uint8_t*)0x7fff001feece = t200;
    *(uint8_t*)0x7fff001feecd = t201;
    *(uint8_t*)0x7fff001feecc = t202;
    *(uint8_t*)0x7fff001feecb = t203;
    *(uint8_t*)0x7fff001feeca = t204;
    *(uint8_t*)0x7fff001feec9 = t205;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t206;
    *(uint8_t*)0x7fff001fee26 = t207;
    *(uint8_t*)0x7fff001fee25 = t208;
    *(uint8_t*)0x7fff001fee24 = t209;
    *(uint8_t*)0x7fff001fee23 = t210;
    *(uint8_t*)0x7fff001fee22 = t211;
    *(uint8_t*)0x7fff001fee21 = t212;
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
    *(uint8_t*)0x7fff001fef2f = t213;
    *(uint8_t*)0x7fff001fef2e = t214;
    *(uint8_t*)0x7fff001fef2d = t215;
    *(uint8_t*)0x7fff001fef2c = t216;
    *(uint8_t*)0x7fff001fef2b = t217;
    *(uint8_t*)0x7fff001fef2a = t218;
    *(uint8_t*)0x7fff001fef29 = t219;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t220;
    *(uint8_t*)0x7fff001fef3e = t221;
    *(uint8_t*)0x7fff001fef3d = t222;
    *(uint8_t*)0x7fff001fef3c = t223;
    *(uint8_t*)0x7fff001fef3b = t224;
    *(uint8_t*)0x7fff001fef3a = t225;
    *(uint8_t*)0x7fff001fef39 = t226;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t227;
    *(uint8_t*)0x7fff001fef46 = t228;
    *(uint8_t*)0x7fff001fef45 = t229;
    *(uint8_t*)0x7fff001fef44 = t230;
    *(uint8_t*)0x7fff001fef43 = t231;
    *(uint8_t*)0x7fff001fef42 = t232;
    *(uint8_t*)0x7fff001fef41 = t233;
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
    *(uint8_t*)0x7fff001fef67 = t234;
    *(uint8_t*)0x7fff001fef66 = t235;
    *(uint8_t*)0x7fff001fef65 = t236;
    *(uint8_t*)0x7fff001fef64 = t237;
    *(uint8_t*)0x7fff001fef63 = t238;
    *(uint8_t*)0x7fff001fef62 = t239;
    *(uint8_t*)0x7fff001fef61 = t240;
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
    *(uint8_t*)0x7fff001fef97 = t241;
    *(uint8_t*)0x7fff001fef96 = t242;
    *(uint8_t*)0x7fff001fef95 = t243;
    *(uint8_t*)0x7fff001fef94 = t244;
    *(uint8_t*)0x7fff001fef93 = t245;
    *(uint8_t*)0x7fff001fef92 = t246;
    *(uint8_t*)0x7fff001fef91 = t247;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t248;
    *(uint8_t*)0x7fff001fef9e = t249;
    *(uint8_t*)0x7fff001fef9d = t250;
    *(uint8_t*)0x7fff001fef9c = t251;
    *(uint8_t*)0x7fff001fef9b = t252;
    *(uint8_t*)0x7fff001fef9a = t253;
    *(uint8_t*)0x7fff001fef99 = t254;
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
    *(uint8_t*)0x7fff001fefb7 = t255;
    *(uint8_t*)0x7fff001fefb6 = t256;
    *(uint8_t*)0x7fff001fefb5 = t257;
    *(uint8_t*)0x7fff001fefb4 = t258;
    *(uint8_t*)0x7fff001fefb3 = t259;
    *(uint8_t*)0x7fff001fefb2 = t260;
    *(uint8_t*)0x7fff001fefb1 = t261;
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

    // 0x1403cd7ff: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141ceae11: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141ceae22: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1423cb8d2: push rbp
    *(uint8_t*)0x7fff001fee37 = t234;
    *(uint8_t*)0x7fff001fee36 = t235;
    *(uint8_t*)0x7fff001fee35 = t236;
    *(uint8_t*)0x7fff001fee34 = t237;
    *(uint8_t*)0x7fff001fee33 = t238;
    *(uint8_t*)0x7fff001fee32 = t239;
    *(uint8_t*)0x7fff001fee31 = t240;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1423cb904: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0xff;
    *(uint8_t*)0x7fff001fedd6 = 0xff;
    *(uint8_t*)0x7fff001fedd5 = 0xff;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0xff;
    *(uint8_t*)0x7fff001fedd2 = 0xff;
    *(uint8_t*)0x7fff001fedd1 = 0xfd;
    *(uint64_t*)0x7fff001fedd0 = v2807;

    // 0x1423cb908: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xf0;
    *(uint64_t*)0x7fff001fed58 = v2792;

    // 0x1423cb92e: cmp r14, rax
    *(bytes<0>*)<sym> = 0xba359de1864bf158;

    // 0x1423cb935: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2874;

    // 0x1423cb946: cmp r14, rax
    *(bytes<0>*)<sym> = 0xcc897720242a12b0;

    // 0x1423cb95c: cmp r14, rax
    *(bytes<0>*)<sym> = 0xcc897720242a12af;

    // 0x1423cb962: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1423cb96b: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v2931;

    // 0x1423cb979: mov qword ptr [rbp - 0xb8], r8
    *(uint64_t*)0x7fff001fed78 = v2956;

    // 0x1423cb98c: cmp r14, rax
    *(bytes<0>*)<sym> = 0xbca7474990f3a7e;

    // 0x1423cb992: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2992;

    // 0x1423cba06: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3132;

    // 0x1423cba39: mov qword ptr [rbp - 0xc8], r8
    *(uint64_t*)0x7fff001fed68 = v3094;

    // 0x1423cba52: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3230;

    // 0x1423cba9b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x95f42a249aa767e2;

    // 0x1423cbaa2: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v3341;

    // 0x1423cbad8: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v3400;

    // 0x1423cbb12: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v2904;

    // 0x1423cbb2c: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = t262;
    *(uint8_t*)0x7fff001fec76 = t263;
    *(uint8_t*)0x7fff001fec75 = t264;
    *(uint8_t*)0x7fff001fec74 = t265;
    *(uint8_t*)0x7fff001fec73 = t266;
    *(uint8_t*)0x7fff001fec72 = t267;
    *(uint8_t*)0x7fff001fec71 = t268;
    *(uint64_t*)0x7fff001fec70 = v3513;

    // 0x1423cbb48: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = t269;
    *(uint8_t*)0x7fff001fed46 = t270;
    *(uint8_t*)0x7fff001fed45 = t271;
    *(uint8_t*)0x7fff001fed44 = t272;
    *(uint8_t*)0x7fff001fed43 = t273;
    *(uint8_t*)0x7fff001fed42 = t274;
    *(uint8_t*)0x7fff001fed41 = t275;
    *(uint64_t*)0x7fff001fed40 = v3358;

    // 0x1423cbb71: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = t276;
    *(uint8_t*)0x7fff001fed76 = t277;
    *(uint8_t*)0x7fff001fed75 = t278;
    *(uint8_t*)0x7fff001fed74 = t279;
    *(uint8_t*)0x7fff001fed73 = t280;
    *(uint8_t*)0x7fff001fed72 = t281;
    *(uint8_t*)0x7fff001fed71 = t282;
    *(uint64_t*)0x7fff001fed70 = v3425;

    // 0x1423cbb85: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = t283;
    *(uint8_t*)0x7fff001fec7e = t284;
    *(uint8_t*)0x7fff001fec7d = t285;
    *(uint8_t*)0x7fff001fec7c = t286;
    *(uint8_t*)0x7fff001fec7b = t287;
    *(uint8_t*)0x7fff001fec7a = t288;
    *(uint8_t*)0x7fff001fec79 = t289;
    *(uint64_t*)0x7fff001fec78 = v3619;

    // 0x1423cbbd0: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = t290;
    *(uint8_t*)0x7fff001fec86 = t291;
    *(uint8_t*)0x7fff001fec85 = t292;
    *(uint8_t*)0x7fff001fec84 = t293;
    *(uint8_t*)0x7fff001fec83 = t294;
    *(uint8_t*)0x7fff001fec82 = t295;
    *(uint8_t*)0x7fff001fec81 = t296;
    *(uint64_t*)0x7fff001fec80 = v3703;

    // 0x1423cbc3a: mov ecx, r13d
    *(bytes<0>*)<sym> = t297;

    // 0x1423cbc43: movzx ecx, cl
    *(bytes<0>*)<sym> = t298;
    *(bytes<0>*)<sym> = t299;

    // 0x1423cbc46: and ecx, r11d
    *(bytes<0>*)<sym> = t300;

    // 0x1423cbc49: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t301;
    *(uint8_t*)0x7fff001fedbe = t302;
    *(uint8_t*)0x7fff001fedbd = t303;
    *(uint8_t*)0x7fff001fedbc = t304;
    *(uint8_t*)0x7fff001fedbb = t305;
    *(uint8_t*)0x7fff001fedba = t306;
    *(uint8_t*)0x7fff001fedb9 = t307;
    *(uint64_t*)0x7fff001fedb8 = v3851;

    // 0x1423cbc63: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x6d1807fa91d4ff1e;

    // 0x1423cbc73: mov qword ptr [rbp - 0x170], r10
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x60;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x4;
    *(uint64_t*)0x7fff001fecc0 = v2906;

    // 0x1423cbc9c: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v3825;

    // 0x1423cbcb0: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xc355cdb98a7e1a7f;

    // 0x1423cbcf7: cmp r15, rax
    *(bytes<0>*)<sym> = 0x5e9dffdf9b3003fa;

    // 0x1423cbd7b: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4071;

    // 0x1423cbdb1: mov qword ptr [rbp - 0x168], r8
    *(uint8_t*)0x7fff001feccf = 0x9f;
    *(uint8_t*)0x7fff001fecce = 0xdf;
    *(uint8_t*)0x7fff001feccd = 0x38;
    *(uint8_t*)0x7fff001feccc = 0xac;
    *(uint8_t*)0x7fff001feccb = 0x5f;
    *(uint8_t*)0x7fff001fecca = 0xac;
    *(uint8_t*)0x7fff001fecc9 = 0x30;
    *(uint64_t*)0x7fff001fecc8 = v4173;

    // 0x1423cbdd5: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4302;

    // 0x1423cbe31: cmp r12, rax
    *(bytes<0>*)<sym> = 0x98d2ed3b6e6981ec;

    // 0x1423cbe3f: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t308;
    *(uint8_t*)0x7fff001fed2e = t309;
    *(uint8_t*)0x7fff001fed2d = t310;
    *(uint8_t*)0x7fff001fed2c = t311;
    *(uint8_t*)0x7fff001fed2b = t312;
    *(uint8_t*)0x7fff001fed2a = t313;
    *(uint8_t*)0x7fff001fed29 = t314;
    *(uint64_t*)0x7fff001fed28 = v4428;

    // 0x1423cbe4e: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v4443;

    // 0x1423cbe77: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t315;
    *(uint8_t*)0x7fff001fecee = t316;
    *(uint8_t*)0x7fff001feced = t317;
    *(uint8_t*)0x7fff001fecec = t318;
    *(uint8_t*)0x7fff001feceb = t319;
    *(uint8_t*)0x7fff001fecea = t320;
    *(uint8_t*)0x7fff001fece9 = t321;
    *(uint64_t*)0x7fff001fece8 = v4470;

    // 0x1423cbe81: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = 0xf9;
    *(uint8_t*)0x7fff001fedc6 = 0x2b;
    *(uint8_t*)0x7fff001fedc5 = 0xc7;
    *(uint8_t*)0x7fff001fedc4 = 0xf7;
    *(uint8_t*)0x7fff001fedc3 = 0x63;
    *(uint8_t*)0x7fff001fedc2 = 0xa9;
    *(uint8_t*)0x7fff001fedc1 = 0x30;
    *(uint64_t*)0x7fff001fedc0 = v2794;

    // 0x1423cbece: movzx ecx, cl
    *(bytes<0>*)<sym> = t322;
    *(bytes<0>*)<sym> = t323;

    // 0x1423cbed1: and ecx, r14d
    *(bytes<0>*)<sym> = t324;

    // 0x1423cbeef: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4551;

    // 0x1423cbf48: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t325;
    *(uint8_t*)0x7fff001fee06 = t326;
    *(uint8_t*)0x7fff001fee05 = t327;
    *(uint8_t*)0x7fff001fee04 = t328;
    *(uint8_t*)0x7fff001fee03 = t329;
    *(uint8_t*)0x7fff001fee02 = t330;
    *(uint8_t*)0x7fff001fee01 = t331;
    *(uint64_t*)0x7fff001fee00 = v4726;

    // 0x1423cbf5c: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t332;
    *(uint8_t*)0x7fff001fece6 = t333;
    *(uint8_t*)0x7fff001fece5 = t334;
    *(uint8_t*)0x7fff001fece4 = t335;
    *(uint8_t*)0x7fff001fece3 = t336;
    *(uint8_t*)0x7fff001fece2 = t337;
    *(uint8_t*)0x7fff001fece1 = t338;
    *(uint64_t*)0x7fff001fece0 = v4747;

    // 0x1423cbf70: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = t339;
    *(uint8_t*)0x7fff001fec96 = t340;
    *(uint8_t*)0x7fff001fec95 = t341;
    *(uint8_t*)0x7fff001fec94 = t342;
    *(uint8_t*)0x7fff001fec93 = t343;
    *(uint8_t*)0x7fff001fec92 = t344;
    *(uint8_t*)0x7fff001fec91 = t345;
    *(uint64_t*)0x7fff001fec90 = v4770;

    // 0x1423cbf87: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t346;
    *(uint8_t*)0x7fff001fed06 = t347;
    *(uint8_t*)0x7fff001fed05 = t348;
    *(uint8_t*)0x7fff001fed04 = t349;
    *(uint8_t*)0x7fff001fed03 = t350;
    *(uint8_t*)0x7fff001fed02 = t351;
    *(uint8_t*)0x7fff001fed01 = t352;
    *(uint64_t*)0x7fff001fed00 = v4791;

    // 0x1423cbf9b: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t353;
    *(uint8_t*)0x7fff001fecde = t354;
    *(uint8_t*)0x7fff001fecdd = t355;
    *(uint8_t*)0x7fff001fecdc = t356;
    *(uint8_t*)0x7fff001fecdb = t357;
    *(uint8_t*)0x7fff001fecda = t358;
    *(uint8_t*)0x7fff001fecd9 = t359;
    *(uint64_t*)0x7fff001fecd8 = v4814;

    // 0x1423cbfb2: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4851;

    // 0x1423cbfbd: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4864;

    // 0x1423cbfc7: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v4879;

    // 0x1423cbfcf: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4897;

    // 0x1423cbfd9: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v4912;

    // 0x1423cbfea: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v4932;

    // 0x1423cc01e: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = t360;
    *(uint8_t*)0x7fff001fec8e = t361;
    *(uint8_t*)0x7fff001fec8d = t362;
    *(uint8_t*)0x7fff001fec8c = t363;
    *(uint8_t*)0x7fff001fec8b = t364;
    *(uint8_t*)0x7fff001fec8a = t365;
    *(uint8_t*)0x7fff001fec89 = t366;
    *(uint64_t*)0x7fff001fec88 = v4989;

    // 0x1423cc028: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x2f;
    *(uint8_t*)0x7fff001fedce = 0x88;
    *(uint8_t*)0x7fff001fedcd = 0xdb;
    *(uint8_t*)0x7fff001fedcc = 0xa5;
    *(uint8_t*)0x7fff001fedcb = 0x67;
    *(uint8_t*)0x7fff001fedca = 0x94;
    *(uint8_t*)0x7fff001fedc9 = 0x60;
    *(uint64_t*)0x7fff001fedc8 = v5004;

    // 0x1423cc030: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v5017;

    // 0x1423cc03b: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v5030;

    // 0x1423cc049: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x1;
    *(uint8_t*)0x7fff001fee13 = 0x40;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x3d;
    *(uint64_t*)0x7fff001fee10 = v5043;

    // 0x1423cc054: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = t367;
    *(uint8_t*)0x7fff001fec9e = t368;
    *(uint8_t*)0x7fff001fec9d = t369;
    *(uint8_t*)0x7fff001fec9c = t370;
    *(uint8_t*)0x7fff001fec9b = t371;
    *(uint8_t*)0x7fff001fec9a = t372;
    *(uint8_t*)0x7fff001fec99 = t373;
    *(uint64_t*)0x7fff001fec98 = v5056;

    // 0x1423cc069: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t374;
    *(uint8_t*)0x7fff001fed9e = t375;
    *(uint8_t*)0x7fff001fed9d = t376;
    *(uint8_t*)0x7fff001fed9c = t377;
    *(uint8_t*)0x7fff001fed9b = t378;
    *(uint8_t*)0x7fff001fed9a = t379;
    *(uint8_t*)0x7fff001fed99 = t380;
    *(uint64_t*)0x7fff001fed98 = v5071;

    // 0x1423cc07f: mov qword ptr [rbp - 0x190], r10
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x7f;
    *(uint8_t*)0x7fff001feca4 = 0xff;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x1f;
    *(uint8_t*)0x7fff001feca1 = 0xee;
    *(uint64_t*)0x7fff001feca0 = v4075;

    // 0x1423cc0a5: mov qword ptr [rcx + rsi], rdx
    *(uint8_t*)0x7fff001fed3f = t381;
    *(uint8_t*)0x7fff001fed3e = t382;
    *(uint8_t*)0x7fff001fed3d = t383;
    *(uint8_t*)0x7fff001fed3c = t384;
    *(uint8_t*)0x7fff001fed3b = t385;
    *(uint8_t*)0x7fff001fed3a = t386;
    *(uint8_t*)0x7fff001fed39 = t387;
    *(uint64_t*)0x7fff001fed38 = v5105;

    // 0x1423cc0ea: mov qword ptr [rdx + rcx], rax
    *(uint8_t*)0x7fff001fed3f = t388;
    *(uint8_t*)0x7fff001fed3e = t389;
    *(uint8_t*)0x7fff001fed3d = t390;
    *(uint8_t*)0x7fff001fed3c = t391;
    *(uint8_t*)0x7fff001fed3b = t392;
    *(uint8_t*)0x7fff001fed3a = t393;
    *(uint8_t*)0x7fff001fed39 = t394;
    *(uint64_t*)0x7fff001fed38 = v5084;

    // 0x1423cc120: mov qword ptr [rax + r13], rcx
    *(uint64_t*)0x7fff001fed38 = v5197;

    // 0x1423cc128: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v5234;

    // 0x1423cc133: mov qword ptr [rbp - 0x160], rbx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v5249;

    // 0x1423cc13e: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = t395;
    *(uint8_t*)0x7fff001fed86 = t396;
    *(uint8_t*)0x7fff001fed85 = t397;
    *(uint8_t*)0x7fff001fed84 = t398;
    *(uint8_t*)0x7fff001fed83 = t399;
    *(uint8_t*)0x7fff001fed82 = t400;
    *(uint8_t*)0x7fff001fed81 = t401;
    *(uint64_t*)0x7fff001fed80 = v5069;

    // 0x1423cc149: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5277;

    // 0x1423cc161: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t402;
    *(uint8_t*)0x7fff001fed7e = t403;
    *(uint8_t*)0x7fff001fed7d = t404;
    *(uint8_t*)0x7fff001fed7c = t405;
    *(uint8_t*)0x7fff001fed7b = t406;
    *(uint8_t*)0x7fff001fed7a = t407;
    *(uint8_t*)0x7fff001fed79 = t408;
    *(uint64_t*)0x7fff001fed78 = v5298;

    // 0x1423cc16b: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = t409;
    *(uint8_t*)0x7fff001fed96 = t410;
    *(uint8_t*)0x7fff001fed95 = t411;
    *(uint8_t*)0x7fff001fed94 = t412;
    *(uint8_t*)0x7fff001fed93 = t413;
    *(uint8_t*)0x7fff001fed92 = t414;
    *(uint8_t*)0x7fff001fed91 = t415;
    *(uint64_t*)0x7fff001fed90 = v5317;

    // 0x1423cc195: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x8;

    // 0x1423cc1b5: cmp edx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423cc1ff: cmp ecx, r11d
    *(bytes<0>*)<sym> = 0x10;

    // 0x1423cc202: mov dword ptr [rbp - 0x100], r11d
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint8_t*)0x7fff001fed30 = 0x0;
    *(uint32_t*)0x7fff001fed30 = 0x0;

    // 0x1423cc21a: mov dword ptr [rbp - 0xfc], ebx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint32_t*)0x7fff001fed34 = 0x0;

    // 0x1423cc220: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423cc265: mov qword ptr [rcx + rax], rdx
    *(uint64_t*)0x7fff001fed38 = v5649;

    // 0x1423cc276: cmp ecx, r11d
    *(bytes<0>*)<sym> = 0x18;

    // 0x1423cc291: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423cc2cf: mov qword ptr [rcx + rax], rdx
    *(uint64_t*)0x7fff001fed38 = v5798;

    // 0x1423cc2dc: cmp ecx, 0x20
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423cc2f0: test esi, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423cc332: mov qword ptr [rcx + rax], rdx
    *(uint64_t*)0x7fff001fed38 = v5941;

    // 0x1423cc33f: cmp ecx, 0x28
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423cc353: test esi, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423cc395: mov qword ptr [rcx + rax], rdx
    *(uint64_t*)0x7fff001fed38 = v6084;

    // 0x1423cc3a2: cmp eax, 0x30
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423cc3b6: test esi, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423cc3f8: mov qword ptr [rdx + rcx], rax
    *(uint64_t*)0x7fff001fed38 = v6227;

    // 0x1423cc405: cmp ecx, 0x38
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423cc419: test esi, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423cc43e: mov qword ptr [rcx + rdi], rax
    *(uint64_t*)0x7fff001fed38 = v6227;

    // 0x1423cc44b: cmp ecx, 0x40
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423cc45f: test esi, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423cc484: mov qword ptr [rcx + rdi], rax
    *(uint64_t*)0x7fff001fed38 = v6227;

    // 0x1423cc491: cmp eax, 0x48
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423cc4a5: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423cc4d9: mov dword ptr [rax + rsi], ecx
    *(uint32_t*)0x7fff001fed38 = 0x75e38921;

    // 0x1423cc4e5: cmp ecx, 0x4c
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423cc4ef: mov qword ptr [rbp - 0x128], r14
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v5390;

    // 0x1423cc500: test esi, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423cc511: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v5746;

    // 0x1423cc54c: mov qword ptr [rcx + rax], r12
    *(uint64_t*)0x7fff001fed38 = v6749;

    // 0x1423cc559: cmp eax, 0x51
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423cc56d: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423cc5ab: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0xad;
    *(uint8_t*)0x7fff001fedb6 = 0x57;
    *(uint8_t*)0x7fff001fedb5 = 0x4c;
    *(uint8_t*)0x7fff001fedb4 = 0xa5;
    *(uint8_t*)0x7fff001fedb3 = 0x1a;
    *(uint8_t*)0x7fff001fedb2 = 0x3b;
    *(uint8_t*)0x7fff001fedb1 = 0x99;
    *(uint64_t*)0x7fff001fedb0 = v6898;

    // 0x1423cc5ed: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xbca7474990f3a7d;

    // 0x1423cc644: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x7d;
    *(uint8_t*)0x7fff001fed26 = 0xe2;
    *(uint8_t*)0x7fff001fed25 = 0xef;
    *(uint8_t*)0x7fff001fed24 = 0xd;
    *(uint8_t*)0x7fff001fed23 = 0xae;
    *(uint8_t*)0x7fff001fed22 = 0xd0;
    *(uint8_t*)0x7fff001fed21 = 0x67;
    *(uint64_t*)0x7fff001fed20 = v7067;

    // 0x1423cc6ef: cmp eax, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423cc6f9: cmp esi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423cc6ff: mov qword ptr [rbx + rdi], r12
    *(uint8_t*)0x7fff001fed3f = 0x40;
    *(uint8_t*)0x7fff001fed3e = 0x4e;
    *(uint8_t*)0x7fff001fed3d = 0x62;
    *(uint8_t*)0x7fff001fed3c = 0x67;
    *(uint8_t*)0x7fff001fed3b = 0x56;
    *(uint8_t*)0x7fff001fed3a = 0x5b;
    *(uint8_t*)0x7fff001fed39 = 0x8b;
    *(uint64_t*)0x7fff001fed38 = v6749;

    // 0x1423cc73f: test r9d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423cc755: cmp r12d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423cc75f: cmp ebx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423cc76d: test ecx, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423cc79c: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0xcd;
    *(uint8_t*)0x7fff001fed1e = 0xd3;
    *(uint8_t*)0x7fff001fed1d = 0x37;
    *(uint8_t*)0x7fff001fed1c = 0xc2;
    *(uint8_t*)0x7fff001fed1b = 0x31;
    *(uint8_t*)0x7fff001fed1a = 0x54;
    *(uint8_t*)0x7fff001fed19 = 0xb6;
    *(uint64_t*)0x7fff001fed18 = v7579;

    // 0x1423cc7dc: mov qword ptr [rcx + r14], rax
    *(uint8_t*)0x7fff001ff00f = 0xcd;
    *(uint8_t*)0x7fff001ff00e = 0xd3;
    *(uint8_t*)0x7fff001ff00d = 0x37;
    *(uint8_t*)0x7fff001ff00c = 0xc2;
    *(uint8_t*)0x7fff001ff00b = 0x31;
    *(uint8_t*)0x7fff001ff00a = 0x54;
    *(uint8_t*)0x7fff001ff009 = 0xb6;
    *(uint64_t*)0x7fff001ff008 = v7639;

    // 0x1423cc852: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x40;
    *(uint8_t*)0x7fff001fee26 = 0x4e;
    *(uint8_t*)0x7fff001fee25 = 0x62;
    *(uint8_t*)0x7fff001fee24 = 0x67;
    *(uint8_t*)0x7fff001fee23 = 0x56;
    *(uint8_t*)0x7fff001fee22 = 0x5b;
    *(uint8_t*)0x7fff001fee21 = 0x8b;
    *(uint64_t*)0x7fff001fee20 = v7774;

    // 0x1423cc890: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0xd8;
    *(uint8_t*)0x7fff001fee0e = 0xa6;
    *(uint8_t*)0x7fff001fee0d = 0x2c;
    *(uint8_t*)0x7fff001fee0c = 0xe8;
    *(uint8_t*)0x7fff001fee0b = 0xbc;
    *(uint8_t*)0x7fff001fee0a = 0xe0;
    *(uint8_t*)0x7fff001fee09 = 0x16;
    *(uint64_t*)0x7fff001fee08 = v7840;

    // 0x1423cc8ce: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = t416;
    *(uint8_t*)0x7fff001fed6e = t417;
    *(uint8_t*)0x7fff001fed6d = t418;
    *(uint8_t*)0x7fff001fed6c = t419;
    *(uint8_t*)0x7fff001fed6b = t420;
    *(uint8_t*)0x7fff001fed6a = t421;
    *(uint8_t*)0x7fff001fed69 = t422;
    *(uint64_t*)0x7fff001fed68 = v7909;

    // 0x1423cca11: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t423;
    *(uint8_t*)0x7fff001fee1e = t424;
    *(uint8_t*)0x7fff001fee1d = t425;
    *(uint8_t*)0x7fff001fee1c = t426;
    *(uint8_t*)0x7fff001fee1b = t427;
    *(uint8_t*)0x7fff001fee1a = t428;
    *(uint8_t*)0x7fff001fee19 = t429;
    *(uint64_t*)0x7fff001fee18 = v8265;

    // 0x1423cca48: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t430;
    *(uint8_t*)0x7fff001fed76 = t431;
    *(uint8_t*)0x7fff001fed75 = t432;
    *(uint8_t*)0x7fff001fed74 = t433;
    *(uint8_t*)0x7fff001fed73 = t434;
    *(uint8_t*)0x7fff001fed72 = t435;
    *(uint8_t*)0x7fff001fed71 = t436;
    *(uint64_t*)0x7fff001fed70 = v8308;

    // 0x1423cca82: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v8387;

    // 0x1423ccabd: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t437;
    *(uint8_t*)0x7fff001fee06 = t438;
    *(uint8_t*)0x7fff001fee05 = t439;
    *(uint8_t*)0x7fff001fee04 = t440;
    *(uint8_t*)0x7fff001fee03 = t441;
    *(uint8_t*)0x7fff001fee02 = t442;
    *(uint8_t*)0x7fff001fee01 = t443;
    *(uint64_t*)0x7fff001fee00 = v8473;

    // 0x1423ccadd: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v8502;

    // 0x1423ccb1e: cmp ecx, dword ptr [rbp - 0x100]
    *(bytes<0>*)<sym> = 0x60;

    // 0x1423ccb3b: cmp r15d, dword ptr [rbp - 0xfc]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423ccbb4: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8745;

    // 0x1423ccc80: mov qword ptr [r9], r15
    *(uint8_t*)0x7fff001fee47 = t444;
    *(uint8_t*)0x7fff001fee46 = t445;
    *(uint8_t*)0x7fff001fee45 = t446;
    *(uint8_t*)0x7fff001fee44 = t447;
    *(uint8_t*)0x7fff001fee43 = t448;
    *(uint8_t*)0x7fff001fee42 = t449;
    *(uint8_t*)0x7fff001fee41 = t450;
    *(uint64_t*)0x7fff001fee40 = v8950;

    // 0x1423ccc87: mov qword ptr [r9 + 8], r15
    *(uint8_t*)0x7fff001fee4f = t451;
    *(uint8_t*)0x7fff001fee4e = t452;
    *(uint8_t*)0x7fff001fee4d = t453;
    *(uint8_t*)0x7fff001fee4c = t454;
    *(uint8_t*)0x7fff001fee4b = t455;
    *(uint8_t*)0x7fff001fee4a = t456;
    *(uint8_t*)0x7fff001fee49 = t457;
    *(uint64_t*)0x7fff001fee48 = v8963;

    // 0x1423ccc8b: mov qword ptr [r9 + 0x18], rdi
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v8528;

    // 0x1423ccc96: mov qword ptr [r9 + 0x10], rdi
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v8987;

    // 0x1423ccca1: mov qword ptr [r9 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t458;
    *(uint8_t*)0x7fff001fee76 = t459;
    *(uint8_t*)0x7fff001fee75 = t460;
    *(uint8_t*)0x7fff001fee74 = t461;
    *(uint8_t*)0x7fff001fee73 = t462;
    *(uint8_t*)0x7fff001fee72 = t463;
    *(uint8_t*)0x7fff001fee71 = t464;
    *(uint64_t*)0x7fff001fee70 = v9000;

    // 0x1423ccca5: mov qword ptr [r9 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t465;
    *(uint8_t*)0x7fff001fee96 = t466;
    *(uint8_t*)0x7fff001fee95 = t467;
    *(uint8_t*)0x7fff001fee94 = t468;
    *(uint8_t*)0x7fff001fee93 = t469;
    *(uint8_t*)0x7fff001fee92 = t470;
    *(uint8_t*)0x7fff001fee91 = t471;
    *(uint64_t*)0x7fff001fee90 = v8767;

    // 0x1423ccca9: mov qword ptr [r9 + 0x60], rax
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint64_t*)0x7fff001feea0 = v8802;

    // 0x1423cccad: mov qword ptr [r9 + 0x58], r14
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint64_t*)0x7fff001fee98 = v8790;

    // 0x1423cccb1: mov qword ptr [r9 + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t472;
    *(uint8_t*)0x7fff001feece = t473;
    *(uint8_t*)0x7fff001feecd = t474;
    *(uint8_t*)0x7fff001feecc = t475;
    *(uint8_t*)0x7fff001feecb = t476;
    *(uint8_t*)0x7fff001feeca = t477;
    *(uint8_t*)0x7fff001feec9 = t478;
    *(uint64_t*)0x7fff001feec8 = v8843;

    // 0x1423cccb8: mov qword ptr [r9 + 0xf0], r12
    *(uint8_t*)0x7fff001fef37 = 0xcd;
    *(uint8_t*)0x7fff001fef36 = 0xd3;
    *(uint8_t*)0x7fff001fef35 = 0x37;
    *(uint8_t*)0x7fff001fef34 = 0xc2;
    *(uint8_t*)0x7fff001fef33 = 0x31;
    *(uint8_t*)0x7fff001fef32 = 0x54;
    *(uint8_t*)0x7fff001fef31 = 0xb6;
    *(uint64_t*)0x7fff001fef30 = v8905;

    // 0x1423ccccb: movzx eax, al
    *(bytes<0>*)<sym> = t479;
    *(bytes<0>*)<sym> = t480;

    // 0x1423cccdc: mov qword ptr [r9 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t481;
    *(uint8_t*)0x7fff001fef3e = t482;
    *(uint8_t*)0x7fff001fef3d = t483;
    *(uint8_t*)0x7fff001fef3c = t484;
    *(uint8_t*)0x7fff001fef3b = t485;
    *(uint8_t*)0x7fff001fef3a = t486;
    *(uint8_t*)0x7fff001fef39 = t487;
    *(uint64_t*)0x7fff001fef38 = v9103;

    // 0x1423ccd59: mov qword ptr [r12 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t488;
    *(uint8_t*)0x7fff001fef66 = t489;
    *(uint8_t*)0x7fff001fef65 = t490;
    *(uint8_t*)0x7fff001fef64 = t491;
    *(uint8_t*)0x7fff001fef63 = t492;
    *(uint8_t*)0x7fff001fef62 = t493;
    *(uint8_t*)0x7fff001fef61 = t494;
    *(uint64_t*)0x7fff001fef60 = v9243;

    // 0x1423ccde0: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t495;
    *(uint8_t*)0x7fff001fefb6 = t496;
    *(uint8_t*)0x7fff001fefb5 = t497;
    *(uint8_t*)0x7fff001fefb4 = t498;
    *(uint8_t*)0x7fff001fefb3 = t499;
    *(uint8_t*)0x7fff001fefb2 = t500;
    *(uint8_t*)0x7fff001fefb1 = t501;
    *(uint64_t*)0x7fff001fefb0 = v9394;

    // 0x1423cce6a: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t502;
    *(uint8_t*)0x7fff001fefde = t503;
    *(uint8_t*)0x7fff001fefdd = t504;
    *(uint8_t*)0x7fff001fefdc = t505;
    *(uint8_t*)0x7fff001fefdb = t506;
    *(uint8_t*)0x7fff001fefda = t507;
    *(uint8_t*)0x7fff001fefd9 = t508;
    *(uint64_t*)0x7fff001fefd8 = v9559;

    // 0x1403e9595: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x95;
    *(uint64_t*)0x7fff001fee38 = 0x1403e959a;

    // 0x1403e95a2: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x95;
    *(uint64_t*)0x7fff001feff8 = 0x1403e95a6;

    // 0xcdd337c23154ca46: add byte ptr [rax], al
    *(uint8_t*)0xcdd337c23154b62c = 0x68;
```
