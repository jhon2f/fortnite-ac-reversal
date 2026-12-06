# Devirtualized pseudocode — chain adll_182223dd9

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x182223dd9` |
| seed | `0x1c556c7328622e8a` |
| insns_emulated | `958` |
| expected_insns | `867` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18005c69d)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18005c69d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 849 |
| raw mem_writes | 1140 |
| stmts after lifting | 1989 |
| constant-only writes before fold | 1031 |
| constant-only writes after fold  | 1031 |
| byte-stores coalesced | 112 |
| stmts killed by DCE | 505 |
| CSE duplicate RHS avoided | 15 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.06 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x8b49c41cd1dd4635
   rdx = 0x4fe5a56b725c4d20
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18005c69d
```

## CSE common sub-expressions

```
    t1 = (v2826 - v2820)
    t2 = (v3175 - v2805)
    t3 = (v3266 + v3000)
    t4 = (v3268 + v3259)
    t5 = (v3361 - v3043)
    t6 = (v3363 - v3310)
    t7 = (v3379 + v3371)
    t8 = (v3389 + v3310)
    t9 = (v3403 - v3393)
   t10 = (v3418 + v3410)
   t11 = (v3436 - v3393)
   t12 = (v3443 - v3430)
   t13 = (v3470 + v3451)
   t14 = (v3393 + v3043)
   t15 = (v3480 + v3430)
   t16 = (v3512 + v3276)
   t17 = -(v3519)
   t18 = (v3535 + v3527)
   t19 = (v3558 + v3519)
   t20 = (v3581 & v3579)
   t21 = (0x8 + v2805)
   t22 = (v3590 & v3579)
   t23 = (v2805 >> 0x23)
   t24 = zext<?>(v3646)
   t25 = (v3647 << 0x23)
   t26 = (v3592 + v3664)
   t27 = (v3672 + v3655)
   t28 = (v3680 - v3043)
   t29 = (v3688 - v3715)
   t30 = (v3715 + v3624)
   t31 = (v3752 - v3727)
   t32 = (v3759 - v3735)
   t33 = (v3775 + v3767)
   t34 = (v3727 + v3043)
   t35 = (v3785 + v3735)
   t36 = (v3815 - v3813)
   t37 = (v3817 - v3844)
   t38 = (v3859 + v3851)
   t39 = (v3844 + v3813)
   t40 = (v4267 ^ v4263)
   t41 = (v4269 * v4263)
   t42 = (v4280 >> 0x3c)
   t43 = (v4289 >> 0x20)
   t44 = (v4291 >> (zext<64>(extract<7:0>(v4282)) & 0x3f))
   t45 = (v4298 ^ v4276)
   t46 = (v4323 * v4263)
   t47 = (v4336 ^ v4334)
   t48 = (v4338 * v4334)
   t49 = (v4349 >> 0x3c)
   t50 = (v4358 >> 0x20)
   t51 = (v4360 >> (zext<64>(extract<7:0>(v4351)) & 0x3f))
   t52 = (v4367 ^ v4345)
   t53 = (v4374 * v4334)
   t54 = (v4381 ^ v4330)
   t55 = (v4392 ^ v4385)
   t56 = (v4403 ^ v4401)
   t57 = (v4405 * v4401)
   t58 = (v4416 >> 0x3c)
   t59 = (v4425 >> 0x20)
   t60 = (v4427 >> (zext<64>(extract<7:0>(v4418)) & 0x3f))
   t61 = (v4434 ^ v4412)
   t62 = (v4441 * v4401)
   t63 = (v4448 ^ v4330)
   t64 = (v4459 ^ v4452)
   t65 = (v4461 | v4394)
   t66 = concat(extract<63:8>(v4394), ((v4528 == 1) ? 0x1 : 0x0))
   t67 = (v4534 ^ v4532)
   t68 = (v4536 * v4532)
   t69 = (v4547 >> 0x3c)
   t70 = (v4556 >> 0x20)
   t71 = (v4558 >> (zext<64>(extract<7:0>(v4549)) & 0x3f))
   t72 = (v4565 ^ v4543)
   t73 = (v4587 * v4532)
   t74 = concat(0x0, (0x1 & ((v4528 == 1) ? 0x1 : 0x0)))
   t75 = (v4594 ^ v4330)
   t76 = concat(0x0, ((v4629 == 1) ? 0x1 : 0x0))
   t77 = (v4637 ^ v4635)
   t78 = (v4639 * v4635)
   t79 = (v4650 >> 0x3c)
   t80 = (v4659 >> 0x20)
   t81 = (v4661 >> (zext<64>(extract<7:0>(v4652)) & 0x3f))
   t82 = zext<?>(v4676)
   t83 = zext<?>(v4679)
   t84 = (v4668 ^ v4646)
   t85 = (v4698 * v4635)
   t86 = (v4705 ^ v4330)
   t87 = (v4735 - v4727)
   t88 = (v4745 + v4737)
   t89 = (v4747 * v4680)
   t90 = (v4755 + v4727)
   t91 = -(v5041)
   t92 = (v5051 - v4759)
   t93 = (v5184 - v5078)
   t94 = (v5196 + v5186)
   t95 = (v5043 - v5227)
   t96 = (v5285 + v5235)
   t97 = (v5602 - v5604)
   t98 = (v5624 - v5631)
   t99 = (v5652 + v5644)
  t100 = -(v5687)
  t101 = (v5708 - v5604)
  t102 = (v5710 + v3167)
  t103 = (v5750 - v5752)
  t104 = (v5743 - v5768)
  t105 = (v5789 + v5781)
  t106 = -(v5822)
  t107 = (v5824 - v5752)
  t108 = (v5754 - v5814)
  t109 = (v5606 - v5679)
  t110 = (v5186 + v5963)
  t111 = (v6007 + v5999)
  t112 = (v4759 + v2792)
  t113 = (v6017 + v5227)
  t114 = (v6041 + v6033)
  t115 = (v6121 - v6119)
  t116 = (v6135 - v6119)
  t117 = (v6119 + v6157)
  t118 = (v6123 - v6157)
  t119 = (v6183 * v6173)
  t120 = (v6165 + v6185)
  t121 = (v6157 + v6185)
  t122 = (v6173 - v6185)
  t123 = -(v6197)
  t124 = (v6189 + v6225)
  t125 = (v6205 - v6225)
  t126 = (v6213 - v6225)
  t127 = (v6345 + v5768)
  t128 = (v6355 * v6357)
  t129 = (v5855 - v6359)
  t130 = (v6357 - v6359)
  t131 = (v6375 - v6371)
  t132 = (v6347 + v6359)
  t133 = (v6399 - v6359)
  t134 = (v6417 - v6371)
  t135 = (v6371 + v6391)
  t136 = (v6521 * v6532)
  t137 = (v6546 - v6540)
  t138 = (v6564 + v6540)
  t139 = (v6532 - v6568)
  t140 = -(v6606)
  t141 = (v6673 + v5631)
  t142 = (v6707 * v6517)
  t143 = (v6517 * v6719)
  t144 = (v6725 - v6721)
  t145 = (v6719 - v6721)
  t146 = (v6739 - v6735)
  t147 = (v6675 + v6721)
  t148 = (v6763 - v6721)
  t149 = (v6781 - v6735)
  t150 = (v6735 + v6755)
  t151 = (v6932 - v6930)
  t152 = (v6942 + v6934)
  t153 = (v6964 - v6956)
  t154 = (v6974 + v6966)
  t155 = (v6956 + v2792)
  t156 = (v6992 + v6984)
  t157 = (v6697 - v6715)
  t158 = (v7033 + v7025)
  t159 = (v7025 - v7043)
  t160 = (v7055 + v7047)
  t161 = (v7077 + v7069)
  t162 = (v7099 + v7091)
  t163 = (v7121 + v6715)
  t164 = (v7129 + v7043)
  t165 = (v7169 + v7161)
  t166 = (v7171 + v6055)
  t167 = (v7333 * v7331)
  t168 = (v7339 >> 0x20)
  t169 = (v7348 >> 0x3c)
  t170 = (v7341 >> (zext<64>(extract<7:0>(v7350)) & 0x3f))
  t171 = (v7357 ^ v7335)
  t172 = (v7364 * v7331)
  t173 = (v7371 ^ v7223)
  t174 = (v7382 * v7375)
  t175 = (v7388 ^ v7384)
  t176 = (v7375 * v7405)
  t177 = (v7411 ^ v7407)
  t178 = (v7430 * v7329)
  t179 = extract<127:64>((zext<?>(v7430) * zext<?>(v7329)))
  t180 = extract<63:0>(bvudiv(concat(v7433, v7432), zext<?>(v7233)))
  t181 = extract<63:0>(bvurem(concat(v7433, v7432), zext<?>(v7233)))
  t182 = extract<63:56>(v2056)
  t183 = extract<55:48>(v2056)
  t184 = extract<47:40>(v2056)
  t185 = extract<39:32>(v2056)
  t186 = extract<31:24>(v2056)
  t187 = extract<23:16>(v2056)
  t188 = extract<15:8>(v2056)
  t189 = extract<63:56>(v2055)
  t190 = extract<55:48>(v2055)
  t191 = extract<47:40>(v2055)
  t192 = extract<39:32>(v2055)
  t193 = extract<31:24>(v2055)
  t194 = extract<23:16>(v2055)
  t195 = extract<15:8>(v2055)
  t196 = extract<63:56>(v2049)
  t197 = extract<55:48>(v2049)
  t198 = extract<47:40>(v2049)
  t199 = extract<39:32>(v2049)
  t200 = extract<31:24>(v2049)
  t201 = extract<23:16>(v2049)
  t202 = extract<15:8>(v2049)
  t203 = extract<63:56>(v2053)
  t204 = extract<55:48>(v2053)
  t205 = extract<47:40>(v2053)
  t206 = extract<39:32>(v2053)
  t207 = extract<31:24>(v2053)
  t208 = extract<23:16>(v2053)
  t209 = extract<15:8>(v2053)
  t210 = extract<63:56>(v2054)
  t211 = extract<55:48>(v2054)
  t212 = extract<47:40>(v2054)
  t213 = extract<39:32>(v2054)
  t214 = extract<31:24>(v2054)
  t215 = extract<23:16>(v2054)
  t216 = extract<15:8>(v2054)
  t217 = extract<63:56>(v2050)
  t218 = extract<55:48>(v2050)
  t219 = extract<47:40>(v2050)
  t220 = extract<39:32>(v2050)
  t221 = extract<31:24>(v2050)
  t222 = extract<23:16>(v2050)
  t223 = extract<15:8>(v2050)
  t224 = extract<63:56>(v2059)
  t225 = extract<55:48>(v2059)
  t226 = extract<47:40>(v2059)
  t227 = extract<39:32>(v2059)
  t228 = extract<31:24>(v2059)
  t229 = extract<23:16>(v2059)
  t230 = extract<15:8>(v2059)
  t231 = extract<63:56>(v2058)
  t232 = extract<55:48>(v2058)
  t233 = extract<47:40>(v2058)
  t234 = extract<39:32>(v2058)
  t235 = extract<31:24>(v2058)
  t236 = extract<23:16>(v2058)
  t237 = extract<15:8>(v2058)
  t238 = extract<63:56>(v2057)
  t239 = extract<55:48>(v2057)
  t240 = extract<47:40>(v2057)
  t241 = extract<39:32>(v2057)
  t242 = extract<31:24>(v2057)
  t243 = extract<23:16>(v2057)
  t244 = extract<15:8>(v2057)
  t245 = extract<63:56>(v2048)
  t246 = extract<55:48>(v2048)
  t247 = extract<47:40>(v2048)
  t248 = extract<39:32>(v2048)
  t249 = extract<31:24>(v2048)
  t250 = extract<23:16>(v2048)
  t251 = extract<15:8>(v2048)
  t252 = extract<63:56>(v2051)
  t253 = extract<55:48>(v2051)
  t254 = extract<47:40>(v2051)
  t255 = extract<39:32>(v2051)
  t256 = extract<31:24>(v2051)
  t257 = extract<23:16>(v2051)
  t258 = extract<15:8>(v2051)
  t259 = extract<63:56>(v2820)
  t260 = extract<55:48>(v2820)
  t261 = extract<47:40>(v2820)
  t262 = extract<39:32>(v2820)
  t263 = extract<31:24>(v2820)
  t264 = extract<23:16>(v2820)
  t265 = extract<15:8>(v2820)
  t266 = extract<63:56>(v2877)
  t267 = extract<55:48>(v2877)
  t268 = extract<47:40>(v2877)
  t269 = extract<39:32>(v2877)
  t270 = extract<31:24>(v2877)
  t271 = extract<23:16>(v2877)
  t272 = extract<15:8>(v2877)
  t273 = extract<63:56>(v2961)
  t274 = extract<55:48>(v2961)
  t275 = extract<47:40>(v2961)
  t276 = extract<39:32>(v2961)
  t277 = extract<31:24>(v2961)
  t278 = extract<23:16>(v2961)
  t279 = extract<15:8>(v2961)
  t280 = extract<63:56>(v2974)
  t281 = extract<55:48>(v2974)
  t282 = extract<47:40>(v2974)
  t283 = extract<39:32>(v2974)
  t284 = extract<31:24>(v2974)
  t285 = extract<23:16>(v2974)
  t286 = extract<15:8>(v2974)
  t287 = extract<63:56>(v2987)
  t288 = extract<55:48>(v2987)
  t289 = extract<47:40>(v2987)
  t290 = extract<39:32>(v2987)
  t291 = extract<31:24>(v2987)
  t292 = extract<23:16>(v2987)
  t293 = extract<15:8>(v2987)
  t294 = extract<63:56>(v3002)
  t295 = extract<55:48>(v3002)
  t296 = extract<47:40>(v3002)
  t297 = extract<39:32>(v3002)
  t298 = extract<31:24>(v3002)
  t299 = extract<23:16>(v3002)
  t300 = extract<15:8>(v3002)
  t301 = extract<63:56>(v3015)
  t302 = extract<55:48>(v3015)
  t303 = extract<47:40>(v3015)
  t304 = extract<39:32>(v3015)
  t305 = extract<31:24>(v3015)
  t306 = extract<23:16>(v3015)
  t307 = extract<15:8>(v3015)
  t308 = extract<63:56>(v3028)
  t309 = extract<55:48>(v3028)
  t310 = extract<47:40>(v3028)
  t311 = extract<39:32>(v3028)
  t312 = extract<31:24>(v3028)
  t313 = extract<23:16>(v3028)
  t314 = extract<15:8>(v3028)
  t315 = extract<63:56>(v3000)
  t316 = extract<55:48>(v3000)
  t317 = extract<47:40>(v3000)
  t318 = extract<39:32>(v3000)
  t319 = extract<31:24>(v3000)
  t320 = extract<23:16>(v3000)
  t321 = extract<15:8>(v3000)
  t322 = extract<63:56>(v3289)
  t323 = extract<55:48>(v3289)
  t324 = extract<47:40>(v3289)
  t325 = extract<39:32>(v3289)
  t326 = extract<31:24>(v3289)
  t327 = extract<23:16>(v3289)
  t328 = extract<15:8>(v3289)
  t329 = extract<63:56>(v3537)
  t330 = extract<55:48>(v3537)
  t331 = extract<47:40>(v3537)
  t332 = extract<39:32>(v3537)
  t333 = extract<31:24>(v3537)
  t334 = extract<23:16>(v3537)
  t335 = extract<15:8>(v3537)
  t336 = extract<63:56>(v3560)
  t337 = extract<55:48>(v3560)
  t338 = extract<47:40>(v3560)
  t339 = extract<39:32>(v3560)
  t340 = extract<31:24>(v3560)
  t341 = extract<23:16>(v3560)
  t342 = extract<15:8>(v3560)
  t343 = extract<63:56>(v3603)
  t344 = extract<55:48>(v3603)
  t345 = extract<47:40>(v3603)
  t346 = extract<39:32>(v3603)
  t347 = extract<31:24>(v3603)
  t348 = extract<23:16>(v3603)
  t349 = extract<15:8>(v3603)
  t350 = (v3592 - v3583)
  t351 = (extract<31:0>(v3631) + zext<?>(v3640))
  t352 = extract<63:56>(v3881)
  t353 = extract<55:48>(v3881)
  t354 = extract<47:40>(v3881)
  t355 = extract<39:32>(v3881)
  t356 = extract<31:24>(v3881)
  t357 = extract<23:16>(v3881)
  t358 = extract<15:8>(v3881)
  t359 = extract<63:56>(v4213)
  t360 = extract<55:48>(v4213)
  t361 = extract<47:40>(v4213)
  t362 = extract<39:32>(v4213)
  t363 = extract<31:24>(v4213)
  t364 = extract<23:16>(v4213)
  t365 = extract<15:8>(v4213)
  t366 = extract<63:56>(v4574)
  t367 = extract<55:48>(v4574)
  t368 = extract<47:40>(v4574)
  t369 = extract<39:32>(v4574)
  t370 = extract<31:24>(v4574)
  t371 = extract<23:16>(v4574)
  t372 = extract<15:8>(v4574)
  t373 = (v4607 - v4614)
  t374 = (0x1 & ((v4528 == 1) ? 0x1 : 0x0))
  t375 = zext<?>(v4675)
  t376 = (extract<31:0>(v4633) & v4676)
  t377 = extract<63:56>(v4680)
  t378 = extract<55:48>(v4680)
  t379 = extract<47:40>(v4680)
  t380 = extract<39:32>(v4680)
  t381 = extract<31:24>(v4679)
  t382 = extract<23:16>(v4679)
  t383 = extract<15:8>(v4679)
  t384 = extract<63:56>(v4709)
  t385 = extract<55:48>(v4709)
  t386 = extract<47:40>(v4709)
  t387 = extract<39:32>(v4709)
  t388 = extract<31:24>(v4709)
  t389 = extract<23:16>(v4709)
  t390 = extract<15:8>(v4709)
  t391 = extract<63:56>(v5631)
  t392 = extract<55:48>(v5631)
  t393 = extract<47:40>(v5631)
  t394 = extract<39:32>(v5631)
  t395 = extract<31:24>(v5631)
  t396 = extract<23:16>(v5631)
  t397 = extract<15:8>(v5631)
  t398 = extract<63:56>(v5664)
  t399 = extract<55:48>(v5664)
  t400 = extract<47:40>(v5664)
  t401 = extract<39:32>(v5664)
  t402 = extract<31:24>(v5664)
  t403 = extract<23:16>(v5664)
  t404 = extract<15:8>(v5664)
  t405 = extract<63:56>(v5689)
  t406 = extract<55:48>(v5689)
  t407 = extract<47:40>(v5689)
  t408 = extract<39:32>(v5689)
  t409 = extract<31:24>(v5689)
  t410 = extract<23:16>(v5689)
  t411 = extract<15:8>(v5689)
  t412 = extract<63:56>(v5722)
  t413 = extract<55:48>(v5722)
  t414 = extract<47:40>(v5722)
  t415 = extract<39:32>(v5722)
  t416 = extract<31:24>(v5722)
  t417 = extract<23:16>(v5722)
  t418 = extract<15:8>(v5722)
  t419 = extract<63:56>(v5768)
  t420 = extract<55:48>(v5768)
  t421 = extract<47:40>(v5768)
  t422 = extract<39:32>(v5768)
  t423 = extract<31:24>(v5768)
  t424 = extract<23:16>(v5768)
  t425 = extract<15:8>(v5768)
  t426 = extract<63:56>(v5799)
  t427 = extract<55:48>(v5799)
  t428 = extract<47:40>(v5799)
  t429 = extract<39:32>(v5799)
  t430 = extract<31:24>(v5799)
  t431 = extract<23:16>(v5799)
  t432 = extract<15:8>(v5799)
  t433 = extract<63:56>(v5824)
  t434 = extract<55:48>(v5824)
  t435 = extract<47:40>(v5824)
  t436 = extract<39:32>(v5824)
  t437 = extract<31:24>(v5824)
  t438 = extract<23:16>(v5824)
  t439 = extract<15:8>(v5824)
  t440 = extract<63:56>(v5863)
  t441 = extract<55:48>(v5863)
  t442 = extract<47:40>(v5863)
  t443 = extract<39:32>(v5863)
  t444 = extract<31:24>(v5863)
  t445 = extract<23:16>(v5863)
  t446 = extract<15:8>(v5863)
  t447 = extract<63:56>(v5882)
  t448 = extract<55:48>(v5882)
  t449 = extract<47:40>(v5882)
  t450 = extract<39:32>(v5882)
  t451 = extract<31:24>(v5882)
  t452 = extract<23:16>(v5882)
  t453 = extract<15:8>(v5882)
  t454 = extract<63:56>(v6055)
  t455 = extract<55:48>(v6055)
  t456 = extract<47:40>(v6055)
  t457 = extract<39:32>(v6055)
  t458 = extract<31:24>(v6055)
  t459 = extract<23:16>(v6055)
  t460 = extract<15:8>(v6055)
  t461 = extract<63:56>(v6321)
  t462 = extract<55:48>(v6321)
  t463 = extract<47:40>(v6321)
  t464 = extract<39:32>(v6321)
  t465 = extract<31:24>(v6321)
  t466 = extract<23:16>(v6321)
  t467 = extract<15:8>(v6321)
  t468 = extract<63:56>(v6311)
  t469 = extract<55:48>(v6311)
  t470 = extract<47:40>(v6311)
  t471 = extract<39:32>(v6311)
  t472 = extract<31:24>(v6311)
  t473 = extract<23:16>(v6311)
  t474 = extract<15:8>(v6311)
  t475 = extract<63:56>(v6496)
  t476 = extract<55:48>(v6496)
  t477 = extract<47:40>(v6496)
  t478 = extract<39:32>(v6496)
  t479 = extract<31:24>(v6496)
  t480 = extract<23:16>(v6496)
  t481 = extract<15:8>(v6496)
  t482 = extract<63:56>(v6654)
  t483 = extract<55:48>(v6654)
  t484 = extract<47:40>(v6654)
  t485 = extract<39:32>(v6654)
  t486 = extract<31:24>(v6654)
  t487 = extract<23:16>(v6654)
  t488 = extract<15:8>(v6654)
  t489 = extract<63:56>(v6849)
  t490 = extract<55:48>(v6849)
  t491 = extract<47:40>(v6849)
  t492 = extract<39:32>(v6849)
  t493 = extract<31:24>(v6849)
  t494 = extract<23:16>(v6849)
  t495 = extract<15:8>(v6849)
  t496 = extract<63:56>(v6911)
  t497 = extract<55:48>(v6911)
  t498 = extract<47:40>(v6911)
  t499 = extract<39:32>(v6911)
  t500 = extract<31:24>(v6911)
  t501 = extract<23:16>(v6911)
  t502 = extract<15:8>(v6911)
  t503 = extract<63:56>(v7006)
  t504 = extract<55:48>(v7006)
  t505 = extract<47:40>(v7006)
  t506 = extract<39:32>(v7006)
  t507 = extract<31:24>(v7006)
  t508 = extract<23:16>(v7006)
  t509 = extract<15:8>(v7006)
  t510 = extract<63:56>(v7259)
  t511 = extract<55:48>(v7259)
  t512 = extract<47:40>(v7259)
  t513 = extract<39:32>(v7259)
  t514 = extract<31:24>(v7259)
  t515 = extract<23:16>(v7259)
  t516 = extract<15:8>(v7259)
  t517 = extract<63:56>(v7249)
  t518 = extract<55:48>(v7249)
  t519 = extract<47:40>(v7249)
  t520 = extract<39:32>(v7249)
  t521 = extract<31:24>(v7249)
  t522 = extract<23:16>(v7249)
  t523 = extract<15:8>(v7249)
  t524 = extract<63:56>(v7215)
  t525 = extract<55:48>(v7215)
  t526 = extract<47:40>(v7215)
  t527 = extract<39:32>(v7215)
  t528 = extract<31:24>(v7215)
  t529 = extract<23:16>(v7215)
  t530 = extract<15:8>(v7215)
  t531 = (v7271 & v7390)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18221a0f4: pop rax
    rax = v2497;

    // 0x18221a122: pop rbx
    rbx = v2056;

    // 0x18221a123: pop rax
    rax = v2598;

    // 0x182247d91: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x182262063: mov rbp, rsp
    rbp = v2770;

    // 0x18226206d: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x182262078: mov rbx, qword ptr [r12 + 8]
    rbx = v2056;

    // 0x182262086: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2054;

    // 0x18226208b: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2731;

    // 0x18226209a: mov rdx, r14
    rdx = v2824;

    // 0x18226209d: sub rdx, rdi
    rdx = t1;

    // 0x1822620be: mov rax, qword ptr [r12 + 0x28]
    rax = v2055;

    // 0x1822620fa: or r11, rsi
    r11 = v2864;

    // 0x182262101: mov rax, qword ptr [r12 + 0x30]
    rax = v2049;

    // 0x18226210d: mov rax, qword ptr [r12 + 0x38]
    rax = v2053;

    // 0x182262116: mov rax, qword ptr [r12 + 0x68]
    rax = v2050;

    // 0x18226211f: mov rax, qword ptr [r12 + 0xd8]
    rax = v2059;

    // 0x182262127: mov rsi, qword ptr [r12 + 0x118]
    rsi = v2058;

    // 0x182262133: mov rsi, qword ptr [r12 + 0x160]
    rsi = v2048;

    // 0x182262142: mov rsi, qword ptr [r12 + 0x168]
    rsi = v2051;

    // 0x18226214e: mov r9, qword ptr [r12 + 0x188]
    r9 = v2598;

    // 0x182262156: mov r13, qword ptr [r12 + 0x190]
    r13 = v2652;

    // 0x18226216c: mov r8, rdx
    r8 = v3045;

    // 0x182262187: or rdx, r10
    rdx = v3060;

    // 0x1822621a7: mov rdi, r14
    rdi = v2824;

    // 0x1822621cf: mov rdx, r14
    rdx = v2824;

    // 0x1822621d2: sub rdx, rbx
    rdx = t2;

    // 0x1822621ed: mov rdx, r14
    rdx = v3209;

    // 0x182262207: add r10, rdi
    r10 = v3241;

    // 0x182262221: add rdi, rax
    rdi = t3;

    // 0x182262224: mov rsi, rax
    rsi = v3000;

    // 0x18226222b: add rdi, rdx
    rdi = t4;

    // 0x182262269: mov r15, rbx
    r15 = v2805;

    // 0x18226226c: sub r15, r13
    r15 = t5;

    // 0x18226226f: sub r15, r8
    r15 = t6;

    // 0x18226227c: add rdi, r15
    rdi = t7;

    // 0x18226227f: imul rdi, rax
    rdi = v3381;

    // 0x182262283: add rdi, r8
    rdi = t8;

    // 0x182262293: sub r8, rdi
    r8 = t9;

    // 0x1822622a0: add r15, r8
    r15 = t10;

    // 0x1822622a3: mov rax, qword ptr [rbp - 0x18]
    rax = v2907;

    // 0x1822622a7: imul r15, rax
    r15 = v3420;

    // 0x1822622b8: sub r8, rdi
    r8 = t11;

    // 0x1822622bb: sub r8, r15
    r8 = t12;

    // 0x1822622cf: add r12, r8
    r12 = t13;

    // 0x1822622d2: add rdi, r13
    rdi = t14;

    // 0x1822622d5: add rdi, r15
    rdi = t15;

    // 0x1822622d8: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2864;

    // 0x1822622e0: add rdi, r12
    rdi = v3488;

    // 0x1822622f0: add r8, rsi
    r8 = t16;

    // 0x1822622f3: sub r9, r8
    r9 = t17;

    // 0x182262300: add r15, r9
    r15 = t18;

    // 0x182262303: mov r12, r15
    r12 = v3537;

    // 0x182262317: add rsi, r8
    rsi = t19;

    // 0x18226232b: mov r15, rbx
    r15 = v2805;

    // 0x18226232e: and r15, r8
    r15 = t20;

    // 0x182262331: lea r9, [rbx + 8]
    r9 = t21;

    // 0x182262335: and r9, r8
    r9 = t22;

    // 0x18226233c: add r12, rsi
    r12 = v3560;

    // 0x182262350: shr rbx, 0x23
    rbx = t23;

    // 0x182262357: adc ebx, 0
    rbx = t24;

    // 0x18226235a: shl rbx, 0x23
    rbx = t25;

    // 0x18226236b: add r9, r15
    r9 = t26;

    // 0x18226236e: add r9, rbx
    r9 = t27;

    // 0x18226237b: sub r9, r13
    r9 = t28;

    // 0x18226237e: imul r9, qword ptr [rbp - 0x20]
    r9 = v3707;

    // 0x182262383: sub r15, r9
    r15 = t29;

    // 0x182262386: add r9, r12
    r9 = t30;

    // 0x182262389: imul r15, rax
    r15 = v3719;

    // 0x18226239e: sub rbx, r9
    rbx = t31;

    // 0x1822623a1: sub rbx, r15
    rbx = t32;

    // 0x1822623ae: add r14, rbx
    r14 = t33;

    // 0x1822623b1: add r9, r13
    r9 = t34;

    // 0x1822623b4: add r9, r15
    r9 = t35;

    // 0x1822623bb: add r9, r14
    r9 = v3793;

    // 0x1822623be: mov rax, qword ptr [rbp - 0x28]
    rax = v2974;

    // 0x1822623c9: sub rdx, rax
    rdx = t36;

    // 0x1822623cc: mov r8, r11
    r8 = v2950;

    // 0x1822623e4: sub rdx, r8
    rdx = t37;

    // 0x1822623f1: add rbx, rdx
    rbx = t38;

    // 0x1822623f8: add r8, rax
    r8 = t39;

    // 0x1822623fb: add r8, rbx
    r8 = v3873;

    // 0x18226240f: mov rax, qword ptr [rbp - 0x70]
    rax = v2807;

    // 0x182262413: mov r14, rax
    r14 = v3902;

    // 0x18226241d: mov rcx, r14
    rcx = v3913;

    // 0x182262424: mov rbx, r14
    rbx = v3913;

    // 0x18226243b: mov r12, rax
    r12 = v3902;

    // 0x182262445: mov rcx, r12
    rcx = v3960;

    // 0x18226244c: mov r14, r12
    r14 = v3960;

    // 0x18226246e: mov r12, rax
    r12 = v3902;

    // 0x182262478: mov rcx, r12
    rcx = v4022;

    // 0x18226247f: mov r13, r12
    r13 = v4022;

    // 0x1822624b7: mov r12, rax
    r12 = v3902;

    // 0x1822624c1: mov rcx, r12
    rcx = v4099;

    // 0x1822624c8: mov r13, r12
    r13 = v4099;

    // 0x1822624fd: mov r12, rax
    r12 = v3902;

    // 0x182262507: mov rcx, r12
    rcx = v4182;

    // 0x18226250e: mov r13, r12
    r13 = v4182;

    // 0x182262515: shr r13, cl
    r13 = v4197;

    // 0x182262522: mov r8, qword ptr [rbp - 0x90]
    r8 = v3289;

    // 0x182262554: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3000;

    // 0x182262558: mov r15, rdx
    r15 = v4265;

    // 0x18226255b: xor r15, rbx
    r15 = t40;

    // 0x18226255e: imul r15, rbx
    r15 = t41;

    // 0x182262562: mov rcx, r15
    rcx = v4276;

    // 0x182262565: shr rcx, 0x3c
    rcx = t42;

    // 0x182262569: mov r10, r15
    r10 = v4276;

    // 0x18226256c: shr r10, 0x20
    r10 = t43;

    // 0x182262570: shr r10, cl
    r10 = t44;

    // 0x18226257d: xor r10, r15
    r10 = t45;

    // 0x182262580: imul r10, rbx
    r10 = t46;

    // 0x18226258e: mov r14, rdx
    r14 = v4265;

    // 0x182262591: xor r14, rbx
    r14 = t47;

    // 0x182262594: imul r14, rbx
    r14 = t48;

    // 0x182262598: mov rcx, r14
    rcx = v4345;

    // 0x18226259b: shr rcx, 0x3c
    rcx = t49;

    // 0x18226259f: mov r15, r14
    r15 = v4345;

    // 0x1822625a2: shr r15, 0x20
    r15 = t50;

    // 0x1822625a6: shr r15, cl
    r15 = t51;

    // 0x1822625a9: xor r15, r14
    r15 = t52;

    // 0x1822625ac: imul r15, rbx
    r15 = t53;

    // 0x1822625b0: xor r15, r10
    r15 = t54;

    // 0x1822625bd: xor r14, r15
    r14 = t55;

    // 0x1822625ca: mov r15, rdx
    r15 = v4265;

    // 0x1822625cd: xor r15, rbx
    r15 = t56;

    // 0x1822625d0: imul r15, rbx
    r15 = t57;

    // 0x1822625d4: mov rcx, r15
    rcx = v4412;

    // 0x1822625d7: shr rcx, 0x3c
    rcx = t58;

    // 0x1822625db: mov r12, r15
    r12 = v4412;

    // 0x1822625de: shr r12, 0x20
    r12 = t59;

    // 0x1822625e2: shr r12, cl
    r12 = t60;

    // 0x1822625e5: xor r12, r15
    r12 = t61;

    // 0x1822625e8: imul r12, rbx
    r12 = t62;

    // 0x1822625ec: xor r12, r10
    r12 = t63;

    // 0x1822625f9: xor rcx, r12
    rcx = t64;

    // 0x182262600: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2822;

    // 0x18226260d: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3348;

    // 0x182262621: sub rbx, r11
    rbx = v4509;

    // 0x182262624: imul rbx, rax
    rbx = v4511;

    // 0x182262628: or rcx, r14
    rcx = t65;

    // 0x18226262b: sete r14b
    r14 = t66;

    // 0x182262639: mov r12, rdx
    r12 = v4265;

    // 0x18226263c: xor r12, r15
    r12 = t67;

    // 0x18226263f: imul r12, r15
    r12 = t68;

    // 0x182262643: mov rcx, r12
    rcx = v4543;

    // 0x182262646: shr rcx, 0x3c
    rcx = t69;

    // 0x18226264a: mov r13, r12
    r13 = v4543;

    // 0x18226264d: shr r13, 0x20
    r13 = t70;

    // 0x182262651: shr r13, cl
    r13 = t71;

    // 0x18226265e: mov rax, qword ptr [rbp - 0x40]
    rax = v3603;

    // 0x182262666: xor r13, r12
    r13 = t72;

    // 0x182262669: imul r13, r15
    r13 = t73;

    // 0x18226266d: and sil, r14b
    rsi = t74;

    // 0x182262670: mov r14, rsi
    r14 = v4598;

    // 0x182262673: xor r13, r10
    r13 = t75;

    // 0x182262685: sete sil
    rsi = t76;

    // 0x182262689: mov r8, rsi
    r8 = v4631;

    // 0x182262696: mov rax, rdx
    rax = v4265;

    // 0x182262699: xor rax, rdi
    rax = t77;

    // 0x18226269c: imul rax, rdi
    rax = t78;

    // 0x1822626a0: mov rcx, rax
    rcx = v4646;

    // 0x1822626a3: shr rcx, 0x3c
    rcx = t79;

    // 0x1822626a7: mov rsi, rax
    rsi = v4646;

    // 0x1822626aa: shr rsi, 0x20
    rsi = t80;

    // 0x1822626ae: shr rsi, cl
    rsi = t81;

    // 0x1822626b1: movzx ecx, r14b
    rcx = t82;

    // 0x1822626b5: and r8d, ecx
    r8 = t83;

    // 0x1822626bf: xor rsi, rax
    rsi = t84;

    // 0x1822626c2: imul rsi, rdi
    rsi = t85;

    // 0x1822626c6: xor rsi, r10
    rsi = t86;

    // 0x1822626d0: add rbx, r11
    rbx = v4519;

    // 0x1822626d3: mov rax, rsi
    rax = v4709;

    // 0x1822626d6: sub rax, rbx
    rax = t87;

    // 0x1822626e3: add r14, rax
    r14 = t88;

    // 0x1822626e6: imul r14, r8
    r14 = t89;

    // 0x1822626ea: add r14, rbx
    r14 = t90;

    // 0x1822626f7: mov r12, qword ptr [rbp - 0x70]
    r12 = v2807;

    // 0x1822626fb: mov rdi, r12
    rdi = v4769;

    // 0x182262705: mov rcx, rdi
    rcx = v4780;

    // 0x18226270c: mov rax, rdi
    rax = v4780;

    // 0x182262720: mov r10, r12
    r10 = v4769;

    // 0x18226272a: mov rcx, r10
    rcx = v4820;

    // 0x182262731: mov rbx, r10
    rbx = v4820;

    // 0x182262763: mov r8, r12
    r8 = v4769;

    // 0x18226276d: mov rcx, r8
    rcx = v4898;

    // 0x182262774: mov r10, r8
    r10 = v4898;

    // 0x18226279f: mov r10, r12
    r10 = v4769;

    // 0x1822627a9: mov rcx, r10
    rcx = v4965;

    // 0x1822627b0: mov rbx, r10
    rbx = v4965;

    // 0x1822627d4: mov r8, qword ptr [rbp - 0x18]
    r8 = v2907;

    // 0x1822627db: mov r15, qword ptr [rbp - 0x30]
    r15 = v2822;

    // 0x1822627e2: mov rdx, r14
    rdx = v4759;

    // 0x1822627e5: neg rdx
    rdx = t91;

    // 0x1822627f2: sub r10, r14
    r10 = t92;

    // 0x1822627fc: imul r10, rsi
    r10 = v5053;

    // 0x182262800: mov rbx, r10
    rbx = v5074;

    // 0x18226281f: mov r9, rcx
    r9 = v5095;

    // 0x182262830: mov rdi, r12
    rdi = v4769;

    // 0x18226283a: mov rcx, rdi
    rcx = v5126;

    // 0x182262841: mov r8, rdi
    r8 = v5126;

    // 0x18226285c: mov r13, rdx
    r13 = v5043;

    // 0x18226285f: sub r13, rbx
    r13 = t93;

    // 0x18226286f: add rax, r13
    rax = t94;

    // 0x18226287d: add rbx, rax
    rbx = v5078;

    // 0x182262880: sub rdx, rbx
    rdx = t95;

    // 0x18226288d: mov r8, r10
    r8 = v5089;

    // 0x182262890: mov rdi, r10
    rdi = v5089;

    // 0x182262893: xor rdi, rsi
    rdi = v5243;

    // 0x18226289a: mov rcx, rdi
    rcx = v5256;

    // 0x1822628a1: mov rax, rdi
    rax = v5256;

    // 0x1822628b5: add rcx, rdx
    rcx = t96;

    // 0x1822628b8: mov r10, rcx
    r10 = v5287;

    // 0x1822628cc: mov rdi, r8
    rdi = v5245;

    // 0x1822628cf: xor rdi, rdx
    rdi = v5308;

    // 0x1822628d6: mov rcx, rdi
    rcx = v5319;

    // 0x1822628dd: mov r11, rdi
    r11 = v5319;

    // 0x182262908: mov rdi, r8
    rdi = v5245;

    // 0x18226290b: mov r9, r8
    r9 = v5245;

    // 0x182262912: xor rdi, rax
    rdi = v5375;

    // 0x182262919: mov rcx, rdi
    rcx = v5399;

    // 0x182262920: mov r8, rdi
    r8 = v5399;

    // 0x182262944: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2864;

    // 0x182262973: mov rdx, r9
    rdx = v5379;

    // 0x182262976: xor rdx, rax
    rdx = v5514;

    // 0x18226297d: mov rcx, rdx
    rcx = v5525;

    // 0x182262984: mov rdi, rdx
    rdi = v5525;

    // 0x1822629ae: mov r10, qword ptr [rbp - 0x78]
    r10 = v3028;

    // 0x1822629b2: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2877;

    // 0x1822629b6: sub r10, rdx
    r10 = t97;

    // 0x1822629b9: mov r12, qword ptr [rbp - 0xd0]
    r12 = v4305;

    // 0x1822629c0: mov rsi, r12
    rsi = v5614;

    // 0x1822629d4: lea r8, [rsi + rdx]
    r8 = v5604;

    // 0x1822629df: sub rcx, r8
    rcx = t98;

    // 0x1822629ec: add r8, rcx
    r8 = t99;

    // 0x1822629ef: mov r9, qword ptr [rbp - 0x68]
    r9 = v4491;

    // 0x1822629f3: imul r8, r9
    r8 = v5654;

    // 0x1822629fe: add rsi, r8
    rsi = v5664;

    // 0x182262a01: mov rcx, rsi
    rcx = v5679;

    // 0x182262a04: neg rcx
    rcx = t100;

    // 0x182262a0e: mov r8, rcx
    r8 = v5689;

    // 0x182262a11: sub r8, rdx
    r8 = t101;

    // 0x182262a14: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3827;

    // 0x182262a18: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2974;

    // 0x182262a1c: add r8, qword ptr [rcx + rdx]
    r8 = t102;

    // 0x182262a31: mov rax, qword ptr [rbp - 0x80]
    rax = v2987;

    // 0x182262a35: mov r8, qword ptr [rbp - 0x58]
    r8 = v3002;

    // 0x182262a39: sub rax, r8
    rax = t103;

    // 0x182262a3c: mov rcx, r12
    rcx = v5614;

    // 0x182262a43: lea rdi, [rcx + r8]
    rdi = v5752;

    // 0x182262a4b: sub rdx, rdi
    rdx = t104;

    // 0x182262a58: add rdi, rdx
    rdi = t105;

    // 0x182262a5b: imul rdi, r9
    rdi = v5791;

    // 0x182262a66: add rcx, rdi
    rcx = v5799;

    // 0x182262a69: mov r9, rcx
    r9 = v5814;

    // 0x182262a6c: neg r9
    r9 = t106;

    // 0x182262a73: sub r9, r8
    r9 = t107;

    // 0x182262a80: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3881;

    // 0x182262a87: add r9, qword ptr [r15 + rdx]
    r9 = v5843;

    // 0x182262a8b: sub rax, rcx
    rax = t108;

    // 0x182262a92: sub r10, rsi
    r10 = t109;

    // 0x182262a9d: mov r8, qword ptr [rbp - 0x10]
    r8 = v5589;

    // 0x182262aae: mov rax, qword ptr [rbp - 0x38]
    rax = v5245;

    // 0x182262ab2: xor rax, r15
    rax = v5912;

    // 0x182262ab9: mov rcx, rax
    rcx = v5923;

    // 0x182262ac0: mov rdx, rax
    rdx = v5923;

    // 0x182262ad8: add r13, rdx
    r13 = t110;

    // 0x182262adb: sub r13, qword ptr [rbp - 0xc8]
    r13 = v5981;

    // 0x182262ae2: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v5479;

    // 0x182262ae9: sub r13, rcx
    r13 = v5989;

    // 0x182262af6: add rax, r13
    rax = t111;

    // 0x182262af9: add r14, qword ptr [rbp - 0x98]
    r14 = t112;

    // 0x182262b00: add r14, rbx
    r14 = t113;

    // 0x182262b03: add r14, rcx
    r14 = v6025;

    // 0x182262b10: add rcx, r14
    rcx = t114;

    // 0x182262b17: add rcx, rax
    rcx = v6043;

    // 0x182262b4d: mov rcx, r12
    rcx = v5614;

    // 0x182262b50: mov r15, qword ptr [rbp - 0x70]
    r15 = v2807;

    // 0x182262b54: mov r12, qword ptr [rbp - 0x118]
    r12 = v2961;

    // 0x182262b5b: sub r12, r15
    r12 = t115;

    // 0x182262b62: mov rax, qword ptr [rbp - 0x110]
    rax = v2820;

    // 0x182262b69: sub rax, r15
    rax = t116;

    // 0x182262b6c: sub rax, rcx
    rax = v6137;

    // 0x182262b6f: imul rax, qword ptr [rbp - 0x68]
    rax = v6145;

    // 0x182262b74: add rax, rcx
    rax = v6153;

    // 0x182262b77: add r15, rax
    r15 = t117;

    // 0x182262b7a: sub r12, rax
    r12 = t118;

    // 0x182262b7d: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v4680;

    // 0x182262b84: mov rcx, rbx
    rcx = v6181;

    // 0x182262b87: imul rcx, r12
    rcx = t119;

    // 0x182262b8b: add r15, rcx
    r15 = t120;

    // 0x182262b8e: add rax, rcx
    rax = t121;

    // 0x182262b91: sub r12, rcx
    r12 = t122;

    // 0x182262b94: neg rax
    rax = t123;

    // 0x182262b97: mov rcx, rax
    rcx = v6213;

    // 0x182262b9a: mov r10, qword ptr [rbp - 0x20]
    r10 = v5061;

    // 0x182262b9e: imul rcx, r10
    rcx = v6221;

    // 0x182262ba2: add r15, rcx
    r15 = t124;

    // 0x182262ba5: sub r12, rcx
    r12 = t125;

    // 0x182262ba8: sub rax, rcx
    rax = t126;

    // 0x182262bab: mov rcx, r12
    rcx = v6237;

    // 0x182262bae: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5095;

    // 0x182262bb6: add r15, rcx
    r15 = v6229;

    // 0x182262bb9: sub rax, rcx
    rax = v6245;

    // 0x182262bbc: sub r12, rcx
    r12 = v6237;

    // 0x182262bbf: mov rsi, qword ptr [rbp - 0x40]
    rsi = v5466;

    // 0x182262bc7: add r15, rax
    r15 = v6261;

    // 0x182262bca: sub r12, rax
    r12 = v6277;

    // 0x182262bd1: add r12, r15
    r12 = v6291;

    // 0x182262bd4: mov r14, qword ptr [rbp - 0x88]
    r14 = v2673;

    // 0x182262bdb: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6055;

    // 0x182262be6: mov r12, qword ptr [rbp - 0xa0]
    r12 = v5799;

    // 0x182262bed: add r12, qword ptr [rbp - 0x48]
    r12 = t127;

    // 0x182262bf1: mov rax, rbx
    rax = v6181;

    // 0x182262bf4: mov rcx, qword ptr [rbp - 0x80]
    rcx = v5863;

    // 0x182262bf8: imul rax, rcx
    rax = t128;

    // 0x182262bfc: sub r9, rax
    r9 = t129;

    // 0x182262bff: imul r9, r10
    r9 = v6363;

    // 0x182262c03: sub rcx, rax
    rcx = t130;

    // 0x182262c06: sub rcx, r9
    rcx = t131;

    // 0x182262c09: add r12, rax
    r12 = t132;

    // 0x182262c0c: mov r15, qword ptr [rbp - 0x30]
    r15 = v5824;

    // 0x182262c10: sub r15, rax
    r15 = t133;

    // 0x182262c13: mov rax, rcx
    rax = v6383;

    // 0x182262c1a: mov r10, rdx
    r10 = v6255;

    // 0x182262c1d: sub r15, rax
    r15 = v6401;

    // 0x182262c20: sub r15, r9
    r15 = t134;

    // 0x182262c23: add r9, r12
    r9 = t135;

    // 0x182262c26: sub rcx, rax
    rcx = v6383;

    // 0x182262c29: add r9, rax
    r9 = v6433;

    // 0x182262c30: mov r14, rsi
    r14 = v6285;

    // 0x182262c33: sub rcx, r15
    rcx = v6441;

    // 0x182262c36: add r9, r15
    r9 = v6449;

    // 0x182262c39: mov r12, r8
    r12 = v5905;

    // 0x182262c44: add r9, rcx
    r9 = v6471;

    // 0x182262c47: mov r8, qword ptr [rbp - 0x88]
    r8 = v2673;

    // 0x182262c52: mov rsi, rbx
    rsi = v6181;

    // 0x182262c55: mov rax, qword ptr [rbp - 0x60]
    rax = v6087;

    // 0x182262c59: or eax, esi
    rax = t83;

    // 0x182262c5b: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3015;

    // 0x182262c62: mov rbx, qword ptr [rbp - 0x38]
    rbx = v5245;

    // 0x182262c66: sub rdx, rbx
    rdx = v6528;

    // 0x182262c69: imul rax, rdx
    rax = t136;

    // 0x182262c6d: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3289;

    // 0x182262c74: sub rcx, rbx
    rcx = v6544;

    // 0x182262c77: sub rcx, rax
    rcx = t137;

    // 0x182262c7a: mov r15, qword ptr [rbp - 0x20]
    r15 = v5061;

    // 0x182262c7e: imul rcx, r15
    rcx = v6554;

    // 0x182262c82: add rcx, rax
    rcx = t138;

    // 0x182262c85: add rbx, rcx
    rbx = v6568;

    // 0x182262c88: sub rdx, rcx
    rdx = t139;

    // 0x182262c8b: mov rax, rdx
    rax = v6584;

    // 0x182262c92: add rbx, rax
    rbx = v6576;

    // 0x182262c95: add rcx, rax
    rcx = v6568;

    // 0x182262c98: sub rdx, rax
    rdx = v6584;

    // 0x182262c9b: neg rcx
    rcx = t140;

    // 0x182262ca2: add rbx, rcx
    rbx = v6598;

    // 0x182262ca5: sub rdx, rcx
    rdx = v6614;

    // 0x182262cac: add rdx, rbx
    rdx = v6634;

    // 0x182262cb6: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v5664;

    // 0x182262cbd: add rcx, qword ptr [rbp - 0xb8]
    rcx = t141;

    // 0x182262cce: add r12, r13
    r12 = v6683;

    // 0x182262cd1: imul r12, qword ptr [rbp - 0x68]
    r12 = v6685;

    // 0x182262ce6: imul rdx, rsi
    rdx = t142;

    // 0x182262cea: mov rbx, qword ptr [rbp - 0x78]
    rbx = v5882;

    // 0x182262cee: imul rsi, rbx
    rsi = t143;

    // 0x182262cf2: mov r10, qword ptr [rbp - 0x50]
    r10 = v5722;

    // 0x182262cf6: sub r10, rsi
    r10 = t144;

    // 0x182262cf9: imul r10, r15
    r10 = v6727;

    // 0x182262cfd: sub rbx, rsi
    rbx = t145;

    // 0x182262d00: sub rbx, r10
    rbx = t146;

    // 0x182262d03: add rcx, rsi
    rcx = t147;

    // 0x182262d06: mov r14, qword ptr [rbp - 0xc0]
    r14 = v5689;

    // 0x182262d0d: sub r14, rsi
    r14 = t148;

    // 0x182262d10: mov rax, rbx
    rax = v6747;

    // 0x182262d13: mov r9, qword ptr [rbp - 0x18]
    r9 = v5095;

    // 0x182262d1b: sub r14, rax
    r14 = v6765;

    // 0x182262d1e: sub r14, r10
    r14 = t149;

    // 0x182262d21: add r10, rcx
    r10 = t150;

    // 0x182262d24: sub rbx, rax
    rbx = v6747;

    // 0x182262d27: add r10, rax
    r10 = v6797;

    // 0x182262d2a: mov rax, qword ptr [rbp - 0x40]
    rax = v5466;

    // 0x182262d32: sub rbx, r14
    rbx = v6805;

    // 0x182262d35: add r10, r14
    r10 = v6813;

    // 0x182262d38: mov r14, qword ptr [rbp - 0x10]
    r14 = v5905;

    // 0x182262d40: add r10, rbx
    r10 = v6835;

    // 0x182262d43: mov rcx, r8
    rcx = v6504;

    // 0x182262d50: or rdi, qword ptr [rbp - 0x128]
    rdi = v2937;

    // 0x182262d57: or rdi, rax
    rdi = v6821;

    // 0x182262d5a: mov rbx, rax
    rbx = v6821;

    // 0x182262d5d: or rdi, r9
    rdi = v6775;

    // 0x182262d60: or rdi, r14
    rdi = v6843;

    // 0x182262d6b: add rdi, qword ptr [rbp - 0x100]
    rdi = v3560;

    // 0x182262d79: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v4709;

    // 0x182262d80: mov r10, qword ptr [rbp - 0xd8]
    r10 = v5166;

    // 0x182262d87: sub r10, rsi
    r10 = t151;

    // 0x182262d94: add rax, r10
    rax = t152;

    // 0x182262d9b: add rax, rsi
    rax = v6930;

    // 0x182262d9e: mov rdi, qword ptr [rbp - 0x58]
    rdi = v5963;

    // 0x182262da2: sub rdi, rax
    rdi = t153;

    // 0x182262daf: add rsi, rdi
    rsi = t154;

    // 0x182262db2: add rax, qword ptr [rbp - 0x98]
    rax = t155;

    // 0x182262dc3: add rdi, rax
    rdi = t156;

    // 0x182262dca: add rdi, rsi
    rdi = v6994;

    // 0x182262dd4: sub r13, rdx
    r13 = t157;

    // 0x182262de1: add rax, r13
    rax = t158;

    // 0x182262de4: imul rax, r15
    rax = v7035;

    // 0x182262de8: sub r13, rax
    r13 = t159;

    // 0x182262df5: add rsi, r13
    rsi = t160;

    // 0x182262dfc: sub r13, rsi
    r13 = v7047;

    // 0x182262e09: add rdi, r13
    rdi = t161;

    // 0x182262e10: sub r13, rdi
    r13 = v7069;

    // 0x182262e1d: add r8, r13
    r8 = t162;

    // 0x182262e24: add r11, qword ptr [rbp - 0xf8]
    r11 = v3043;

    // 0x182262e2e: add r11, rdx
    r11 = t163;

    // 0x182262e31: add r11, rax
    r11 = t164;

    // 0x182262e34: add r11, rsi
    r11 = v7137;

    // 0x182262e37: add r11, rdi
    r11 = v7145;

    // 0x182262e3a: add r11, r8
    r11 = v7153;

    // 0x182262e47: add rax, r11
    rax = t165;

    // 0x182262e4a: add rax, qword ptr [rbp - 0x28]
    rax = t166;

    // 0x182262e4e: mov r12, rcx
    r12 = v6857;

    // 0x182262e58: pop rbp
    rbp = v2057;

    // 0x18221ebe6: mov rsp, r12
    rsp = v7187;

    // 0x18221a20d: mov rbx, qword ptr [rsp + 0x10]
    rbx = v2056;

    // 0x18221a212: mov r12, qword ptr [rsp + 0x18]
    r12 = 0x600000000400;

    // 0x18221a217: movups xmm7, xmmword ptr [rsp + 0x20]
    zmm7 = 0x0;

    // 0x18221a21c: mov r15, qword ptr [rsp + 0x30]
    r15 = v2055;

    // 0x18221a221: mov rdx, qword ptr [rsp + 0x38]
    rdx = v6311;

    // 0x18221a226: mov r13, qword ptr [rsp + 0x40]
    r13 = v2053;

    // 0x18221a22b: movups xmm0, xmmword ptr [rsp + 0x48]
    zmm0 = 0x0;

    // 0x18221a230: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x18221a235: movups xmm14, xmmword ptr [rsp + 0x60]
    zmm14 = 0x0;

    // 0x18221a23b: mov r8, qword ptr [rsp + 0x70]
    r8 = v6496;

    // 0x18221a240: movups xmm6, xmmword ptr [rsp + 0x78]
    zmm6 = 0x0;

    // 0x18221a245: movups xmm12, xmmword ptr [rsp + 0x88]
    zmm12 = 0x0;

    // 0x18221a256: movups xmm8, xmmword ptr [rsp + 0xa0]
    zmm8 = 0x0;

    // 0x18221a25f: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x18221a268: movups xmm9, xmmword ptr [rsp + 0xc0]
    zmm9 = 0x0;

    // 0x18221a271: movups xmm11, xmmword ptr [rsp + 0xd0]
    zmm11 = 0x0;

    // 0x18221a27a: mov rdi, qword ptr [rsp + 0xe0]
    rdi = v2059;

    // 0x18221a282: movups xmm15, xmmword ptr [rsp + 0xe8]
    zmm15 = 0x0;

    // 0x18221a28b: movups xmm5, xmmword ptr [rsp + 0xf8]
    zmm5 = 0x0;

    // 0x18221a293: movups xmm3, xmmword ptr [rsp + 0x108]
    zmm3 = 0x0;

    // 0x18221a2a3: mov rsi, qword ptr [rsp + 0x120]
    rsi = v2058;

    // 0x18221a2ab: movups xmm10, xmmword ptr [rsp + 0x128]
    zmm10 = 0x0;

    // 0x18221a2b4: mov rbp, qword ptr [rsp + 0x138]
    rbp = v2057;

    // 0x18221a2bc: movups xmm4, xmmword ptr [rsp + 0x140]
    zmm4 = 0x0;

    // 0x18221a2c4: movups xmm2, xmmword ptr [rsp + 0x158]
    zmm2 = 0x0;

    // 0x18221a2cc: mov rcx, qword ptr [rsp + 0x168]
    rcx = v6654;

    // 0x18221a2d4: mov r9, qword ptr [rsp + 0x170]
    r9 = v6849;

    // 0x18221a2dc: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x18221a2e4: mov rax, qword ptr [rsp + 0x190]
    rax = v6911;

    // 0x18005c624: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18005c625: mov r10, rcx
    r10 = v7269;

    // 0x18005c632: mov rsi, rdx
    rsi = v7223;

    // 0x18005c635: imul rsi, r11
    rsi = t167;

    // 0x18005c639: mov rax, rsi
    rax = v7335;

    // 0x18005c63c: shr rax, 0x20
    rax = t168;

    // 0x18005c640: mov rcx, rsi
    rcx = v7335;

    // 0x18005c643: shr rcx, 0x3c
    rcx = t169;

    // 0x18005c647: shr rax, cl
    rax = t170;

    // 0x18005c64a: xor rax, rsi
    rax = t171;

    // 0x18005c64d: imul rax, r11
    rax = t172;

    // 0x18005c651: xor rax, rdx
    rax = t173;

    // 0x18005c65e: imul rdx, rax
    rdx = t174;

    // 0x18005c66c: xor rcx, rdx
    rcx = t175;

    // 0x18005c67e: imul rax, rdx
    rax = t176;

    // 0x18005c68c: xor rsi, rax
    rsi = t177;

    // 0x18005c68f: mov r11, rcx
    r11 = v7390;

    // 0x18005c697: mov rax, r11
    rax = v7420;

    // 0x18005c69a: mul r10
    rax = t178;
    rdx = t179;

    // 0x18005c69d: div r8
    rax = t180;
    rdx = t181;

    // 0x18221a000: mov qword ptr [rsp + 0x10], rbx
    *(uint8_t*)0x7fff001fee4f = t182;
    *(uint8_t*)0x7fff001fee4e = t183;
    *(uint8_t*)0x7fff001fee4d = t184;
    *(uint8_t*)0x7fff001fee4c = t185;
    *(uint8_t*)0x7fff001fee4b = t186;
    *(uint8_t*)0x7fff001fee4a = t187;
    *(uint8_t*)0x7fff001fee49 = t188;
    *(uint64_t*)0x7fff001fee48 = v2056;

    // 0x18221a005: mov qword ptr [rsp + 0x18], r12
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x60;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x4;
    *(uint64_t*)0x7fff001fee50 = 0x600000000400;

    // 0x18221a00a: movups xmmword ptr [rsp + 0x20], xmm7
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

    // 0x18221a00f: mov qword ptr [rsp + 0x30], r15
    *(uint8_t*)0x7fff001fee6f = t189;
    *(uint8_t*)0x7fff001fee6e = t190;
    *(uint8_t*)0x7fff001fee6d = t191;
    *(uint8_t*)0x7fff001fee6c = t192;
    *(uint8_t*)0x7fff001fee6b = t193;
    *(uint8_t*)0x7fff001fee6a = t194;
    *(uint8_t*)0x7fff001fee69 = t195;
    *(uint64_t*)0x7fff001fee68 = v2055;

    // 0x18221a014: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fee77 = t196;
    *(uint8_t*)0x7fff001fee76 = t197;
    *(uint8_t*)0x7fff001fee75 = t198;
    *(uint8_t*)0x7fff001fee74 = t199;
    *(uint8_t*)0x7fff001fee73 = t200;
    *(uint8_t*)0x7fff001fee72 = t201;
    *(uint8_t*)0x7fff001fee71 = t202;
    *(uint64_t*)0x7fff001fee70 = v2049;

    // 0x18221a019: mov qword ptr [rsp + 0x40], r13
    *(uint8_t*)0x7fff001fee7f = t203;
    *(uint8_t*)0x7fff001fee7e = t204;
    *(uint8_t*)0x7fff001fee7d = t205;
    *(uint8_t*)0x7fff001fee7c = t206;
    *(uint8_t*)0x7fff001fee7b = t207;
    *(uint8_t*)0x7fff001fee7a = t208;
    *(uint8_t*)0x7fff001fee79 = t209;
    *(uint64_t*)0x7fff001fee78 = v2053;

    // 0x18221a01e: movups xmmword ptr [rsp + 0x48], xmm0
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

    // 0x18221a023: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t210;
    *(uint8_t*)0x7fff001fee96 = t211;
    *(uint8_t*)0x7fff001fee95 = t212;
    *(uint8_t*)0x7fff001fee94 = t213;
    *(uint8_t*)0x7fff001fee93 = t214;
    *(uint8_t*)0x7fff001fee92 = t215;
    *(uint8_t*)0x7fff001fee91 = t216;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x18221a028: movups xmmword ptr [rsp + 0x60], xmm14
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

    // 0x18221a02e: mov qword ptr [rsp + 0x70], r8
    *(uint8_t*)0x7fff001feeaf = t217;
    *(uint8_t*)0x7fff001feeae = t218;
    *(uint8_t*)0x7fff001feead = t219;
    *(uint8_t*)0x7fff001feeac = t220;
    *(uint8_t*)0x7fff001feeab = t221;
    *(uint8_t*)0x7fff001feeaa = t222;
    *(uint8_t*)0x7fff001feea9 = t223;
    *(uint64_t*)0x7fff001feea8 = v2050;

    // 0x18221a033: movups xmmword ptr [rsp + 0x78], xmm6
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint8_t*)0x7fff001feeb8 = 0x0;
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint128_t*)0x7fff001feeb0 = 0x0;

    // 0x18221a038: movups xmmword ptr [rsp + 0x88], xmm12
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint8_t*)0x7fff001feec8 = 0x0;
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint128_t*)0x7fff001feec0 = 0x0;

    // 0x18221a041: mov qword ptr [rsp + 0x98], r10
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = 0x0;

    // 0x18221a049: movups xmmword ptr [rsp + 0xa0], xmm8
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

    // 0x18221a052: movups xmmword ptr [rsp + 0xb0], xmm13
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

    // 0x18221a05b: movups xmmword ptr [rsp + 0xc0], xmm9
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint8_t*)0x7fff001fef00 = 0x0;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x18221a064: movups xmmword ptr [rsp + 0xd0], xmm11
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

    // 0x18221a06d: mov qword ptr [rsp + 0xe0], rdi
    *(uint8_t*)0x7fff001fef1f = t224;
    *(uint8_t*)0x7fff001fef1e = t225;
    *(uint8_t*)0x7fff001fef1d = t226;
    *(uint8_t*)0x7fff001fef1c = t227;
    *(uint8_t*)0x7fff001fef1b = t228;
    *(uint8_t*)0x7fff001fef1a = t229;
    *(uint8_t*)0x7fff001fef19 = t230;
    *(uint64_t*)0x7fff001fef18 = v2059;

    // 0x18221a075: movups xmmword ptr [rsp + 0xe8], xmm15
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

    // 0x18221a07e: movups xmmword ptr [rsp + 0xf8], xmm5
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint8_t*)0x7fff001fef38 = 0x0;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint128_t*)0x7fff001fef30 = 0x0;

    // 0x18221a086: movups xmmword ptr [rsp + 0x108], xmm3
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

    // 0x18221a08e: mov qword ptr [rsp + 0x118], r11
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint64_t*)0x7fff001fef50 = 0x0;

    // 0x18221a096: mov qword ptr [rsp + 0x120], rsi
    *(uint8_t*)0x7fff001fef5f = t231;
    *(uint8_t*)0x7fff001fef5e = t232;
    *(uint8_t*)0x7fff001fef5d = t233;
    *(uint8_t*)0x7fff001fef5c = t234;
    *(uint8_t*)0x7fff001fef5b = t235;
    *(uint8_t*)0x7fff001fef5a = t236;
    *(uint8_t*)0x7fff001fef59 = t237;
    *(uint64_t*)0x7fff001fef58 = v2058;

    // 0x18221a09e: movups xmmword ptr [rsp + 0x128], xmm10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint8_t*)0x7fff001fef68 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x18221a0a7: mov qword ptr [rsp + 0x138], rbp
    *(uint8_t*)0x7fff001fef77 = t238;
    *(uint8_t*)0x7fff001fef76 = t239;
    *(uint8_t*)0x7fff001fef75 = t240;
    *(uint8_t*)0x7fff001fef74 = t241;
    *(uint8_t*)0x7fff001fef73 = t242;
    *(uint8_t*)0x7fff001fef72 = t243;
    *(uint8_t*)0x7fff001fef71 = t244;
    *(uint64_t*)0x7fff001fef70 = v2057;

    // 0x18221a0af: movups xmmword ptr [rsp + 0x140], xmm4
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef80 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;

    // 0x18221a0c0: mov qword ptr [rsp + 0x158], rax
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x7f;
    *(uint8_t*)0x7fff001fef8c = 0xff;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x1f;
    *(uint8_t*)0x7fff001fef89 = 0xf0;
    *(uint64_t*)0x7fff001fef88 = v2484;

    // 0x18221a0c9: movups xmmword ptr [rsp + 0x158], xmm2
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

    // 0x18221a0d1: mov qword ptr [rsp + 0x168], rcx
    *(uint8_t*)0x7fff001fefa7 = t245;
    *(uint8_t*)0x7fff001fefa6 = t246;
    *(uint8_t*)0x7fff001fefa5 = t247;
    *(uint8_t*)0x7fff001fefa4 = t248;
    *(uint8_t*)0x7fff001fefa3 = t249;
    *(uint8_t*)0x7fff001fefa2 = t250;
    *(uint8_t*)0x7fff001fefa1 = t251;
    *(uint64_t*)0x7fff001fefa0 = v2048;

    // 0x18221a0d9: mov qword ptr [rsp + 0x170], r9
    *(uint8_t*)0x7fff001fefaf = t252;
    *(uint8_t*)0x7fff001fefae = t253;
    *(uint8_t*)0x7fff001fefad = t254;
    *(uint8_t*)0x7fff001fefac = t255;
    *(uint8_t*)0x7fff001fefab = t256;
    *(uint8_t*)0x7fff001fefaa = t257;
    *(uint8_t*)0x7fff001fefa9 = t258;
    *(uint64_t*)0x7fff001fefa8 = v2051;

    // 0x18221a0e1: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint8_t*)0x7fff001fefb8 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x18221a0e9: push rax
    *(uint64_t*)0x7fff001fee30 = v2497;

    // 0x18221a0ec: mov qword ptr [rsp + 0x190], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v2584;

    // 0x18221a0f5: mov qword ptr [rsp + 0x190], rax
    *(uint64_t*)0x7fff001fefc8 = v2598;

    // 0x18221a108: push rax
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2598;

    // 0x18221a109: push rbx
    *(uint8_t*)0x7fff001fee27 = t182;
    *(uint8_t*)0x7fff001fee26 = t183;
    *(uint8_t*)0x7fff001fee25 = t184;
    *(uint8_t*)0x7fff001fee24 = t185;
    *(uint8_t*)0x7fff001fee23 = t186;
    *(uint8_t*)0x7fff001fee22 = t187;
    *(uint8_t*)0x7fff001fee21 = t188;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x18221a11a: mov qword ptr [rsp + 0x1b0], rbx
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x1;
    *(uint8_t*)0x7fff001fefd3 = 0x7f;
    *(uint8_t*)0x7fff001fefd2 = 0xff;
    *(uint8_t*)0x7fff001fefd1 = 0xbd;
    *(uint64_t*)0x7fff001fefd0 = v2652;

    // 0x182223df0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x182247da2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x182247db3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x182262062: push rbp
    *(uint8_t*)0x7fff001fee37 = t238;
    *(uint8_t*)0x7fff001fee36 = t239;
    *(uint8_t*)0x7fff001fee35 = t240;
    *(uint8_t*)0x7fff001fee34 = t241;
    *(uint8_t*)0x7fff001fee33 = t242;
    *(uint8_t*)0x7fff001fee32 = t243;
    *(uint8_t*)0x7fff001fee31 = t244;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x182262071: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0xc5;
    *(uint8_t*)0x7fff001fed9e = 0xb7;
    *(uint8_t*)0x7fff001fed9d = 0x2f;
    *(uint8_t*)0x7fff001fed9c = 0xda;
    *(uint8_t*)0x7fff001fed9b = 0xc6;
    *(uint8_t*)0x7fff001fed9a = 0xb4;
    *(uint8_t*)0x7fff001fed99 = 0x64;
    *(uint64_t*)0x7fff001fed98 = v2792;

    // 0x182262082: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x60;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x4;
    *(uint64_t*)0x7fff001fedc0 = v2807;

    // 0x1822620a0: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = t259;
    *(uint8_t*)0x7fff001fed26 = t260;
    *(uint8_t*)0x7fff001fed25 = t261;
    *(uint8_t*)0x7fff001fed24 = t262;
    *(uint8_t*)0x7fff001fed23 = t263;
    *(uint8_t*)0x7fff001fed22 = t264;
    *(uint8_t*)0x7fff001fed21 = t265;
    *(uint64_t*)0x7fff001fed20 = v2820;

    // 0x1822620b3: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xf975d5ada0edf92e;

    // 0x1822620ba: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2864;

    // 0x1822620c3: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t266;
    *(uint8_t*)0x7fff001fede6 = t267;
    *(uint8_t*)0x7fff001fede5 = t268;
    *(uint8_t*)0x7fff001fede4 = t269;
    *(uint8_t*)0x7fff001fede3 = t270;
    *(uint8_t*)0x7fff001fede2 = t271;
    *(uint8_t*)0x7fff001fede1 = t272;
    *(uint64_t*)0x7fff001fede0 = v2877;

    // 0x1822620d4: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x1fc72dea510df45a;

    // 0x1822620db: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v2907;

    // 0x1822620ec: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x1fc72dea510df459;

    // 0x1822620f3: mov qword ptr [rbp - 0x128], r11
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v2937;

    // 0x182262106: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t273;
    *(uint8_t*)0x7fff001fed1e = t274;
    *(uint8_t*)0x7fff001fed1d = t275;
    *(uint8_t*)0x7fff001fed1c = t276;
    *(uint8_t*)0x7fff001fed1b = t277;
    *(uint8_t*)0x7fff001fed1a = t278;
    *(uint8_t*)0x7fff001fed19 = t279;
    *(uint64_t*)0x7fff001fed18 = v2961;

    // 0x182262112: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t280;
    *(uint8_t*)0x7fff001fee0e = t281;
    *(uint8_t*)0x7fff001fee0d = t282;
    *(uint8_t*)0x7fff001fee0c = t283;
    *(uint8_t*)0x7fff001fee0b = t284;
    *(uint8_t*)0x7fff001fee0a = t285;
    *(uint8_t*)0x7fff001fee09 = t286;
    *(uint64_t*)0x7fff001fee08 = v2974;

    // 0x18226211b: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t287;
    *(uint8_t*)0x7fff001fedb6 = t288;
    *(uint8_t*)0x7fff001fedb5 = t289;
    *(uint8_t*)0x7fff001fedb4 = t290;
    *(uint8_t*)0x7fff001fedb3 = t291;
    *(uint8_t*)0x7fff001fedb2 = t292;
    *(uint8_t*)0x7fff001fedb1 = t293;
    *(uint64_t*)0x7fff001fedb0 = v2987;

    // 0x18226212f: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t294;
    *(uint8_t*)0x7fff001fedde = t295;
    *(uint8_t*)0x7fff001feddd = t296;
    *(uint8_t*)0x7fff001feddc = t297;
    *(uint8_t*)0x7fff001feddb = t298;
    *(uint8_t*)0x7fff001fedda = t299;
    *(uint8_t*)0x7fff001fedd9 = t300;
    *(uint64_t*)0x7fff001fedd8 = v3002;

    // 0x18226213b: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t301;
    *(uint8_t*)0x7fff001fed16 = t302;
    *(uint8_t*)0x7fff001fed15 = t303;
    *(uint8_t*)0x7fff001fed14 = t304;
    *(uint8_t*)0x7fff001fed13 = t305;
    *(uint8_t*)0x7fff001fed12 = t306;
    *(uint8_t*)0x7fff001fed11 = t307;
    *(uint64_t*)0x7fff001fed10 = v3015;

    // 0x18226214a: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t308;
    *(uint8_t*)0x7fff001fedbe = t309;
    *(uint8_t*)0x7fff001fedbd = t310;
    *(uint8_t*)0x7fff001fedbc = t311;
    *(uint8_t*)0x7fff001fedbb = t312;
    *(uint8_t*)0x7fff001fedba = t313;
    *(uint8_t*)0x7fff001fedb9 = t314;
    *(uint64_t*)0x7fff001fedb8 = v3028;

    // 0x18226217d: cmp r10, r8
    *(bytes<0>*)<sym> = v3060;

    // 0x1822621b1: mov qword ptr [rdi + rdx], r8
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x82;
    *(uint8_t*)0x1a = 0x1d;
    *(uint8_t*)0x19 = 0x3b;
    *(uint64_t*)0x18 = v3123;

    // 0x1822621d9: mov qword ptr [rdx + rbx], rdi
    *(uint8_t*)0x7 = 0xa4;
    *(uint8_t*)0x6 = 0x9e;
    *(uint8_t*)0x5 = 0xe6;
    *(uint8_t*)0x4 = 0xa5;
    *(uint8_t*)0x3 = 0xa4;
    *(uint8_t*)0x2 = 0x5a;
    *(uint8_t*)0x1 = 0xca;
    *(uint64_t*)0x0 = v3167;

    // 0x182262227: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t315;
    *(uint8_t*)0x7fff001fedfe = t316;
    *(uint8_t*)0x7fff001fedfd = t317;
    *(uint8_t*)0x7fff001fedfc = t318;
    *(uint8_t*)0x7fff001fedfb = t319;
    *(uint8_t*)0x7fff001fedfa = t320;
    *(uint8_t*)0x7fff001fedf9 = t321;
    *(uint64_t*)0x7fff001fedf8 = v3000;

    // 0x18226222e: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t322;
    *(uint8_t*)0x7fff001feda6 = t323;
    *(uint8_t*)0x7fff001feda5 = t324;
    *(uint8_t*)0x7fff001feda4 = t325;
    *(uint8_t*)0x7fff001feda3 = t326;
    *(uint8_t*)0x7fff001feda2 = t327;
    *(uint8_t*)0x7fff001feda1 = t328;
    *(uint64_t*)0x7fff001feda0 = v3289;

    // 0x18226224c: cmp rcx, rdx
    *(bytes<0>*)<sym> = 0x3a729d34a9d66651;

    // 0x18226225f: cmp rcx, rdi
    *(bytes<0>*)<sym> = 0x3a729d34a9d66652;

    // 0x182262265: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3348;

    // 0x1822622be: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v2673;

    // 0x182262306: mov qword ptr [rbp - 0x108], r15
    *(uint8_t*)0x7fff001fed2f = t329;
    *(uint8_t*)0x7fff001fed2e = t330;
    *(uint8_t*)0x7fff001fed2d = t331;
    *(uint8_t*)0x7fff001fed2c = t332;
    *(uint8_t*)0x7fff001fed2b = t333;
    *(uint8_t*)0x7fff001fed2a = t334;
    *(uint8_t*)0x7fff001fed29 = t335;
    *(uint64_t*)0x7fff001fed28 = v3537;

    // 0x18226231a: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t336;
    *(uint8_t*)0x7fff001fed36 = t337;
    *(uint8_t*)0x7fff001fed35 = t338;
    *(uint8_t*)0x7fff001fed34 = t339;
    *(uint8_t*)0x7fff001fed33 = t340;
    *(uint8_t*)0x7fff001fed32 = t341;
    *(uint8_t*)0x7fff001fed31 = t342;
    *(uint64_t*)0x7fff001fed30 = v3560;

    // 0x18226233f: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = t343;
    *(uint8_t*)0x7fff001fedf6 = t344;
    *(uint8_t*)0x7fff001fedf5 = t345;
    *(uint8_t*)0x7fff001fedf4 = t346;
    *(uint8_t*)0x7fff001fedf3 = t347;
    *(uint8_t*)0x7fff001fedf2 = t348;
    *(uint8_t*)0x7fff001fedf1 = t349;
    *(uint64_t*)0x7fff001fedf0 = v3603;

    // 0x182262354: cmp r9, r15
    *(bytes<0>*)<sym> = t350;

    // 0x182262357: adc ebx, 0
    *(bytes<0>*)<sym> = t351;

    // 0x182262374: mov qword ptr [rbp - 0xf8], r13
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x7f;
    *(uint8_t*)0x7fff001fed3a = 0xff;
    *(uint8_t*)0x7fff001fed39 = 0xbd;
    *(uint64_t*)0x7fff001fed38 = v3043;

    // 0x182262397: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v2822;

    // 0x1822623d3: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v3827;

    // 0x1822623fe: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = t352;
    *(uint8_t*)0x7fff001fed4e = t353;
    *(uint8_t*)0x7fff001fed4d = t354;
    *(uint8_t*)0x7fff001fed4c = t355;
    *(uint8_t*)0x7fff001fed4b = t356;
    *(uint8_t*)0x7fff001fed4a = t357;
    *(uint8_t*)0x7fff001fed49 = t358;
    *(uint64_t*)0x7fff001fed48 = v3881;

    // 0x182262529: mov qword ptr [rcx + r10], r8
    *(uint8_t*)0x1821d3be7 = t359;
    *(uint8_t*)0x1821d3be6 = t360;
    *(uint8_t*)0x1821d3be5 = t361;
    *(uint8_t*)0x1821d3be4 = t362;
    *(uint8_t*)0x1821d3be3 = t363;
    *(uint8_t*)0x1821d3be2 = t364;
    *(uint8_t*)0x1821d3be1 = t365;
    *(uint64_t*)0x1821d3be0 = v4213;

    // 0x182262543: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x5e407b62be8ca159;

    // 0x182262576: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4305;

    // 0x182262608: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0x46;

    // 0x182262613: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4491;

    // 0x182262662: mov qword ptr [rcx + rdi], rax
    *(uint8_t*)0x1821d3bef = t366;
    *(uint8_t*)0x1821d3bee = t367;
    *(uint8_t*)0x1821d3bed = t368;
    *(uint8_t*)0x1821d3bec = t369;
    *(uint8_t*)0x1821d3beb = t370;
    *(uint8_t*)0x1821d3bea = t371;
    *(uint8_t*)0x1821d3be9 = t372;
    *(uint64_t*)0x1821d3be8 = v4574;

    // 0x182262682: cmp r13, rcx
    *(bytes<0>*)<sym> = t373;

    // 0x1822626b1: movzx ecx, r14b
    *(bytes<0>*)<sym> = t374;
    *(bytes<0>*)<sym> = t375;

    // 0x1822626b5: and r8d, ecx
    *(bytes<0>*)<sym> = t376;

    // 0x1822626b8: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = t377;
    *(uint8_t*)0x7fff001fed56 = t378;
    *(uint8_t*)0x7fff001fed55 = t379;
    *(uint8_t*)0x7fff001fed54 = t380;
    *(uint8_t*)0x7fff001fed53 = t381;
    *(uint8_t*)0x7fff001fed52 = t382;
    *(uint8_t*)0x7fff001fed51 = t383;
    *(uint64_t*)0x7fff001fed50 = v4680;

    // 0x1822626c9: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t384;
    *(uint8_t*)0x7fff001fed46 = t385;
    *(uint8_t*)0x7fff001fed45 = t386;
    *(uint8_t*)0x7fff001fed44 = t387;
    *(uint8_t*)0x7fff001fed43 = t388;
    *(uint8_t*)0x7fff001fed42 = t389;
    *(uint8_t*)0x7fff001fed41 = t390;
    *(uint64_t*)0x7fff001fed40 = v4709;

    // 0x1822627f8: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5061;

    // 0x182262822: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5095;

    // 0x182262855: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0x64;
    *(uint8_t*)0x7fff001fed5e = 0x9d;
    *(uint8_t*)0x7fff001fed5d = 0xa1;
    *(uint8_t*)0x7fff001fed5c = 0xa3;
    *(uint8_t*)0x7fff001fed5b = 0x8e;
    *(uint8_t*)0x7fff001fed5a = 0x27;
    *(uint8_t*)0x7fff001fed59 = 0xb3;
    *(uint64_t*)0x7fff001fed58 = v5166;

    // 0x182262876: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5212;

    // 0x18226290e: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5245;

    // 0x18226294e: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5466;

    // 0x182262956: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5479;

    // 0x182262966: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1822629a4: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xf7e3f8fdd6965ab7;

    // 0x1822629aa: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5589;

    // 0x1822629d8: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = t391;
    *(uint8_t*)0x7fff001fed7e = t392;
    *(uint8_t*)0x7fff001fed7d = t393;
    *(uint8_t*)0x7fff001fed7c = t394;
    *(uint8_t*)0x7fff001fed7b = t395;
    *(uint8_t*)0x7fff001fed7a = t396;
    *(uint8_t*)0x7fff001fed79 = t397;
    *(uint64_t*)0x7fff001fed78 = v5631;

    // 0x1822629f7: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = t398;
    *(uint8_t*)0x7fff001fed86 = t399;
    *(uint8_t*)0x7fff001fed85 = t400;
    *(uint8_t*)0x7fff001fed84 = t401;
    *(uint8_t*)0x7fff001fed83 = t402;
    *(uint8_t*)0x7fff001fed82 = t403;
    *(uint8_t*)0x7fff001fed81 = t404;
    *(uint64_t*)0x7fff001fed80 = v5664;

    // 0x182262a07: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t405;
    *(uint8_t*)0x7fff001fed76 = t406;
    *(uint8_t*)0x7fff001fed75 = t407;
    *(uint8_t*)0x7fff001fed74 = t408;
    *(uint8_t*)0x7fff001fed73 = t409;
    *(uint8_t*)0x7fff001fed72 = t410;
    *(uint8_t*)0x7fff001fed71 = t411;
    *(uint64_t*)0x7fff001fed70 = v5689;

    // 0x182262a20: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t412;
    *(uint8_t*)0x7fff001fede6 = t413;
    *(uint8_t*)0x7fff001fede5 = t414;
    *(uint8_t*)0x7fff001fede4 = t415;
    *(uint8_t*)0x7fff001fede3 = t416;
    *(uint8_t*)0x7fff001fede2 = t417;
    *(uint8_t*)0x7fff001fede1 = t418;
    *(uint64_t*)0x7fff001fede0 = v5722;

    // 0x182262a47: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t419;
    *(uint8_t*)0x7fff001fedee = t420;
    *(uint8_t*)0x7fff001feded = t421;
    *(uint8_t*)0x7fff001fedec = t422;
    *(uint8_t*)0x7fff001fedeb = t423;
    *(uint8_t*)0x7fff001fedea = t424;
    *(uint8_t*)0x7fff001fede9 = t425;
    *(uint64_t*)0x7fff001fede8 = v5768;

    // 0x182262a5f: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t426;
    *(uint8_t*)0x7fff001fed96 = t427;
    *(uint8_t*)0x7fff001fed95 = t428;
    *(uint8_t*)0x7fff001fed94 = t429;
    *(uint8_t*)0x7fff001fed93 = t430;
    *(uint8_t*)0x7fff001fed92 = t431;
    *(uint8_t*)0x7fff001fed91 = t432;
    *(uint64_t*)0x7fff001fed90 = v5799;

    // 0x182262a6f: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = t433;
    *(uint8_t*)0x7fff001fee06 = t434;
    *(uint8_t*)0x7fff001fee05 = t435;
    *(uint8_t*)0x7fff001fee04 = t436;
    *(uint8_t*)0x7fff001fee03 = t437;
    *(uint8_t*)0x7fff001fee02 = t438;
    *(uint8_t*)0x7fff001fee01 = t439;
    *(uint64_t*)0x7fff001fee00 = v5824;

    // 0x182262a8e: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t440;
    *(uint8_t*)0x7fff001fedb6 = t441;
    *(uint8_t*)0x7fff001fedb5 = t442;
    *(uint8_t*)0x7fff001fedb4 = t443;
    *(uint8_t*)0x7fff001fedb3 = t444;
    *(uint8_t*)0x7fff001fedb2 = t445;
    *(uint8_t*)0x7fff001fedb1 = t446;
    *(uint64_t*)0x7fff001fedb0 = v5863;

    // 0x182262a95: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = t447;
    *(uint8_t*)0x7fff001fedbe = t448;
    *(uint8_t*)0x7fff001fedbd = t449;
    *(uint8_t*)0x7fff001fedbc = t450;
    *(uint8_t*)0x7fff001fedbb = t451;
    *(uint8_t*)0x7fff001fedba = t452;
    *(uint8_t*)0x7fff001fedb9 = t453;
    *(uint64_t*)0x7fff001fedb8 = v5882;

    // 0x182262ad4: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x85;
    *(uint8_t*)0x7fff001fedde = 0x32;
    *(uint8_t*)0x7fff001feddd = 0x6b;
    *(uint8_t*)0x7fff001feddc = 0xd8;
    *(uint8_t*)0x7fff001feddb = 0x8e;
    *(uint8_t*)0x7fff001fedda = 0x2c;
    *(uint8_t*)0x7fff001fedd9 = 0xee;
    *(uint64_t*)0x7fff001fedd8 = v5963;

    // 0x182262b1a: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t454;
    *(uint8_t*)0x7fff001fee0e = t455;
    *(uint8_t*)0x7fff001fee0d = t456;
    *(uint8_t*)0x7fff001fee0c = t457;
    *(uint8_t*)0x7fff001fee0b = t458;
    *(uint8_t*)0x7fff001fee0a = t459;
    *(uint8_t*)0x7fff001fee09 = t460;
    *(uint64_t*)0x7fff001fee08 = v6055;

    // 0x182262b2d: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6087;

    // 0x182262bdf: mov qword ptr [r14], rcx
    *(uint8_t*)0x7fff001fee47 = t461;
    *(uint8_t*)0x7fff001fee46 = t462;
    *(uint8_t*)0x7fff001fee45 = t463;
    *(uint8_t*)0x7fff001fee44 = t464;
    *(uint8_t*)0x7fff001fee43 = t465;
    *(uint8_t*)0x7fff001fee42 = t466;
    *(uint8_t*)0x7fff001fee41 = t467;
    *(uint64_t*)0x7fff001fee40 = v6321;

    // 0x182262be2: mov qword ptr [r14 + 0x30], r12
    *(uint8_t*)0x7fff001fee77 = t468;
    *(uint8_t*)0x7fff001fee76 = t469;
    *(uint8_t*)0x7fff001fee75 = t470;
    *(uint8_t*)0x7fff001fee74 = t471;
    *(uint8_t*)0x7fff001fee73 = t472;
    *(uint8_t*)0x7fff001fee72 = t473;
    *(uint8_t*)0x7fff001fee71 = t474;
    *(uint64_t*)0x7fff001fee70 = v6311;

    // 0x182262c3c: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5905;

    // 0x182262c4e: mov qword ptr [r8 + 0x68], r9
    *(uint8_t*)0x7fff001feeaf = t475;
    *(uint8_t*)0x7fff001feeae = t476;
    *(uint8_t*)0x7fff001feead = t477;
    *(uint8_t*)0x7fff001feeac = t478;
    *(uint8_t*)0x7fff001feeab = t479;
    *(uint8_t*)0x7fff001feeaa = t480;
    *(uint8_t*)0x7fff001feea9 = t481;
    *(uint64_t*)0x7fff001feea8 = v6496;

    // 0x182262caf: mov qword ptr [r8 + 0x160], rdx
    *(uint8_t*)0x7fff001fefa7 = t482;
    *(uint8_t*)0x7fff001fefa6 = t483;
    *(uint8_t*)0x7fff001fefa5 = t484;
    *(uint8_t*)0x7fff001fefa4 = t485;
    *(uint8_t*)0x7fff001fefa3 = t486;
    *(uint8_t*)0x7fff001fefa2 = t487;
    *(uint8_t*)0x7fff001fefa1 = t488;
    *(uint64_t*)0x7fff001fefa0 = v6654;

    // 0x182262d46: mov qword ptr [r8 + 0x168], r10
    *(uint8_t*)0x7fff001fefaf = t489;
    *(uint8_t*)0x7fff001fefae = t490;
    *(uint8_t*)0x7fff001fefad = t491;
    *(uint8_t*)0x7fff001fefac = t492;
    *(uint8_t*)0x7fff001fefab = t493;
    *(uint8_t*)0x7fff001fefaa = t494;
    *(uint8_t*)0x7fff001fefa9 = t495;
    *(uint64_t*)0x7fff001fefa8 = v6849;

    // 0x182262d72: mov qword ptr [r8 + 0x188], rdi
    *(uint8_t*)0x7fff001fefcf = t496;
    *(uint8_t*)0x7fff001fefce = t497;
    *(uint8_t*)0x7fff001fefcd = t498;
    *(uint8_t*)0x7fff001fefcc = t499;
    *(uint8_t*)0x7fff001fefcb = t500;
    *(uint8_t*)0x7fff001fefca = t501;
    *(uint8_t*)0x7fff001fefc9 = t502;
    *(uint64_t*)0x7fff001fefc8 = v6911;

    // 0x182262dcd: mov qword ptr [r8 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = t503;
    *(uint8_t*)0x7fff001fefde = t504;
    *(uint8_t*)0x7fff001fefdd = t505;
    *(uint8_t*)0x7fff001fefdc = t506;
    *(uint8_t*)0x7fff001fefdb = t507;
    *(uint8_t*)0x7fff001fefda = t508;
    *(uint8_t*)0x7fff001fefd9 = t509;
    *(uint64_t*)0x7fff001fefd8 = v7006;

    // 0x18221ebe9: call 0x18221a20d
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x82;
    *(uint8_t*)0x7fff001fee3a = 0x21;
    *(uint8_t*)0x7fff001fee39 = 0xeb;
    *(uint64_t*)0x7fff001fee38 = 0x18221ebee;

    // 0x18221ebf6: call 0x18005c622
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x82;
    *(uint8_t*)0x7fff001feffa = 0x21;
    *(uint8_t*)0x7fff001feff9 = 0xeb;
    *(uint64_t*)0x7fff001feff8 = 0x18221ebfb;

    // 0x18005c622: push rsi
    *(uint8_t*)0x7fff001feff7 = t510;
    *(uint8_t*)0x7fff001feff6 = t511;
    *(uint8_t*)0x7fff001feff5 = t512;
    *(uint8_t*)0x7fff001feff4 = t513;
    *(uint8_t*)0x7fff001feff3 = t514;
    *(uint8_t*)0x7fff001feff2 = t515;
    *(uint8_t*)0x7fff001feff1 = t516;
    *(uint64_t*)0x7fff001feff0 = v7259;

    // 0x18005c623: push rdi
    *(uint8_t*)0x7fff001fefef = t517;
    *(uint8_t*)0x7fff001fefee = t518;
    *(uint8_t*)0x7fff001fefed = t519;
    *(uint8_t*)0x7fff001fefec = t520;
    *(uint8_t*)0x7fff001fefeb = t521;
    *(uint8_t*)0x7fff001fefea = t522;
    *(uint8_t*)0x7fff001fefe9 = t523;
    *(uint64_t*)0x7fff001fefe8 = v7249;

    // 0x18005c624: push rbx
    *(uint8_t*)0x7fff001fefe7 = t524;
    *(uint8_t*)0x7fff001fefe6 = t525;
    *(uint8_t*)0x7fff001fefe5 = t526;
    *(uint8_t*)0x7fff001fefe4 = t527;
    *(uint8_t*)0x7fff001fefe3 = t528;
    *(uint8_t*)0x7fff001fefe2 = t529;
    *(uint8_t*)0x7fff001fefe1 = t530;
    *(uint64_t*)0x7fff001fefe0 = v7215;

    // 0x18005c66f: test r9, r9
    *(bytes<0>*)<sym> = v7271;

    // 0x18005c692: test r9, rcx
    *(bytes<0>*)<sym> = t531;
```
