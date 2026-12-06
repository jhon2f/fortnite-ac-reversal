# Devirtualized pseudocode — chain bdll_1803d5a41

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803d5a41` |
| seed | `0x6ef1010a74a48cc2` |
| insns_emulated | `1303` |
| expected_insns | `1077` |
| halt_reason | `cpu_fault=1 (disasm='div r11' va=0x18000fc0a)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18000fc0a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1174 |
| raw mem_writes | 1420 |
| stmts after lifting | 2594 |
| constant-only writes before fold | 1587 |
| constant-only writes after fold  | 1587 |
| byte-stores coalesced | 143 |
| stmts killed by DCE | 910 |
| CSE duplicate RHS avoided | 15 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.07 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0x54df061ab2beab83
   r13 = 0x0
   rsp = 0x7fff001fef20
   rip = 0x18000fc0a
```

## CSE common sub-expressions

```
    t1 = (0x28 + v2792)
    t2 = (v2796 >> 0x27)
    t3 = (v2818 & v2794)
    t4 = zext<?>(v2835)
    t5 = (v2836 << 0x27)
    t6 = (v2844 | v2820)
    t7 = (v2895 - v2851)
    t8 = (v2798 - v2893)
    t9 = (v2949 + v2939)
   t10 = (v2964 + v2956)
   t11 = (v2974 + v2931)
   t12 = (v3249 - v2995)
   t13 = (v3265 + v2995)
   t14 = (v3269 + v2782)
   t15 = (v3347 + 0xffffffffffffff80)
   t16 = -(v3269)
   t17 = (v3382 + v2939)
   t18 = (v3397 + v3389)
   t19 = (v3407 + v2893)
   t20 = (v3524 - v3540)
   t21 = (v3540 + v3558)
   t22 = (v3558 + v3407)
   t23 = -(v3570)
   t24 = (v3665 + v2939)
   t25 = (v3680 + v3672)
   t26 = (v3696 + v2939)
   t27 = (v3703 - v3690)
   t28 = (v3719 + v3711)
   t29 = (v3729 + v3690)
   t30 = (v3733 + v2782)
   t31 = (v3792 + 0xffffffffffffff80)
   t32 = -(v3733)
   t33 = (v3827 + v2939)
   t34 = (v3842 + v3834)
   t35 = (v3860 + v2939)
   t36 = (v3867 - v3852)
   t37 = (v3883 + v3875)
   t38 = (v3895 + v3852)
   t39 = (v3916 - v3909)
   t40 = (v3926 + v3918)
   t41 = (v3938 + v3946)
   t42 = (v3899 + v2782)
   t43 = (v3960 + 0xffffffffffffff80)
   t44 = -(v3899)
   t45 = (v2893 - v3993)
   t46 = (v2931 + v3995)
   t47 = (v4024 + v3993)
   t48 = (v4026 + v2911)
   t49 = (v4074 + v2939)
   t50 = (v4089 + v4081)
   t51 = (v4105 + v2939)
   t52 = (v4112 - v4099)
   t53 = (v4128 + v4120)
   t54 = (v4138 + v4099)
   t55 = (v4142 + v2782)
   t56 = (v4208 + 0xffffffffffffff80)
   t57 = -(v4142)
   t58 = (v4243 + v2939)
   t59 = (v4258 + v4250)
   t60 = (v4285 + v2939)
   t61 = (v4292 - v4268)
   t62 = (v4308 + v4300)
   t63 = (v4318 + v4268)
   t64 = (v4381 + v2939)
   t65 = (v4396 + v4388)
   t66 = (v4408 + v2939)
   t67 = (v4415 - v4423)
   t68 = (v4435 + v4427)
   t69 = (v4445 + v4423)
   t70 = (v3995 - v4459)
   t71 = (v4474 + v4466)
   t72 = (v4508 - v3993)
   t73 = (v4510 + v4501)
   t74 = (v4518 - v4459)
   t75 = (v4526 - v4495)
   t76 = (v4542 + v4534)
   t77 = (v4459 + v3993)
   t78 = (v4552 + v4495)
   t79 = (v4322 + v2782)
   t80 = (v4591 + 0xffffffffffffff80)
   t81 = -(v4322)
   t82 = (v4449 + v2782)
   t83 = (v4657 + 0xffffffffffffff80)
   t84 = -(v4449)
   t85 = zext<?>(v4750)
   t86 = zext<?>(v4753)
   t87 = (v4761 >> 0x1d)
   t88 = concat(0x0, ((v4779 == 1) ? 0x1 : 0x0))
   t89 = zext<?>(v4787)
   t90 = (v4796 << 0x1d)
   t91 = (v4754 | v4798)
   t92 = (v4812 >> 0x3a)
   t93 = concat(extract<63:8>(v4788), ((v4828 == 1) ? 0x1 : 0x0))
   t94 = concat(0x0, (((v4779 == 1) ? 0x1 : 0x0) & ((v4828 == 1) ? 0x1 : 0x0)))
   t95 = concat(0x0, ((((v4779 == 1) ? 0x1 : 0x0) & ((v4828 == 1) ? 0x1 : 0x0)) + extract<7:0>(v4816)))
   t96 = (v4847 & v4805)
   t97 = zext<?>(v4857)
   t98 = (v4858 << 0x3a)
   t99 = (v4849 | v4860)
  t100 = (v4814 - zext<?>(v4889))
  t101 = (v7041 - v7043)
  t102 = (v7090 - v7088)
  t103 = -(v7088)
  t104 = (v7115 - v7111)
  t105 = (v7133 + v7111)
  t106 = (v7088 + v7137)
  t107 = (v7092 - v7137)
  t108 = -(v7137)
  t109 = (v7216 - v7223)
  t110 = (v7233 + v7225)
  t111 = (v7223 + v7243)
  t112 = (v7249 - v7256)
  t113 = (v7272 + v7264)
  t114 = (v7243 + v7282)
  t115 = -(v7286)
  t116 = (v7308 - v7256)
  t117 = (v7315 - v7282)
  t118 = (v7339 + v7331)
  t119 = (v7282 + v7256)
  t120 = (v7410 - v7425)
  t121 = (v7437 + v7429)
  t122 = (v7393 - v7425)
  t123 = (v7447 + v7463)
  t124 = (v7455 - v7463)
  t125 = (v7485 - v7043)
  t126 = (v7540 - zext<?>(v7534))
  t127 = concat(extract<63:8>(v7475), 0x0)
  t128 = concat(extract<63:8>(v7669), 0x1)
  t129 = concat(extract<63:8>(v7669), 0x0)
  t130 = -(zext<?>(v7807))
  t131 = (v8386 * v8384)
  t132 = (v8392 >> 0x20)
  t133 = (v8401 >> 0x3c)
  t134 = (v8394 >> (zext<64>(extract<7:0>(v8403)) & 0x3f))
  t135 = (v8410 ^ v8388)
  t136 = (v8417 * v8384)
  t137 = (v8424 ^ v8246)
  t138 = (v8449 * v8428)
  t139 = (v8455 ^ v8451)
  t140 = (v8380 << (zext<64>(extract<7:0>(v8457)) & 0x3f))
  t141 = (v8487 * v8428)
  t142 = (v8493 ^ v8376)
  t143 = (v8495 ^ v8489)
  t144 = (v8509 * v8428)
  t145 = (v8515 - v8511)
  t146 = (v8575 * v8573)
  t147 = (v8581 >> 0x20)
  t148 = (v8590 >> 0x3c)
  t149 = (v8583 >> (zext<64>(extract<7:0>(v8592)) & 0x3f))
  t150 = (v8577 ^ v8599)
  t151 = (v8614 * v8573)
  t152 = (v8621 ^ v8571)
  t153 = (v8638 * v8625)
  t154 = (v8644 ^ v8640)
  t155 = (v8634 * v8625)
  t156 = (v8571 ^ v8632)
  t157 = (v8666 ^ v8662)
  t158 = (v8636 * v8625)
  t159 = (v8684 - v8680)
  t160 = (v8797 * v8795)
  t161 = (v8803 >> 0x20)
  t162 = (v8812 >> 0x3c)
  t163 = (v8805 >> (zext<64>(extract<7:0>(v8814)) & 0x3f))
  t164 = (v8821 ^ v8799)
  t165 = (v8828 * v8795)
  t166 = (v8835 ^ v8793)
  t167 = (v8846 * v8839)
  t168 = -(v8848)
  t169 = (v8864 * v8839)
  t170 = -(v8866)
  t171 = (v8882 * v8839)
  t172 = -(v8884)
  t173 = (v8900 * v8839)
  t174 = -(v8902)
  t175 = (v8918 * v8839)
  t176 = (v8924 ^ v8793)
  t177 = (v8926 ^ v8920)
  t178 = (v8940 * v8839)
  t179 = (v8946 - v8942)
  t180 = (v9010 * v9008)
  t181 = (v9016 >> 0x20)
  t182 = (v9025 >> 0x3c)
  t183 = (v9018 >> (zext<64>(extract<7:0>(v9027)) & 0x3f))
  t184 = (v9034 ^ v9012)
  t185 = (v9041 * v9008)
  t186 = (v9048 ^ v8933)
  t187 = (v9059 * v9052)
  t188 = (v9065 ^ v9061)
  t189 = (v9074 * v9052)
  t190 = (v9080 ^ v9076)
  t191 = (v9089 * v9052)
  t192 = (v9095 ^ v9091)
  t193 = extract<63:56>(v2059)
  t194 = extract<55:48>(v2059)
  t195 = extract<47:40>(v2059)
  t196 = extract<39:32>(v2059)
  t197 = extract<31:24>(v2059)
  t198 = extract<23:16>(v2059)
  t199 = extract<15:8>(v2059)
  t200 = extract<63:56>(v2050)
  t201 = extract<55:48>(v2050)
  t202 = extract<47:40>(v2050)
  t203 = extract<39:32>(v2050)
  t204 = extract<31:24>(v2050)
  t205 = extract<23:16>(v2050)
  t206 = extract<15:8>(v2050)
  t207 = extract<63:56>(v2056)
  t208 = extract<55:48>(v2056)
  t209 = extract<47:40>(v2056)
  t210 = extract<39:32>(v2056)
  t211 = extract<31:24>(v2056)
  t212 = extract<23:16>(v2056)
  t213 = extract<15:8>(v2056)
  t214 = extract<63:56>(v2048)
  t215 = extract<55:48>(v2048)
  t216 = extract<47:40>(v2048)
  t217 = extract<39:32>(v2048)
  t218 = extract<31:24>(v2048)
  t219 = extract<23:16>(v2048)
  t220 = extract<15:8>(v2048)
  t221 = extract<63:56>(v2049)
  t222 = extract<55:48>(v2049)
  t223 = extract<47:40>(v2049)
  t224 = extract<39:32>(v2049)
  t225 = extract<31:24>(v2049)
  t226 = extract<23:16>(v2049)
  t227 = extract<15:8>(v2049)
  t228 = extract<63:56>(v2055)
  t229 = extract<55:48>(v2055)
  t230 = extract<47:40>(v2055)
  t231 = extract<39:32>(v2055)
  t232 = extract<31:24>(v2055)
  t233 = extract<23:16>(v2055)
  t234 = extract<15:8>(v2055)
  t235 = extract<63:56>(v2054)
  t236 = extract<55:48>(v2054)
  t237 = extract<47:40>(v2054)
  t238 = extract<39:32>(v2054)
  t239 = extract<31:24>(v2054)
  t240 = extract<23:16>(v2054)
  t241 = extract<15:8>(v2054)
  t242 = extract<63:56>(v2051)
  t243 = extract<55:48>(v2051)
  t244 = extract<47:40>(v2051)
  t245 = extract<39:32>(v2051)
  t246 = extract<31:24>(v2051)
  t247 = extract<23:16>(v2051)
  t248 = extract<15:8>(v2051)
  t249 = extract<63:56>(v2247)
  t250 = extract<55:48>(v2247)
  t251 = extract<47:40>(v2247)
  t252 = extract<39:32>(v2247)
  t253 = extract<31:24>(v2247)
  t254 = extract<23:16>(v2247)
  t255 = extract<15:8>(v2247)
  t256 = extract<63:56>(v2058)
  t257 = extract<55:48>(v2058)
  t258 = extract<47:40>(v2058)
  t259 = extract<39:32>(v2058)
  t260 = extract<31:24>(v2058)
  t261 = extract<23:16>(v2058)
  t262 = extract<15:8>(v2058)
  t263 = extract<63:56>(v2053)
  t264 = extract<55:48>(v2053)
  t265 = extract<47:40>(v2053)
  t266 = extract<39:32>(v2053)
  t267 = extract<31:24>(v2053)
  t268 = extract<23:16>(v2053)
  t269 = extract<15:8>(v2053)
  t270 = extract<63:56>(v2057)
  t271 = extract<55:48>(v2057)
  t272 = extract<47:40>(v2057)
  t273 = extract<39:32>(v2057)
  t274 = extract<31:24>(v2057)
  t275 = extract<23:16>(v2057)
  t276 = extract<15:8>(v2057)
  t277 = extract<63:56>(v2792)
  t278 = extract<55:48>(v2792)
  t279 = extract<47:40>(v2792)
  t280 = extract<39:32>(v2792)
  t281 = extract<31:24>(v2792)
  t282 = extract<23:16>(v2792)
  t283 = extract<15:8>(v2792)
  t284 = (v2820 - 0x28)
  t285 = (extract<31:0>(v2811) + zext<?>(v2829))
  t286 = extract<63:56>(v2976)
  t287 = extract<55:48>(v2976)
  t288 = extract<47:40>(v2976)
  t289 = extract<39:32>(v2976)
  t290 = extract<31:24>(v2976)
  t291 = extract<23:16>(v2976)
  t292 = extract<15:8>(v2976)
  t293 = extract<63:56>(v3076)
  t294 = extract<55:48>(v3076)
  t295 = extract<47:40>(v3076)
  t296 = extract<39:32>(v3076)
  t297 = extract<31:24>(v3076)
  t298 = extract<23:16>(v3076)
  t299 = extract<15:8>(v3076)
  t300 = extract<63:56>(v3089)
  t301 = extract<55:48>(v3089)
  t302 = extract<47:40>(v3089)
  t303 = extract<39:32>(v3089)
  t304 = extract<31:24>(v3089)
  t305 = extract<23:16>(v3089)
  t306 = extract<15:8>(v3089)
  t307 = extract<63:56>(v3102)
  t308 = extract<55:48>(v3102)
  t309 = extract<47:40>(v3102)
  t310 = extract<39:32>(v3102)
  t311 = extract<31:24>(v3102)
  t312 = extract<23:16>(v3102)
  t313 = extract<15:8>(v3102)
  t314 = extract<63:56>(v3128)
  t315 = extract<55:48>(v3128)
  t316 = extract<47:40>(v3128)
  t317 = extract<39:32>(v3128)
  t318 = extract<31:24>(v3128)
  t319 = extract<23:16>(v3128)
  t320 = extract<15:8>(v3128)
  t321 = extract<63:56>(v3141)
  t322 = extract<55:48>(v3141)
  t323 = extract<47:40>(v3141)
  t324 = extract<39:32>(v3141)
  t325 = extract<31:24>(v3141)
  t326 = extract<23:16>(v3141)
  t327 = extract<15:8>(v3141)
  t328 = extract<63:56>(v3952)
  t329 = extract<55:48>(v3952)
  t330 = extract<47:40>(v3952)
  t331 = extract<39:32>(v3952)
  t332 = extract<31:24>(v3952)
  t333 = extract<23:16>(v3952)
  t334 = extract<15:8>(v3952)
  t335 = extract<63:56>(v4034)
  t336 = extract<55:48>(v4034)
  t337 = extract<47:40>(v4034)
  t338 = extract<39:32>(v4034)
  t339 = extract<31:24>(v4034)
  t340 = extract<23:16>(v4034)
  t341 = extract<15:8>(v4034)
  t342 = extract<63:56>(v4572)
  t343 = extract<55:48>(v4572)
  t344 = extract<47:40>(v4572)
  t345 = extract<39:32>(v4572)
  t346 = extract<31:24>(v4572)
  t347 = extract<23:16>(v4572)
  t348 = extract<15:8>(v4572)
  t349 = extract<63:56>(v4659)
  t350 = extract<55:48>(v4659)
  t351 = extract<47:40>(v4659)
  t352 = extract<39:32>(v4659)
  t353 = extract<31:24>(v4659)
  t354 = extract<23:16>(v4659)
  t355 = extract<15:8>(v4659)
  t356 = extract<31:0>((0x10 + v3993))
  t357 = (v4750 & 0x1fffffff)
  t358 = (v4753 - 0x10)
  t359 = (extract<31:0>(v4763) + extract<31:0>(v4785))
  t360 = (v4787 & 0x1fffffff)
  t361 = ((((v4779 == 1) ? 0x1 : 0x0) & ((v4828 == 1) ? 0x1 : 0x0)) + extract<7:0>(v4816))
  t362 = zext<?>(v4856)
  t363 = extract<63:56>(v4867)
  t364 = extract<55:48>(v4867)
  t365 = extract<47:40>(v4867)
  t366 = extract<39:32>(v4867)
  t367 = extract<31:24>(v4867)
  t368 = extract<23:16>(v4867)
  t369 = extract<15:8>(v4867)
  t370 = extract<63:56>(v7193)
  t371 = extract<55:48>(v7193)
  t372 = extract<47:40>(v7193)
  t373 = extract<39:32>(v7193)
  t374 = extract<31:24>(v7193)
  t375 = extract<23:16>(v7193)
  t376 = extract<15:8>(v7193)
  t377 = extract<63:56>(v7080)
  t378 = extract<55:48>(v7080)
  t379 = extract<47:40>(v7080)
  t380 = extract<39:32>(v7080)
  t381 = extract<31:24>(v7080)
  t382 = extract<23:16>(v7080)
  t383 = extract<15:8>(v7080)
  t384 = extract<63:56>(v7669)
  t385 = extract<55:48>(v7669)
  t386 = extract<47:40>(v7669)
  t387 = extract<39:32>(v7669)
  t388 = extract<31:24>(v7669)
  t389 = extract<23:16>(v7669)
  t390 = extract<15:8>(v7669)
  t391 = extract<63:56>(v7369)
  t392 = extract<55:48>(v7369)
  t393 = extract<47:40>(v7369)
  t394 = extract<39:32>(v7369)
  t395 = extract<31:24>(v7369)
  t396 = extract<23:16>(v7369)
  t397 = extract<15:8>(v7369)
  t398 = extract<63:56>(v7522)
  t399 = extract<55:48>(v7522)
  t400 = extract<47:40>(v7522)
  t401 = extract<39:32>(v7522)
  t402 = extract<31:24>(v7522)
  t403 = extract<23:16>(v7522)
  t404 = extract<15:8>(v7522)
  t405 = extract<63:56>(v7514)
  t406 = extract<55:48>(v7514)
  t407 = extract<47:40>(v7514)
  t408 = extract<39:32>(v7514)
  t409 = extract<31:24>(v7514)
  t410 = extract<23:16>(v7514)
  t411 = extract<15:8>(v7514)
  t412 = extract<63:56>(v8240)
  t413 = extract<55:48>(v8240)
  t414 = extract<47:40>(v8240)
  t415 = extract<39:32>(v8240)
  t416 = extract<31:24>(v8240)
  t417 = extract<23:16>(v8240)
  t418 = extract<15:8>(v8240)
  t419 = extract<63:56>(v8244)
  t420 = extract<55:48>(v8244)
  t421 = extract<47:40>(v8244)
  t422 = extract<39:32>(v8244)
  t423 = extract<31:24>(v8244)
  t424 = extract<23:16>(v8244)
  t425 = extract<15:8>(v8244)
  t426 = extract<63:56>(v8260)
  t427 = extract<55:48>(v8260)
  t428 = extract<47:40>(v8260)
  t429 = extract<39:32>(v8260)
  t430 = extract<31:24>(v8260)
  t431 = extract<23:16>(v8260)
  t432 = extract<15:8>(v8260)
  t433 = extract<63:56>(v8218)
  t434 = extract<55:48>(v8218)
  t435 = extract<47:40>(v8218)
  t436 = extract<39:32>(v8218)
  t437 = extract<31:24>(v8218)
  t438 = extract<23:16>(v8218)
  t439 = extract<15:8>(v8218)
  t440 = extract<63:56>(v8252)
  t441 = extract<55:48>(v8252)
  t442 = extract<47:40>(v8252)
  t443 = extract<39:32>(v8252)
  t444 = extract<31:24>(v8252)
  t445 = extract<23:16>(v8252)
  t446 = extract<15:8>(v8252)
  t447 = -(v8380)
  t448 = extract<63:56>(v8382)
  t449 = extract<55:48>(v8382)
  t450 = extract<47:40>(v8382)
  t451 = extract<39:32>(v8382)
  t452 = extract<31:24>(v8382)
  t453 = extract<23:16>(v8382)
  t454 = extract<15:8>(v8382)
  t455 = extract<63:56>(v8480)
  t456 = extract<55:48>(v8480)
  t457 = extract<47:40>(v8480)
  t458 = extract<39:32>(v8480)
  t459 = extract<31:24>(v8480)
  t460 = extract<23:16>(v8480)
  t461 = extract<15:8>(v8480)
  t462 = (v8525 - v8646)
  t463 = extract<63:56>(v8376)
  t464 = extract<55:48>(v8376)
  t465 = extract<47:40>(v8376)
  t466 = extract<39:32>(v8376)
  t467 = extract<31:24>(v8376)
  t468 = extract<23:16>(v8376)
  t469 = extract<15:8>(v8376)
  t470 = extract<63:56>(v8428)
  t471 = extract<55:48>(v8428)
  t472 = extract<47:40>(v8428)
  t473 = extract<39:32>(v8428)
  t474 = extract<31:24>(v8428)
  t475 = extract<23:16>(v8428)
  t476 = extract<15:8>(v8428)
  t477 = extract<63:56>(v8707)
  t478 = extract<55:48>(v8707)
  t479 = extract<47:40>(v8707)
  t480 = extract<39:32>(v8707)
  t481 = extract<31:24>(v8707)
  t482 = extract<23:16>(v8707)
  t483 = extract<15:8>(v8707)
  t484 = extract<63:56>(v8704)
  t485 = extract<55:48>(v8704)
  t486 = extract<47:40>(v8704)
  t487 = extract<39:32>(v8704)
  t488 = extract<31:24>(v8704)
  t489 = extract<23:16>(v8704)
  t490 = extract<15:8>(v8704)
  t491 = extract<63:56>(v8378)
  t492 = extract<55:48>(v8378)
  t493 = extract<47:40>(v8378)
  t494 = extract<39:32>(v8378)
  t495 = extract<31:24>(v8378)
  t496 = extract<23:16>(v8378)
  t497 = extract<15:8>(v8378)
  t498 = extract<63:56>(v8791)
  t499 = extract<55:48>(v8791)
  t500 = extract<47:40>(v8791)
  t501 = extract<39:32>(v8791)
  t502 = extract<31:24>(v8791)
  t503 = extract<23:16>(v8791)
  t504 = extract<15:8>(v8791)
  t505 = extract<63:56>(v8793)
  t506 = extract<55:48>(v8793)
  t507 = extract<47:40>(v8793)
  t508 = extract<39:32>(v8793)
  t509 = extract<31:24>(v8793)
  t510 = extract<23:16>(v8793)
  t511 = extract<15:8>(v8793)
  t512 = (v9082 & v9067)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1813d9ca9: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180834017: mov rbp, rsp
    rbp = v2770;

    // 0x180834021: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x180834029: lea rax, [rcx + 0x28]
    rax = t1;

    // 0x18083402d: mov r11, rcx
    r11 = v2792;

    // 0x180834030: mov r8, rcx
    r8 = v2792;

    // 0x180834037: shr r11, 0x27
    r11 = t2;

    // 0x180834045: and rcx, rax
    rcx = t3;

    // 0x18083404c: adc r11d, 0
    r11 = t4;

    // 0x180834050: shl r11, 0x27
    r11 = t5;

    // 0x180834054: or r11, rcx
    r11 = t6;

    // 0x180834057: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x180834087: mov rbx, r10
    rbx = v2893;

    // 0x18083408a: sub rbx, r11
    rbx = t7;

    // 0x18083408d: imul rbx, rdi
    rbx = v2897;

    // 0x1808340af: sub r8, r10
    r8 = t8;

    // 0x1808340bf: add rax, r8
    rax = t9;

    // 0x1808340cc: add r15, rax
    r15 = t10;

    // 0x1808340cf: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1808340d4: add rax, r9
    rax = t11;

    // 0x1808340de: imul r15, rdi
    r15 = v2966;

    // 0x180834116: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180834121: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x18083412d: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180834139: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x180834148: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x180834154: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x180834160: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x18083416f: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x1808341b1: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x1808341e2: mov r11, rcx
    r11 = v3206;

    // 0x1808341e8: sub r11, r15
    r11 = t12;

    // 0x1808341eb: imul r11, rdx
    r11 = v3257;

    // 0x1808341ef: add r11, r15
    r11 = t13;

    // 0x180834213: mov r14, rcx
    r14 = v3206;

    // 0x180834233: imul r15, rdx
    r15 = v3317;

    // 0x18083423a: lea rbx, [r11 + rbp]
    rbx = t14;

    // 0x18083423e: add rbx, -0x80
    rbx = t15;

    // 0x180834242: neg r11
    r11 = t16;

    // 0x18083425a: add rbx, r8
    rbx = t17;

    // 0x180834267: add r11, rbx
    r11 = t18;

    // 0x18083426a: imul r11, rdi
    r11 = v3399;

    // 0x180834287: mov r12, rcx
    r12 = v3206;

    // 0x1808342a1: or r15, r12
    r15 = v3424;

    // 0x1808342a4: mov r14, rcx
    r14 = v3206;

    // 0x1808342c6: lea r15, [r11 + r10]
    r15 = t19;

    // 0x1808342ca: sub rbx, r15
    rbx = t20;

    // 0x1808342cd: add rbx, rax
    rbx = v3542;

    // 0x1808342d0: imul rbx, rdx
    rbx = v3550;

    // 0x1808342d4: add r15, rbx
    r15 = t21;

    // 0x1808342d7: add rbx, r11
    rbx = t22;

    // 0x1808342e7: mov r11, rcx
    r11 = v3206;

    // 0x18083430e: imul r14, rdx
    r14 = v3610;

    // 0x180834315: neg rbx
    rbx = t23;

    // 0x18083432d: add rax, r8
    rax = t24;

    // 0x18083433a: add rbx, rax
    rbx = t25;

    // 0x18083433d: imul rbx, rdi
    rbx = v3682;

    // 0x18083434e: add rax, r8
    rax = t26;

    // 0x180834351: sub rax, rbx
    rax = t27;

    // 0x18083435e: add r11, rax
    r11 = t28;

    // 0x180834361: imul r11, rdx
    r11 = v3721;

    // 0x180834365: add r11, rbx
    r11 = t29;

    // 0x180834392: imul r14, rdx
    r14 = v3760;

    // 0x180834396: mov rcx, rdx
    rcx = v3046;

    // 0x18083439c: lea rax, [r11 + rbp]
    rax = t30;

    // 0x1808343a0: add rax, -0x80
    rax = t31;

    // 0x1808343a4: neg r11
    r11 = t32;

    // 0x1808343bc: add rax, r8
    rax = t33;

    // 0x1808343c9: add rbx, rax
    rbx = t34;

    // 0x1808343cc: imul rbx, rdi
    rbx = v3844;

    // 0x1808343d0: mov rdx, rdi
    rdx = v2891;

    // 0x1808343e0: add rax, r8
    rax = t35;

    // 0x1808343e3: sub rax, rbx
    rax = t36;

    // 0x1808343f0: add r11, rax
    r11 = t37;

    // 0x1808343f3: mov rdi, rcx
    rdi = v3782;

    // 0x1808343f6: imul r11, rcx
    r11 = v3885;

    // 0x1808343fa: add r11, rbx
    r11 = t38;

    // 0x18083440a: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3102;

    // 0x18083440e: sub rcx, rax
    rcx = t39;

    // 0x18083441b: add rbx, rcx
    rbx = t40;

    // 0x18083442b: imul rbx, rdi
    rbx = v3928;

    // 0x18083442f: mov r14, rdi
    r14 = v3893;

    // 0x180834432: add rcx, rbx
    rcx = t41;

    // 0x180834435: lea rax, [r11 + rbp]
    rax = t42;

    // 0x180834439: add rax, -0x80
    rax = t43;

    // 0x18083443d: neg r11
    r11 = t44;

    // 0x180834448: mov r12, qword ptr [rbp - 0x60]
    r12 = v2792;

    // 0x18083444c: sub r10, r12
    r10 = t45;

    // 0x18083444f: add r9, r10
    r9 = t46;

    // 0x180834452: mov rax, qword ptr [rbp - 0xa0]
    rax = v3016;

    // 0x180834459: or rax, r13
    rax = v3294;

    // 0x18083446a: add rcx, r12
    rcx = t47;

    // 0x18083446d: add rcx, qword ptr [rbp - 0x18]
    rcx = t48;

    // 0x180834489: add rax, r8
    rax = t49;

    // 0x180834496: add rcx, rax
    rcx = t50;

    // 0x180834499: imul rcx, rdx
    rcx = v4091;

    // 0x1808344aa: add rdi, r8
    rdi = t51;

    // 0x1808344ad: sub rdi, rcx
    rdi = t52;

    // 0x1808344ba: add rax, rdi
    rax = t53;

    // 0x1808344bd: imul rax, r14
    rax = v4130;

    // 0x1808344c1: add rax, rcx
    rax = t54;

    // 0x1808344fb: imul r9, r14
    r9 = v4178;

    // 0x180834502: lea rcx, [rax + rbp]
    rcx = t55;

    // 0x180834506: add rcx, -0x80
    rcx = t56;

    // 0x18083450a: neg rax
    rax = t57;

    // 0x180834522: add rax, r8
    rax = t58;

    // 0x18083452f: add rcx, rax
    rcx = t59;

    // 0x180834532: imul rcx, rdx
    rcx = v4260;

    // 0x180834547: add rax, r8
    rax = t60;

    // 0x18083454a: sub rax, rcx
    rax = t61;

    // 0x180834557: add rdi, rax
    rdi = t62;

    // 0x18083455a: imul rdi, r14
    rdi = v4310;

    // 0x18083455e: add rdi, rcx
    rdi = t63;

    // 0x18083457e: mov rbx, rax
    rbx = v4332;

    // 0x1808345a2: add rcx, r8
    rcx = t64;

    // 0x1808345af: add r11, rcx
    r11 = t65;

    // 0x1808345bf: add rcx, r8
    rcx = t66;

    // 0x1808345c2: imul r11, rdx
    r11 = v4398;

    // 0x1808345c6: sub rcx, r11
    rcx = t67;

    // 0x1808345d3: add r15, rcx
    r15 = t68;

    // 0x1808345d6: imul r15, r14
    r15 = v4437;

    // 0x1808345da: add r15, r11
    r15 = t69;

    // 0x1808345ea: sub r10, r8
    r10 = t70;

    // 0x1808345f7: add rcx, r10
    rcx = t71;

    // 0x180834603: imul rcx, rdx
    rcx = v4476;

    // 0x180834614: mov r9, qword ptr [rbp - 0x40]
    r9 = v3115;

    // 0x180834618: sub r9, r12
    r9 = t72;

    // 0x18083461b: add r9, rdx
    r9 = t73;

    // 0x18083461e: sub r9, r8
    r9 = t74;

    // 0x180834621: sub r9, rcx
    r9 = t75;

    // 0x18083462e: add rdx, r9
    rdx = t76;

    // 0x180834631: add r8, r12
    r8 = t77;

    // 0x180834634: add r8, rcx
    r8 = t78;

    // 0x18083463b: add r8, rdx
    r8 = v4560;

    // 0x180834642: lea rdx, [rdi + rbp]
    rdx = t79;

    // 0x180834646: add rdx, -0x80
    rdx = t80;

    // 0x18083464a: neg rdi
    rdi = t81;

    // 0x180834658: imul rax, r14
    rax = v4371;

    // 0x180834673: lea rcx, [r15 + rbp]
    rcx = t82;

    // 0x180834677: add rcx, -0x80
    rcx = t83;

    // 0x18083467f: neg r15
    r15 = t84;

    // 0x180834686: mov r9, rsi
    r9 = v2858;

    // 0x1808346b2: lea esi, [r12 + 0x10]
    rsi = t85;

    // 0x1808346b7: and esi, 0x1fffffff
    rsi = t86;

    // 0x1808346bd: mov rcx, r12
    rcx = v3993;

    // 0x1808346c0: shr rcx, 0x1d
    rcx = t87;

    // 0x1808346ca: setb r8b
    r8 = t88;

    // 0x1808346ce: add ecx, r8d
    rcx = t89;

    // 0x1808346d1: mov r11, rcx
    r11 = v4788;

    // 0x1808346d4: shl r11, 0x1d
    r11 = t90;

    // 0x1808346d8: or rsi, r11
    rsi = t91;

    // 0x1808346db: mov r11, r12
    r11 = v3993;

    // 0x1808346de: mov r14, r12
    r14 = v3993;

    // 0x1808346e1: shr r11, 0x3a
    r11 = t92;

    // 0x1808346eb: sete cl
    rcx = t93;

    // 0x1808346ee: and r8b, cl
    r8 = t94;

    // 0x1808346f1: add r8b, r11b
    r8 = t95;

    // 0x1808346fe: and r10, rsi
    r10 = t96;

    // 0x180834701: movzx ecx, r8b
    rcx = t97;

    // 0x180834705: shl rcx, 0x3a
    rcx = t98;

    // 0x180834709: or r10, rcx
    r10 = t99;

    // 0x180834713: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3180;

    // 0x180834717: sub r10, rsi
    r10 = v4867;

    // 0x18083471a: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3193;

    // 0x18083471e: sbb r14, rcx
    r14 = t100;

    // 0x180834730: add r10, rsi
    r10 = v4885;

    // 0x180834752: mov r10, qword ptr [rbp - 0x98]
    r10 = v3234;

    // 0x180834759: mov rdi, r10
    rdi = v4975;

    // 0x18083475c: xor rdi, rsi
    rdi = v4973;

    // 0x180834763: mov rdx, rdi
    rdx = v4986;

    // 0x180834771: mov r8, rdi
    r8 = v4986;

    // 0x180834785: mov r12, r8
    r12 = v5043;

    // 0x180834792: mov r8, r10
    r8 = v4975;

    // 0x180834795: xor r8, rsi
    r8 = v5049;

    // 0x18083479c: mov rdx, r8
    rdx = v5060;

    // 0x1808347a3: mov rdi, r8
    rdi = v5060;

    // 0x1808347ad: shr rdi, cl
    rdi = v5077;

    // 0x1808347bd: mov r14, r10
    r14 = v4975;

    // 0x1808347c0: xor r14, r11
    r14 = v5100;

    // 0x1808347c7: mov rdx, r14
    rdx = v5111;

    // 0x1808347ce: mov r8, r14
    r8 = v5111;

    // 0x1808347f3: mov r11, r10
    r11 = v4975;

    // 0x1808347f6: xor r11, rsi
    r11 = v5166;

    // 0x1808347fd: mov rdx, r11
    rdx = v5177;

    // 0x180834804: mov r14, r11
    r14 = v5177;

    // 0x180834860: mov r14, r10
    r14 = v4975;

    // 0x180834863: xor r14, r11
    r14 = v5290;

    // 0x18083486a: mov rdx, r14
    rdx = v5301;

    // 0x180834871: mov r12, r14
    r12 = v5301;

    // 0x1808348a0: mov r13, rax
    r13 = v5366;

    // 0x1808348b1: mov rbx, qword ptr [rbp - 0x88]
    rbx = v3206;

    // 0x1808348b8: mov rdi, rbx
    rdi = v5388;

    // 0x1808348bb: xor rdi, r11
    rdi = v5386;

    // 0x1808348c2: mov rdx, rdi
    rdx = v5399;

    // 0x1808348d2: mov r8, rdi
    r8 = v5399;

    // 0x1808348d7: shr r8, cl
    r8 = v5432;

    // 0x1808348ec: mov r12, rbx
    r12 = v5388;

    // 0x1808348ef: xor r12, r14
    r12 = v5459;

    // 0x1808348f6: mov rdx, r12
    rdx = v5470;

    // 0x1808348fd: mov rdi, r12
    rdi = v5470;

    // 0x180834902: shr rdi, cl
    rdi = v5483;

    // 0x180834922: mov r14, rbx
    r14 = v5388;

    // 0x180834925: xor r14, r11
    r14 = v5525;

    // 0x18083492c: mov rdx, r14
    rdx = v5536;

    // 0x180834933: mov r12, r14
    r12 = v5536;

    // 0x180834938: shr r12, cl
    r12 = v5549;

    // 0x18083494d: mov r10, rcx
    r10 = v5571;

    // 0x180834979: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3856;

    // 0x18083498c: sub r8, rsi
    r8 = v5644;

    // 0x180834996: imul r8, rcx
    r8 = v5646;

    // 0x18083499a: mov rcx, r10
    rcx = v5578;

    // 0x1808349b1: mov r12, rbx
    r12 = v5388;

    // 0x1808349b4: xor r12, r14
    r12 = v5689;

    // 0x1808349bb: mov rdx, r12
    rdx = v5700;

    // 0x1808349c2: mov r13, r12
    r13 = v5700;

    // 0x1808349c7: shr r13, cl
    r13 = v5713;

    // 0x1808349fb: mov r10, rdx
    r10 = v5777;

    // 0x180834a0c: mov r14, rbx
    r14 = v5388;

    // 0x180834a0f: xor r14, r11
    r14 = v5797;

    // 0x180834a16: mov rdx, r14
    rdx = v5808;

    // 0x180834a1d: mov r12, r14
    r12 = v5808;

    // 0x180834a22: shr r12, cl
    r12 = v5821;

    // 0x180834a3b: add r8, rsi
    r8 = v5667;

    // 0x180834a3e: mov rax, r12
    rax = v5852;

    // 0x180834a55: add rcx, r8
    rcx = v5870;

    // 0x180834a58: mov r13, rcx
    r13 = v5902;

    // 0x180834a65: mov rdi, rbx
    rdi = v5388;

    // 0x180834a68: xor rdi, r8
    rdi = v5912;

    // 0x180834a6f: mov rdx, rdi
    rdx = v5923;

    // 0x180834a76: mov r10, qword ptr [rbp - 0x58]
    r10 = v4690;

    // 0x180834a81: mov r12, rdi
    r12 = v5923;

    // 0x180834a9b: mov r14, rbx
    r14 = v5388;

    // 0x180834a9e: mov rsi, rbx
    rsi = v5388;

    // 0x180834aa1: xor r14, r11
    r14 = v5982;

    // 0x180834aa8: mov rdx, r14
    rdx = v5995;

    // 0x180834aaf: mov rdi, r14
    rdi = v5995;

    // 0x180834ab9: shr rdi, cl
    rdi = v6012;

    // 0x180834ac7: mov rdx, r10
    rdx = v5936;

    // 0x180834ad4: mov r9, qword ptr [rbp - 0xc8]
    r9 = v3950;

    // 0x180834aeb: mov r10, r13
    r10 = v5910;

    // 0x180834af9: imul rdx, rcx
    rdx = v6071;

    // 0x180834b14: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4692;

    // 0x180834b18: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v4735;

    // 0x180834b34: mov r12, rsi
    r12 = v5986;

    // 0x180834b37: xor r12, r11
    r12 = v6152;

    // 0x180834b3e: mov rdx, r12
    rdx = v6163;

    // 0x180834b45: mov r13, r12
    r13 = v6163;

    // 0x180834b4f: shr r13, cl
    r13 = v6180;

    // 0x180834b52: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4659;

    // 0x180834b96: mov r11, rsi
    r11 = v5986;

    // 0x180834b99: xor r11, r9
    r11 = v6255;

    // 0x180834ba0: mov rdx, r11
    rdx = v6266;

    // 0x180834ba7: mov r12, r11
    r12 = v6266;

    // 0x180834bbe: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4572;

    // 0x180834be7: mov rbx, rcx
    rbx = v6354;

    // 0x180834bf4: mov r11, rsi
    r11 = v5986;

    // 0x180834bf7: xor r11, r9
    r11 = v6363;

    // 0x180834bfe: mov rdx, r11
    rdx = v6374;

    // 0x180834c05: mov r13, r11
    r13 = v6374;

    // 0x180834c15: mov r14, rbx
    r14 = v6407;

    // 0x180834c26: mov rax, r13
    rax = v6438;

    // 0x180834c2c: mov rbx, qword ptr [rbp - 0x20]
    rbx = v6105;

    // 0x180834c4a: mov r9, rsi
    r9 = v5986;

    // 0x180834c4d: xor r9, r8
    r9 = v6475;

    // 0x180834c54: mov rdx, r9
    rdx = v6486;

    // 0x180834c5b: mov r10, qword ptr [rbp - 0x58]
    r10 = v4690;

    // 0x180834c66: mov rdi, r9
    rdi = v6486;

    // 0x180834c84: mov r9, rsi
    r9 = v5986;

    // 0x180834c87: xor r9, r8
    r9 = v6549;

    // 0x180834c8e: mov rdx, r9
    rdx = v6560;

    // 0x180834c95: mov r11, r9
    r11 = v6560;

    // 0x180834cc3: mov r9, rsi
    r9 = v5986;

    // 0x180834cc6: xor r9, r8
    r9 = v6620;

    // 0x180834ccd: mov rdx, r9
    rdx = v6631;

    // 0x180834cd4: mov r11, r9
    r11 = v6631;

    // 0x180834cff: mov r10, qword ptr [rbp - 0x90]
    r10 = v3294;

    // 0x180834d09: lea r8, [rbx + r15]
    r8 = v6455;

    // 0x180834d3a: mov r12, rsi
    r12 = v5986;

    // 0x180834d3d: mov rbx, rsi
    rbx = v5986;

    // 0x180834d40: xor r12, r14
    r12 = v6752;

    // 0x180834d47: mov rsi, r12
    rsi = v6765;

    // 0x180834d4e: mov rdx, r12
    rdx = v6765;

    // 0x180834d83: mov r12, rdx
    r12 = v6839;

    // 0x180834d90: mov r10, rbx
    r10 = v6756;

    // 0x180834d93: xor r10, rsi
    r10 = v6848;

    // 0x180834d9a: mov rdx, r10
    rdx = v6859;

    // 0x180834da1: mov r11, r10
    r11 = v6859;

    // 0x180834dc0: sub r11, r15
    r11 = v6918;

    // 0x180834dc3: sub r11, r9
    r11 = v6926;

    // 0x180834dda: add r8, r9
    r8 = v6952;

    // 0x180834dea: mov rdx, r12
    rdx = v6846;

    // 0x180834df5: add rax, rcx
    rax = v6970;

    // 0x180834e07: or rsi, qword ptr [rbp - 0xa0]
    rsi = v3016;

    // 0x180834e0e: mov rax, qword ptr [rbp - 0x120]
    rax = v2976;

    // 0x180834e15: mov r12, qword ptr [rbp - 0x60]
    r12 = v2792;

    // 0x180834e19: sub rax, r12
    rax = t101;

    // 0x180834e1c: or rdx, qword ptr [rbp - 0x18]
    rdx = v6726;

    // 0x180834e20: mov r14, qword ptr [rbp - 0x28]
    r14 = v6407;

    // 0x180834e24: or rsi, r14
    rsi = v7060;

    // 0x180834e27: or rsi, rdx
    rsi = v7053;

    // 0x180834e2e: add rsi, qword ptr [rbp - 0x110]
    rsi = v4034;

    // 0x180834e35: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3076;

    // 0x180834e3c: mov rax, qword ptr [rbp - 0x68]
    rax = v3141;

    // 0x180834e40: sub rax, rcx
    rax = t102;

    // 0x180834e43: mov r8, qword ptr [rbp - 0x40]
    r8 = v5777;

    // 0x180834e47: or r8, qword ptr [rbp - 0x50]
    r8 = v5654;

    // 0x180834e4b: mov rdi, r8
    rdi = v7102;

    // 0x180834e4e: imul rdi, rax
    rdi = v7092;

    // 0x180834e52: sub rbx, rcx
    rbx = t103;

    // 0x180834e55: sub rbx, rdi
    rbx = t104;

    // 0x180834e58: mov r15, qword ptr [rbp - 0x38]
    r15 = v6092;

    // 0x180834e5c: imul rbx, r15
    rbx = v7123;

    // 0x180834e60: add rbx, rdi
    rbx = t105;

    // 0x180834e63: add rcx, rbx
    rcx = t106;

    // 0x180834e66: sub rax, rbx
    rax = t107;

    // 0x180834e69: neg rbx
    rbx = t108;

    // 0x180834e70: add rcx, rbx
    rcx = v7145;

    // 0x180834e73: sub rax, rbx
    rax = v7153;

    // 0x180834e7a: add rax, rcx
    rax = v7173;

    // 0x180834e8b: mov rbx, qword ptr [rbp - 0x58]
    rbx = v4690;

    // 0x180834e92: mov rax, qword ptr [rbp - 0x128]
    rax = v3089;

    // 0x180834e99: sub rdi, rax
    rdi = t109;

    // 0x180834ea6: add r9, rdi
    r9 = t110;

    // 0x180834ea9: imul r9, r8
    r9 = v7235;

    // 0x180834eba: add rax, r9
    rax = t111;

    // 0x180834ebd: sub r10, rax
    r10 = t112;

    // 0x180834eca: add rdi, r10
    rdi = t113;

    // 0x180834ecd: imul rdi, r15
    rdi = v7274;

    // 0x180834ed1: add r9, rdi
    r9 = t114;

    // 0x180834ed4: neg r9
    r9 = t115;

    // 0x180834ee8: sub r10, rax
    r10 = t116;

    // 0x180834eeb: sub r10, rdi
    r10 = t117;

    // 0x180834eee: sub r10, r9
    r10 = v7323;

    // 0x180834efb: add r11, r10
    r11 = t118;

    // 0x180834efe: add rdi, rax
    rdi = t119;

    // 0x180834f01: add rdi, r9
    rdi = v7349;

    // 0x180834f08: add rdi, r11
    rdi = v7357;

    // 0x180834f15: mov rax, qword ptr [rbp - 0x98]
    rax = v3234;

    // 0x180834f2e: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3128;

    // 0x180834f35: add rcx, r10
    rcx = v7391;

    // 0x180834f45: add r11, r10
    r11 = v7403;

    // 0x180834f48: or r8, qword ptr [rbp - 0x48]
    r8 = v7102;

    // 0x180834f4c: imul r8, rcx
    r8 = v7393;

    // 0x180834f50: sub r11, r8
    r11 = t120;

    // 0x180834f5d: add r10, r11
    r10 = t121;

    // 0x180834f60: add r9, r8
    r9 = v7425;

    // 0x180834f63: sub rcx, r8
    rcx = t122;

    // 0x180834f66: imul r10, r15
    r10 = v7439;

    // 0x180834f6a: add r9, r10
    r9 = t123;

    // 0x180834f6d: sub rcx, r10
    rcx = t124;

    // 0x180834f70: mov r15, qword ptr [rbp - 0xf8]
    r15 = v4867;

    // 0x180834f77: mov r8, r15
    r8 = v7483;

    // 0x180834f7a: mov rax, r12
    rax = v7043;

    // 0x180834f7d: sub r8, r12
    r8 = t125;

    // 0x180834f84: or rdx, r14
    rdx = v7060;

    // 0x180834f87: mov r12, rcx
    r12 = v7475;

    // 0x180834f8e: add r12, r9
    r12 = v7467;

    // 0x180834f91: add r8, rax
    r8 = v7487;

    // 0x180834f94: mov r10, qword ptr [rbp - 0x140]
    r10 = v3167;

    // 0x180834f9b: sub r15, r10
    r15 = v7483;

    // 0x180834f9e: mov r9, rax
    r9 = v7487;

    // 0x180834fa1: mov rax, qword ptr [rbp - 0x148]
    rax = v3154;

    // 0x180834fa8: sbb r9, rax
    r9 = t126;

    // 0x180834fab: mov r11, qword ptr [rbp - 0x90]
    r11 = v3294;

    // 0x180834fc1: mov rbx, r11
    rbx = v7561;

    // 0x180834fc4: add r15, r10
    r15 = v7530;

    // 0x180834fc7: mov r11, r15
    r11 = v7578;

    // 0x180834fcd: mov rax, qword ptr [rbp - 0x88]
    rax = v3206;

    // 0x180834fe8: mov r15, qword ptr [rbp - 0xd0]
    r15 = v5753;

    // 0x180834ff6: mov cl, byte ptr [rbp - 1]
    rcx = t127;

    // 0x180834ff9: mov rax, qword ptr [rbp - 0x20]
    rax = v7014;

    // 0x180835006: mov r15, qword ptr [rbp - 0x138]
    r15 = v2673;

    // 0x18083500d: mov r14, qword ptr [rbp - 0x30]
    r14 = v6995;

    // 0x180835018: mov rsi, qword ptr [rbp - 0x68]
    rsi = v7193;

    // 0x180835043: setne sil
    rsi = t128;

    // 0x180835047: or sil, cl
    rsi = t128;

    // 0x18083504a: and sil, al
    rsi = t129;

    // 0x180835051: mov r11, qword ptr [rbp - 0x38]
    r11 = v6092;

    // 0x180835055: or rcx, r11
    rcx = v7755;

    // 0x180835058: or rcx, rdx
    rcx = v7757;

    // 0x18083505b: imul rcx, r10
    rcx = v7608;

    // 0x18083506f: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2792;

    // 0x180835073: mov rsi, qword ptr [rbp - 0x150]
    rsi = v3221;

    // 0x18083507a: sub rdx, rsi
    rdx = v7801;

    // 0x18083507d: mov rax, qword ptr [rbp - 0x158]
    rax = v3208;

    // 0x180835084: sbb rcx, rax
    rcx = t130;

    // 0x18083508f: add rdx, rsi
    rdx = v7803;

    // 0x1808350b4: mov rax, qword ptr [rbp - 0x48]
    rax = v5366;

    // 0x1808350bc: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v5852;

    // 0x1808350c3: sub rsi, rcx
    rsi = v7885;

    // 0x1808350d3: mov r9, qword ptr [rbp - 0x40]
    r9 = v5777;

    // 0x1808350db: sub r13, rcx
    r13 = v6438;

    // 0x1808350de: sub r13, rdx
    r13 = v7911;

    // 0x1808350ee: add rcx, qword ptr [rbp - 0xa8]
    rcx = v3050;

    // 0x1808350f5: add rcx, rdx
    rcx = v7937;

    // 0x180835105: mov r10, qword ptr [rbp - 0x28]
    r10 = v6407;

    // 0x18083510d: add rdx, rsi
    rdx = v7955;

    // 0x180835125: add rdx, qword ptr [rbp - 0x160]
    rdx = v3063;

    // 0x180835144: add rcx, rsi
    rcx = v8008;

    // 0x180835147: imul rcx, qword ptr [rbp - 0x50]
    rcx = v8010;

    // 0x180835161: sub rsi, r8
    rsi = v8022;

    // 0x180835171: imul r9, r11
    r9 = v8048;

    // 0x18083517f: sub rsi, rdi
    rsi = v8060;

    // 0x180835194: sub rsi, r10
    rsi = v8080;

    // 0x1808351ac: add rcx, r8
    rcx = v8124;

    // 0x1808351b2: add rcx, rdi
    rcx = v8140;

    // 0x1808351b5: add rcx, r10
    rcx = v8148;

    // 0x1808351b8: add rcx, r11
    rcx = v8156;

    // 0x1808351cb: mov r12, r15
    r12 = v7643;

    // 0x1808351d5: pop rbp
    rbp = v2057;

    // 0x1803f5b46: mov rsp, r12
    rsp = v8190;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7080;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7669;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7369;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7522;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7514;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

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
    rax = v7775;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x1800e6bdb: mov r14, r9
    r14 = v8246;

    // 0x1800e6bde: mov rbx, r8
    rbx = v8224;

    // 0x1800e6be1: mov rdi, rdx
    rdi = v8234;

    // 0x1800e6be4: mov rsi, rcx
    rsi = v8232;

    // 0x1800e6bf1: mov rdx, r9
    rdx = v8246;

    // 0x1800e6bf4: imul rdx, rax
    rdx = t131;

    // 0x1800e6bf8: mov r12, rdx
    r12 = v8388;

    // 0x1800e6bfb: shr r12, 0x20
    r12 = t132;

    // 0x1800e6bff: mov rcx, rdx
    rcx = v8388;

    // 0x1800e6c02: shr rcx, 0x3c
    rcx = t133;

    // 0x1800e6c06: shr r12, cl
    r12 = t134;

    // 0x1800e6c09: xor r12, rdx
    r12 = t135;

    // 0x1800e6c0c: imul r12, rax
    r12 = t136;

    // 0x1800e6c10: xor r12, r9
    r12 = t137;

    // 0x1800e6c1a: mov r8, rdx
    r8 = v8437;

    // 0x1800e6c1d: sub r8, rax
    r8 = v8439;

    // 0x1800e6c2a: imul r9, r12
    r9 = t138;

    // 0x1800e6c38: xor rcx, r9
    rcx = t139;

    // 0x1800e6c47: shl rdi, cl
    rdi = t140;

    // 0x1800e6c54: imul rax, r12
    rax = t141;

    // 0x1800e6c62: xor rcx, r14
    rcx = t142;

    // 0x1800e6c65: xor rcx, rax
    rcx = t143;

    // 0x1800e6c72: imul rax, r12
    rax = t144;

    // 0x1800e6c7d: sub r8, rax
    r8 = t145;

    // 0x1800e6c80: mov rdx, rdi
    rdx = v8480;

    // 0x180005711: mov rax, rcx
    rax = v8502;

    // 0x18000571e: mov rsi, rcx
    rsi = v8502;

    // 0x180005721: imul rsi, r8
    rsi = t146;

    // 0x180005725: mov r9, rsi
    r9 = v8577;

    // 0x180005728: shr r9, 0x20
    r9 = t147;

    // 0x18000572c: mov rcx, rsi
    rcx = v8577;

    // 0x18000572f: shr rcx, 0x3c
    rcx = t148;

    // 0x180005733: shr r9, cl
    r9 = t149;

    // 0x18000573f: xor rsi, r9
    rsi = t150;

    // 0x180005742: imul rsi, r8
    rsi = t151;

    // 0x180005746: xor rsi, rax
    rsi = t152;

    // 0x180005771: imul r10, rsi
    r10 = t153;

    // 0x18000577f: xor r11, r10
    r11 = t154;

    // 0x1800057f6: imul r8, rsi
    r8 = t155;

    // 0x1800057fa: xor rax, r9
    rax = t156;

    // 0x1800057fd: xor rax, r8
    rax = t157;

    // 0x180005800: imul rcx, rsi
    rcx = t158;

    // 0x18000580b: sub r8, rcx
    r8 = t159;

    // 0x18000580e: mov rcx, rax
    rcx = v8673;

    // 0x180005815: pop rdi
    rdi = v8480;

    // 0x180005816: pop rsi
    rsi = v8382;

    // 0x180185a9d: mov rsi, rdx
    rsi = v8525;

    // 0x180185aa0: mov rbx, rcx
    rbx = v8694;

    // 0x180185aad: mov rdx, rcx
    rdx = v8694;

    // 0x180185ab0: imul rdx, rax
    rdx = t160;

    // 0x180185ab4: mov r15, rdx
    r15 = v8799;

    // 0x180185ab7: shr r15, 0x20
    r15 = t161;

    // 0x180185abb: mov rcx, rdx
    rcx = v8799;

    // 0x180185abe: shr rcx, 0x3c
    rcx = t162;

    // 0x180185ac2: shr r15, cl
    r15 = t163;

    // 0x180185ac5: xor r15, rdx
    r15 = t164;

    // 0x180185ac8: imul r15, rax
    r15 = t165;

    // 0x180185acc: xor r15, rbx
    r15 = t166;

    // 0x180185ad9: imul rax, r15
    rax = t167;

    // 0x180185ae4: neg rax
    rax = t168;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185af5: imul rax, r15
    rax = t169;

    // 0x180185b00: neg rax
    rax = t170;

    // 0x180185b11: imul rax, r15
    rax = t171;

    // 0x180185b1c: neg rax
    rax = t172;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b2d: imul rax, r15
    rax = t173;

    // 0x180185b38: neg rax
    rax = t174;

    // 0x180185b49: imul rax, r15
    rax = t175;

    // 0x180185b57: xor r8, rbx
    r8 = t176;

    // 0x180185b5a: xor r8, rax
    r8 = t177;

    // 0x180185b67: imul rax, r15
    rax = t178;

    // 0x180185b72: sub r9, rax
    r9 = t179;

    // 0x18000fb78: push rbx
    rsp = 0x7fff001fef20;

    // 0x18000fb79: mov r11, rdx
    r11 = v8916;

    // 0x18000fb7c: mov r9, rcx
    r9 = v8880;

    // 0x18000fb89: mov rdx, r8
    rdx = v8933;

    // 0x18000fb8c: imul rdx, rax
    rdx = t180;

    // 0x18000fb90: mov r10, rdx
    r10 = v9012;

    // 0x18000fb93: shr r10, 0x20
    r10 = t181;

    // 0x18000fb97: mov rcx, rdx
    rcx = v9012;

    // 0x18000fb9a: shr rcx, 0x3c
    rcx = t182;

    // 0x18000fb9e: shr r10, cl
    r10 = t183;

    // 0x18000fba1: xor r10, rdx
    r10 = t184;

    // 0x18000fba4: imul r10, rax
    r10 = t185;

    // 0x18000fba8: xor r10, r8
    r10 = t186;

    // 0x18000fbb5: imul rax, r10
    rax = t187;

    // 0x18000fbc3: xor rcx, rax
    rcx = t188;

    // 0x18000fbd0: imul rax, r10
    rax = t189;

    // 0x18000fbde: xor r8, rax
    r8 = t190;

    // 0x18000fbeb: imul rax, r10
    rax = t191;

    // 0x18000fbf9: xor rsi, rax
    rsi = t192;

    // 0x18000fbfc: mov r10, rcx
    r10 = v9067;

    // 0x18000fc04: mov rax, r10
    rax = v9104;

    // 0x18000fc0a: div r11
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t193;
    *(uint8_t*)0x7fff001fee4e = t194;
    *(uint8_t*)0x7fff001fee4d = t195;
    *(uint8_t*)0x7fff001fee4c = t196;
    *(uint8_t*)0x7fff001fee4b = t197;
    *(uint8_t*)0x7fff001fee4a = t198;
    *(uint8_t*)0x7fff001fee49 = t199;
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
    *(uint8_t*)0x7fff001fee7f = t200;
    *(uint8_t*)0x7fff001fee7e = t201;
    *(uint8_t*)0x7fff001fee7d = t202;
    *(uint8_t*)0x7fff001fee7c = t203;
    *(uint8_t*)0x7fff001fee7b = t204;
    *(uint8_t*)0x7fff001fee7a = t205;
    *(uint8_t*)0x7fff001fee79 = t206;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t207;
    *(uint8_t*)0x7fff001fee26 = t208;
    *(uint8_t*)0x7fff001fee25 = t209;
    *(uint8_t*)0x7fff001fee24 = t210;
    *(uint8_t*)0x7fff001fee23 = t211;
    *(uint8_t*)0x7fff001fee22 = t212;
    *(uint8_t*)0x7fff001fee21 = t213;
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
    *(uint8_t*)0x7fff001feebf = t214;
    *(uint8_t*)0x7fff001feebe = t215;
    *(uint8_t*)0x7fff001feebd = t216;
    *(uint8_t*)0x7fff001feebc = t217;
    *(uint8_t*)0x7fff001feebb = t218;
    *(uint8_t*)0x7fff001feeba = t219;
    *(uint8_t*)0x7fff001feeb9 = t220;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t221;
    *(uint8_t*)0x7fff001feec6 = t222;
    *(uint8_t*)0x7fff001feec5 = t223;
    *(uint8_t*)0x7fff001feec4 = t224;
    *(uint8_t*)0x7fff001feec3 = t225;
    *(uint8_t*)0x7fff001feec2 = t226;
    *(uint8_t*)0x7fff001feec1 = t227;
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
    *(uint8_t*)0x7fff001feee7 = t228;
    *(uint8_t*)0x7fff001feee6 = t229;
    *(uint8_t*)0x7fff001feee5 = t230;
    *(uint8_t*)0x7fff001feee4 = t231;
    *(uint8_t*)0x7fff001feee3 = t232;
    *(uint8_t*)0x7fff001feee2 = t233;
    *(uint8_t*)0x7fff001feee1 = t234;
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
    *(uint8_t*)0x7fff001feeff = t235;
    *(uint8_t*)0x7fff001feefe = t236;
    *(uint8_t*)0x7fff001feefd = t237;
    *(uint8_t*)0x7fff001feefc = t238;
    *(uint8_t*)0x7fff001feefb = t239;
    *(uint8_t*)0x7fff001feefa = t240;
    *(uint8_t*)0x7fff001feef9 = t241;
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
    *(uint8_t*)0x7fff001fef0f = t242;
    *(uint8_t*)0x7fff001fef0e = t243;
    *(uint8_t*)0x7fff001fef0d = t244;
    *(uint8_t*)0x7fff001fef0c = t245;
    *(uint8_t*)0x7fff001fef0b = t246;
    *(uint8_t*)0x7fff001fef0a = t247;
    *(uint8_t*)0x7fff001fef09 = t248;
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
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t249;
    *(uint8_t*)0x7fff001fef36 = t250;
    *(uint8_t*)0x7fff001fef35 = t251;
    *(uint8_t*)0x7fff001fef34 = t252;
    *(uint8_t*)0x7fff001fef33 = t253;
    *(uint8_t*)0x7fff001fef32 = t254;
    *(uint8_t*)0x7fff001fef31 = t255;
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
    *(uint8_t*)0x7fff001fef67 = t256;
    *(uint8_t*)0x7fff001fef66 = t257;
    *(uint8_t*)0x7fff001fef65 = t258;
    *(uint8_t*)0x7fff001fef64 = t259;
    *(uint8_t*)0x7fff001fef63 = t260;
    *(uint8_t*)0x7fff001fef62 = t261;
    *(uint8_t*)0x7fff001fef61 = t262;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t263;
    *(uint8_t*)0x7fff001fef7e = t264;
    *(uint8_t*)0x7fff001fef7d = t265;
    *(uint8_t*)0x7fff001fef7c = t266;
    *(uint8_t*)0x7fff001fef7b = t267;
    *(uint8_t*)0x7fff001fef7a = t268;
    *(uint8_t*)0x7fff001fef79 = t269;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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
    *(uint8_t*)0x7fff001fefbf = t270;
    *(uint8_t*)0x7fff001fefbe = t271;
    *(uint8_t*)0x7fff001fefbd = t272;
    *(uint8_t*)0x7fff001fefbc = t273;
    *(uint8_t*)0x7fff001fefbb = t274;
    *(uint8_t*)0x7fff001fefba = t275;
    *(uint8_t*)0x7fff001fefb9 = t276;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803d5a58: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1813d9cba: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1813d9ccb: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180834016: push rbp
    *(uint8_t*)0x7fff001fee37 = t270;
    *(uint8_t*)0x7fff001fee36 = t271;
    *(uint8_t*)0x7fff001fee35 = t272;
    *(uint8_t*)0x7fff001fee34 = t273;
    *(uint8_t*)0x7fff001fee33 = t274;
    *(uint8_t*)0x7fff001fee32 = t275;
    *(uint8_t*)0x7fff001fee31 = t276;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180834033: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t277;
    *(uint8_t*)0x7fff001fedd6 = t278;
    *(uint8_t*)0x7fff001fedd5 = t279;
    *(uint8_t*)0x7fff001fedd4 = t280;
    *(uint8_t*)0x7fff001fedd3 = t281;
    *(uint8_t*)0x7fff001fedd2 = t282;
    *(uint8_t*)0x7fff001fedd1 = t283;
    *(uint64_t*)0x7fff001fedd0 = v2792;

    // 0x180834048: cmp rcx, 0x28
    *(bytes<0>*)<sym> = t284;

    // 0x18083404c: adc r11d, 0
    *(bytes<0>*)<sym> = t285;

    // 0x180834069: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x5c8ca88707801901;

    // 0x18083406c: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x18083407c: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x5c8ca88707801902;

    // 0x18083409e: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2911;

    // 0x1808340d7: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t286;
    *(uint8_t*)0x7fff001fed16 = t287;
    *(uint8_t*)0x7fff001fed15 = t288;
    *(uint8_t*)0x7fff001fed14 = t289;
    *(uint8_t*)0x7fff001fed13 = t290;
    *(uint8_t*)0x7fff001fed12 = t291;
    *(uint8_t*)0x7fff001fed11 = t292;
    *(uint64_t*)0x7fff001fed10 = v2976;

    // 0x1808340ee: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x224d8a2f23f87639;

    // 0x1808340f4: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3016;

    // 0x180834107: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x224d8a2f23f8763a;

    // 0x18083411a: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x9d;
    *(uint8_t*)0x7fff001fed8e = 0x52;
    *(uint8_t*)0x7fff001fed8d = 0x91;
    *(uint8_t*)0x7fff001fed8c = 0xe5;
    *(uint8_t*)0x7fff001fed8b = 0x43;
    *(uint8_t*)0x7fff001fed8a = 0x5a;
    *(uint8_t*)0x7fff001fed89 = 0x6d;
    *(uint64_t*)0x7fff001fed88 = v3050;

    // 0x180834126: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x1;
    *(uint8_t*)0x7fff001fecd3 = 0x7f;
    *(uint8_t*)0x7fff001fecd2 = 0xff;
    *(uint8_t*)0x7fff001fecd1 = 0xb6;
    *(uint64_t*)0x7fff001fecd0 = v3063;

    // 0x180834132: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t293;
    *(uint8_t*)0x7fff001fed1e = t294;
    *(uint8_t*)0x7fff001fed1d = t295;
    *(uint8_t*)0x7fff001fed1c = t296;
    *(uint8_t*)0x7fff001fed1b = t297;
    *(uint8_t*)0x7fff001fed1a = t298;
    *(uint8_t*)0x7fff001fed19 = t299;
    *(uint64_t*)0x7fff001fed18 = v3076;

    // 0x180834141: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t300;
    *(uint8_t*)0x7fff001fed0e = t301;
    *(uint8_t*)0x7fff001fed0d = t302;
    *(uint8_t*)0x7fff001fed0c = t303;
    *(uint8_t*)0x7fff001fed0b = t304;
    *(uint8_t*)0x7fff001fed0a = t305;
    *(uint8_t*)0x7fff001fed09 = t306;
    *(uint64_t*)0x7fff001fed08 = v3089;

    // 0x180834150: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t307;
    *(uint8_t*)0x7fff001fee26 = t308;
    *(uint8_t*)0x7fff001fee25 = t309;
    *(uint8_t*)0x7fff001fee24 = t310;
    *(uint8_t*)0x7fff001fee23 = t311;
    *(uint8_t*)0x7fff001fee22 = t312;
    *(uint8_t*)0x7fff001fee21 = t313;
    *(uint64_t*)0x7fff001fee20 = v3102;

    // 0x18083415c: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3115;

    // 0x180834168: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t314;
    *(uint8_t*)0x7fff001fed06 = t315;
    *(uint8_t*)0x7fff001fed05 = t316;
    *(uint8_t*)0x7fff001fed04 = t317;
    *(uint8_t*)0x7fff001fed03 = t318;
    *(uint8_t*)0x7fff001fed02 = t319;
    *(uint8_t*)0x7fff001fed01 = t320;
    *(uint64_t*)0x7fff001fed00 = v3128;

    // 0x180834177: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t321;
    *(uint8_t*)0x7fff001fedce = t322;
    *(uint8_t*)0x7fff001fedcd = t323;
    *(uint8_t*)0x7fff001fedcc = t324;
    *(uint8_t*)0x7fff001fedcb = t325;
    *(uint8_t*)0x7fff001fedca = t326;
    *(uint8_t*)0x7fff001fedc9 = t327;
    *(uint64_t*)0x7fff001fedc8 = v3141;

    // 0x180834183: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3154;

    // 0x180834192: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3167;

    // 0x1808341a1: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3180;

    // 0x1808341ad: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3193;

    // 0x1808341c1: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3208;

    // 0x1808341d0: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3221;

    // 0x1808341db: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3234;

    // 0x1808341ff: cmp rsi, rbx
    *(bytes<0>*)<sym> = 0xa7427ea248a31814;

    // 0x180834249: mov qword ptr [r11 + rbx], r14
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint64_t*)0x0 = v3339;

    // 0x180834280: mov qword ptr [rbp - 0x138], r12
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x7f;
    *(uint8_t*)0x7fff001fecfc = 0xff;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x1f;
    *(uint8_t*)0x7fff001fecf9 = 0xee;
    *(uint64_t*)0x7fff001fecf8 = v2673;

    // 0x180834293: cmp r15d, r14d
    *(bytes<0>*)<sym> = 0x8;

    // 0x1808342ab: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808342ea: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3206;

    // 0x18083431c: mov qword ptr [rbx + r15], r11
    *(uint8_t*)0xf = 0x0;
    *(uint8_t*)0xe = 0x0;
    *(uint8_t*)0xd = 0x0;
    *(uint8_t*)0xc = 0x0;
    *(uint8_t*)0xb = 0x0;
    *(uint8_t*)0xa = 0x0;
    *(uint8_t*)0x9 = 0x0;
    *(uint64_t*)0x8 = v3632;

    // 0x1808343ab: mov qword ptr [r11 + rax], rbx
    *(uint8_t*)0x2df = 0x0;
    *(uint8_t*)0x2de = 0x0;
    *(uint8_t*)0x2dd = 0x0;
    *(uint8_t*)0x2dc = 0x0;
    *(uint8_t*)0x2db = 0x0;
    *(uint8_t*)0x2da = 0x0;
    *(uint8_t*)0x2d9 = 0x0;
    *(uint64_t*)0x2d8 = v3784;

    // 0x180834444: mov qword ptr [r11 + rax], rcx
    *(uint8_t*)0x2ff = t328;
    *(uint8_t*)0x2fe = t329;
    *(uint8_t*)0x2fd = t330;
    *(uint8_t*)0x2fc = t331;
    *(uint8_t*)0x2fb = t332;
    *(uint8_t*)0x2fa = t333;
    *(uint8_t*)0x2f9 = t334;
    *(uint64_t*)0x2f8 = v3952;

    // 0x180834471: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t335;
    *(uint8_t*)0x7fff001fed26 = t336;
    *(uint8_t*)0x7fff001fed25 = t337;
    *(uint8_t*)0x7fff001fed24 = t338;
    *(uint8_t*)0x7fff001fed23 = t339;
    *(uint8_t*)0x7fff001fed22 = t340;
    *(uint8_t*)0x7fff001fed21 = t341;
    *(uint64_t*)0x7fff001fed20 = v4034;

    // 0x180834478: movups xmmword ptr [rax + rcx], xmm0
    *(uint8_t*)0x2f7 = 0x0;
    *(uint8_t*)0x2f6 = 0x0;
    *(uint8_t*)0x2f5 = 0x0;
    *(uint8_t*)0x2f4 = 0x0;
    *(uint8_t*)0x2f3 = 0x0;
    *(uint8_t*)0x2f2 = 0x0;
    *(uint8_t*)0x2f1 = 0x0;
    *(uint8_t*)0x2f0 = 0x0;
    *(uint8_t*)0x2ef = 0x0;
    *(uint8_t*)0x2ee = 0x0;
    *(uint8_t*)0x2ed = 0x0;
    *(uint8_t*)0x2ec = 0x0;
    *(uint8_t*)0x2eb = 0x0;
    *(uint8_t*)0x2ea = 0x0;
    *(uint8_t*)0x2e9 = 0x0;
    *(uint128_t*)0x2e8 = 0x0;

    // 0x180834511: mov qword ptr [rax + rcx], rdi
    *(uint8_t*)0x307 = 0x0;
    *(uint8_t*)0x306 = 0x0;
    *(uint8_t*)0x305 = 0x0;
    *(uint8_t*)0x304 = 0x0;
    *(uint8_t*)0x303 = 0x0;
    *(uint8_t*)0x302 = 0x0;
    *(uint8_t*)0x301 = 0x0;
    *(uint64_t*)0x300 = v4200;

    // 0x180834536: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3856;

    // 0x180834581: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x87;
    *(uint8_t*)0x7fff001fed36 = 0x5;
    *(uint8_t*)0x7fff001fed35 = 0x93;
    *(uint8_t*)0x7fff001fed34 = 0x2b;
    *(uint8_t*)0x7fff001fed33 = 0xc3;
    *(uint8_t*)0x7fff001fed32 = 0xbc;
    *(uint8_t*)0x7fff001fed31 = 0x6e;
    *(uint64_t*)0x7fff001fed30 = v4332;

    // 0x18083463e: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t342;
    *(uint8_t*)0x7fff001fee1e = t343;
    *(uint8_t*)0x7fff001fee1d = t344;
    *(uint8_t*)0x7fff001fee1c = t345;
    *(uint8_t*)0x7fff001fee1b = t346;
    *(uint8_t*)0x7fff001fee1a = t347;
    *(uint8_t*)0x7fff001fee19 = t348;
    *(uint64_t*)0x7fff001fee18 = v4572;

    // 0x180834651: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3950;

    // 0x180834669: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x6a;
    *(uint8_t*)0x7fff001fed2e = 0x6;
    *(uint8_t*)0x7fff001fed2d = 0x85;
    *(uint8_t*)0x7fff001fed2c = 0x89;
    *(uint8_t*)0x7fff001fed2b = 0x63;
    *(uint8_t*)0x7fff001fed2a = 0x9a;
    *(uint8_t*)0x7fff001fed29 = 0xb1;
    *(uint64_t*)0x7fff001fed28 = v4630;

    // 0x18083467b: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t349;
    *(uint8_t*)0x7fff001fee26 = t350;
    *(uint8_t*)0x7fff001fee25 = t351;
    *(uint8_t*)0x7fff001fee24 = t352;
    *(uint8_t*)0x7fff001fee23 = t353;
    *(uint8_t*)0x7fff001fee22 = t354;
    *(uint8_t*)0x7fff001fee21 = t355;
    *(uint64_t*)0x7fff001fee20 = v4659;

    // 0x18083468f: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v4692;

    // 0x1808346ab: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x4c;
    *(uint8_t*)0x7fff001fed82 = 0x10;
    *(uint8_t*)0x7fff001fed81 = 0x9e;
    *(uint64_t*)0x7fff001fed80 = v4735;

    // 0x1808346b2: lea esi, [r12 + 0x10]
    *(bytes<0>*)<sym> = t356;

    // 0x1808346b7: and esi, 0x1fffffff
    *(bytes<0>*)<sym> = t357;

    // 0x1808346c7: cmp esi, 0x10
    *(bytes<0>*)<sym> = t358;

    // 0x1808346ce: add ecx, r8d
    *(bytes<0>*)<sym> = t359;

    // 0x1808346e5: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = t360;

    // 0x180834701: movzx ecx, r8b
    *(bytes<0>*)<sym> = t361;
    *(bytes<0>*)<sym> = t362;

    // 0x18083470c: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = t363;
    *(uint8_t*)0x7fff001fed3e = t364;
    *(uint8_t*)0x7fff001fed3d = t365;
    *(uint8_t*)0x7fff001fed3c = t366;
    *(uint8_t*)0x7fff001fed3b = t367;
    *(uint8_t*)0x7fff001fed3a = t368;
    *(uint8_t*)0x7fff001fed39 = t369;
    *(uint64_t*)0x7fff001fed38 = v4867;

    // 0x180834721: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3294;

    // 0x180834733: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4924;

    // 0x18083473d: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4943;

    // 0x180834744: mov qword ptr [rdi + rdx], rax
    *(uint8_t*)0x30f = 0x0;
    *(uint8_t*)0x30e = 0x0;
    *(uint8_t*)0x30d = 0x0;
    *(uint8_t*)0x30c = 0x0;
    *(uint8_t*)0x30b = 0x0;
    *(uint8_t*)0x30a = 0x0;
    *(uint8_t*)0x309 = 0x0;
    *(uint64_t*)0x308 = v4649;

    // 0x180834838: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0xe7;
    *(uint8_t*)0x7fff001fed46 = 0x8;
    *(uint8_t*)0x7fff001fed45 = 0xbf;
    *(uint8_t*)0x7fff001fed44 = 0xbd;
    *(uint8_t*)0x7fff001fed43 = 0xf5;
    *(uint8_t*)0x7fff001fed42 = 0x5;
    *(uint8_t*)0x7fff001fed41 = 0x17;
    *(uint64_t*)0x7fff001fed40 = v5246;

    // 0x180834892: cmp r12, rax
    *(bytes<0>*)<sym> = 0xd8432069b03866d9;

    // 0x1808348a3: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5366;

    // 0x1808348c9: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x8d;
    *(uint8_t*)0x7fff001fedde = 0xae;
    *(uint8_t*)0x7fff001feddd = 0xee;
    *(uint8_t*)0x7fff001feddc = 0xc2;
    *(uint8_t*)0x7fff001feddb = 0xe8;
    *(uint8_t*)0x7fff001fedda = 0x3d;
    *(uint8_t*)0x7fff001fedd9 = 0xcb;
    *(uint64_t*)0x7fff001fedd8 = v4690;

    // 0x180834950: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0xb1;
    *(uint8_t*)0x7fff001fed4e = 0xf7;
    *(uint8_t*)0x7fff001fed4d = 0x61;
    *(uint8_t*)0x7fff001fed4c = 0xcc;
    *(uint8_t*)0x7fff001fed4b = 0x9a;
    *(uint8_t*)0x7fff001fed4a = 0xac;
    *(uint8_t*)0x7fff001fed49 = 0x5c;
    *(uint64_t*)0x7fff001fed48 = v5571;

    // 0x18083496e: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = 0xcc;
    *(uint8_t*)0x7fff001fed56 = 0x72;
    *(uint8_t*)0x7fff001fed55 = 0xee;
    *(uint8_t*)0x7fff001fed54 = 0x1e;
    *(uint8_t*)0x7fff001fed53 = 0x38;
    *(uint8_t*)0x7fff001fed52 = 0x8a;
    *(uint8_t*)0x7fff001fed51 = 0x67;
    *(uint64_t*)0x7fff001fed50 = v5611;

    // 0x180834992: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5654;

    // 0x1808349e6: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x18;
    *(uint8_t*)0x7fff001fed66 = 0xbd;
    *(uint8_t*)0x7fff001fed65 = 0x13;
    *(uint8_t*)0x7fff001fed64 = 0x6d;
    *(uint8_t*)0x7fff001fed63 = 0xe;
    *(uint8_t*)0x7fff001fed62 = 0x27;
    *(uint8_t*)0x7fff001fed61 = 0xf9;
    *(uint64_t*)0x7fff001fed60 = v5753;

    // 0x1808349fe: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5777;

    // 0x180834a34: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x94;
    *(uint8_t*)0x7fff001fed5e = 0xb7;
    *(uint8_t*)0x7fff001fed5d = 0xf7;
    *(uint8_t*)0x7fff001fed5c = 0x7c;
    *(uint8_t*)0x7fff001fed5b = 0xcd;
    *(uint8_t*)0x7fff001fed5a = 0x9a;
    *(uint8_t*)0x7fff001fed59 = 0xfb;
    *(uint64_t*)0x7fff001fed58 = v5852;

    // 0x180834acf: mov byte ptr [rbp - 2], cl
    *(uint8_t*)0x7fff001fee2e = 0x2;

    // 0x180834aee: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v5910;

    // 0x180834af5: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6092;

    // 0x180834afd: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v6105;

    // 0x180834b11: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x86f9e418d151cfd2;

    // 0x180834b56: mov dword ptr [r15 + rcx], ebx
    *(uint8_t*)0x2d3 = 0x3f;
    *(uint8_t*)0x2d2 = 0x80;
    *(uint8_t*)0x2d1 = 0x0;
    *(uint8_t*)0x2d0 = 0x0;
    *(uint32_t*)0x2d0 = 0x3f800000;

    // 0x180834b73: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x1352935e286b3600;

    // 0x180834bc2: movups xmmword ptr [rcx + rdx], xmm1
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint8_t*)0x7fff001fedb8 = 0x0;
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint128_t*)0x7fff001fedb0 = 0x0;

    // 0x180834bda: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xa73e425c8de50ad3;

    // 0x180834c18: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6407;

    // 0x180834d21: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6726;

    // 0x180834d72: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x71db0b7e9f57a1f8;

    // 0x180834ded: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6846;

    // 0x180834df8: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x18;
    *(uint8_t*)0x7fff001fee06 = 0x5a;
    *(uint8_t*)0x7fff001fee05 = 0xfd;
    *(uint8_t*)0x7fff001fee04 = 0x9d;
    *(uint8_t*)0x7fff001fee03 = 0xe4;
    *(uint8_t*)0x7fff001fee02 = 0xdb;
    *(uint8_t*)0x7fff001fee01 = 0x2a;
    *(uint64_t*)0x7fff001fee00 = v6995;

    // 0x180834e00: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7014;

    // 0x180834e7d: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t370;
    *(uint8_t*)0x7fff001fedce = t371;
    *(uint8_t*)0x7fff001fedcd = t372;
    *(uint8_t*)0x7fff001fedcc = t373;
    *(uint8_t*)0x7fff001fedcb = t374;
    *(uint8_t*)0x7fff001fedca = t375;
    *(uint8_t*)0x7fff001fedc9 = t376;
    *(uint64_t*)0x7fff001fedc8 = v7193;

    // 0x180835011: mov qword ptr [r15], r14
    *(uint8_t*)0x7fff001fee47 = 0x18;
    *(uint8_t*)0x7fff001fee46 = 0x5a;
    *(uint8_t*)0x7fff001fee45 = 0xfd;
    *(uint8_t*)0x7fff001fee44 = 0x9d;
    *(uint8_t*)0x7fff001fee43 = 0xe4;
    *(uint8_t*)0x7fff001fee42 = 0xdb;
    *(uint8_t*)0x7fff001fee41 = 0x2a;
    *(uint64_t*)0x7fff001fee40 = v7645;

    // 0x180835014: mov qword ptr [r15 + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t377;
    *(uint8_t*)0x7fff001fee7e = t378;
    *(uint8_t*)0x7fff001fee7d = t379;
    *(uint8_t*)0x7fff001fee7c = t380;
    *(uint8_t*)0x7fff001fee7b = t381;
    *(uint8_t*)0x7fff001fee7a = t382;
    *(uint8_t*)0x7fff001fee79 = t383;
    *(uint64_t*)0x7fff001fee78 = v7080;

    // 0x18083501c: mov qword ptr [r15 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t384;
    *(uint8_t*)0x7fff001feebe = t385;
    *(uint8_t*)0x7fff001feebd = t386;
    *(uint8_t*)0x7fff001feebc = t387;
    *(uint8_t*)0x7fff001feebb = t388;
    *(uint8_t*)0x7fff001feeba = t389;
    *(uint8_t*)0x7fff001feeb9 = t390;
    *(uint64_t*)0x7fff001feeb8 = v7669;

    // 0x180835020: mov qword ptr [r15 + 0x80], rdi
    *(uint8_t*)0x7fff001feec7 = t391;
    *(uint8_t*)0x7fff001feec6 = t392;
    *(uint8_t*)0x7fff001feec5 = t393;
    *(uint8_t*)0x7fff001feec4 = t394;
    *(uint8_t*)0x7fff001feec3 = t395;
    *(uint8_t*)0x7fff001feec2 = t396;
    *(uint8_t*)0x7fff001feec1 = t397;
    *(uint64_t*)0x7fff001feec0 = v7369;

    // 0x180835027: mov qword ptr [r15 + 0xb8], r8
    *(uint8_t*)0x7fff001feeff = t398;
    *(uint8_t*)0x7fff001feefe = t399;
    *(uint8_t*)0x7fff001feefd = t400;
    *(uint8_t*)0x7fff001feefc = t401;
    *(uint8_t*)0x7fff001feefb = t402;
    *(uint8_t*)0x7fff001feefa = t403;
    *(uint8_t*)0x7fff001feef9 = t404;
    *(uint64_t*)0x7fff001feef8 = v7522;

    // 0x18083502e: mov qword ptr [r15 + 0xc8], r12
    *(uint8_t*)0x7fff001fef0f = t405;
    *(uint8_t*)0x7fff001fef0e = t406;
    *(uint8_t*)0x7fff001fef0d = t407;
    *(uint8_t*)0x7fff001fef0c = t408;
    *(uint8_t*)0x7fff001fef0b = t409;
    *(uint8_t*)0x7fff001fef0a = t410;
    *(uint8_t*)0x7fff001fef09 = t411;
    *(uint64_t*)0x7fff001fef08 = v7514;

    // 0x180835035: mov qword ptr [r15 + 0x148], r9
    *(uint64_t*)0x7fff001fef88 = v7588;

    // 0x18083503c: mov qword ptr [r15 + 0x140], r11
    *(uint64_t*)0x7fff001fef80 = v7586;

    // 0x180835066: mov qword ptr [r15 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7775;

    // 0x180835095: mov qword ptr [r15 + 0x188], rcx
    *(uint64_t*)0x7fff001fefc8 = v7839;

    // 0x18083509c: mov qword ptr [r15 + 0x180], rdx
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v7831;

    // 0x180835110: mov qword ptr [r15 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v7969;

    // 0x1803f5b49: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x5b;
    *(uint64_t*)0x7fff001fee38 = 0x1803f5b4e;

    // 0x1803f5b56: call 0x1800e6bce
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x5b;
    *(uint64_t*)0x7fff001feff8 = 0x1803f5b5b;

    // 0x1800e6bce: push r15
    *(uint8_t*)0x7fff001feff7 = t412;
    *(uint8_t*)0x7fff001feff6 = t413;
    *(uint8_t*)0x7fff001feff5 = t414;
    *(uint8_t*)0x7fff001feff4 = t415;
    *(uint8_t*)0x7fff001feff3 = t416;
    *(uint8_t*)0x7fff001feff2 = t417;
    *(uint8_t*)0x7fff001feff1 = t418;
    *(uint64_t*)0x7fff001feff0 = v8240;

    // 0x1800e6bd0: push r14
    *(uint8_t*)0x7fff001fefef = t419;
    *(uint8_t*)0x7fff001fefee = t420;
    *(uint8_t*)0x7fff001fefed = t421;
    *(uint8_t*)0x7fff001fefec = t422;
    *(uint8_t*)0x7fff001fefeb = t423;
    *(uint8_t*)0x7fff001fefea = t424;
    *(uint8_t*)0x7fff001fefe9 = t425;
    *(uint64_t*)0x7fff001fefe8 = v8244;

    // 0x1800e6bd2: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v8254;

    // 0x1800e6bd4: push rsi
    *(uint8_t*)0x7fff001fefdf = t426;
    *(uint8_t*)0x7fff001fefde = t427;
    *(uint8_t*)0x7fff001fefdd = t428;
    *(uint8_t*)0x7fff001fefdc = t429;
    *(uint8_t*)0x7fff001fefdb = t430;
    *(uint8_t*)0x7fff001fefda = t431;
    *(uint8_t*)0x7fff001fefd9 = t432;
    *(uint64_t*)0x7fff001fefd8 = v8260;

    // 0x1800e6bd5: push rdi
    *(uint8_t*)0x7fff001fefd7 = t433;
    *(uint8_t*)0x7fff001fefd6 = t434;
    *(uint8_t*)0x7fff001fefd5 = t435;
    *(uint8_t*)0x7fff001fefd4 = t436;
    *(uint8_t*)0x7fff001fefd3 = t437;
    *(uint8_t*)0x7fff001fefd2 = t438;
    *(uint8_t*)0x7fff001fefd1 = t439;
    *(uint64_t*)0x7fff001fefd0 = v8218;

    // 0x1800e6bd6: push rbx
    *(uint8_t*)0x7fff001fefcf = t440;
    *(uint8_t*)0x7fff001fefce = t441;
    *(uint8_t*)0x7fff001fefcd = t442;
    *(uint8_t*)0x7fff001fefcc = t443;
    *(uint8_t*)0x7fff001fefcb = t444;
    *(uint8_t*)0x7fff001fefca = t445;
    *(uint8_t*)0x7fff001fefc9 = t446;
    *(uint64_t*)0x7fff001fefc8 = v8252;

    // 0x1800e6c3e: cmp r8, rdi
    *(bytes<0>*)<sym> = t447;

    // 0x1800e6c83: call r8
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0xe;
    *(uint8_t*)0x7fff001fef99 = 0x6c;
    *(uint64_t*)0x7fff001fef98 = 0x1800e6c86;

    // 0x18000570b: push rsi
    *(uint8_t*)0x7fff001fef97 = t448;
    *(uint8_t*)0x7fff001fef96 = t449;
    *(uint8_t*)0x7fff001fef95 = t450;
    *(uint8_t*)0x7fff001fef94 = t451;
    *(uint8_t*)0x7fff001fef93 = t452;
    *(uint8_t*)0x7fff001fef92 = t453;
    *(uint8_t*)0x7fff001fef91 = t454;
    *(uint64_t*)0x7fff001fef90 = v8382;

    // 0x18000570c: push rdi
    *(uint8_t*)0x7fff001fef8f = t455;
    *(uint8_t*)0x7fff001fef8e = t456;
    *(uint8_t*)0x7fff001fef8d = t457;
    *(uint8_t*)0x7fff001fef8c = t458;
    *(uint8_t*)0x7fff001fef8b = t459;
    *(uint8_t*)0x7fff001fef8a = t460;
    *(uint8_t*)0x7fff001fef89 = t461;
    *(uint64_t*)0x7fff001fef88 = v8480;

    // 0x180005736: test rdx, rdx
    *(bytes<0>*)<sym> = v8525;

    // 0x180005782: cmp rdx, r11
    *(bytes<0>*)<sym> = t462;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001fef97 = t412;
    *(uint8_t*)0x7fff001fef96 = t413;
    *(uint8_t*)0x7fff001fef95 = t414;
    *(uint8_t*)0x7fff001fef94 = t415;
    *(uint8_t*)0x7fff001fef93 = t416;
    *(uint8_t*)0x7fff001fef92 = t417;
    *(uint8_t*)0x7fff001fef91 = t418;
    *(uint64_t*)0x7fff001fef90 = v8240;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fef8f = t463;
    *(uint8_t*)0x7fff001fef8e = t464;
    *(uint8_t*)0x7fff001fef8d = t465;
    *(uint8_t*)0x7fff001fef8c = t466;
    *(uint8_t*)0x7fff001fef8b = t467;
    *(uint8_t*)0x7fff001fef8a = t468;
    *(uint8_t*)0x7fff001fef89 = t469;
    *(uint64_t*)0x7fff001fef88 = v8376;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fef87 = t470;
    *(uint8_t*)0x7fff001fef86 = t471;
    *(uint8_t*)0x7fff001fef85 = t472;
    *(uint8_t*)0x7fff001fef84 = t473;
    *(uint8_t*)0x7fff001fef83 = t474;
    *(uint8_t*)0x7fff001fef82 = t475;
    *(uint8_t*)0x7fff001fef81 = t476;
    *(uint64_t*)0x7fff001fef80 = v8428;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fef7f = t477;
    *(uint8_t*)0x7fff001fef7e = t478;
    *(uint8_t*)0x7fff001fef7d = t479;
    *(uint8_t*)0x7fff001fef7c = t480;
    *(uint8_t*)0x7fff001fef7b = t481;
    *(uint8_t*)0x7fff001fef7a = t482;
    *(uint8_t*)0x7fff001fef79 = t483;
    *(uint64_t*)0x7fff001fef78 = v8707;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fef77 = t484;
    *(uint8_t*)0x7fff001fef76 = t485;
    *(uint8_t*)0x7fff001fef75 = t486;
    *(uint8_t*)0x7fff001fef74 = t487;
    *(uint8_t*)0x7fff001fef73 = t488;
    *(uint8_t*)0x7fff001fef72 = t489;
    *(uint8_t*)0x7fff001fef71 = t490;
    *(uint64_t*)0x7fff001fef70 = v8704;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fef6f = t491;
    *(uint8_t*)0x7fff001fef6e = t492;
    *(uint8_t*)0x7fff001fef6d = t493;
    *(uint8_t*)0x7fff001fef6c = t494;
    *(uint8_t*)0x7fff001fef6b = t495;
    *(uint8_t*)0x7fff001fef6a = t496;
    *(uint8_t*)0x7fff001fef69 = t497;
    *(uint64_t*)0x7fff001fef68 = v8378;

    // 0x180185b75: call r9
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x1;
    *(uint8_t*)0x7fff001fef3b = 0x80;
    *(uint8_t*)0x7fff001fef3a = 0x18;
    *(uint8_t*)0x7fff001fef39 = 0x5b;
    *(uint64_t*)0x7fff001fef38 = 0x180185b78;

    // 0x18000fb76: push rsi
    *(uint8_t*)0x7fff001fef37 = t498;
    *(uint8_t*)0x7fff001fef36 = t499;
    *(uint8_t*)0x7fff001fef35 = t500;
    *(uint8_t*)0x7fff001fef34 = t501;
    *(uint8_t*)0x7fff001fef33 = t502;
    *(uint8_t*)0x7fff001fef32 = t503;
    *(uint8_t*)0x7fff001fef31 = t504;
    *(uint64_t*)0x7fff001fef30 = v8791;

    // 0x18000fb77: push rdi
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v8862;

    // 0x18000fb78: push rbx
    *(uint8_t*)0x7fff001fef27 = t505;
    *(uint8_t*)0x7fff001fef26 = t506;
    *(uint8_t*)0x7fff001fef25 = t507;
    *(uint8_t*)0x7fff001fef24 = t508;
    *(uint8_t*)0x7fff001fef23 = t509;
    *(uint8_t*)0x7fff001fef22 = t510;
    *(uint8_t*)0x7fff001fef21 = t511;
    *(uint64_t*)0x7fff001fef20 = v8793;

    // 0x18000fbff: test r8, rcx
    *(bytes<0>*)<sym> = t512;
```
