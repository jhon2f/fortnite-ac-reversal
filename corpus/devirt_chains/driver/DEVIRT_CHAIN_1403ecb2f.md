# Devirtualized pseudocode — chain driver_1403ecb2f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ecb2f` |
| seed | `0x2847c681057efd41` |
| insns_emulated | `3483` |
| expected_insns | `877` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x13e0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 841 |
| raw mem_writes | 6139 |
| stmts after lifting | 1976 |
| constant-only writes before fold | 1016 |
| constant-only writes after fold  | 1016 |
| byte-stores coalesced | 101 |
| stmts killed by DCE | 477 |
| CSE duplicate RHS avoided | 52 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.55 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x600000000400
   rdx = 0x2
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x13e2
```

## CSE common sub-expressions

```
    t1 = (v3045 ^ v3043)
    t2 = (v3047 * v3043)
    t3 = (v3058 >> 0x3c)
    t4 = (v3067 >> 0x20)
    t5 = (v3069 >> (zext<64>(extract<7:0>(v3060)) & 0x3f))
    t6 = (v3076 ^ v3054)
    t7 = (v3106 * v3043)
    t8 = (v3119 ^ v3117)
    t9 = (v3121 * v3117)
   t10 = (v3132 >> 0x3c)
   t11 = (v3141 >> 0x20)
   t12 = (v3143 >> (zext<64>(extract<7:0>(v3134)) & 0x3f))
   t13 = (v3150 ^ v3128)
   t14 = (v3157 * v3117)
   t15 = (v3164 ^ v3113)
   t16 = (v3175 ^ v3168)
   t17 = (v3186 ^ v3184)
   t18 = (v3201 * v3184)
   t19 = (v3212 >> 0x3c)
   t20 = (v3221 >> 0x20)
   t21 = (v3223 >> (zext<64>(extract<7:0>(v3214)) & 0x3f))
   t22 = (v3230 ^ v3208)
   t23 = (v3237 * v3184)
   t24 = (v3244 ^ v3113)
   t25 = (v3266 ^ v3248)
   t26 = (v3367 + v2055)
   t27 = (v3268 | v3177)
   t28 = concat(0x0, ((v3405 == 1) ? 0x1 : 0x0))
   t29 = (v3188 ^ v3409)
   t30 = (v3411 * v3409)
   t31 = (v3422 >> 0x3c)
   t32 = (v3431 >> 0x20)
   t33 = (v3433 >> (zext<64>(extract<7:0>(v3424)) & 0x3f))
   t34 = (v3440 ^ v3418)
   t35 = (v3447 * v3409)
   t36 = (v3454 ^ v3113)
   t37 = concat(0x0, ((v3473 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v3479)
   t39 = (v3498 * v3480)
   t40 = (v3500 + v2390)
   t41 = zext<?>(v3629)
   t42 = zext<?>(v3779)
   t43 = zext<?>(v3792)
   t44 = (v3966 - v3645)
   t45 = (v3989 + v3645)
   t46 = (v3377 - v4122)
   t47 = (v4142 - v4166)
   t48 = (v4158 + v4166)
   t49 = (v4367 ^ v4363)
   t50 = (v4369 * v4363)
   t51 = (v4380 >> 0x3c)
   t52 = (v4389 >> 0x20)
   t53 = (v4391 >> (zext<64>(extract<7:0>(v4382)) & 0x3f))
   t54 = (v4398 ^ v4376)
   t55 = (v4405 * v4363)
   t56 = (v4412 ^ v3113)
   t57 = (v4425 ^ v4423)
   t58 = (v4429 * v4423)
   t59 = (v4440 >> 0x3c)
   t60 = (v4449 >> 0x20)
   t61 = (v4451 >> (zext<64>(extract<7:0>(v4442)) & 0x3f))
   t62 = (v4465 + v4416)
   t63 = (v4458 ^ v4436)
   t64 = (v4475 * v4423)
   t65 = (v4488 ^ v4486)
   t66 = (v4490 * v4486)
   t67 = (v4501 >> 0x3c)
   t68 = (v4510 >> 0x20)
   t69 = (v4512 >> (zext<64>(extract<7:0>(v4503)) & 0x3f))
   t70 = (v4519 ^ v4497)
   t71 = (v4526 * v4486)
   t72 = (v4482 ^ v4533)
   t73 = (v4544 ^ v4537)
   t74 = (v4555 ^ v4553)
   t75 = (v4557 * v4553)
   t76 = (v4568 >> 0x3c)
   t77 = (v4577 >> 0x20)
   t78 = (v4579 >> (zext<64>(extract<7:0>(v4570)) & 0x3f))
   t79 = (v4586 ^ v4564)
   t80 = (v4593 * v4553)
   t81 = (v4600 ^ v4533)
   t82 = (v4613 ^ v4611)
   t83 = (v4615 * v4611)
   t84 = (v4626 >> 0x3c)
   t85 = (v4635 >> 0x20)
   t86 = (v4637 >> (zext<64>(extract<7:0>(v4628)) & 0x3f))
   t87 = (v4651 ^ v4604)
   t88 = (v4653 | v4546)
   t89 = (v4644 ^ v4622)
   t90 = (v4667 * v4611)
   t91 = (v4674 ^ v4533)
   t92 = (v4685 ^ v4678)
   t93 = (v4467 * v3480)
   t94 = (v4718 - v4694)
   t95 = (v4687 | v4660)
   t96 = concat(0x0, ((v4737 == 1) ? 0x1 : 0x0))
   t97 = zext<?>(v4743)
   t98 = (v4766 ^ v4764)
   t99 = (v4768 * v4764)
  t100 = (v4779 >> 0x3c)
  t101 = (v4788 >> 0x20)
  t102 = (v4790 >> (zext<64>(extract<7:0>(v4781)) & 0x3f))
  t103 = (v4797 ^ v4775)
  t104 = (v4804 * v4764)
  t105 = (v4811 ^ v4533)
  t106 = (v4728 + v4694)
  t107 = (v4841 - v4833)
  t108 = (v4851 + v4843)
  t109 = (v4853 * v4751)
  t110 = (v4903 + v4833)
  t111 = (v5075 - v4915)
  t112 = (v5285 - v5085)
  t113 = (v5287 - v5104)
  t114 = (v5325 + v5306)
  t115 = (v5537 + v5085)
  t116 = (v5547 - v5539)
  t117 = concat(v3663, v3664, v3665, v3666, v3815, v3816, v3817, v3818)
  t118 = concat(extract<63:8>(v5104), 0x0)
  t119 = (v5757 - v5085)
  t120 = (v5759 - v5104)
  t121 = (v5791 + v5783)
  t122 = (v5539 + v3536)
  t123 = (v5817 + v5809)
  t124 = (v5850 * v5852)
  t125 = (v5852 - v5858)
  t126 = (v5870 * v5860)
  t127 = (v5858 + v5872)
  t128 = (v5585 - v5876)
  t129 = (v5872 + v5892)
  t130 = (v5860 - v5896)
  t131 = (v5914 - v5912)
  t132 = (v5924 + v5916)
  t133 = (v5948 - v5940)
  t134 = (v5750 - v5940)
  t135 = (v5991 + v5983)
  t136 = (v5904 * v6025)
  t137 = (v6031 - v5876)
  t138 = (v6033 - v6027)
  t139 = (v6041 - v5892)
  t140 = (v5854 - v5876)
  t141 = (v6057 - v6027)
  t142 = (v6065 - v5892)
  t143 = (v5892 + v5876)
  t144 = (v6081 + v6027)
  t145 = (v6073 - v6106)
  t146 = (v6089 + v6106)
  t147 = (v6175 - v6168)
  t148 = (v6177 + v6185)
  t149 = (v6195 * v5868)
  t150 = (v6210 - v6197)
  t151 = (v6226 + v6218)
  t152 = (v6269 - v6197)
  t153 = (v6197 + v6265)
  t154 = (v6271 - v6265)
  t155 = (v6187 - v6279)
  t156 = (v6297 * v6025)
  t157 = (v6281 - v6299)
  t158 = (v6289 - v6299)
  t159 = (v6279 + v6321)
  t160 = (v6329 + v6299)
  t161 = (v6311 - v6345)
  t162 = (v6337 + v6345)
  t163 = (v6420 - v6422)
  t164 = (v6457 - v6168)
  t165 = (v6467 - v6168)
  t166 = (v6459 + v6477)
  t167 = (v6487 * v5868)
  t168 = (v6469 - v6489)
  t169 = (v6493 + v6477)
  t170 = (v6255 - v6489)
  t171 = (v6489 + v6509)
  t172 = (v6513 - v6509)
  t173 = (v6479 - v6521)
  t174 = (v6321 + v6521)
  t175 = (v6553 * v6025)
  t176 = (v6529 - v6555)
  t177 = (v6537 - v6555)
  t178 = (v6545 + v6555)
  t179 = (v6567 - v6583)
  t180 = (v6575 + v6583)
  t181 = zext<?>(v6686)
  t182 = (v6694 * v6696)
  t183 = (v6696 - v6682)
  t184 = zext<?>(v6710)
  t185 = (v6711 * v6702)
  t186 = (v6718 + v6682)
  t187 = (v6666 - v6722)
  t188 = (v6738 + v6730)
  t189 = (v6748 * v5868)
  t190 = (v6754 * v6654)
  t191 = (v6760 - v6756)
  t192 = (v6776 | v6025)
  t193 = (v6654 - v6756)
  t194 = (v6789 - v6772)
  t195 = (v6797 * v6782)
  t196 = (v6809 - v6756)
  t197 = (v6819 - v3006)
  t198 = (v6827 - v6772)
  t199 = (v6835 - v6805)
  t200 = (v6843 + v6851)
  t201 = (v6756 + v3312)
  t202 = (v6861 + v6772)
  t203 = (v6869 + v6805)
  t204 = (v6412 - v6910)
  t205 = (v6698 - v6722)
  t206 = (v6943 - v6778)
  t207 = (v6778 + v6722)
  t208 = (v5940 + v3536)
  t209 = (v7006 + v6998)
  t210 = (v7037 + v6750)
  t211 = (v6750 - v7047)
  t212 = (v7059 + v7051)
  t213 = (v7061 * v6025)
  t214 = (v7051 - v7069)
  t215 = (v7081 + v7073)
  t216 = (v7073 - v7091)
  t217 = (v7110 + v7102)
  t218 = (v7047 + v3517)
  t219 = (v7124 + v7069)
  t220 = (v7132 + v7091)
  t221 = (v7156 + v7148)
  t222 = (v7158 + v5831)
  t223 = extract<63:56>(v2048)
  t224 = extract<55:48>(v2048)
  t225 = extract<47:40>(v2048)
  t226 = extract<39:32>(v2048)
  t227 = extract<31:24>(v2048)
  t228 = extract<23:16>(v2048)
  t229 = extract<15:8>(v2048)
  t230 = extract<63:56>(v2050)
  t231 = extract<55:48>(v2050)
  t232 = extract<47:40>(v2050)
  t233 = extract<39:32>(v2050)
  t234 = extract<31:24>(v2050)
  t235 = extract<23:16>(v2050)
  t236 = extract<15:8>(v2050)
  t237 = extract<63:56>(v2054)
  t238 = extract<55:48>(v2054)
  t239 = extract<47:40>(v2054)
  t240 = extract<39:32>(v2054)
  t241 = extract<31:24>(v2054)
  t242 = extract<23:16>(v2054)
  t243 = extract<15:8>(v2054)
  t244 = extract<63:56>(v2058)
  t245 = extract<55:48>(v2058)
  t246 = extract<47:40>(v2058)
  t247 = extract<39:32>(v2058)
  t248 = extract<31:24>(v2058)
  t249 = extract<23:16>(v2058)
  t250 = extract<15:8>(v2058)
  t251 = extract<63:56>(v2056)
  t252 = extract<55:48>(v2056)
  t253 = extract<47:40>(v2056)
  t254 = extract<39:32>(v2056)
  t255 = extract<31:24>(v2056)
  t256 = extract<23:16>(v2056)
  t257 = extract<15:8>(v2056)
  t258 = extract<63:56>(v2051)
  t259 = extract<55:48>(v2051)
  t260 = extract<47:40>(v2051)
  t261 = extract<39:32>(v2051)
  t262 = extract<31:24>(v2051)
  t263 = extract<23:16>(v2051)
  t264 = extract<15:8>(v2051)
  t265 = extract<63:56>(v2053)
  t266 = extract<55:48>(v2053)
  t267 = extract<47:40>(v2053)
  t268 = extract<39:32>(v2053)
  t269 = extract<31:24>(v2053)
  t270 = extract<23:16>(v2053)
  t271 = extract<15:8>(v2053)
  t272 = extract<63:56>(v2055)
  t273 = extract<55:48>(v2055)
  t274 = extract<47:40>(v2055)
  t275 = extract<39:32>(v2055)
  t276 = extract<31:24>(v2055)
  t277 = extract<23:16>(v2055)
  t278 = extract<15:8>(v2055)
  t279 = extract<63:56>(v2057)
  t280 = extract<55:48>(v2057)
  t281 = extract<47:40>(v2057)
  t282 = extract<39:32>(v2057)
  t283 = extract<31:24>(v2057)
  t284 = extract<23:16>(v2057)
  t285 = extract<15:8>(v2057)
  t286 = extract<63:56>(v2403)
  t287 = extract<55:48>(v2403)
  t288 = extract<47:40>(v2403)
  t289 = extract<39:32>(v2403)
  t290 = extract<31:24>(v2403)
  t291 = extract<23:16>(v2403)
  t292 = extract<15:8>(v2403)
  t293 = extract<63:56>(v2059)
  t294 = extract<55:48>(v2059)
  t295 = extract<47:40>(v2059)
  t296 = extract<39:32>(v2059)
  t297 = extract<31:24>(v2059)
  t298 = extract<23:16>(v2059)
  t299 = extract<15:8>(v2059)
  t300 = extract<63:56>(v2049)
  t301 = extract<55:48>(v2049)
  t302 = extract<47:40>(v2049)
  t303 = extract<39:32>(v2049)
  t304 = extract<31:24>(v2049)
  t305 = extract<23:16>(v2049)
  t306 = extract<15:8>(v2049)
  t307 = extract<63:56>(v2794)
  t308 = extract<55:48>(v2794)
  t309 = extract<47:40>(v2794)
  t310 = extract<39:32>(v2794)
  t311 = extract<31:24>(v2794)
  t312 = extract<23:16>(v2794)
  t313 = extract<15:8>(v2794)
  t314 = extract<63:56>(v3113)
  t315 = extract<55:48>(v3113)
  t316 = extract<47:40>(v3113)
  t317 = extract<39:32>(v3113)
  t318 = extract<31:24>(v3113)
  t319 = extract<23:16>(v3113)
  t320 = extract<15:8>(v3113)
  t321 = (v3458 - v3465)
  t322 = (extract<31:0>(v3477) & extract<31:0>(v3407))
  t323 = extract<63:56>(v3480)
  t324 = extract<55:48>(v3480)
  t325 = extract<47:40>(v3480)
  t326 = extract<39:32>(v3480)
  t327 = extract<31:24>(v3479)
  t328 = extract<23:16>(v3479)
  t329 = extract<15:8>(v3479)
  t330 = extract<63:56>(v3517)
  t331 = extract<55:48>(v3517)
  t332 = extract<47:40>(v3517)
  t333 = extract<39:32>(v3517)
  t334 = extract<31:24>(v3517)
  t335 = extract<23:16>(v3517)
  t336 = extract<15:8>(v3517)
  t337 = extract<63:56>(v3549)
  t338 = extract<55:48>(v3549)
  t339 = extract<47:40>(v3549)
  t340 = extract<39:32>(v3549)
  t341 = extract<31:24>(v3549)
  t342 = extract<23:16>(v3549)
  t343 = extract<15:8>(v3549)
  t344 = extract<63:56>(v3562)
  t345 = extract<55:48>(v3562)
  t346 = extract<47:40>(v3562)
  t347 = extract<39:32>(v3562)
  t348 = extract<31:24>(v3562)
  t349 = extract<23:16>(v3562)
  t350 = extract<15:8>(v3562)
  t351 = extract<63:56>(v3588)
  t352 = extract<55:48>(v3588)
  t353 = extract<47:40>(v3588)
  t354 = extract<39:32>(v3588)
  t355 = extract<31:24>(v3588)
  t356 = extract<23:16>(v3588)
  t357 = extract<15:8>(v3588)
  t358 = extract<63:56>(v3601)
  t359 = extract<55:48>(v3601)
  t360 = extract<47:40>(v3601)
  t361 = extract<39:32>(v3601)
  t362 = extract<31:24>(v3601)
  t363 = extract<23:16>(v3601)
  t364 = extract<15:8>(v3601)
  t365 = extract<31:0>(v2057)
  t366 = extract<63:56>(v3632)
  t367 = extract<55:48>(v3632)
  t368 = extract<47:40>(v3632)
  t369 = extract<39:32>(v3632)
  t370 = extract<31:24>(v3632)
  t371 = extract<23:16>(v3632)
  t372 = extract<15:8>(v3632)
  t373 = extract<63:56>(v3647)
  t374 = extract<55:48>(v3647)
  t375 = extract<47:40>(v3647)
  t376 = extract<39:32>(v3647)
  t377 = extract<31:24>(v3647)
  t378 = extract<23:16>(v3647)
  t379 = extract<15:8>(v3647)
  t380 = (v3629 - extract<31:0>(v3627))
  t381 = (v3779 + extract<31:0>(v3627))
  t382 = extract<63:56>(v3627)
  t383 = extract<55:48>(v3627)
  t384 = extract<47:40>(v3627)
  t385 = extract<39:32>(v3627)
  t386 = extract<31:24>(v3627)
  t387 = extract<23:16>(v3627)
  t388 = extract<15:8>(v3627)
  t389 = extract<31:24>(v3792)
  t390 = extract<23:16>(v3792)
  t391 = extract<15:8>(v3792)
  t392 = extract<63:56>(v3645)
  t393 = extract<55:48>(v3645)
  t394 = extract<47:40>(v3645)
  t395 = extract<39:32>(v3645)
  t396 = extract<31:24>(v3645)
  t397 = extract<23:16>(v3645)
  t398 = extract<15:8>(v3645)
  t399 = extract<63:56>(v3993)
  t400 = extract<55:48>(v3993)
  t401 = extract<47:40>(v3993)
  t402 = extract<39:32>(v3993)
  t403 = extract<31:24>(v3993)
  t404 = extract<23:16>(v3993)
  t405 = extract<15:8>(v3993)
  t406 = (extract<31:0>(v4741) & 0x1)
  t407 = extract<63:56>(v4744)
  t408 = extract<55:48>(v4744)
  t409 = extract<47:40>(v4744)
  t410 = extract<39:32>(v4744)
  t411 = extract<31:24>(v4743)
  t412 = extract<23:16>(v4743)
  t413 = extract<15:8>(v4743)
  t414 = extract<63:56>(v4815)
  t415 = extract<55:48>(v4815)
  t416 = extract<47:40>(v4815)
  t417 = extract<39:32>(v4815)
  t418 = extract<31:24>(v4815)
  t419 = extract<23:16>(v4815)
  t420 = extract<15:8>(v4815)
  t421 = extract<63:56>(v5085)
  t422 = extract<55:48>(v5085)
  t423 = extract<47:40>(v5085)
  t424 = extract<39:32>(v5085)
  t425 = extract<31:24>(v5085)
  t426 = extract<23:16>(v5085)
  t427 = extract<15:8>(v5085)
  t428 = extract<63:56>(v5104)
  t429 = extract<55:48>(v5104)
  t430 = extract<47:40>(v5104)
  t431 = extract<39:32>(v5104)
  t432 = extract<31:24>(v5104)
  t433 = extract<23:16>(v5104)
  t434 = extract<15:8>(v5104)
  t435 = extract<63:56>(v5831)
  t436 = extract<55:48>(v5831)
  t437 = extract<47:40>(v5831)
  t438 = extract<39:32>(v5831)
  t439 = extract<31:24>(v5831)
  t440 = extract<23:16>(v5831)
  t441 = extract<15:8>(v5831)
  t442 = extract<63:56>(v6140)
  t443 = extract<55:48>(v6140)
  t444 = extract<47:40>(v6140)
  t445 = extract<39:32>(v6140)
  t446 = extract<31:24>(v6140)
  t447 = extract<23:16>(v6140)
  t448 = extract<15:8>(v6140)
  t449 = extract<63:56>(v6130)
  t450 = extract<55:48>(v6130)
  t451 = extract<47:40>(v6130)
  t452 = extract<39:32>(v6130)
  t453 = extract<31:24>(v6130)
  t454 = extract<23:16>(v6130)
  t455 = extract<15:8>(v6130)
  t456 = extract<63:56>(v6380)
  t457 = extract<55:48>(v6380)
  t458 = extract<47:40>(v6380)
  t459 = extract<39:32>(v6380)
  t460 = extract<31:24>(v6380)
  t461 = extract<23:16>(v6380)
  t462 = extract<15:8>(v6380)
  t463 = extract<63:56>(v6436)
  t464 = extract<55:48>(v6436)
  t465 = extract<47:40>(v6436)
  t466 = extract<39:32>(v6436)
  t467 = extract<31:24>(v6436)
  t468 = extract<23:16>(v6436)
  t469 = extract<15:8>(v6436)
  t470 = extract<63:56>(v6607)
  t471 = extract<55:48>(v6607)
  t472 = extract<47:40>(v6607)
  t473 = extract<39:32>(v6607)
  t474 = extract<31:24>(v6607)
  t475 = extract<23:16>(v6607)
  t476 = extract<15:8>(v6607)
  t477 = (0xae & v3479)
  t478 = (v6686 | v4743)
  t479 = extract<63:56>(v6889)
  t480 = extract<55:48>(v6889)
  t481 = extract<47:40>(v6889)
  t482 = extract<39:32>(v6889)
  t483 = extract<31:24>(v6889)
  t484 = extract<23:16>(v6889)
  t485 = extract<15:8>(v6889)
  t486 = extract<63:56>(v6924)
  t487 = extract<55:48>(v6924)
  t488 = extract<47:40>(v6924)
  t489 = extract<39:32>(v6924)
  t490 = extract<31:24>(v6924)
  t491 = extract<23:16>(v6924)
  t492 = extract<15:8>(v6924)
  t493 = extract<63:56>(v6971)
  t494 = extract<55:48>(v6971)
  t495 = extract<47:40>(v6971)
  t496 = extract<39:32>(v6971)
  t497 = extract<31:24>(v6971)
  t498 = extract<23:16>(v6971)
  t499 = extract<15:8>(v6971)
  t500 = extract<63:56>(v7016)
  t501 = extract<55:48>(v7016)
  t502 = extract<47:40>(v7016)
  t503 = extract<39:32>(v7016)
  t504 = extract<31:24>(v7016)
  t505 = extract<23:16>(v7016)
  t506 = extract<15:8>(v7016)
  t507 = extract<7:0>(v7234)
  t508 = (0x2 * extract<7:0>(v7234))
  t509 = (0x3 * extract<7:0>(v7234))
  t510 = (0x4 * extract<7:0>(v7234))
  t511 = (0x5 * extract<7:0>(v7234))
  t512 = (0x6 * extract<7:0>(v7234))
  t513 = (0x7 * extract<7:0>(v7234))
  t514 = (0x8 * extract<7:0>(v7234))
  t515 = (0x9 * extract<7:0>(v7234))
  t516 = (0xa * extract<7:0>(v7234))
  t517 = (0xb * extract<7:0>(v7234))
  t518 = (0xc * extract<7:0>(v7234))
  t519 = (0xd * extract<7:0>(v7234))
  t520 = (0xe * extract<7:0>(v7234))
  t521 = (0xf * extract<7:0>(v7234))
  t522 = (0x10 * extract<7:0>(v7234))
  t523 = (0x11 * extract<7:0>(v7234))
  t524 = (0x12 * extract<7:0>(v7234))
  t525 = (0x13 * extract<7:0>(v7234))
  t526 = (0x14 * extract<7:0>(v7234))
  t527 = (0x15 * extract<7:0>(v7234))
  t528 = (0x16 * extract<7:0>(v7234))
  t529 = (0x17 * extract<7:0>(v7234))
  t530 = (0x18 * extract<7:0>(v7234))
  t531 = (0x19 * extract<7:0>(v7234))
  t532 = (0x1a * extract<7:0>(v7234))
  t533 = (0x1b * extract<7:0>(v7234))
  t534 = (0x1c * extract<7:0>(v7234))
  t535 = (0x1d * extract<7:0>(v7234))
  t536 = (0x1e * extract<7:0>(v7234))
  t537 = (0x1f * extract<7:0>(v7234))
  t538 = (0x20 * extract<7:0>(v7234))
  t539 = (0x21 * extract<7:0>(v7234))
  t540 = (0x22 * extract<7:0>(v7234))
  t541 = (0x23 * extract<7:0>(v7234))
  t542 = (0x24 * extract<7:0>(v7234))
  t543 = (0x25 * extract<7:0>(v7234))
  t544 = (0x26 * extract<7:0>(v7234))
  t545 = (0x27 * extract<7:0>(v7234))
  t546 = (0x28 * extract<7:0>(v7234))
  t547 = (0x29 * extract<7:0>(v7234))
  t548 = (0x2a * extract<7:0>(v7234))
  t549 = (0x2b * extract<7:0>(v7234))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14148cb6c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142598333: mov rbp, rsp
    rbp = v2770;

    // 0x14259833d: mov r13, r12
    r13 = v2673;

    // 0x142598340: mov r10, qword ptr [r12 + 0x88]
    r10 = v2058;

    // 0x142598348: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x142598350: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x142598388: mov rdi, rcx
    rdi = v2840;

    // 0x1425983ac: imul rax, rdi
    rax = v2874;

    // 0x1425983c2: mov rdi, rdx
    rdi = v2903;

    // 0x1425983ea: imul rdx, rdi
    rdx = v2957;

    // 0x142598418: mov r8, rcx
    r8 = v3006;

    // 0x14259842c: mov r11, r10
    r11 = v2794;

    // 0x14259842f: xor r11, r9
    r11 = t1;

    // 0x142598432: imul r11, r9
    r11 = t2;

    // 0x142598436: mov rcx, r11
    rcx = v3054;

    // 0x142598439: shr rcx, 0x3c
    rcx = t3;

    // 0x14259843d: mov r14, r11
    r14 = v3054;

    // 0x142598440: shr r14, 0x20
    r14 = t4;

    // 0x142598444: shr r14, cl
    r14 = t5;

    // 0x142598454: mov rbx, rcx
    rbx = v3085;

    // 0x14259845e: xor r14, r11
    r14 = t6;

    // 0x142598461: imul r14, r9
    r14 = t7;

    // 0x14259846f: mov r9, r10
    r9 = v2794;

    // 0x142598472: xor r9, rax
    r9 = t8;

    // 0x142598475: imul r9, rax
    r9 = t9;

    // 0x142598479: mov rcx, r9
    rcx = v3128;

    // 0x14259847c: shr rcx, 0x3c
    rcx = t10;

    // 0x142598480: mov r11, r9
    r11 = v3128;

    // 0x142598483: shr r11, 0x20
    r11 = t11;

    // 0x142598487: shr r11, cl
    r11 = t12;

    // 0x14259848a: xor r11, r9
    r11 = t13;

    // 0x14259848d: imul r11, rax
    r11 = t14;

    // 0x142598491: xor r11, r14
    r11 = t15;

    // 0x14259849e: xor r12, r11
    r12 = t16;

    // 0x1425984ab: mov r9, r10
    r9 = v2794;

    // 0x1425984ae: mov rdi, r10
    rdi = v2794;

    // 0x1425984b5: xor r9, rax
    r9 = t17;

    // 0x1425984b8: imul r9, rax
    r9 = t18;

    // 0x1425984bc: mov rcx, r9
    rcx = v3208;

    // 0x1425984bf: shr rcx, 0x3c
    rcx = t19;

    // 0x1425984c3: mov r11, r9
    r11 = v3208;

    // 0x1425984c6: shr r11, 0x20
    r11 = t20;

    // 0x1425984ca: shr r11, cl
    r11 = t21;

    // 0x1425984cd: xor r11, r9
    r11 = t22;

    // 0x1425984d0: imul r11, rax
    r11 = t23;

    // 0x1425984d4: xor r11, r14
    r11 = t24;

    // 0x1425984e5: xor rcx, r11
    rcx = t25;

    // 0x1425984e8: mov rax, r15
    rax = v2796;

    // 0x1425984f2: imul rbx, qword ptr [rbp - 0x10]
    rbx = v3093;

    // 0x142598504: mov rdx, r15
    rdx = v2796;

    // 0x14259850a: mov r8, rax
    r8 = v3312;

    // 0x14259851e: mov r11, qword ptr [rbp - 0x58]
    r11 = v2798;

    // 0x142598536: mov r15, r9
    r15 = v3357;

    // 0x14259853c: mov rax, r13
    rax = v2792;

    // 0x14259853f: add r15, qword ptr [r13 + 0x100]
    r15 = t26;

    // 0x14259854c: or rcx, r12
    rcx = t27;

    // 0x14259854f: sete r13b
    r13 = t28;

    // 0x14259855d: xor rdi, r12
    rdi = t29;

    // 0x142598560: imul rdi, r12
    rdi = t30;

    // 0x142598564: mov rcx, rdi
    rcx = v3418;

    // 0x142598567: shr rcx, 0x3c
    rcx = t31;

    // 0x14259856b: mov r8, rdi
    r8 = v3418;

    // 0x14259856e: shr r8, 0x20
    r8 = t32;

    // 0x142598572: shr r8, cl
    r8 = t33;

    // 0x142598575: xor r8, rdi
    r8 = t34;

    // 0x142598578: imul r8, r12
    r8 = t35;

    // 0x14259857c: xor r8, r14
    r8 = t36;

    // 0x142598592: sete r8b
    r8 = t37;

    // 0x142598596: and r8d, r13d
    r8 = t38;

    // 0x1425985a7: imul rcx, r8
    rcx = t39;

    // 0x1425985ab: mov r14, rax
    r14 = v3375;

    // 0x1425985b2: add rcx, qword ptr [rax + 0xc0]
    rcx = t40;

    // 0x1425985c0: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x1425985ca: mov rcx, qword ptr [rax + 8]
    rcx = v2048;

    // 0x1425985d2: mov rcx, qword ptr [rax + 0x30]
    rcx = v2050;

    // 0x1425985e5: mov rcx, qword ptr [rax + 0x50]
    rcx = v2054;

    // 0x1425985f0: mov rcx, qword ptr [rax + 0xe8]
    rcx = v2051;

    // 0x1425985fe: mov rax, qword ptr [rax + 0xf0]
    rax = v2406;

    // 0x142598609: mov r12, qword ptr [r14 + 0xf8]
    r12 = v2053;

    // 0x142598610: mov ecx, dword ptr [r14 + 0x120]
    rcx = t41;

    // 0x142598617: mov r8, qword ptr [r14 + 0x150]
    r8 = v2403;

    // 0x142598625: mov r13, qword ptr [r14 + 0x158]
    r13 = v2059;

    // 0x14259862c: mov r8, qword ptr [r14 + 0x170]
    r8 = v2049;

    // 0x142598662: mov r14, r11
    r14 = v3335;

    // 0x142598675: mov rax, qword ptr [rbp - 0x10]
    rax = v2840;

    // 0x142598679: imul r10, rax
    r10 = v3703;

    // 0x14259867d: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2920;

    // 0x142598681: mov r8, rdi
    r8 = v3717;

    // 0x14259869a: mov r11, rdx
    r11 = v3310;

    // 0x1425986a0: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2903;

    // 0x1425986a4: imul rbx, rdx
    rbx = v3739;

    // 0x1425986ab: sub ecx, r12d
    rcx = t42;

    // 0x1425986ae: imul ecx, eax
    rcx = t42;

    // 0x1425986b1: add ecx, r12d
    rcx = t43;

    // 0x1425986d6: mov r8, rdi
    r8 = v3717;

    // 0x1425986e9: mov rbx, rsi
    rbx = v3842;

    // 0x1425986ec: imul rbx, rax
    rbx = v3850;

    // 0x142598710: imul r10, rdx
    r10 = v3883;

    // 0x142598739: add rcx, rsi
    rcx = v3946;

    // 0x14259873c: mov rsi, r12
    rsi = v3627;

    // 0x142598743: sub rsi, r13
    rsi = t44;

    // 0x142598746: mov r10, rdx
    r10 = v3765;

    // 0x142598749: imul rsi, rdx
    rsi = v3979;

    // 0x14259874d: add rsi, r13
    rsi = t45;

    // 0x14259876b: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2920;

    // 0x14259876f: mov rcx, rdi
    rcx = v4023;

    // 0x142598788: mov r13, rdx
    r13 = v3765;

    // 0x14259878e: imul rcx, rsi
    rcx = v4037;

    // 0x142598792: mov r10, r11
    r10 = v3755;

    // 0x1425987ac: mov r11, qword ptr [rbp - 0x40]
    r11 = v3337;

    // 0x1425987c0: mov r8, qword ptr [rbp - 0x10]
    r8 = v2840;

    // 0x1425987c4: imul rsi, r8
    rsi = v4112;

    // 0x1425987c8: sub r15, rsi
    r15 = t46;

    // 0x1425987d7: imul r15, rdx
    r15 = v4126;

    // 0x1425987db: sub r9, r15
    r9 = t47;

    // 0x1425987de: add r11, r15
    r11 = t48;

    // 0x1425987e1: mov rdx, rax
    rdx = v3912;

    // 0x1425987ef: add r11, r9
    r11 = v4178;

    // 0x1425987f2: mov r12, r11
    r12 = v4203;

    // 0x14259881f: imul rsi, r8
    rsi = v4241;

    // 0x142598823: mov r11, r8
    r11 = v4120;

    // 0x142598846: imul rcx, r13
    rcx = v4282;

    // 0x14259884a: mov rax, rdi
    rax = v4023;

    // 0x142598853: mov rdi, rax
    rdi = v4304;

    // 0x14259886d: add rsi, rax
    rsi = v4332;

    // 0x142598881: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2794;

    // 0x142598885: mov r8, rsi
    r8 = v4365;

    // 0x142598888: xor r8, rax
    r8 = t49;

    // 0x14259888b: imul r8, rax
    r8 = t50;

    // 0x14259888f: mov rcx, r8
    rcx = v4376;

    // 0x142598892: shr rcx, 0x3c
    rcx = t51;

    // 0x142598896: mov rdi, r8
    rdi = v4376;

    // 0x142598899: shr rdi, 0x20
    rdi = t52;

    // 0x14259889d: shr rdi, cl
    rdi = t53;

    // 0x1425988a0: xor rdi, r8
    rdi = t54;

    // 0x1425988a3: imul rdi, rax
    rdi = t55;

    // 0x1425988a7: xor rdi, qword ptr [rbp - 0x28]
    rdi = t56;

    // 0x1425988b5: mov r8, rsi
    r8 = v4365;

    // 0x1425988b8: mov r15, rsi
    r15 = v4365;

    // 0x1425988bb: xor r8, rdx
    r8 = t57;

    // 0x1425988be: imul r8, rdx
    r8 = t58;

    // 0x1425988c2: mov rcx, r8
    rcx = v4436;

    // 0x1425988c5: shr rcx, 0x3c
    rcx = t59;

    // 0x1425988c9: mov r9, r8
    r9 = v4436;

    // 0x1425988cc: shr r9, 0x20
    r9 = t60;

    // 0x1425988d0: shr r9, cl
    r9 = t61;

    // 0x1425988dd: add rax, rdi
    rax = t62;

    // 0x1425988e0: xor r9, r8
    r9 = t63;

    // 0x1425988e3: imul r9, rdx
    r9 = t64;

    // 0x1425988f1: mov r8, rsi
    r8 = v4365;

    // 0x1425988f4: xor r8, rdi
    r8 = t65;

    // 0x1425988f7: imul r8, rdi
    r8 = t66;

    // 0x1425988fb: mov rcx, r8
    rcx = v4497;

    // 0x1425988fe: shr rcx, 0x3c
    rcx = t67;

    // 0x142598902: mov rdx, r8
    rdx = v4497;

    // 0x142598905: shr rdx, 0x20
    rdx = t68;

    // 0x142598909: shr rdx, cl
    rdx = t69;

    // 0x14259890c: xor rdx, r8
    rdx = t70;

    // 0x14259890f: imul rdx, rdi
    rdx = t71;

    // 0x142598913: xor r9, rdx
    r9 = t72;

    // 0x142598920: xor rdi, r9
    rdi = t73;

    // 0x14259892d: mov r10, rsi
    r10 = v4365;

    // 0x142598930: xor r10, r8
    r10 = t74;

    // 0x142598933: imul r10, r8
    r10 = t75;

    // 0x142598937: mov rcx, r10
    rcx = v4564;

    // 0x14259893a: shr rcx, 0x3c
    rcx = t76;

    // 0x14259893e: mov r9, r10
    r9 = v4564;

    // 0x142598941: shr r9, 0x20
    r9 = t77;

    // 0x142598945: shr r9, cl
    r9 = t78;

    // 0x142598948: xor r9, r10
    r9 = t79;

    // 0x14259894b: imul r9, r8
    r9 = t80;

    // 0x14259894f: xor r9, rdx
    r9 = t81;

    // 0x14259895c: mov r10, rsi
    r10 = v4365;

    // 0x14259895f: xor r10, r8
    r10 = t82;

    // 0x142598962: imul r10, r8
    r10 = t83;

    // 0x142598966: mov rcx, r10
    rcx = v4622;

    // 0x142598969: shr rcx, 0x3c
    rcx = t84;

    // 0x14259896d: mov rbx, r10
    rbx = v4622;

    // 0x142598970: shr rbx, 0x20
    rbx = t85;

    // 0x142598974: shr rbx, cl
    rbx = t86;

    // 0x142598981: xor rcx, r9
    rcx = t87;

    // 0x142598984: or rcx, rdi
    rcx = t88;

    // 0x142598987: xor rbx, r10
    rbx = t89;

    // 0x14259898a: imul rbx, r8
    rbx = t90;

    // 0x14259898e: xor rbx, rdx
    rbx = t91;

    // 0x14259899b: xor rdi, rbx
    rdi = t92;

    // 0x14259899e: imul rax, qword ptr [rbp - 0x70]
    rax = t93;

    // 0x1425989b7: sub r9, rax
    r9 = t94;

    // 0x1425989ba: imul r9, rsi
    r9 = v4720;

    // 0x1425989be: or rdi, rcx
    rdi = t95;

    // 0x1425989c6: sete cl
    rcx = t96;

    // 0x1425989c9: and ecx, r11d
    rcx = t97;

    // 0x1425989cc: mov r10, rcx
    r10 = v4744;

    // 0x1425989dd: mov r8, r15
    r8 = v4427;

    // 0x1425989e0: xor r8, rdi
    r8 = t98;

    // 0x1425989e3: imul r8, rdi
    r8 = t99;

    // 0x1425989e7: mov rcx, r8
    rcx = v4775;

    // 0x1425989ea: shr rcx, 0x3c
    rcx = t100;

    // 0x1425989ee: mov rsi, r8
    rsi = v4775;

    // 0x1425989f1: shr rsi, 0x20
    rsi = t101;

    // 0x1425989f5: shr rsi, cl
    rsi = t102;

    // 0x1425989f8: xor rsi, r8
    rsi = t103;

    // 0x1425989fb: imul rsi, rdi
    rsi = t104;

    // 0x1425989ff: xor rsi, rdx
    rsi = t105;

    // 0x142598a06: add r9, rax
    r9 = t106;

    // 0x142598a09: mov rax, rsi
    rax = v4815;

    // 0x142598a0c: sub rax, r9
    rax = t107;

    // 0x142598a19: add rdi, rax
    rdi = t108;

    // 0x142598a26: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3614;

    // 0x142598a2a: mov r8, rsi
    r8 = v4863;

    // 0x142598a2d: xor r8, rdx
    r8 = v4861;

    // 0x142598a34: mov rcx, r8
    rcx = v4874;

    // 0x142598a3b: mov rax, r8
    rax = v4874;

    // 0x142598a45: imul rdi, r10
    rdi = t109;

    // 0x142598a49: add rdi, r9
    rdi = t110;

    // 0x142598a4c: mov r11, rdi
    r11 = v4907;

    // 0x142598a60: mov r9, rsi
    r9 = v4863;

    // 0x142598a63: xor r9, r8
    r9 = v4928;

    // 0x142598a6a: mov rcx, r9
    rcx = v4939;

    // 0x142598a71: mov rdx, r9
    rdx = v4939;

    // 0x142598a8f: mov r9, rsi
    r9 = v4863;

    // 0x142598a92: mov rdi, rsi
    rdi = v4863;

    // 0x142598a95: xor r9, r8
    r9 = v4986;

    // 0x142598a9c: mov rcx, r9
    rcx = v4999;

    // 0x142598aa3: mov r10, r9
    r10 = v4999;

    // 0x142598ad4: mov r9, r14
    r9 = v3691;

    // 0x142598ae4: sub r8, r11
    r8 = t111;

    // 0x142598ae7: mov r14, r11
    r14 = v4915;

    // 0x142598af1: imul r8, rsi
    r8 = v5077;

    // 0x142598af5: mov r11, r8
    r11 = v5100;

    // 0x142598b0b: mov r10, rdi
    r10 = v4990;

    // 0x142598b0e: xor r10, r8
    r10 = v5122;

    // 0x142598b15: mov rcx, r10
    rcx = v5133;

    // 0x142598b1c: mov rbx, r10
    rbx = v5133;

    // 0x142598b4b: mov r10, rsi
    r10 = v5196;

    // 0x142598b5c: mov r8, rdi
    r8 = v4990;

    // 0x142598b5f: xor r8, rdx
    r8 = v5216;

    // 0x142598b66: mov rcx, r8
    rcx = v5227;

    // 0x142598b6d: mov rsi, r8
    rsi = v5227;

    // 0x142598b85: mov rax, rsi
    rax = v5267;

    // 0x142598b88: sub rax, r14
    rax = t112;

    // 0x142598b92: sub rax, r11
    rax = t113;

    // 0x142598ba6: add r15, rax
    r15 = t114;

    // 0x142598bb3: mov r8, rdi
    r8 = v4990;

    // 0x142598bb6: mov rdx, rdi
    rdx = v4990;

    // 0x142598bb9: xor r8, rsi
    r8 = v5335;

    // 0x142598bc0: mov rcx, r8
    rcx = v5348;

    // 0x142598bc7: mov rdi, r8
    rdi = v5348;

    // 0x142598bdb: mov rax, rdx
    rax = v5339;

    // 0x142598bde: xor rax, rbx
    rax = v5377;

    // 0x142598be5: mov rcx, rax
    rcx = v5388;

    // 0x142598bec: mov r13, rax
    r13 = v5388;

    // 0x142598c1e: mov rsi, rdx
    rsi = v5339;

    // 0x142598c21: xor rsi, rax
    rsi = v5455;

    // 0x142598c28: mov rcx, rsi
    rcx = v5466;

    // 0x142598c2f: mov rbx, rsi
    rbx = v5466;

    // 0x142598c57: mov r10, qword ptr [rbp - 0xa8]
    r10 = v3912;

    // 0x142598c61: lea r13, [r11 + r15]
    r13 = v5104;

    // 0x142598c65: add r13, r14
    r13 = t115;

    // 0x142598c72: sub r9, r13
    r9 = t116;

    // 0x142598c90: mov rax, qword ptr [rbp - 0x30]
    rax = v4072;

    // 0x142598c94: mov r14, qword ptr [rcx + rax]
    r14 = t117;

    // 0x142598ca6: sete r11b
    r11 = t118;

    // 0x142598cb4: mov rsi, rdx
    rsi = v5339;

    // 0x142598cb7: xor rdx, rbx
    rdx = v5593;

    // 0x142598cbe: mov rcx, rdx
    rcx = v5604;

    // 0x142598cc5: mov rax, rdx
    rax = v5604;

    // 0x142598cd9: mov r12, qword ptr [rbp - 0xb8]
    r12 = v4344;

    // 0x142598ce4: and r11b, r10b
    r11 = t118;

    // 0x142598d13: xor rsi, rdx
    rsi = v5701;

    // 0x142598d1a: mov rcx, rsi
    rcx = v5710;

    // 0x142598d21: mov rax, rsi
    rax = v5710;

    // 0x142598d35: mov rcx, rax
    rcx = v5750;

    // 0x142598d38: sub rcx, qword ptr [rbp - 0x98]
    rcx = t119;

    // 0x142598d3f: sub rcx, qword ptr [rbp - 0xa0]
    rcx = t120;

    // 0x142598d46: sub rcx, r15
    rcx = v5767;

    // 0x142598d49: sub rcx, r9
    rcx = v5775;

    // 0x142598d56: add rdx, rcx
    rdx = t121;

    // 0x142598d59: add r13, qword ptr [rbp - 0x88]
    r13 = t122;

    // 0x142598d60: add r13, r9
    r13 = v5801;

    // 0x142598d6d: add rcx, r13
    rcx = t123;

    // 0x142598d74: add rcx, rdx
    rcx = v5819;

    // 0x142598d85: mov r11, qword ptr [rbp - 0x50]
    r11 = v3549;

    // 0x142598d89: imul rdx, r11
    rdx = t124;

    // 0x142598d8d: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3645;

    // 0x142598d91: sub r11, rsi
    r11 = t125;

    // 0x142598d94: mov r12, qword ptr [rbp - 0x70]
    r12 = v3480;

    // 0x142598d98: mov rcx, r12
    rcx = v5868;

    // 0x142598d9b: imul rcx, r11
    rcx = t126;

    // 0x142598d9f: add rsi, rcx
    rsi = t127;

    // 0x142598da2: sub r14, rsi
    r14 = t128;

    // 0x142598da5: imul r14, qword ptr [rbp - 0x18]
    r14 = v5884;

    // 0x142598daa: add rcx, r14
    rcx = t129;

    // 0x142598dad: sub r11, rcx
    r11 = t130;

    // 0x142598db0: mov r15, qword ptr [rbp - 0x20]
    r15 = v4815;

    // 0x142598db4: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5267;

    // 0x142598db8: sub rcx, r15
    rcx = t131;

    // 0x142598dc5: add rdi, rcx
    rdi = t132;

    // 0x142598dc8: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5196;

    // 0x142598dd0: add rdi, r15
    rdi = v5912;

    // 0x142598ddd: sub r10, rdi
    r10 = t133;

    // 0x142598de0: mov r9, qword ptr [rbp - 0xb0]
    r9 = v5557;

    // 0x142598def: sub rax, rdi
    rax = t134;

    // 0x142598df2: sub rax, r10
    rax = v5975;

    // 0x142598dff: add r10, rax
    r10 = t135;

    // 0x142598e0a: mov r13, rbx
    r13 = v5694;

    // 0x142598e0d: or r13, r9
    r13 = v5958;

    // 0x142598e10: mov r10, qword ptr [rbp - 0x40]
    r10 = v4744;

    // 0x142598e14: imul r11, r10
    r11 = t136;

    // 0x142598e18: mov rax, qword ptr [rbp - 0x78]
    rax = v3575;

    // 0x142598e1c: sub rax, rsi
    rax = t137;

    // 0x142598e1f: sub rax, r11
    rax = t138;

    // 0x142598e22: sub rax, r14
    rax = t139;

    // 0x142598e25: sub rdx, rsi
    rdx = t140;

    // 0x142598e28: sub rdx, r11
    rdx = t141;

    // 0x142598e2b: sub rdx, r14
    rdx = t142;

    // 0x142598e2e: add r14, rsi
    r14 = t143;

    // 0x142598e31: add r14, r11
    r14 = t144;

    // 0x142598e34: mov r11, rcx
    r11 = v5934;

    // 0x142598e37: or r11, qword ptr [rbp - 0x10]
    r11 = v5087;

    // 0x142598e3b: imul rax, r11
    rax = v6049;

    // 0x142598e3f: sub rdx, rax
    rdx = t145;

    // 0x142598e42: add r14, rax
    r14 = t146;

    // 0x142598e49: add r14, rdx
    r14 = v6118;

    // 0x142598e4c: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3375;

    // 0x142598e50: mov rax, qword ptr [rbp - 0x30]
    rax = v5831;

    // 0x142598e65: mov rsi, qword ptr [rbp - 0x58]
    rsi = v2798;

    // 0x142598e6c: mov r15, qword ptr [rbp - 0xc0]
    r15 = v3562;

    // 0x142598e73: sub r15, rbx
    r15 = t147;

    // 0x142598e80: add r15, rax
    r15 = t148;

    // 0x142598e83: mov rax, r15
    rax = v6187;

    // 0x142598e86: imul rax, r12
    rax = t149;

    // 0x142598e9a: sub rdx, rax
    rdx = t150;

    // 0x142598ea7: add r9, rdx
    r9 = t151;

    // 0x142598ec7: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4700;

    // 0x142598ecb: imul r9, rcx
    r9 = v6228;

    // 0x142598ecf: mov rdx, r8
    rdx = v6255;

    // 0x142598ed2: sub rdx, rax
    rdx = t152;

    // 0x142598ed5: lea r14, [rax + r9]
    r14 = t153;

    // 0x142598ed9: sub rdx, r9
    rdx = t154;

    // 0x142598edc: sub r15, r14
    r15 = t155;

    // 0x142598edf: mov r9, r15
    r9 = v6289;

    // 0x142598ee2: imul r9, r10
    r9 = t156;

    // 0x142598ee6: sub rdx, r9
    rdx = t157;

    // 0x142598ee9: sub r15, r9
    r15 = t158;

    // 0x142598ef9: add r14, rax
    r14 = t159;

    // 0x142598efc: add r14, r9
    r14 = t160;

    // 0x142598eff: imul rdx, r11
    rdx = v6303;

    // 0x142598f07: sub r15, rdx
    r15 = t161;

    // 0x142598f0a: add r14, rdx
    r14 = t162;

    // 0x142598f11: add r14, r15
    r14 = v6368;

    // 0x142598f14: mov r15, qword ptr [rbp - 0x60]
    r15 = v3375;

    // 0x142598f36: mov r9, rdx
    r9 = v6412;

    // 0x142598f39: mov r14, qword ptr [rbp - 0xd0]
    r14 = v3588;

    // 0x142598f40: sub r9, r14
    r9 = t163;

    // 0x142598f47: add r9, r14
    r9 = v6422;

    // 0x142598f4e: mov rsi, r15
    rsi = v6388;

    // 0x142598f51: mov r14, qword ptr [rbp - 0xe0]
    r14 = v3601;

    // 0x142598f58: sub r14, rbx
    r14 = t164;

    // 0x142598f5b: mov r15, qword ptr [rbp - 0xd8]
    r15 = v3632;

    // 0x142598f62: sub r15, rbx
    r15 = t165;

    // 0x142598f6f: add r14, rbx
    r14 = t166;

    // 0x142598f72: mov r9, r14
    r9 = v6479;

    // 0x142598f75: imul r9, r12
    r9 = t167;

    // 0x142598f79: sub r15, r9
    r15 = t168;

    // 0x142598f7c: add r15, rbx
    r15 = t169;

    // 0x142598f7f: imul r15, rcx
    r15 = v6501;

    // 0x142598f83: sub r8, r9
    r8 = t170;

    // 0x142598f86: add r9, r15
    r9 = t171;

    // 0x142598f89: sub r8, r15
    r8 = t172;

    // 0x142598f8c: sub r14, r9
    r14 = t173;

    // 0x142598f8f: add rax, r9
    rax = t174;

    // 0x142598f92: mov r9, r14
    r9 = v6537;

    // 0x142598f95: imul r9, r10
    r9 = t175;

    // 0x142598f99: sub r8, r9
    r8 = t176;

    // 0x142598f9c: sub r14, r9
    r14 = t177;

    // 0x142598f9f: add rax, r9
    rax = t178;

    // 0x142598fa2: imul r8, r11
    r8 = v6559;

    // 0x142598fa6: sub r14, r8
    r14 = t179;

    // 0x142598fa9: add rax, r8
    rax = t180;

    // 0x142598fb0: add rax, r14
    rax = v6595;

    // 0x142598fc4: mov rax, qword ptr [rbp - 0x68]
    rax = v3614;

    // 0x142598fd6: add rax, rsi
    rax = v6634;

    // 0x142598fd9: mov r14, qword ptr [rbp - 0x80]
    r14 = v3277;

    // 0x142598ff1: mov rax, qword ptr [rbp - 0x58]
    rax = v2798;

    // 0x142599005: and r11d, r12d
    r11 = t181;

    // 0x142599012: mov rax, qword ptr [rbp - 0xe8]
    rax = v3647;

    // 0x142599019: imul rbx, rax
    rbx = t182;

    // 0x14259901d: sub rax, r9
    rax = t183;

    // 0x142599020: or r11d, r10d
    r11 = t184;

    // 0x142599023: imul r11, rax
    r11 = t185;

    // 0x142599027: add r11, r9
    r11 = t186;

    // 0x14259902a: sub r8, r11
    r8 = t187;

    // 0x142599037: add rcx, r8
    rcx = t188;

    // 0x142599044: imul r8, r12
    r8 = t189;

    // 0x142599048: mov r9, r12
    r9 = v5868;

    // 0x14259904b: imul r9, r14
    r9 = t190;

    // 0x14259904f: mov rax, qword ptr [rbp - 0xf0]
    rax = v3085;

    // 0x142599056: sub rax, r9
    rax = t191;

    // 0x142599059: mov r12, qword ptr [rbp - 0x18]
    r12 = v4700;

    // 0x14259905d: imul rax, r12
    rax = v6762;

    // 0x142599061: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6099;

    // 0x142599065: imul rcx, rsi
    rcx = v6740;

    // 0x142599069: or rsi, r10
    rsi = t192;

    // 0x14259906c: sub r14, r9
    r14 = t193;

    // 0x14259906f: sub r14, rax
    r14 = t194;

    // 0x142599072: imul r14, rsi
    r14 = t195;

    // 0x142599076: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3277;

    // 0x14259907a: sub rsi, r9
    rsi = t196;

    // 0x14259907d: add rsi, r15
    rsi = v6811;

    // 0x142599080: sub rsi, qword ptr [rbp - 0x90]
    rsi = t197;

    // 0x142599087: sub rsi, rax
    rsi = t198;

    // 0x14259908a: sub rsi, r14
    rsi = t199;

    // 0x142599097: add rsi, r15
    rsi = t200;

    // 0x14259909a: add r9, qword ptr [rbp - 0xf8]
    r9 = t201;

    // 0x1425990a1: add r9, rax
    r9 = t202;

    // 0x1425990a4: add r9, r14
    r9 = t203;

    // 0x1425990ab: add r9, rsi
    r9 = v6877;

    // 0x1425990ae: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3375;

    // 0x1425990b9: mov rax, qword ptr [rbp - 0xc8]
    rax = v3627;

    // 0x1425990c0: sub rdx, rax
    rdx = t204;

    // 0x1425990c7: add rdx, rax
    rdx = v6910;

    // 0x1425990d1: sub rbx, r11
    rbx = t205;

    // 0x1425990d4: sub rbx, rcx
    rbx = t206;

    // 0x1425990d7: add rcx, r11
    rcx = t207;

    // 0x1425990de: add rcx, rbx
    rcx = v6959;

    // 0x1425990e8: add rdi, qword ptr [rbp - 0x88]
    rdi = t208;

    // 0x1425990ef: add rdi, qword ptr [rbp - 0x50]
    rdi = v6990;

    // 0x1425990fd: add rax, rdi
    rax = t209;

    // 0x142599100: add rax, qword ptr [rbp - 0x48]
    rax = v7008;

    // 0x14259910b: mov rdi, rsi
    rdi = v6897;

    // 0x142599118: add rax, r8
    rax = t210;

    // 0x14259911b: imul rax, r12
    rax = v7039;

    // 0x14259911f: sub r8, rax
    r8 = t211;

    // 0x14259912c: add rcx, r8
    rcx = t212;

    // 0x14259912f: imul rcx, r10
    rcx = t213;

    // 0x142599133: sub r8, rcx
    r8 = t214;

    // 0x142599140: add rdx, r8
    rdx = t215;

    // 0x142599143: imul rdx, qword ptr [rbp - 0x10]
    rdx = v7083;

    // 0x142599148: or r13, qword ptr [rbp - 0x28]
    r13 = v5196;

    // 0x14259914c: sub r8, rdx
    r8 = t216;

    // 0x142599159: add rsi, r8
    rsi = t217;

    // 0x142599160: add rax, qword ptr [rbp - 0x100]
    rax = t218;

    // 0x142599167: add rax, rcx
    rax = t219;

    // 0x14259916a: add rax, rdx
    rax = t220;

    // 0x14259916d: add rax, rsi
    rax = v7140;

    // 0x14259917a: add rcx, rax
    rcx = t221;

    // 0x14259917d: add rcx, qword ptr [rbp - 0x30]
    rcx = t222;

    // 0x142599181: mov r12, rdi
    r12 = v7035;

    // 0x14259918b: pop rbp
    rbp = v2057;

    // 0x140400c2d: mov rsp, r12
    rsp = v7174;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6130;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6380;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6436;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6607;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6889;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6924;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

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
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6971;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140400c3d: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t223;
    *(uint8_t*)0x7fff001fee4e = t224;
    *(uint8_t*)0x7fff001fee4d = t225;
    *(uint8_t*)0x7fff001fee4c = t226;
    *(uint8_t*)0x7fff001fee4b = t227;
    *(uint8_t*)0x7fff001fee4a = t228;
    *(uint8_t*)0x7fff001fee49 = t229;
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
    *(uint8_t*)0x7fff001fee77 = t230;
    *(uint8_t*)0x7fff001fee76 = t231;
    *(uint8_t*)0x7fff001fee75 = t232;
    *(uint8_t*)0x7fff001fee74 = t233;
    *(uint8_t*)0x7fff001fee73 = t234;
    *(uint8_t*)0x7fff001fee72 = t235;
    *(uint8_t*)0x7fff001fee71 = t236;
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
    *(uint8_t*)0x7fff001fee97 = t237;
    *(uint8_t*)0x7fff001fee96 = t238;
    *(uint8_t*)0x7fff001fee95 = t239;
    *(uint8_t*)0x7fff001fee94 = t240;
    *(uint8_t*)0x7fff001fee93 = t241;
    *(uint8_t*)0x7fff001fee92 = t242;
    *(uint8_t*)0x7fff001fee91 = t243;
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
    *(uint8_t*)0x7fff001feecf = t244;
    *(uint8_t*)0x7fff001feece = t245;
    *(uint8_t*)0x7fff001feecd = t246;
    *(uint8_t*)0x7fff001feecc = t247;
    *(uint8_t*)0x7fff001feecb = t248;
    *(uint8_t*)0x7fff001feeca = t249;
    *(uint8_t*)0x7fff001feec9 = t250;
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
    *(uint8_t*)0x7fff001fee27 = t251;
    *(uint8_t*)0x7fff001fee26 = t252;
    *(uint8_t*)0x7fff001fee25 = t253;
    *(uint8_t*)0x7fff001fee24 = t254;
    *(uint8_t*)0x7fff001fee23 = t255;
    *(uint8_t*)0x7fff001fee22 = t256;
    *(uint8_t*)0x7fff001fee21 = t257;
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
    *(uint8_t*)0x7fff001fef2f = t258;
    *(uint8_t*)0x7fff001fef2e = t259;
    *(uint8_t*)0x7fff001fef2d = t260;
    *(uint8_t*)0x7fff001fef2c = t261;
    *(uint8_t*)0x7fff001fef2b = t262;
    *(uint8_t*)0x7fff001fef2a = t263;
    *(uint8_t*)0x7fff001fef29 = t264;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t265;
    *(uint8_t*)0x7fff001fef3e = t266;
    *(uint8_t*)0x7fff001fef3d = t267;
    *(uint8_t*)0x7fff001fef3c = t268;
    *(uint8_t*)0x7fff001fef3b = t269;
    *(uint8_t*)0x7fff001fef3a = t270;
    *(uint8_t*)0x7fff001fef39 = t271;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t272;
    *(uint8_t*)0x7fff001fef46 = t273;
    *(uint8_t*)0x7fff001fef45 = t274;
    *(uint8_t*)0x7fff001fef44 = t275;
    *(uint8_t*)0x7fff001fef43 = t276;
    *(uint8_t*)0x7fff001fef42 = t277;
    *(uint8_t*)0x7fff001fef41 = t278;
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
    *(uint8_t*)0x7fff001fef67 = t279;
    *(uint8_t*)0x7fff001fef66 = t280;
    *(uint8_t*)0x7fff001fef65 = t281;
    *(uint8_t*)0x7fff001fef64 = t282;
    *(uint8_t*)0x7fff001fef63 = t283;
    *(uint8_t*)0x7fff001fef62 = t284;
    *(uint8_t*)0x7fff001fef61 = t285;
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
    *(uint8_t*)0x7fff001fef97 = t286;
    *(uint8_t*)0x7fff001fef96 = t287;
    *(uint8_t*)0x7fff001fef95 = t288;
    *(uint8_t*)0x7fff001fef94 = t289;
    *(uint8_t*)0x7fff001fef93 = t290;
    *(uint8_t*)0x7fff001fef92 = t291;
    *(uint8_t*)0x7fff001fef91 = t292;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t293;
    *(uint8_t*)0x7fff001fef9e = t294;
    *(uint8_t*)0x7fff001fef9d = t295;
    *(uint8_t*)0x7fff001fef9c = t296;
    *(uint8_t*)0x7fff001fef9b = t297;
    *(uint8_t*)0x7fff001fef9a = t298;
    *(uint8_t*)0x7fff001fef99 = t299;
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
    *(uint8_t*)0x7fff001fefb7 = t300;
    *(uint8_t*)0x7fff001fefb6 = t301;
    *(uint8_t*)0x7fff001fefb5 = t302;
    *(uint8_t*)0x7fff001fefb4 = t303;
    *(uint8_t*)0x7fff001fefb3 = t304;
    *(uint8_t*)0x7fff001fefb2 = t305;
    *(uint8_t*)0x7fff001fefb1 = t306;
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

    // 0x1403ecb46: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14148cb7d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14148cb8e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142598332: push rbp
    *(uint8_t*)0x7fff001fee37 = t279;
    *(uint8_t*)0x7fff001fee36 = t280;
    *(uint8_t*)0x7fff001fee35 = t281;
    *(uint8_t*)0x7fff001fee34 = t282;
    *(uint8_t*)0x7fff001fee33 = t283;
    *(uint8_t*)0x7fff001fee32 = t284;
    *(uint8_t*)0x7fff001fee31 = t285;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14259836f: cmp r8, rax
    *(bytes<0>*)<sym> = 0x7bf5925030b0fa7b;

    // 0x142598372: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x142598382: cmp r8, rax
    *(bytes<0>*)<sym> = 0x7bf5925030b0fa7c;

    // 0x14259838b: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2840;

    // 0x1425983bc: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x4a078bc50d02ff0;

    // 0x1425983c5: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v2903;

    // 0x1425983d3: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2920;

    // 0x142598401: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0xcf;
    *(uint8_t*)0x7fff001fedde = 0xb8;
    *(uint8_t*)0x7fff001feddd = 0x4a;
    *(uint8_t*)0x7fff001feddc = 0x54;
    *(uint8_t*)0x7fff001feddb = 0x5c;
    *(uint8_t*)0x7fff001fedda = 0x45;
    *(uint8_t*)0x7fff001fedd9 = 0x65;
    *(uint64_t*)0x7fff001fedd8 = v2798;

    // 0x14259841b: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0xc2;
    *(uint8_t*)0x7fff001feda6 = 0x54;
    *(uint8_t*)0x7fff001feda5 = 0x4b;
    *(uint8_t*)0x7fff001feda4 = 0x39;
    *(uint8_t*)0x7fff001feda3 = 0x8b;
    *(uint8_t*)0x7fff001feda2 = 0xf9;
    *(uint8_t*)0x7fff001feda1 = 0x71;
    *(uint64_t*)0x7fff001feda0 = v3006;

    // 0x142598457: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x87;
    *(uint8_t*)0x7fff001fed46 = 0xb8;
    *(uint8_t*)0x7fff001fed45 = 0xb2;
    *(uint8_t*)0x7fff001fed44 = 0x2b;
    *(uint8_t*)0x7fff001fed43 = 0xb6;
    *(uint8_t*)0x7fff001fed42 = 0x2c;
    *(uint8_t*)0x7fff001fed41 = 0xde;
    *(uint64_t*)0x7fff001fed40 = v3085;

    // 0x1425984b1: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = t307;
    *(uint8_t*)0x7fff001fee16 = t308;
    *(uint8_t*)0x7fff001fee15 = t309;
    *(uint8_t*)0x7fff001fee14 = t310;
    *(uint8_t*)0x7fff001fee13 = t311;
    *(uint8_t*)0x7fff001fee12 = t312;
    *(uint8_t*)0x7fff001fee11 = t313;
    *(uint64_t*)0x7fff001fee10 = v2794;

    // 0x1425984d7: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = t314;
    *(uint8_t*)0x7fff001fee0e = t315;
    *(uint8_t*)0x7fff001fee0d = t316;
    *(uint8_t*)0x7fff001fee0c = t317;
    *(uint8_t*)0x7fff001fee0b = t318;
    *(uint8_t*)0x7fff001fee0a = t319;
    *(uint8_t*)0x7fff001fee09 = t320;
    *(uint64_t*)0x7fff001fee08 = v3113;

    // 0x1425984ee: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0xff;
    *(uint8_t*)0x7fff001fedb6 = 0xff;
    *(uint8_t*)0x7fff001fedb5 = 0x80;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0xff;
    *(uint8_t*)0x7fff001fedb2 = 0xe0;
    *(uint8_t*)0x7fff001fedb1 = 0x10;
    *(uint64_t*)0x7fff001fedb0 = v3277;

    // 0x14259850d: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0xaf;
    *(uint8_t*)0x7fff001fed3e = 0x6d;
    *(uint8_t*)0x7fff001fed3d = 0xa6;
    *(uint8_t*)0x7fff001fed3c = 0x6e;
    *(uint8_t*)0x7fff001fed3b = 0x3;
    *(uint8_t*)0x7fff001fed3a = 0x8b;
    *(uint8_t*)0x7fff001fed39 = 0xe1;
    *(uint64_t*)0x7fff001fed38 = v3312;

    // 0x142598525: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3337;

    // 0x142598589: cmp r8, rcx
    *(bytes<0>*)<sym> = t321;

    // 0x142598596: and r8d, r13d
    *(bytes<0>*)<sym> = t322;

    // 0x142598599: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t323;
    *(uint8_t*)0x7fff001fedc6 = t324;
    *(uint8_t*)0x7fff001fedc5 = t325;
    *(uint8_t*)0x7fff001fedc4 = t326;
    *(uint8_t*)0x7fff001fedc3 = t327;
    *(uint8_t*)0x7fff001fedc2 = t328;
    *(uint8_t*)0x7fff001fedc1 = t329;
    *(uint64_t*)0x7fff001fedc0 = v3480;

    // 0x1425985ae: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xee;
    *(uint64_t*)0x7fff001fedd0 = v3375;

    // 0x1425985b9: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t330;
    *(uint8_t*)0x7fff001fed36 = t331;
    *(uint8_t*)0x7fff001fed35 = t332;
    *(uint8_t*)0x7fff001fed34 = t333;
    *(uint8_t*)0x7fff001fed33 = t334;
    *(uint8_t*)0x7fff001fed32 = t335;
    *(uint8_t*)0x7fff001fed31 = t336;
    *(uint64_t*)0x7fff001fed30 = v3517;

    // 0x1425985c3: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x95;
    *(uint8_t*)0x7fff001fedae = 0xd7;
    *(uint8_t*)0x7fff001fedad = 0xb6;
    *(uint8_t*)0x7fff001fedac = 0x25;
    *(uint8_t*)0x7fff001fedab = 0x1a;
    *(uint8_t*)0x7fff001fedaa = 0xaa;
    *(uint8_t*)0x7fff001feda9 = 0x6e;
    *(uint64_t*)0x7fff001feda8 = v3536;

    // 0x1425985ce: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t337;
    *(uint8_t*)0x7fff001fede6 = t338;
    *(uint8_t*)0x7fff001fede5 = t339;
    *(uint8_t*)0x7fff001fede4 = t340;
    *(uint8_t*)0x7fff001fede3 = t341;
    *(uint8_t*)0x7fff001fede2 = t342;
    *(uint8_t*)0x7fff001fede1 = t343;
    *(uint64_t*)0x7fff001fede0 = v3549;

    // 0x1425985d6: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t344;
    *(uint8_t*)0x7fff001fed76 = t345;
    *(uint8_t*)0x7fff001fed75 = t346;
    *(uint8_t*)0x7fff001fed74 = t347;
    *(uint8_t*)0x7fff001fed73 = t348;
    *(uint8_t*)0x7fff001fed72 = t349;
    *(uint8_t*)0x7fff001fed71 = t350;
    *(uint64_t*)0x7fff001fed70 = v3562;

    // 0x1425985e1: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x60;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x4;
    *(uint64_t*)0x7fff001fedb8 = v3575;

    // 0x1425985e9: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t351;
    *(uint8_t*)0x7fff001fed66 = t352;
    *(uint8_t*)0x7fff001fed65 = t353;
    *(uint8_t*)0x7fff001fed64 = t354;
    *(uint8_t*)0x7fff001fed63 = t355;
    *(uint8_t*)0x7fff001fed62 = t356;
    *(uint8_t*)0x7fff001fed61 = t357;
    *(uint64_t*)0x7fff001fed60 = v3588;

    // 0x1425985f7: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t358;
    *(uint8_t*)0x7fff001fed56 = t359;
    *(uint8_t*)0x7fff001fed55 = t360;
    *(uint8_t*)0x7fff001fed54 = t361;
    *(uint8_t*)0x7fff001fed53 = t362;
    *(uint8_t*)0x7fff001fed52 = t363;
    *(uint8_t*)0x7fff001fed51 = t364;
    *(uint64_t*)0x7fff001fed50 = v3601;

    // 0x142598605: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3614;

    // 0x142598610: mov ecx, dword ptr [r14 + 0x120]
    *(bytes<0>*)<sym> = t365;

    // 0x14259861e: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = t366;
    *(uint8_t*)0x7fff001fed5e = t367;
    *(uint8_t*)0x7fff001fed5d = t368;
    *(uint8_t*)0x7fff001fed5c = t369;
    *(uint8_t*)0x7fff001fed5b = t370;
    *(uint8_t*)0x7fff001fed5a = t371;
    *(uint8_t*)0x7fff001fed59 = t372;
    *(uint64_t*)0x7fff001fed58 = v3632;

    // 0x142598633: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = t373;
    *(uint8_t*)0x7fff001fed4e = t374;
    *(uint8_t*)0x7fff001fed4d = t375;
    *(uint8_t*)0x7fff001fed4c = t376;
    *(uint8_t*)0x7fff001fed4b = t377;
    *(uint8_t*)0x7fff001fed4a = t378;
    *(uint8_t*)0x7fff001fed49 = t379;
    *(uint64_t*)0x7fff001fed48 = v3647;

    // 0x142598644: mov qword ptr [r8 + rsi], rbx
    *(uint8_t*)0x7fff001fed2f = 0x37;
    *(uint8_t*)0x7fff001fed2e = 0x26;
    *(uint8_t*)0x7fff001fed2d = 0x58;
    *(uint8_t*)0x7fff001fed2c = 0x99;
    *(uint64_t*)0x7fff001fed28 = v3385;

    // 0x1425986ab: sub ecx, r12d
    *(bytes<0>*)<sym> = t380;

    // 0x1425986b1: add ecx, r12d
    *(bytes<0>*)<sym> = t381;

    // 0x1425986b4: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = t382;
    *(uint8_t*)0x7fff001fed6e = t383;
    *(uint8_t*)0x7fff001fed6d = t384;
    *(uint8_t*)0x7fff001fed6c = t385;
    *(uint8_t*)0x7fff001fed6b = t386;
    *(uint8_t*)0x7fff001fed6a = t387;
    *(uint8_t*)0x7fff001fed69 = t388;
    *(uint64_t*)0x7fff001fed68 = v3627;

    // 0x1425986c5: mov dword ptr [r8 + rsi], ecx
    *(uint8_t*)0x7fff001fed2b = t389;
    *(uint8_t*)0x7fff001fed2a = t390;
    *(uint8_t*)0x7fff001fed29 = t391;
    *(uint32_t*)0x7fff001fed28 = v3792;

    // 0x142598720: cmp r14, r8
    *(bytes<0>*)<sym> = 0xf8391b24829d2020;

    // 0x14259873f: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = t392;
    *(uint8_t*)0x7fff001fedee = t393;
    *(uint8_t*)0x7fff001feded = t394;
    *(uint8_t*)0x7fff001fedec = t395;
    *(uint8_t*)0x7fff001fedeb = t396;
    *(uint8_t*)0x7fff001fedea = t397;
    *(uint8_t*)0x7fff001fede9 = t398;
    *(uint64_t*)0x7fff001fede8 = v3645;

    // 0x14259875a: mov qword ptr [r8 + rcx], rsi
    *(uint8_t*)0x7fff001ff027 = t399;
    *(uint8_t*)0x7fff001ff026 = t400;
    *(uint8_t*)0x7fff001ff025 = t401;
    *(uint8_t*)0x7fff001ff024 = t402;
    *(uint8_t*)0x7fff001ff023 = t403;
    *(uint8_t*)0x7fff001ff022 = t404;
    *(uint8_t*)0x7fff001ff021 = t405;
    *(uint64_t*)0x7fff001ff020 = v3993;

    // 0x14259879b: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v4072;

    // 0x1425987e4: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3912;

    // 0x142598870: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x39;
    *(uint8_t*)0x7fff001fed7e = 0xab;
    *(uint8_t*)0x7fff001fed7d = 0x97;
    *(uint8_t*)0x7fff001fed7c = 0x15;
    *(uint8_t*)0x7fff001fed7b = 0x37;
    *(uint8_t*)0x7fff001fed7a = 0xb;
    *(uint8_t*)0x7fff001fed79 = 0x62;
    *(uint64_t*)0x7fff001fed78 = v4344;

    // 0x1425989a9: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4700;

    // 0x1425989c9: and ecx, r11d
    *(bytes<0>*)<sym> = t406;

    // 0x1425989cf: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t407;
    *(uint8_t*)0x7fff001fedf6 = t408;
    *(uint8_t*)0x7fff001fedf5 = t409;
    *(uint8_t*)0x7fff001fedf4 = t410;
    *(uint8_t*)0x7fff001fedf3 = t411;
    *(uint8_t*)0x7fff001fedf2 = t412;
    *(uint8_t*)0x7fff001fedf1 = t413;
    *(uint64_t*)0x7fff001fedf0 = v4744;

    // 0x142598a02: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t414;
    *(uint8_t*)0x7fff001fee16 = t415;
    *(uint8_t*)0x7fff001fee15 = t416;
    *(uint8_t*)0x7fff001fee14 = t417;
    *(uint8_t*)0x7fff001fee13 = t418;
    *(uint8_t*)0x7fff001fee12 = t419;
    *(uint8_t*)0x7fff001fee11 = t420;
    *(uint64_t*)0x7fff001fee10 = v4815;

    // 0x142598aed: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5087;

    // 0x142598b3a: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x570250fa13c0d54f;

    // 0x142598b4e: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5196;

    // 0x142598b81: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x94;
    *(uint8_t*)0x7fff001fedfe = 0x48;
    *(uint8_t*)0x7fff001fedfd = 0x96;
    *(uint8_t*)0x7fff001fedfc = 0xc6;
    *(uint8_t*)0x7fff001fedfb = 0x82;
    *(uint8_t*)0x7fff001fedfa = 0xd;
    *(uint8_t*)0x7fff001fedf9 = 0xa1;
    *(uint64_t*)0x7fff001fedf8 = v5267;

    // 0x142598b8b: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = t421;
    *(uint8_t*)0x7fff001fed9e = t422;
    *(uint8_t*)0x7fff001fed9d = t423;
    *(uint8_t*)0x7fff001fed9c = t424;
    *(uint8_t*)0x7fff001fed9b = t425;
    *(uint8_t*)0x7fff001fed9a = t426;
    *(uint8_t*)0x7fff001fed99 = t427;
    *(uint64_t*)0x7fff001fed98 = v5085;

    // 0x142598b95: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = t428;
    *(uint8_t*)0x7fff001fed96 = t429;
    *(uint8_t*)0x7fff001fed95 = t430;
    *(uint8_t*)0x7fff001fed94 = t431;
    *(uint8_t*)0x7fff001fed93 = t432;
    *(uint8_t*)0x7fff001fed92 = t433;
    *(uint8_t*)0x7fff001fed91 = t434;
    *(uint64_t*)0x7fff001fed90 = v5104;

    // 0x142598c78: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5557;

    // 0x142598ce0: mov qword ptr [rcx + r12], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v5589;

    // 0x142598cfd: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x83e15a4588265b7d;

    // 0x142598d77: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t435;
    *(uint8_t*)0x7fff001fee06 = t436;
    *(uint8_t*)0x7fff001fee05 = t437;
    *(uint8_t*)0x7fff001fee04 = t438;
    *(uint8_t*)0x7fff001fee03 = t439;
    *(uint8_t*)0x7fff001fee02 = t440;
    *(uint8_t*)0x7fff001fee01 = t441;
    *(uint64_t*)0x7fff001fee00 = v5831;

    // 0x142598deb: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5960;

    // 0x142598e06: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6001;

    // 0x142598e54: mov qword ptr [rcx], rax
    *(uint8_t*)0x7fff001fee47 = t442;
    *(uint8_t*)0x7fff001fee46 = t443;
    *(uint8_t*)0x7fff001fee45 = t444;
    *(uint8_t*)0x7fff001fee44 = t445;
    *(uint8_t*)0x7fff001fee43 = t446;
    *(uint8_t*)0x7fff001fee42 = t447;
    *(uint8_t*)0x7fff001fee41 = t448;
    *(uint64_t*)0x7fff001fee40 = v6140;

    // 0x142598e57: mov qword ptr [rcx + 8], r14
    *(uint8_t*)0x7fff001fee4f = t449;
    *(uint8_t*)0x7fff001fee4e = t450;
    *(uint8_t*)0x7fff001fee4d = t451;
    *(uint8_t*)0x7fff001fee4c = t452;
    *(uint8_t*)0x7fff001fee4b = t453;
    *(uint8_t*)0x7fff001fee4a = t454;
    *(uint8_t*)0x7fff001fee49 = t455;
    *(uint64_t*)0x7fff001fee48 = v6130;

    // 0x142598f03: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6099;

    // 0x142598f18: mov qword ptr [r15 + 0x30], r14
    *(uint8_t*)0x7fff001fee77 = t456;
    *(uint8_t*)0x7fff001fee76 = t457;
    *(uint8_t*)0x7fff001fee75 = t458;
    *(uint8_t*)0x7fff001fee74 = t459;
    *(uint8_t*)0x7fff001fee73 = t460;
    *(uint8_t*)0x7fff001fee72 = t461;
    *(uint8_t*)0x7fff001fee71 = t462;
    *(uint64_t*)0x7fff001fee70 = v6380;

    // 0x142598f4a: mov qword ptr [r15 + 0x50], r9
    *(uint8_t*)0x7fff001fee97 = t463;
    *(uint8_t*)0x7fff001fee96 = t464;
    *(uint8_t*)0x7fff001fee95 = t465;
    *(uint8_t*)0x7fff001fee94 = t466;
    *(uint8_t*)0x7fff001fee93 = t467;
    *(uint8_t*)0x7fff001fee92 = t468;
    *(uint8_t*)0x7fff001fee91 = t469;
    *(uint64_t*)0x7fff001fee90 = v6436;

    // 0x142598fb3: mov qword ptr [rsi + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t470;
    *(uint8_t*)0x7fff001fef2e = t471;
    *(uint8_t*)0x7fff001fef2d = t472;
    *(uint8_t*)0x7fff001fef2c = t473;
    *(uint8_t*)0x7fff001fef2b = t474;
    *(uint8_t*)0x7fff001fef2a = t475;
    *(uint8_t*)0x7fff001fef29 = t476;
    *(uint64_t*)0x7fff001fef28 = v6607;

    // 0x142599005: and r11d, r12d
    *(bytes<0>*)<sym> = t477;

    // 0x142599020: or r11d, r10d
    *(bytes<0>*)<sym> = t478;

    // 0x1425990b2: mov qword ptr [rsi + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = t479;
    *(uint8_t*)0x7fff001fef36 = t480;
    *(uint8_t*)0x7fff001fef35 = t481;
    *(uint8_t*)0x7fff001fef34 = t482;
    *(uint8_t*)0x7fff001fef33 = t483;
    *(uint8_t*)0x7fff001fef32 = t484;
    *(uint8_t*)0x7fff001fef31 = t485;
    *(uint64_t*)0x7fff001fef30 = v6889;

    // 0x1425990ca: mov qword ptr [rsi + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t486;
    *(uint8_t*)0x7fff001fef3e = t487;
    *(uint8_t*)0x7fff001fef3d = t488;
    *(uint8_t*)0x7fff001fef3c = t489;
    *(uint8_t*)0x7fff001fef3b = t490;
    *(uint8_t*)0x7fff001fef3a = t491;
    *(uint8_t*)0x7fff001fef39 = t492;
    *(uint64_t*)0x7fff001fef38 = v6924;

    // 0x1425990e1: mov qword ptr [rsi + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t493;
    *(uint8_t*)0x7fff001fefb6 = t494;
    *(uint8_t*)0x7fff001fefb5 = t495;
    *(uint8_t*)0x7fff001fefb4 = t496;
    *(uint8_t*)0x7fff001fefb3 = t497;
    *(uint8_t*)0x7fff001fefb2 = t498;
    *(uint8_t*)0x7fff001fefb1 = t499;
    *(uint64_t*)0x7fff001fefb0 = v6971;

    // 0x142599104: mov qword ptr [rsi + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t500;
    *(uint8_t*)0x7fff001fefde = t501;
    *(uint8_t*)0x7fff001fefdd = t502;
    *(uint8_t*)0x7fff001fefdc = t503;
    *(uint8_t*)0x7fff001fefdb = t504;
    *(uint8_t*)0x7fff001fefda = t505;
    *(uint8_t*)0x7fff001fefd9 = t506;
    *(uint64_t*)0x7fff001fefd8 = v7016;

    // 0x140400c30: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0xc;
    *(uint64_t*)0x7fff001fee38 = 0x140400c35;

    // 0x140400c3d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0xc;
    *(uint64_t*)0x7fff001feff8 = 0x140400c41;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t507;
    *(uint8_t*)0x0 = t507;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t508;
    *(uint8_t*)0x0 = t508;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t509;
    *(uint8_t*)0x0 = t509;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t510;
    *(uint8_t*)0x0 = t510;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t511;
    *(uint8_t*)0x0 = t511;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t512;
    *(uint8_t*)0x0 = t512;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t513;
    *(uint8_t*)0x0 = t513;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t514;
    *(uint8_t*)0x0 = t514;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t515;
    *(uint8_t*)0x0 = t515;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t516;
    *(uint8_t*)0x0 = t516;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t517;
    *(uint8_t*)0x0 = t517;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t518;
    *(uint8_t*)0x0 = t518;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t519;
    *(uint8_t*)0x0 = t519;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t520;
    *(uint8_t*)0x0 = t520;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t521;
    *(uint8_t*)0x0 = t521;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t522;
    *(uint8_t*)0x0 = t522;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t523;
    *(uint8_t*)0x0 = t523;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t524;
    *(uint8_t*)0x0 = t524;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t525;
    *(uint8_t*)0x0 = t525;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t526;
    *(uint8_t*)0x0 = t526;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t527;
    *(uint8_t*)0x0 = t527;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t528;
    *(uint8_t*)0x0 = t528;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t529;
    *(uint8_t*)0x0 = t529;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t530;
    *(uint8_t*)0x0 = t530;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t531;
    *(uint8_t*)0x0 = t531;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t532;
    *(uint8_t*)0x0 = t532;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t533;
    *(uint8_t*)0x0 = t533;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t534;
    *(uint8_t*)0x0 = t534;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t535;
    *(uint8_t*)0x0 = t535;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t536;
    *(uint8_t*)0x0 = t536;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t537;
    *(uint8_t*)0x0 = t537;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t538;
    *(uint8_t*)0x0 = t538;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t539;
    *(uint8_t*)0x0 = t539;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t540;
    *(uint8_t*)0x0 = t540;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t541;
    *(uint8_t*)0x0 = t541;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t542;
    *(uint8_t*)0x0 = t542;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t543;
    *(uint8_t*)0x0 = t543;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t544;
    *(uint8_t*)0x0 = t544;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t545;
    *(uint8_t*)0x0 = t545;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t546;
    *(uint8_t*)0x0 = t546;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t547;
    *(uint8_t*)0x0 = t547;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t548;
    *(uint8_t*)0x0 = t548;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t549;
    *(uint8_t*)0x0 = t549;
```
