# Devirtualized pseudocode — chain driver_1403eb9bd

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403eb9bd` |
| seed | `0xab55702dd04904db` |
| insns_emulated | `3485` |
| expected_insns | `895` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x27967d4d549299c4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 883 |
| raw mem_writes | 6165 |
| stmts after lifting | 2144 |
| constant-only writes before fold | 1119 |
| constant-only writes after fold  | 1119 |
| byte-stores coalesced | 116 |
| stmts killed by DCE | 587 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.82 |

## Final register state (meta.final_regs)

```
   rax = 0x27967d4d54928648
   rcx = 0xcf74a6d8fcf72c20
   rdx = 0xff51afd7ed558ccd
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x27967d4d549299c6
```

## CSE common sub-expressions

```
    t1 = (v3052 ^ v2058)
    t2 = (v3393 ^ v3391)
    t3 = (v3397 * v3391)
    t4 = (v3408 >> 0x3c)
    t5 = (v3436 >> 0x6)
    t6 = zext<?>(v3447)
    t7 = (v3440 >> (zext<64>(extract<7:0>(v3410)) & 0x3f))
    t8 = (v3450 ^ v3404)
    t9 = (v3466 ^ v3464)
   t10 = (v3468 * v3464)
   t11 = (v3479 >> 0x3c)
   t12 = (v3488 >> 0x6)
   t13 = zext<?>(v3499)
   t14 = (v3492 >> (zext<64>(extract<7:0>(v3481)) & 0x3f))
   t15 = (v3457 * v3391)
   t16 = (v3528 ^ v3513)
   t17 = (v3530 * v3513)
   t18 = (v3541 >> 0x3c)
   t19 = (v3550 >> 0x6)
   t20 = zext<?>(v3561)
   t21 = (v3554 >> (zext<64>(extract<7:0>(v3543)) & 0x3f))
   t22 = (v3502 ^ v3475)
   t23 = (v3571 * v3464)
   t24 = (v3564 ^ v3537)
   t25 = (v3582 * v3513)
   t26 = (v3589 ^ v3509)
   t27 = (v3613 ^ v3600)
   t28 = (v3615 * v3600)
   t29 = (v3626 >> 0x3c)
   t30 = (v3635 >> 0x6)
   t31 = zext<?>(v3646)
   t32 = (v3639 >> (zext<64>(extract<7:0>(v3628)) & 0x3f))
   t33 = (v3656 ^ v3593)
   t34 = (v3649 ^ v3622)
   t35 = (v3665 * v3600)
   t36 = (v3672 ^ v3509)
   t37 = (v3683 ^ v3676)
   t38 = (v3578 ^ v3509)
   t39 = (v3710 + v3692)
   t40 = (v3685 | v3658)
   t41 = concat(0x0, ((v3732 == 1) ? 0x1 : 0x0))
   t42 = (v3738 ^ v3736)
   t43 = (v3740 * v3736)
   t44 = (v3751 >> 0x3c)
   t45 = (v3760 >> 0x6)
   t46 = zext<?>(v3771)
   t47 = (v3764 >> (zext<64>(extract<7:0>(v3753)) & 0x3f))
   t48 = (v3774 ^ v3747)
   t49 = (v3781 * v3736)
   t50 = (v3788 ^ v3509)
   t51 = concat(0x0, ((v3807 == 1) ? 0x1 : 0x0))
   t52 = zext<?>(v3813)
   t53 = (v3712 * v3821)
   t54 = (v4080 - v4056)
   t55 = (v4090 + v4056)
   t56 = (v4307 - v4299)
   t57 = (v4317 + v4309)
   t58 = (v4333 ^ v4331)
   t59 = (v4337 * v4331)
   t60 = (v4348 >> 0x3c)
   t61 = (v4385 >> 0x20)
   t62 = zext<?>(v4396)
   t63 = (v4389 >> (zext<64>(extract<7:0>(v4350)) & 0x3f))
   t64 = (v4399 ^ v4344)
   t65 = (v4418 * v4331)
   t66 = (v4431 ^ v4429)
   t67 = (v4433 * v4429)
   t68 = (v4444 >> 0x3c)
   t69 = (v4453 >> 0x20)
   t70 = zext<?>(v4464)
   t71 = (v4457 >> (zext<64>(extract<7:0>(v4446)) & 0x3f))
   t72 = (v4467 ^ v4440)
   t73 = (v4474 * v4429)
   t74 = (v4481 ^ v4425)
   t75 = (v4492 ^ v4485)
   t76 = (v4516 ^ v4514)
   t77 = (v4518 * v4514)
   t78 = (v4529 >> 0x3c)
   t79 = (v4538 >> 0x20)
   t80 = zext<?>(v4549)
   t81 = (v4542 >> (zext<64>(extract<7:0>(v4531)) & 0x3f))
   t82 = (v4552 ^ v4525)
   t83 = (v4559 * v4514)
   t84 = (v4566 ^ v4425)
   t85 = (v4577 ^ v4570)
   t86 = (v4608 - v4410)
   t87 = (v4637 | v4579)
   t88 = concat(extract<63:8>(v4501), ((v4644 == 1) ? 0x1 : 0x0))
   t89 = (v4661 ^ v4648)
   t90 = (v4663 * v4648)
   t91 = (v4674 >> 0x3c)
   t92 = (v4683 >> 0x20)
   t93 = zext<?>(v4694)
   t94 = (v4687 >> (zext<64>(extract<7:0>(v4676)) & 0x3f))
   t95 = concat(extract<63:8>(v4501), (((v4644 == 1) ? 0x1 : 0x0) & 0x1))
   t96 = (v4697 ^ v4670)
   t97 = (v4836 * v4648)
   t98 = (v4843 ^ v4425)
   t99 = (v4854 ^ v4847)
  t100 = concat(0x0, ((v4868 == 1) ? 0x1 : 0x0))
  t101 = (v4887 ^ v4885)
  t102 = (v4889 * v4885)
  t103 = (v4900 >> 0x3c)
  t104 = (v4909 >> 0x20)
  t105 = zext<?>(v4920)
  t106 = (v4913 >> (zext<64>(extract<7:0>(v4902)) & 0x3f))
  t107 = zext<?>(v4931)
  t108 = zext<?>(v4934)
  t109 = (v4923 ^ v4896)
  t110 = (v4955 * v4885)
  t111 = (v4962 ^ v4425)
  t112 = (v4966 - v4410)
  t113 = (v4973 - v4635)
  t114 = (v5002 + v4994)
  t115 = (v5004 * v4942)
  t116 = (v4981 + v5228)
  t117 = (v5243 + v4410)
  t118 = (v5253 - v5245)
  t119 = (v5440 - v4410)
  t120 = (v5447 - v4635)
  t121 = (v5455 - v5228)
  t122 = (v5479 + v5471)
  t123 = (v5245 + v4706)
  t124 = (v5505 + v5497)
  t125 = (v5553 * v5549)
  t126 = (v5559 + v5555)
  t127 = (v5555 - v5569)
  t128 = (v5609 + v5601)
  t129 = (v5627 * v5551)
  t130 = (v5569 + v5629)
  t131 = (v5682 | v4618)
  t132 = (v5666 * v5684)
  t133 = (v5658 + v5702)
  t134 = (v5674 - v5702)
  t135 = (v6202 | v4579)
  t136 = (v6204 | v4494)
  t137 = concat(0x7fff001fee, ((v6231 == 0) ? 0x1 : 0x0))
  t138 = concat(0x7fff001fee, (((v6231 == 0) ? 0x1 : 0x0) & 0xf0))
  t139 = zext<?>(v6278)
  t140 = (v6288 - v6195)
  t141 = (v6290 * v6281)
  t142 = (v6298 + v6195)
  t143 = (v6388 * v3814)
  t144 = (v6394 + v6390)
  t145 = (v6390 - v6406)
  t146 = (v6429 + v6421)
  t147 = (v6451 + v6443)
  t148 = (v6443 - v6461)
  t149 = (v6473 + v6465)
  t150 = (v6475 * v4935)
  t151 = (v6465 - v6483)
  t152 = (v6512 + v6504)
  t153 = (v6533 | v5684)
  t154 = (v6554 * v6547)
  t155 = (v6560 + v6556)
  t156 = (v6562 * v3987)
  t157 = (v6585 * v6547)
  t158 = (v6591 + v6587)
  t159 = (v6593 * v4335)
  t160 = (v6627 ^ v6671)
  t161 = (v6646 & v6673)
  t162 = (v6673 >> 0x2e)
  t163 = (v6694 - v6687)
  t164 = (v6696 * v6281)
  t165 = (v6704 + v6687)
  t166 = (v6731 * v6281)
  t167 = (v6739 + v6727)
  t168 = (v6764 * v6771)
  t169 = (v6773 * v6547)
  t170 = (v6777 + v5629)
  t171 = (v6800 - v2792)
  t172 = (v6802 - v2965)
  t173 = (v6820 + v6818)
  t174 = (v6822 * v6281)
  t175 = (v6830 + v3004)
  t176 = (v6853 * v6547)
  t177 = (v6859 + v6855)
  t178 = (v6861 * v6671)
  t179 = (v6771 - v6886)
  t180 = (v6896 + v6886)
  t181 = (v6908 - v6900)
  t182 = (v6680 - v6900)
  t183 = (v6932 * v5684)
  t184 = (v6944 + v6940)
  t185 = (v6952 - v6940)
  t186 = (v7028 + v3692)
  t187 = (v7049 * v3814)
  t188 = (v7063 + v7055)
  t189 = (v7051 + v3327)
  t190 = (v7077 + v6406)
  t191 = (v7093 + v6461)
  t192 = (v7101 + v6483)
  t193 = (v7133 + v7125)
  t194 = (v7135 + v5530)
  t195 = (v7313 << 0x39)
  t196 = (v7317 | v4814)
  t197 = (v7209 << 0x2e)
  t198 = (v7331 | v7235)
  t199 = (v7347 * v7345)
  t200 = (v7353 >> 0x20)
  t201 = (v7362 >> 0x3c)
  t202 = (v7355 >> (zext<64>(extract<7:0>(v7364)) & 0x3f))
  t203 = (v7371 ^ v7349)
  t204 = (v7378 * v7345)
  t205 = (v7385 ^ v7338)
  t206 = (v7409 * v7389)
  t207 = (v7415 ^ v7338)
  t208 = (v7417 ^ v7411)
  t209 = (v7389 * v7315)
  t210 = (v7435 - v7431)
  t211 = extract<63:56>(v2048)
  t212 = extract<55:48>(v2048)
  t213 = extract<47:40>(v2048)
  t214 = extract<39:32>(v2048)
  t215 = extract<31:24>(v2048)
  t216 = extract<23:16>(v2048)
  t217 = extract<15:8>(v2048)
  t218 = extract<63:56>(v2050)
  t219 = extract<55:48>(v2050)
  t220 = extract<47:40>(v2050)
  t221 = extract<39:32>(v2050)
  t222 = extract<31:24>(v2050)
  t223 = extract<23:16>(v2050)
  t224 = extract<15:8>(v2050)
  t225 = extract<63:56>(v2054)
  t226 = extract<55:48>(v2054)
  t227 = extract<47:40>(v2054)
  t228 = extract<39:32>(v2054)
  t229 = extract<31:24>(v2054)
  t230 = extract<23:16>(v2054)
  t231 = extract<15:8>(v2054)
  t232 = extract<63:56>(v2058)
  t233 = extract<55:48>(v2058)
  t234 = extract<47:40>(v2058)
  t235 = extract<39:32>(v2058)
  t236 = extract<31:24>(v2058)
  t237 = extract<23:16>(v2058)
  t238 = extract<15:8>(v2058)
  t239 = extract<63:56>(v2056)
  t240 = extract<55:48>(v2056)
  t241 = extract<47:40>(v2056)
  t242 = extract<39:32>(v2056)
  t243 = extract<31:24>(v2056)
  t244 = extract<23:16>(v2056)
  t245 = extract<15:8>(v2056)
  t246 = extract<63:56>(v2051)
  t247 = extract<55:48>(v2051)
  t248 = extract<47:40>(v2051)
  t249 = extract<39:32>(v2051)
  t250 = extract<31:24>(v2051)
  t251 = extract<23:16>(v2051)
  t252 = extract<15:8>(v2051)
  t253 = extract<63:56>(v2053)
  t254 = extract<55:48>(v2053)
  t255 = extract<47:40>(v2053)
  t256 = extract<39:32>(v2053)
  t257 = extract<31:24>(v2053)
  t258 = extract<23:16>(v2053)
  t259 = extract<15:8>(v2053)
  t260 = extract<63:56>(v2055)
  t261 = extract<55:48>(v2055)
  t262 = extract<47:40>(v2055)
  t263 = extract<39:32>(v2055)
  t264 = extract<31:24>(v2055)
  t265 = extract<23:16>(v2055)
  t266 = extract<15:8>(v2055)
  t267 = extract<63:56>(v2057)
  t268 = extract<55:48>(v2057)
  t269 = extract<47:40>(v2057)
  t270 = extract<39:32>(v2057)
  t271 = extract<31:24>(v2057)
  t272 = extract<23:16>(v2057)
  t273 = extract<15:8>(v2057)
  t274 = extract<63:56>(v2403)
  t275 = extract<55:48>(v2403)
  t276 = extract<47:40>(v2403)
  t277 = extract<39:32>(v2403)
  t278 = extract<31:24>(v2403)
  t279 = extract<23:16>(v2403)
  t280 = extract<15:8>(v2403)
  t281 = extract<63:56>(v2059)
  t282 = extract<55:48>(v2059)
  t283 = extract<47:40>(v2059)
  t284 = extract<39:32>(v2059)
  t285 = extract<31:24>(v2059)
  t286 = extract<23:16>(v2059)
  t287 = extract<15:8>(v2059)
  t288 = extract<63:56>(v2049)
  t289 = extract<55:48>(v2049)
  t290 = extract<47:40>(v2049)
  t291 = extract<39:32>(v2049)
  t292 = extract<31:24>(v2049)
  t293 = extract<23:16>(v2049)
  t294 = extract<15:8>(v2049)
  t295 = extract<63:56>(v3060)
  t296 = extract<55:48>(v3060)
  t297 = extract<47:40>(v3060)
  t298 = extract<39:32>(v3060)
  t299 = extract<31:24>(v3060)
  t300 = extract<23:16>(v3060)
  t301 = extract<15:8>(v3060)
  t302 = extract<31:0>(v3410)
  t303 = extract<31:0>(v3481)
  t304 = extract<31:0>(v3543)
  t305 = extract<63:56>(v3395)
  t306 = extract<55:48>(v3395)
  t307 = extract<47:40>(v3395)
  t308 = extract<39:32>(v3395)
  t309 = extract<31:24>(v3395)
  t310 = extract<23:16>(v3395)
  t311 = extract<15:8>(v3395)
  t312 = extract<31:0>(v3628)
  t313 = extract<63:56>(v3692)
  t314 = extract<55:48>(v3692)
  t315 = extract<47:40>(v3692)
  t316 = extract<39:32>(v3692)
  t317 = extract<31:24>(v3692)
  t318 = extract<23:16>(v3692)
  t319 = extract<15:8>(v3692)
  t320 = extract<31:0>(v3753)
  t321 = (v3792 - v3799)
  t322 = (extract<31:0>(v3811) & extract<31:0>(v3734))
  t323 = extract<63:56>(v3814)
  t324 = extract<55:48>(v3814)
  t325 = extract<47:40>(v3814)
  t326 = extract<39:32>(v3814)
  t327 = extract<31:24>(v3813)
  t328 = extract<23:16>(v3813)
  t329 = extract<15:8>(v3813)
  t330 = extract<31:0>(v4350)
  t331 = extract<31:0>(v4446)
  t332 = extract<63:56>(v4494)
  t333 = extract<55:48>(v4494)
  t334 = extract<47:40>(v4494)
  t335 = extract<39:32>(v4494)
  t336 = extract<31:24>(v4494)
  t337 = extract<23:16>(v4494)
  t338 = extract<15:8>(v4494)
  t339 = extract<31:0>(v4531)
  t340 = extract<63:56>(v4579)
  t341 = extract<55:48>(v4579)
  t342 = extract<47:40>(v4579)
  t343 = extract<39:32>(v4579)
  t344 = extract<31:24>(v4579)
  t345 = extract<23:16>(v4579)
  t346 = extract<15:8>(v4579)
  t347 = extract<63:56>(v4335)
  t348 = extract<55:48>(v4335)
  t349 = extract<47:40>(v4335)
  t350 = extract<39:32>(v4335)
  t351 = extract<31:24>(v4335)
  t352 = extract<23:16>(v4335)
  t353 = extract<15:8>(v4335)
  t354 = extract<31:0>(v4676)
  t355 = extract<63:56>(v4719)
  t356 = extract<55:48>(v4719)
  t357 = extract<47:40>(v4719)
  t358 = extract<39:32>(v4719)
  t359 = extract<31:24>(v4719)
  t360 = extract<23:16>(v4719)
  t361 = extract<15:8>(v4719)
  t362 = extract<63:56>(v4732)
  t363 = extract<55:48>(v4732)
  t364 = extract<47:40>(v4732)
  t365 = extract<39:32>(v4732)
  t366 = extract<31:24>(v4732)
  t367 = extract<23:16>(v4732)
  t368 = extract<15:8>(v4732)
  t369 = extract<63:56>(v4747)
  t370 = extract<55:48>(v4747)
  t371 = extract<47:40>(v4747)
  t372 = extract<39:32>(v4747)
  t373 = extract<31:24>(v4747)
  t374 = extract<23:16>(v4747)
  t375 = extract<15:8>(v4747)
  t376 = extract<63:56>(v4760)
  t377 = extract<55:48>(v4760)
  t378 = extract<47:40>(v4760)
  t379 = extract<39:32>(v4760)
  t380 = extract<31:24>(v4760)
  t381 = extract<23:16>(v4760)
  t382 = extract<15:8>(v4760)
  t383 = extract<63:56>(v4773)
  t384 = extract<55:48>(v4773)
  t385 = extract<47:40>(v4773)
  t386 = extract<39:32>(v4773)
  t387 = extract<31:24>(v4773)
  t388 = extract<23:16>(v4773)
  t389 = extract<15:8>(v4773)
  t390 = extract<63:56>(v4786)
  t391 = extract<55:48>(v4786)
  t392 = extract<47:40>(v4786)
  t393 = extract<39:32>(v4786)
  t394 = extract<31:24>(v4786)
  t395 = extract<23:16>(v4786)
  t396 = extract<15:8>(v4786)
  t397 = extract<63:56>(v4799)
  t398 = extract<55:48>(v4799)
  t399 = extract<47:40>(v4799)
  t400 = extract<39:32>(v4799)
  t401 = extract<31:24>(v4799)
  t402 = extract<23:16>(v4799)
  t403 = extract<15:8>(v4799)
  t404 = extract<63:56>(v4863)
  t405 = extract<55:48>(v4863)
  t406 = extract<47:40>(v4863)
  t407 = extract<39:32>(v4863)
  t408 = extract<31:24>(v4863)
  t409 = extract<23:16>(v4863)
  t410 = extract<15:8>(v4863)
  t411 = extract<31:0>(v4902)
  t412 = (((v4644 == 1) ? 0x1 : 0x0) & 0x1)
  t413 = zext<?>(v4930)
  t414 = (extract<31:0>(v4883) & v4931)
  t415 = extract<63:56>(v4935)
  t416 = extract<55:48>(v4935)
  t417 = extract<47:40>(v4935)
  t418 = extract<39:32>(v4935)
  t419 = extract<31:24>(v4934)
  t420 = extract<23:16>(v4934)
  t421 = extract<15:8>(v4934)
  t422 = extract<63:56>(v4635)
  t423 = extract<55:48>(v4635)
  t424 = extract<47:40>(v4635)
  t425 = extract<39:32>(v4635)
  t426 = extract<31:24>(v4635)
  t427 = extract<23:16>(v4635)
  t428 = extract<15:8>(v4635)
  t429 = extract<63:56>(v5530)
  t430 = extract<55:48>(v5530)
  t431 = extract<47:40>(v5530)
  t432 = extract<39:32>(v5530)
  t433 = extract<31:24>(v5530)
  t434 = extract<23:16>(v5530)
  t435 = extract<15:8>(v5530)
  t436 = extract<63:56>(v5629)
  t437 = extract<55:48>(v5629)
  t438 = extract<47:40>(v5629)
  t439 = extract<39:32>(v5629)
  t440 = extract<31:24>(v5629)
  t441 = extract<23:16>(v5629)
  t442 = extract<15:8>(v5629)
  t443 = extract<63:56>(v5684)
  t444 = extract<55:48>(v5684)
  t445 = extract<47:40>(v5684)
  t446 = extract<39:32>(v5684)
  t447 = extract<31:24>(v5684)
  t448 = extract<23:16>(v5684)
  t449 = extract<15:8>(v5684)
  t450 = extract<63:56>(v6235)
  t451 = extract<55:48>(v6235)
  t452 = extract<47:40>(v6235)
  t453 = extract<39:32>(v6235)
  t454 = extract<31:24>(v6235)
  t455 = extract<23:16>(v6235)
  t456 = extract<15:8>(v6235)
  t457 = extract<63:56>(v5744)
  t458 = extract<55:48>(v5744)
  t459 = extract<47:40>(v5744)
  t460 = extract<39:32>(v5744)
  t461 = extract<31:24>(v5744)
  t462 = extract<23:16>(v5744)
  t463 = extract<15:8>(v5744)
  t464 = (((v6231 == 0) ? 0x1 : 0x0) & 0xf0)
  t465 = zext<?>(v6277)
  t466 = extract<63:56>(v6302)
  t467 = extract<55:48>(v6302)
  t468 = extract<47:40>(v6302)
  t469 = extract<39:32>(v6302)
  t470 = extract<31:24>(v6302)
  t471 = extract<23:16>(v6302)
  t472 = extract<15:8>(v6302)
  t473 = extract<63:56>(v6406)
  t474 = extract<55:48>(v6406)
  t475 = extract<47:40>(v6406)
  t476 = extract<39:32>(v6406)
  t477 = extract<31:24>(v6406)
  t478 = extract<23:16>(v6406)
  t479 = extract<15:8>(v6406)
  t480 = extract<63:56>(v6570)
  t481 = extract<55:48>(v6570)
  t482 = extract<47:40>(v6570)
  t483 = extract<39:32>(v6570)
  t484 = extract<31:24>(v6570)
  t485 = extract<23:16>(v6570)
  t486 = extract<15:8>(v6570)
  t487 = extract<63:56>(v6601)
  t488 = extract<55:48>(v6601)
  t489 = extract<47:40>(v6601)
  t490 = extract<39:32>(v6601)
  t491 = extract<31:24>(v6601)
  t492 = extract<23:16>(v6601)
  t493 = extract<15:8>(v6601)
  t494 = extract<63:56>(v6708)
  t495 = extract<55:48>(v6708)
  t496 = extract<47:40>(v6708)
  t497 = extract<39:32>(v6708)
  t498 = extract<31:24>(v6708)
  t499 = extract<23:16>(v6708)
  t500 = extract<15:8>(v6708)
  t501 = extract<63:56>(v6743)
  t502 = extract<55:48>(v6743)
  t503 = extract<47:40>(v6743)
  t504 = extract<39:32>(v6743)
  t505 = extract<31:24>(v6743)
  t506 = extract<23:16>(v6743)
  t507 = extract<15:8>(v6743)
  t508 = extract<63:56>(v6781)
  t509 = extract<55:48>(v6781)
  t510 = extract<47:40>(v6781)
  t511 = extract<39:32>(v6781)
  t512 = extract<31:24>(v6781)
  t513 = extract<23:16>(v6781)
  t514 = extract<15:8>(v6781)
  t515 = extract<63:56>(v6834)
  t516 = extract<55:48>(v6834)
  t517 = extract<47:40>(v6834)
  t518 = extract<39:32>(v6834)
  t519 = extract<31:24>(v6834)
  t520 = extract<23:16>(v6834)
  t521 = extract<15:8>(v6834)
  t522 = extract<63:56>(v6869)
  t523 = extract<55:48>(v6869)
  t524 = extract<47:40>(v6869)
  t525 = extract<39:32>(v6869)
  t526 = extract<31:24>(v6869)
  t527 = extract<23:16>(v6869)
  t528 = extract<15:8>(v6869)
  t529 = extract<63:56>(v6980)
  t530 = extract<55:48>(v6980)
  t531 = extract<47:40>(v6980)
  t532 = extract<39:32>(v6980)
  t533 = extract<31:24>(v6980)
  t534 = extract<23:16>(v6980)
  t535 = extract<15:8>(v6980)
  t536 = extract<63:56>(v7030)
  t537 = extract<55:48>(v7030)
  t538 = extract<47:40>(v7030)
  t539 = extract<39:32>(v7030)
  t540 = extract<31:24>(v7030)
  t541 = extract<23:16>(v7030)
  t542 = extract<15:8>(v7030)
  t543 = extract<63:56>(v7191)
  t544 = extract<55:48>(v7191)
  t545 = extract<47:40>(v7191)
  t546 = extract<39:32>(v7191)
  t547 = extract<31:24>(v7191)
  t548 = extract<23:16>(v7191)
  t549 = extract<15:8>(v7191)
  t550 = extract<63:56>(v7199)
  t551 = extract<55:48>(v7199)
  t552 = extract<47:40>(v7199)
  t553 = extract<39:32>(v7199)
  t554 = extract<31:24>(v7199)
  t555 = extract<23:16>(v7199)
  t556 = extract<15:8>(v7199)
  t557 = extract<63:56>(v7231)
  t558 = extract<55:48>(v7231)
  t559 = extract<47:40>(v7231)
  t560 = extract<39:32>(v7231)
  t561 = extract<31:24>(v7231)
  t562 = extract<23:16>(v7231)
  t563 = extract<15:8>(v7231)
  t564 = extract<63:56>(v7229)
  t565 = extract<55:48>(v7229)
  t566 = extract<47:40>(v7229)
  t567 = extract<39:32>(v7229)
  t568 = extract<31:24>(v7229)
  t569 = extract<23:16>(v7229)
  t570 = extract<15:8>(v7229)
  t571 = extract<63:56>(v7185)
  t572 = extract<55:48>(v7185)
  t573 = extract<47:40>(v7185)
  t574 = extract<39:32>(v7185)
  t575 = extract<31:24>(v7185)
  t576 = extract<23:16>(v7185)
  t577 = extract<15:8>(v7185)
  t578 = extract<7:0>(v7437)
  t579 = (0x2 * extract<7:0>(v7437))
  t580 = (0x3 * extract<7:0>(v7437))
  t581 = (0x4 * extract<7:0>(v7437))
  t582 = (0x5 * extract<7:0>(v7437))
  t583 = (0x6 * extract<7:0>(v7437))
  t584 = (0x7 * extract<7:0>(v7437))
  t585 = (0x8 * extract<7:0>(v7437))
  t586 = (0x9 * extract<7:0>(v7437))
  t587 = (0xa * extract<7:0>(v7437))
  t588 = (0xb * extract<7:0>(v7437))
  t589 = (0xc * extract<7:0>(v7437))
  t590 = (0xd * extract<7:0>(v7437))
  t591 = (0xe * extract<7:0>(v7437))
  t592 = (0xf * extract<7:0>(v7437))
  t593 = (0x10 * extract<7:0>(v7437))
  t594 = (0x11 * extract<7:0>(v7437))
  t595 = (0x12 * extract<7:0>(v7437))
  t596 = (0x13 * extract<7:0>(v7437))
  t597 = (0x14 * extract<7:0>(v7437))
  t598 = (0x15 * extract<7:0>(v7437))
  t599 = (0x16 * extract<7:0>(v7437))
  t600 = (0x17 * extract<7:0>(v7437))
  t601 = (0x18 * extract<7:0>(v7437))
  t602 = (0x19 * extract<7:0>(v7437))
  t603 = (0x1a * extract<7:0>(v7437))
  t604 = (0x1b * extract<7:0>(v7437))
  t605 = (0x1c * extract<7:0>(v7437))
  t606 = (0x1d * extract<7:0>(v7437))
  t607 = (0x1e * extract<7:0>(v7437))
  t608 = (0x1f * extract<7:0>(v7437))
  t609 = (0x20 * extract<7:0>(v7437))
  t610 = (0x21 * extract<7:0>(v7437))
  t611 = (0x22 * extract<7:0>(v7437))
  t612 = (0x23 * extract<7:0>(v7437))
  t613 = (0x24 * extract<7:0>(v7437))
  t614 = (0x25 * extract<7:0>(v7437))
  t615 = (0x26 * extract<7:0>(v7437))
  t616 = (0x27 * extract<7:0>(v7437))
  t617 = (0x28 * extract<7:0>(v7437))
  t618 = (0x29 * extract<7:0>(v7437))
  t619 = (0x2a * extract<7:0>(v7437))
  t620 = (0x2b * extract<7:0>(v7437))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1413312d6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14278cc01: mov rbp, rsp
    rbp = v2770;

    // 0x14278cc0b: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x14278cc13: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x14278cc32: mov rcx, rax
    rcx = v2807;

    // 0x14278cc6c: mov r11, r10
    r11 = v2871;

    // 0x14278cc85: mov r10, rdi
    r10 = v2852;

    // 0x14278cc96: add r9, rcx
    r9 = v2917;

    // 0x14278cd0a: xor rdx, qword ptr [r12 + 0x88]
    rdx = t1;

    // 0x14278cd53: imul r9, rdi
    r9 = v3125;

    // 0x14278cd77: imul rdx, r11
    rdx = v3164;

    // 0x14278cd9c: add r9, rcx
    r9 = v3221;

    // 0x14278cdd0: imul rdx, rdi
    rdx = v3280;

    // 0x14278cdf4: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x14278ce16: imul rsi, r11
    rsi = v3319;

    // 0x14278ce24: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14278ce33: mov rsi, rax
    rsi = v3389;

    // 0x14278ce36: mov r11, rax
    r11 = v3389;

    // 0x14278ce39: xor rsi, r9
    rsi = t2;

    // 0x14278ce3c: imul rsi, r9
    rsi = t3;

    // 0x14278ce40: mov rdx, rsi
    rdx = v3404;

    // 0x14278ce43: shr rdx, 0x3c
    rdx = t4;

    // 0x14278ce4a: mov r14, r8
    r14 = v2794;

    // 0x14278ce51: mov r8, rsi
    r8 = v3404;

    // 0x14278ce56: shr r8, cl
    r8 = t5;

    // 0x14278ce59: mov ecx, edx
    rcx = t6;

    // 0x14278ce5b: shr r8, cl
    r8 = t7;

    // 0x14278ce5e: xor r8, rsi
    r8 = t8;

    // 0x14278ce6b: mov r10, r11
    r10 = v3395;

    // 0x14278ce6e: xor r10, rsi
    r10 = t9;

    // 0x14278ce71: imul r10, rsi
    r10 = t10;

    // 0x14278ce75: mov rdx, r10
    rdx = v3475;

    // 0x14278ce78: shr rdx, 0x3c
    rdx = t11;

    // 0x14278ce7c: mov rbx, r10
    rbx = v3475;

    // 0x14278ce81: shr rbx, cl
    rbx = t12;

    // 0x14278ce84: mov ecx, edx
    rcx = t13;

    // 0x14278ce86: shr rbx, cl
    rbx = t14;

    // 0x14278ce89: imul r8, r9
    r8 = t15;

    // 0x14278ce97: mov r13, r12
    r13 = v2673;

    // 0x14278ce9e: mov r12, r11
    r12 = v3395;

    // 0x14278cea1: xor r12, r15
    r12 = t16;

    // 0x14278cea4: imul r12, r15
    r12 = t17;

    // 0x14278cea8: mov rdx, r12
    rdx = v3537;

    // 0x14278ceab: shr rdx, 0x3c
    rdx = t18;

    // 0x14278ceaf: mov r9, r12
    r9 = v3537;

    // 0x14278ceb4: shr r9, cl
    r9 = t19;

    // 0x14278ceb7: mov ecx, edx
    rcx = t20;

    // 0x14278ceb9: shr r9, cl
    r9 = t21;

    // 0x14278cebc: xor rbx, r10
    rbx = t22;

    // 0x14278cebf: imul rbx, rsi
    rbx = t23;

    // 0x14278cec3: xor r9, r12
    r9 = t24;

    // 0x14278cec6: imul r9, r15
    r9 = t25;

    // 0x14278ceca: xor r9, r8
    r9 = t26;

    // 0x14278cedb: mov r10, r11
    r10 = v3395;

    // 0x14278cede: xor r10, rsi
    r10 = t27;

    // 0x14278cee1: imul r10, rsi
    r10 = t28;

    // 0x14278cee5: mov rdx, r10
    rdx = v3622;

    // 0x14278cee8: shr rdx, 0x3c
    rdx = t29;

    // 0x14278ceec: mov r15, r10
    r15 = v3622;

    // 0x14278cef1: shr r15, cl
    r15 = t30;

    // 0x14278cef4: mov ecx, edx
    rcx = t31;

    // 0x14278cef6: shr r15, cl
    r15 = t32;

    // 0x14278cf03: xor rcx, r9
    rcx = t33;

    // 0x14278cf06: xor r15, r10
    r15 = t34;

    // 0x14278cf09: imul r15, rsi
    r15 = t35;

    // 0x14278cf0d: xor r15, r8
    r15 = t36;

    // 0x14278cf1a: xor rdx, r15
    rdx = t37;

    // 0x14278cf1d: xor rbx, r8
    rbx = t38;

    // 0x14278cf31: add rsi, rbx
    rsi = t39;

    // 0x14278cf37: or rdx, rcx
    rdx = t40;

    // 0x14278cf3a: sete r9b
    r9 = t41;

    // 0x14278cf48: mov r15, r11
    r15 = v3395;

    // 0x14278cf4b: xor r15, r10
    r15 = t42;

    // 0x14278cf4e: imul r15, r10
    r15 = t43;

    // 0x14278cf52: mov rdx, r15
    rdx = v3747;

    // 0x14278cf55: shr rdx, 0x3c
    rdx = t44;

    // 0x14278cf59: mov r12, r15
    r12 = v3747;

    // 0x14278cf5e: shr r12, cl
    r12 = t45;

    // 0x14278cf61: mov ecx, edx
    rcx = t46;

    // 0x14278cf63: shr r12, cl
    r12 = t47;

    // 0x14278cf66: xor r12, r15
    r12 = t48;

    // 0x14278cf69: imul r12, r10
    r12 = t49;

    // 0x14278cf6d: xor r12, r8
    r12 = t50;

    // 0x14278cf82: sete al
    rax = t51;

    // 0x14278cf85: and eax, r9d
    rax = t52;

    // 0x14278cf88: mov rbx, rax
    rbx = v3814;

    // 0x14278cf9d: mov r10, rax
    r10 = v3834;

    // 0x14278cfa0: mov r12, rax
    r12 = v3834;

    // 0x14278cfaa: mov rdx, r10
    rdx = v3849;

    // 0x14278cfb1: mov r11, r14
    r11 = v3419;

    // 0x14278cfbb: mov r9, r10
    r9 = v3849;

    // 0x14278cfd9: mov r15, r12
    r15 = v3840;

    // 0x14278cfe3: mov rdx, r15
    rdx = v3923;

    // 0x14278cfea: mov r8, r15
    r8 = v3923;

    // 0x14278d018: mov r15, r12
    r15 = v3840;

    // 0x14278d01b: mov r13, r12
    r13 = v3840;

    // 0x14278d025: mov rdx, r15
    rdx = v3996;

    // 0x14278d02c: mov r12, r15
    r12 = v3996;

    // 0x14278d050: imul rsi, rbx
    rsi = t53;

    // 0x14278d067: sub r9, rsi
    r9 = t54;

    // 0x14278d06a: imul r9, rdx
    r9 = v4082;

    // 0x14278d07f: mov rbx, r13
    rbx = v3987;

    // 0x14278d089: mov r12, r13
    r12 = v3987;

    // 0x14278d093: mov rdx, r12
    rdx = v4127;

    // 0x14278d09a: mov r13, r12
    r13 = v4127;

    // 0x14278d0a4: shr r13, cl
    r13 = v4144;

    // 0x14278d0c6: mov r14, rdx
    r14 = v4202;

    // 0x14278d0d7: mov r12, rbx
    r12 = v4105;

    // 0x14278d0e1: mov rdx, r12
    rdx = v4219;

    // 0x14278d0e8: mov rbx, r12
    rbx = v4219;

    // 0x14278d0f2: shr rbx, cl
    rbx = v4236;

    // 0x14278d10d: add r9, rsi
    r9 = t55;

    // 0x14278d110: mov rax, rbx
    rax = v4281;

    // 0x14278d113: sub rax, r9
    rax = t56;

    // 0x14278d120: add r15, rax
    r15 = t57;

    // 0x14278d123: mov rax, qword ptr [rbp - 0x50]
    rax = v2673;

    // 0x14278d127: mov rax, qword ptr [rax + 0x50]
    rax = v2054;

    // 0x14278d135: mov r10, rax
    r10 = v4329;

    // 0x14278d138: mov r8, rax
    r8 = v4329;

    // 0x14278d13b: xor r10, rdi
    r10 = t58;

    // 0x14278d13e: imul r10, rdi
    r10 = t59;

    // 0x14278d142: mov rdx, r10
    rdx = v4344;

    // 0x14278d145: shr rdx, 0x3c
    rdx = t60;

    // 0x14278d157: mov rsi, r10
    rsi = v4344;

    // 0x14278d15c: shr rsi, cl
    rsi = t61;

    // 0x14278d15f: mov ecx, edx
    rcx = t62;

    // 0x14278d161: shr rsi, cl
    rsi = t63;

    // 0x14278d168: add r15, r9
    r15 = v4299;

    // 0x14278d16b: xor rsi, r10
    rsi = t64;

    // 0x14278d16e: imul rsi, rdi
    rsi = t65;

    // 0x14278d17c: mov r9, r8
    r9 = v4335;

    // 0x14278d17f: xor r9, rdi
    r9 = t66;

    // 0x14278d182: imul r9, rdi
    r9 = t67;

    // 0x14278d186: mov rdx, r9
    rdx = v4440;

    // 0x14278d189: shr rdx, 0x3c
    rdx = t68;

    // 0x14278d18d: mov r10, r9
    r10 = v4440;

    // 0x14278d192: shr r10, cl
    r10 = t69;

    // 0x14278d195: mov ecx, edx
    rcx = t70;

    // 0x14278d197: shr r10, cl
    r10 = t71;

    // 0x14278d19a: xor r10, r9
    r10 = t72;

    // 0x14278d19d: imul r10, rdi
    r10 = t73;

    // 0x14278d1a1: xor r10, rsi
    r10 = t74;

    // 0x14278d1ae: xor rcx, r10
    rcx = t75;

    // 0x14278d1b1: mov rbx, rcx
    rbx = v4494;

    // 0x14278d1c5: mov r9, r8
    r9 = v4335;

    // 0x14278d1c8: xor r9, rdi
    r9 = t76;

    // 0x14278d1cb: imul r9, rdi
    r9 = t77;

    // 0x14278d1cf: mov rdx, r9
    rdx = v4525;

    // 0x14278d1d2: shr rdx, 0x3c
    rdx = t78;

    // 0x14278d1d6: mov r10, r9
    r10 = v4525;

    // 0x14278d1db: shr r10, cl
    r10 = t79;

    // 0x14278d1de: mov ecx, edx
    rcx = t80;

    // 0x14278d1e0: shr r10, cl
    r10 = t81;

    // 0x14278d1e3: xor r10, r9
    r10 = t82;

    // 0x14278d1e6: imul r10, rdi
    r10 = t83;

    // 0x14278d1ea: xor r10, rsi
    r10 = t84;

    // 0x14278d1f7: xor rdx, r10
    rdx = t85;

    // 0x14278d201: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2873;

    // 0x14278d214: sub r9, r15
    r9 = t86;

    // 0x14278d21e: imul r9, rcx
    r9 = v4610;

    // 0x14278d222: mov r14, r9
    r14 = v4631;

    // 0x14278d225: mov rcx, rbx
    rcx = v4501;

    // 0x14278d228: or rcx, rdx
    rcx = t87;

    // 0x14278d22b: sete bl
    rbx = t88;

    // 0x14278d23f: mov r12, r8
    r12 = v4335;

    // 0x14278d242: xor r12, r9
    r12 = t89;

    // 0x14278d245: imul r12, r9
    r12 = t90;

    // 0x14278d249: mov rdx, r12
    rdx = v4670;

    // 0x14278d24c: shr rdx, 0x3c
    rdx = t91;

    // 0x14278d250: mov r13, r12
    r13 = v4670;

    // 0x14278d255: shr r13, cl
    r13 = t92;

    // 0x14278d258: mov ecx, edx
    rcx = t93;

    // 0x14278d25a: shr r13, cl
    r13 = t94;

    // 0x14278d25d: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2673;

    // 0x14278d261: mov rcx, qword ptr [rdx]
    rcx = v2710;

    // 0x14278d268: mov rcx, qword ptr [rdx + 0x30]
    rcx = v2050;

    // 0x14278d273: mov rcx, qword ptr [rdx + 0xe8]
    rcx = v2051;

    // 0x14278d281: mov r10, qword ptr [rdx + 0xf0]
    r10 = v2406;

    // 0x14278d288: mov rcx, qword ptr [rdx + 0xf8]
    rcx = v2053;

    // 0x14278d296: mov rcx, qword ptr [rdx + 0x100]
    rcx = v2055;

    // 0x14278d2a1: mov rcx, qword ptr [rdx + 0x120]
    rcx = v2057;

    // 0x14278d2af: mov rcx, qword ptr [rdx + 0x150]
    rcx = v2403;

    // 0x14278d2bd: mov rcx, qword ptr [rdx + 0x170]
    rcx = v2049;

    // 0x14278d2d5: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3023;

    // 0x14278d2d9: mov r11, qword ptr [rbp - 0x20]
    r11 = v2925;

    // 0x14278d2e1: and bl, dil
    rbx = t95;

    // 0x14278d2e4: xor r13, r12
    r13 = t96;

    // 0x14278d2e7: imul r13, r9
    r13 = t97;

    // 0x14278d2eb: xor r13, rsi
    r13 = t98;

    // 0x14278d2fa: xor rdx, r13
    rdx = t99;

    // 0x14278d304: sete cl
    rcx = t100;

    // 0x14278d307: mov r11, rcx
    r11 = v4881;

    // 0x14278d314: mov r12, r8
    r12 = v4335;

    // 0x14278d317: xor r12, r9
    r12 = t101;

    // 0x14278d31a: imul r12, r9
    r12 = t102;

    // 0x14278d31e: mov rdx, r12
    rdx = v4896;

    // 0x14278d321: shr rdx, 0x3c
    rdx = t103;

    // 0x14278d325: mov r13, r12
    r13 = v4896;

    // 0x14278d32a: shr r13, cl
    r13 = t104;

    // 0x14278d32d: mov ecx, edx
    rcx = t105;

    // 0x14278d32f: shr r13, cl
    r13 = t106;

    // 0x14278d332: movzx eax, bl
    rax = t107;

    // 0x14278d335: and r11d, eax
    r11 = t108;

    // 0x14278d338: mov r8, r11
    r8 = v4935;

    // 0x14278d33f: xor r13, r12
    r13 = t109;

    // 0x14278d342: imul r13, r9
    r13 = t110;

    // 0x14278d346: xor r13, rsi
    r13 = t111;

    // 0x14278d349: sub r13, r15
    r13 = t112;

    // 0x14278d34c: mov r11, r14
    r11 = v4635;

    // 0x14278d353: sub r13, r14
    r13 = t113;

    // 0x14278d360: add r14, r13
    r14 = t114;

    // 0x14278d36d: mov r12, r10
    r12 = v4745;

    // 0x14278d370: xor r12, r9
    r12 = v5012;

    // 0x14278d377: mov rdx, r12
    rdx = v5023;

    // 0x14278d37e: mov rbx, qword ptr [rbp - 0x90]
    rbx = v3862;

    // 0x14278d38b: mov rdi, r12
    rdi = v5023;

    // 0x14278d3a9: mov r13, r10
    r13 = v4745;

    // 0x14278d3ac: xor r13, r12
    r13 = v5086;

    // 0x14278d3b3: mov rdx, r13
    rdx = v5097;

    // 0x14278d3ba: mov r9, r13
    r9 = v5097;

    // 0x14278d3e8: mov rdx, r10
    rdx = v4745;

    // 0x14278d3eb: xor rdx, rdi
    rdx = v5157;

    // 0x14278d3f2: mov rsi, rdx
    rsi = v5168;

    // 0x14278d3f9: mov r13, rdx
    r13 = v5168;

    // 0x14278d403: shr r13, cl
    r13 = v5185;

    // 0x14278d41d: imul r14, r8
    r14 = t115;

    // 0x14278d421: mov r8, qword ptr [rbp - 0x28]
    r8 = v2852;

    // 0x14278d42a: lea r13, [r11 + r14]
    r13 = t116;

    // 0x14278d42e: add r13, r15
    r13 = t117;

    // 0x14278d43b: sub rdi, r13
    rdi = t118;

    // 0x14278d45d: mov r12, r10
    r12 = v4745;

    // 0x14278d460: xor r12, r11
    r12 = v5296;

    // 0x14278d467: mov r8, r12
    r8 = v5307;

    // 0x14278d46e: mov rdx, r12
    rdx = v5307;

    // 0x14278d4a1: mov r12, rdx
    r12 = v5374;

    // 0x14278d4ae: mov r8, r10
    r8 = v4745;

    // 0x14278d4b1: mov r11, r10
    r11 = v4745;

    // 0x14278d4b4: xor r8, rsi
    r8 = v5383;

    // 0x14278d4bb: mov rdx, r8
    rdx = v5396;

    // 0x14278d4c2: mov r10, r8
    r10 = v5396;

    // 0x14278d4d9: sub r10, r15
    r10 = t119;

    // 0x14278d4dc: sub r10, qword ptr [rbp - 0x40]
    r10 = t120;

    // 0x14278d4e0: sub r10, r14
    r10 = t121;

    // 0x14278d4e3: sub r10, rdi
    r10 = v5463;

    // 0x14278d4f0: add rax, r10
    rax = t122;

    // 0x14278d4f3: add r13, qword ptr [rbp - 0x30]
    r13 = t123;

    // 0x14278d4f7: add r13, rdi
    r13 = v5489;

    // 0x14278d504: add rcx, r13
    rcx = t124;

    // 0x14278d50f: add rcx, rax
    rcx = v5507;

    // 0x14278d520: mov rdi, qword ptr [rbp - 0x68]
    rdi = v4760;

    // 0x14278d524: mov rax, rdi
    rax = v5551;

    // 0x14278d527: imul rax, rcx
    rax = t125;

    // 0x14278d52b: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3060;

    // 0x14278d52f: add rsi, rax
    rsi = t126;

    // 0x14278d532: imul rsi, qword ptr [rbp - 0x60]
    rsi = v5561;

    // 0x14278d539: mov r15, rbx
    r15 = v5036;

    // 0x14278d542: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3004;

    // 0x14278d54c: sub rax, rsi
    rax = t127;

    // 0x14278d54f: mov r13, qword ptr [rbp - 8]
    r13 = v3395;

    // 0x14278d553: add r13, rax
    r13 = t128;

    // 0x14278d556: add rdx, rax
    rdx = v5601;

    // 0x14278d563: imul rax, rdi
    rax = t129;

    // 0x14278d56b: add rsi, rax
    rsi = t130;

    // 0x14278d56e: mov rax, qword ptr [rbp - 0x58]
    rax = v4252;

    // 0x14278d576: add rsi, rax
    rsi = v5644;

    // 0x14278d579: sub rdx, rax
    rdx = v5619;

    // 0x14278d57c: sub r13, rax
    r13 = v5611;

    // 0x14278d57f: mov rax, qword ptr [rbp - 0x20]
    rax = v4935;

    // 0x14278d583: or rax, qword ptr [rbp - 0x38]
    rax = t131;

    // 0x14278d58b: imul rdx, rax
    rdx = t132;

    // 0x14278d58f: add rsi, rdx
    rsi = t133;

    // 0x14278d592: sub r13, rdx
    r13 = t134;

    // 0x14278d595: or r12, qword ptr [rbp - 0x18]
    r12 = v5263;

    // 0x14278d5a1: add r13, rsi
    r13 = v5706;

    // 0x14278d5ab: mov rcx, r11
    rcx = v5387;

    // 0x14278d5bc: mov rax, rcx
    rax = v5765;

    // 0x14278d5c2: mov rsi, rax
    rsi = v5776;

    // 0x14278d5e2: mov rax, rcx
    rax = v5795;

    // 0x14278d5ee: add rax, rsi
    rax = v5781;

    // 0x14278d5fd: mov rsi, qword ptr [rbp - 0x100]
    rsi = v3233;

    // 0x14278d604: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v3370;

    // 0x14278d633: mov r10, rax
    r10 = v5821;

    // 0x14278d63a: mov r9, rax
    r9 = v5821;

    // 0x14278d67f: mov r14, rax
    r14 = v5821;

    // 0x14278d6de: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v4863;

    // 0x14278d6e5: or rdx, qword ptr [rbp - 0xb0]
    rdx = t135;

    // 0x14278d6ec: mov rdi, r15
    rdi = v5575;

    // 0x14278d6f8: or rdx, qword ptr [rbp - 0xb8]
    rdx = t136;

    // 0x14278d6ff: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2673;

    // 0x14278d703: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5530;

    // 0x14278d70e: mov rsi, rdx
    rsi = v6233;

    // 0x14278d711: setne dl
    rdx = t137;

    // 0x14278d714: or dl, bl
    rdx = t137;

    // 0x14278d716: and dl, cl
    rdx = t138;

    // 0x14278d718: movzx r9d, dl
    r9 = t139;

    // 0x14278d71c: or r9, qword ptr [rbp - 8]
    r9 = v6279;

    // 0x14278d720: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4719;

    // 0x14278d727: sub rcx, rax
    rcx = t140;

    // 0x14278d72a: imul rcx, r9
    rcx = t141;

    // 0x14278d72e: add rcx, rax
    rcx = t142;

    // 0x14278d73f: mov rax, qword ptr [rbp - 0x30]
    rax = v4706;

    // 0x14278d74d: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4252;

    // 0x14278d766: sub rax, r14
    rax = v6323;

    // 0x14278d776: mov r8, rdx
    r8 = v6378;

    // 0x14278d783: imul r11, qword ptr [rbp - 0x78]
    r11 = t143;

    // 0x14278d792: add rdx, r11
    rdx = t144;

    // 0x14278d795: mov rax, qword ptr [rbp - 0x60]
    rax = v4062;

    // 0x14278d799: imul rdx, rax
    rdx = v6396;

    // 0x14278d7a1: sub r11, rdx
    r11 = t145;

    // 0x14278d7ae: add r13, r11
    r13 = t146;

    // 0x14278d7b5: sub r11, r13
    r11 = v6421;

    // 0x14278d7c2: add r12, r11
    r12 = t147;

    // 0x14278d7c5: imul r12, qword ptr [rbp - 0x38]
    r12 = v6453;

    // 0x14278d7ca: sub r11, r12
    r11 = t148;

    // 0x14278d7d7: add r15, r11
    r15 = t149;

    // 0x14278d7da: imul r15, qword ptr [rbp - 0x20]
    r15 = t150;

    // 0x14278d7df: mov r10, qword ptr [rbp - 0x18]
    r10 = v5263;

    // 0x14278d7eb: sub r11, r15
    r11 = t151;

    // 0x14278d7f8: add rbx, r11
    rbx = t152;

    // 0x14278d7ff: or r10, rax
    r10 = v6404;

    // 0x14278d802: or r10, rcx
    r10 = v6526;

    // 0x14278d805: or r10, qword ptr [rbp - 0x10]
    r10 = t153;

    // 0x14278d809: or r10, qword ptr [rbp - 0x70]
    r10 = v6540;

    // 0x14278d817: imul rax, r10
    rax = t154;

    // 0x14278d825: add rcx, rax
    rcx = t155;

    // 0x14278d828: imul rcx, qword ptr [rbp - 0x108]
    rcx = t156;

    // 0x14278d83e: imul rax, r10
    rax = t157;

    // 0x14278d84c: add rcx, rax
    rcx = t158;

    // 0x14278d84f: imul rcx, qword ptr [rbp - 0xc0]
    rcx = t159;

    // 0x14278d897: mov r8, qword ptr [rbp - 0xc8]
    r8 = v4786;

    // 0x14278d89e: xor rax, r8
    rax = t160;

    // 0x14278d8a1: and rdx, rax
    rdx = t161;

    // 0x14278d8a4: shr rax, cl
    rax = t162;

    // 0x14278d8a7: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4732;

    // 0x14278d8ae: sub rcx, rax
    rcx = t163;

    // 0x14278d8b1: imul rcx, r9
    rcx = t164;

    // 0x14278d8b5: add rcx, rax
    rcx = t165;

    // 0x14278d8bf: mov rax, qword ptr [rbp - 0x80]
    rax = v3023;

    // 0x14278d8c3: mov rcx, qword ptr [rbp - 0x98]
    rcx = v5387;

    // 0x14278d8cd: imul rcx, r9
    rcx = t166;

    // 0x14278d8d1: add rcx, rax
    rcx = t167;

    // 0x14278d8e8: mov rdi, qword ptr [rbp - 0x68]
    rdi = v4760;

    // 0x14278d8ec: imul rax, rdi
    rax = t168;

    // 0x14278d8f0: imul rax, r10
    rax = t169;

    // 0x14278d8f4: add rax, qword ptr [rbp - 0x40]
    rax = t170;

    // 0x14278d8ff: mov rax, qword ptr [rbp - 0xe0]
    rax = v4773;

    // 0x14278d906: sub rax, qword ptr [rbp - 0x118]
    rax = t171;

    // 0x14278d90d: sub rax, qword ptr [rbp - 0x128]
    rax = t172;

    // 0x14278d914: mov rcx, rax
    rcx = v6810;

    // 0x14278d921: add rax, rcx
    rax = t173;

    // 0x14278d924: imul rax, r9
    rax = t174;

    // 0x14278d928: add rax, qword ptr [rbp - 0x88]
    rax = t175;

    // 0x14278d940: imul rax, r10
    rax = t176;

    // 0x14278d94e: add rcx, rax
    rcx = t177;

    // 0x14278d951: imul rcx, r8
    rcx = t178;

    // 0x14278d95c: mov r10, rsi
    r10 = v6259;

    // 0x14278d95f: mov rax, qword ptr [rbp - 0xf0]
    rax = v4747;

    // 0x14278d966: sub rdi, rax
    rdi = t179;

    // 0x14278d969: imul rdi, qword ptr [rbp - 0x60]
    rdi = v6888;

    // 0x14278d96e: add rdi, rax
    rdi = t180;

    // 0x14278d971: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v4799;

    // 0x14278d978: sub rsi, rdi
    rsi = t181;

    // 0x14278d97b: mov rax, qword ptr [rbp - 0x58]
    rax = v4252;

    // 0x14278d983: sub rdx, rdi
    rdx = t182;

    // 0x14278d986: sub rdx, rax
    rdx = v6924;

    // 0x14278d989: imul rdx, qword ptr [rbp - 0x10]
    rdx = t183;

    // 0x14278d98e: add rdi, rax
    rdi = v6900;

    // 0x14278d991: sub rsi, rax
    rsi = v6910;

    // 0x14278d994: add rdi, rdx
    rdi = t184;

    // 0x14278d997: sub rsi, rdx
    rsi = t185;

    // 0x14278d99f: add rsi, rdi
    rsi = v6960;

    // 0x14278d9b3: add rax, r14
    rax = v6999;

    // 0x14278d9b6: add rax, qword ptr [rbp - 0x38]
    rax = v7001;

    // 0x14278d9c1: mov rax, qword ptr [rbp - 0x48]
    rax = v6349;

    // 0x14278d9c5: add rax, qword ptr [rbp - 0x110]
    rax = t186;

    // 0x14278d9dd: imul rax, qword ptr [rbp - 0x78]
    rax = t187;

    // 0x14278d9e2: sub r11, rbx
    r11 = v6504;

    // 0x14278d9ef: add rcx, r11
    rcx = t188;

    // 0x14278d9f7: add rax, qword ptr [rbp - 0x120]
    rax = t189;

    // 0x14278d9fe: add rax, qword ptr [rbp - 0x30]
    rax = t190;

    // 0x14278da02: add rax, r13
    rax = v7085;

    // 0x14278da05: add rax, r12
    rax = t191;

    // 0x14278da08: add rax, r15
    rax = t192;

    // 0x14278da0b: add rax, rbx
    rax = v7109;

    // 0x14278da0e: add rax, rcx
    rax = v7117;

    // 0x14278da1b: add rcx, rax
    rcx = t193;

    // 0x14278da1e: add rcx, qword ptr [rbp - 0x28]
    rcx = t194;

    // 0x14278da22: mov r12, r10
    r12 = v6884;

    // 0x14278da2c: pop rbp
    rbp = v2057;

    // 0x1404240ca: mov rsp, r12
    rsp = v7151;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5744;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6302;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6570;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6601;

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
    r9 = v6708;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6743;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6781;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6834;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v6869;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6980;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140015ed3: mov rsi, rcx
    rsi = v7179;

    // 0x140015ee0: shl rsi, 0x39
    rsi = t195;

    // 0x140015ee4: or rsi, qword ptr [rsp + 0x70]
    rsi = t196;

    // 0x140015ee9: shl r9, 0x2e
    r9 = t197;

    // 0x140015eed: or r9, rdx
    r9 = t198;

    // 0x140015ef0: movabs rdx, 0xff51afd7ed558ccd
    rdx = 0xff51afd7ed558ccd;

    // 0x140015efa: mov r10, r9
    r10 = v7338;

    // 0x140015efd: imul r10, rdx
    r10 = t199;

    // 0x140015f01: mov rbx, r10
    rbx = v7349;

    // 0x140015f04: shr rbx, 0x20
    rbx = t200;

    // 0x140015f08: mov rcx, r10
    rcx = v7349;

    // 0x140015f0b: shr rcx, 0x3c
    rcx = t201;

    // 0x140015f0f: shr rbx, cl
    rbx = t202;

    // 0x140015f12: xor rbx, r10
    rbx = t203;

    // 0x140015f15: imul rbx, rdx
    rbx = t204;

    // 0x140015f19: xor rbx, r9
    rbx = t205;

    // 0x140015f1f: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x140015f32: imul rcx, rbx
    rcx = t206;

    // 0x140015f40: xor rdi, r9
    rdi = t207;

    // 0x140015f43: xor rdi, rcx
    rdi = t208;

    // 0x140015f46: imul rbx, rax
    rbx = t209;

    // 0x140015f51: sub rax, rbx
    rax = t210;

    // 0x140015f54: mov rcx, rdi
    rcx = v7424;

    // 0x140015f57: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t211;
    *(uint8_t*)0x7fff001fee4e = t212;
    *(uint8_t*)0x7fff001fee4d = t213;
    *(uint8_t*)0x7fff001fee4c = t214;
    *(uint8_t*)0x7fff001fee4b = t215;
    *(uint8_t*)0x7fff001fee4a = t216;
    *(uint8_t*)0x7fff001fee49 = t217;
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
    *(uint8_t*)0x7fff001fee77 = t218;
    *(uint8_t*)0x7fff001fee76 = t219;
    *(uint8_t*)0x7fff001fee75 = t220;
    *(uint8_t*)0x7fff001fee74 = t221;
    *(uint8_t*)0x7fff001fee73 = t222;
    *(uint8_t*)0x7fff001fee72 = t223;
    *(uint8_t*)0x7fff001fee71 = t224;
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

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t225;
    *(uint8_t*)0x7fff001fee96 = t226;
    *(uint8_t*)0x7fff001fee95 = t227;
    *(uint8_t*)0x7fff001fee94 = t228;
    *(uint8_t*)0x7fff001fee93 = t229;
    *(uint8_t*)0x7fff001fee92 = t230;
    *(uint8_t*)0x7fff001fee91 = t231;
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
    *(uint8_t*)0x7fff001feecf = t232;
    *(uint8_t*)0x7fff001feece = t233;
    *(uint8_t*)0x7fff001feecd = t234;
    *(uint8_t*)0x7fff001feecc = t235;
    *(uint8_t*)0x7fff001feecb = t236;
    *(uint8_t*)0x7fff001feeca = t237;
    *(uint8_t*)0x7fff001feec9 = t238;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t239;
    *(uint8_t*)0x7fff001fee26 = t240;
    *(uint8_t*)0x7fff001fee25 = t241;
    *(uint8_t*)0x7fff001fee24 = t242;
    *(uint8_t*)0x7fff001fee23 = t243;
    *(uint8_t*)0x7fff001fee22 = t244;
    *(uint8_t*)0x7fff001fee21 = t245;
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
    *(uint8_t*)0x7fff001fef2f = t246;
    *(uint8_t*)0x7fff001fef2e = t247;
    *(uint8_t*)0x7fff001fef2d = t248;
    *(uint8_t*)0x7fff001fef2c = t249;
    *(uint8_t*)0x7fff001fef2b = t250;
    *(uint8_t*)0x7fff001fef2a = t251;
    *(uint8_t*)0x7fff001fef29 = t252;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t253;
    *(uint8_t*)0x7fff001fef3e = t254;
    *(uint8_t*)0x7fff001fef3d = t255;
    *(uint8_t*)0x7fff001fef3c = t256;
    *(uint8_t*)0x7fff001fef3b = t257;
    *(uint8_t*)0x7fff001fef3a = t258;
    *(uint8_t*)0x7fff001fef39 = t259;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t260;
    *(uint8_t*)0x7fff001fef46 = t261;
    *(uint8_t*)0x7fff001fef45 = t262;
    *(uint8_t*)0x7fff001fef44 = t263;
    *(uint8_t*)0x7fff001fef43 = t264;
    *(uint8_t*)0x7fff001fef42 = t265;
    *(uint8_t*)0x7fff001fef41 = t266;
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
    *(uint8_t*)0x7fff001fef67 = t267;
    *(uint8_t*)0x7fff001fef66 = t268;
    *(uint8_t*)0x7fff001fef65 = t269;
    *(uint8_t*)0x7fff001fef64 = t270;
    *(uint8_t*)0x7fff001fef63 = t271;
    *(uint8_t*)0x7fff001fef62 = t272;
    *(uint8_t*)0x7fff001fef61 = t273;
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
    *(uint8_t*)0x7fff001fef97 = t274;
    *(uint8_t*)0x7fff001fef96 = t275;
    *(uint8_t*)0x7fff001fef95 = t276;
    *(uint8_t*)0x7fff001fef94 = t277;
    *(uint8_t*)0x7fff001fef93 = t278;
    *(uint8_t*)0x7fff001fef92 = t279;
    *(uint8_t*)0x7fff001fef91 = t280;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t281;
    *(uint8_t*)0x7fff001fef9e = t282;
    *(uint8_t*)0x7fff001fef9d = t283;
    *(uint8_t*)0x7fff001fef9c = t284;
    *(uint8_t*)0x7fff001fef9b = t285;
    *(uint8_t*)0x7fff001fef9a = t286;
    *(uint8_t*)0x7fff001fef99 = t287;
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
    *(uint8_t*)0x7fff001fefb7 = t288;
    *(uint8_t*)0x7fff001fefb6 = t289;
    *(uint8_t*)0x7fff001fefb5 = t290;
    *(uint8_t*)0x7fff001fefb4 = t291;
    *(uint8_t*)0x7fff001fefb3 = t292;
    *(uint8_t*)0x7fff001fefb2 = t293;
    *(uint8_t*)0x7fff001fefb1 = t294;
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

    // 0x1403eb9d4: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1413312e7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1413312f8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14278cc00: push rbp
    *(uint8_t*)0x7fff001fee37 = t267;
    *(uint8_t*)0x7fff001fee36 = t268;
    *(uint8_t*)0x7fff001fee35 = t269;
    *(uint8_t*)0x7fff001fee34 = t270;
    *(uint8_t*)0x7fff001fee33 = t271;
    *(uint8_t*)0x7fff001fee32 = t272;
    *(uint8_t*)0x7fff001fee31 = t273;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14278cc51: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xf38540ba0f449512;

    // 0x14278cc65: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x33534b63fd6a484e;

    // 0x14278cc79: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x33534b63fd6a484d;

    // 0x14278cc88: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v2852;

    // 0x14278cc99: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v2925;

    // 0x14278ccc4: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0xdf;
    *(uint8_t*)0x7fff001fed0e = 0x77;
    *(uint8_t*)0x7fff001fed0d = 0xdc;
    *(uint8_t*)0x7fff001fed0c = 0x6e;
    *(uint8_t*)0x7fff001fed0b = 0xa0;
    *(uint8_t*)0x7fff001fed0a = 0x60;
    *(uint8_t*)0x7fff001fed09 = 0xef;
    *(uint64_t*)0x7fff001fed08 = v2965;

    // 0x14278ccd8: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xf0;
    *(uint64_t*)0x7fff001fed18 = v2792;

    // 0x14278cce2: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xf0;
    *(uint64_t*)0x7fff001feda8 = v3004;

    // 0x14278ccec: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xf0;
    *(uint64_t*)0x7fff001fedb0 = v3023;

    // 0x14278cd12: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t295;
    *(uint8_t*)0x7fff001fee26 = t296;
    *(uint8_t*)0x7fff001fee25 = t297;
    *(uint8_t*)0x7fff001fee24 = t298;
    *(uint8_t*)0x7fff001fee23 = t299;
    *(uint8_t*)0x7fff001fee22 = t300;
    *(uint8_t*)0x7fff001fee21 = t301;
    *(uint64_t*)0x7fff001fee20 = v3060;

    // 0x14278cd2f: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x8336b03341a92ff4;

    // 0x14278cd7b: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v2873;

    // 0x14278cd9f: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = 0x1;
    *(uint8_t*)0x7fff001fed36 = 0x26;
    *(uint8_t*)0x7fff001fed35 = 0xff;
    *(uint8_t*)0x7fff001fed34 = 0x73;
    *(uint8_t*)0x7fff001fed33 = 0x25;
    *(uint8_t*)0x7fff001fed32 = 0xc6;
    *(uint8_t*)0x7fff001fed31 = 0x2b;
    *(uint64_t*)0x7fff001fed30 = v3233;

    // 0x14278cdfc: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x40;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x3d;
    *(uint64_t*)0x7fff001fed10 = v3327;

    // 0x14278ce1d: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0x1;
    *(uint8_t*)0x7fff001fed39 = 0x5e;
    *(uint64_t*)0x7fff001fed38 = v3370;

    // 0x14278ce59: mov ecx, edx
    *(bytes<0>*)<sym> = t302;

    // 0x14278ce84: mov ecx, edx
    *(bytes<0>*)<sym> = t303;

    // 0x14278ce9a: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xee;
    *(uint64_t*)0x7fff001fede0 = v2673;

    // 0x14278ceb7: mov ecx, edx
    *(bytes<0>*)<sym> = t304;

    // 0x14278ced7: mov qword ptr [rbp - 8], r11
    *(uint8_t*)0x7fff001fee2f = t305;
    *(uint8_t*)0x7fff001fee2e = t306;
    *(uint8_t*)0x7fff001fee2d = t307;
    *(uint8_t*)0x7fff001fee2c = t308;
    *(uint8_t*)0x7fff001fee2b = t309;
    *(uint8_t*)0x7fff001fee2a = t310;
    *(uint8_t*)0x7fff001fee29 = t311;
    *(uint64_t*)0x7fff001fee28 = v3395;

    // 0x14278cef4: mov ecx, edx
    *(bytes<0>*)<sym> = t312;

    // 0x14278cf20: mov qword ptr [rbp - 0x110], rbx
    *(uint8_t*)0x7fff001fed27 = t313;
    *(uint8_t*)0x7fff001fed26 = t314;
    *(uint8_t*)0x7fff001fed25 = t315;
    *(uint8_t*)0x7fff001fed24 = t316;
    *(uint8_t*)0x7fff001fed23 = t317;
    *(uint8_t*)0x7fff001fed22 = t318;
    *(uint8_t*)0x7fff001fed21 = t319;
    *(uint64_t*)0x7fff001fed20 = v3692;

    // 0x14278cf61: mov ecx, edx
    *(bytes<0>*)<sym> = t320;

    // 0x14278cf7a: cmp r12, rax
    *(bytes<0>*)<sym> = t321;

    // 0x14278cf85: and eax, r9d
    *(bytes<0>*)<sym> = t322;

    // 0x14278cf8b: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t323;
    *(uint8_t*)0x7fff001fedbe = t324;
    *(uint8_t*)0x7fff001fedbd = t325;
    *(uint8_t*)0x7fff001fedbc = t326;
    *(uint8_t*)0x7fff001fedbb = t327;
    *(uint8_t*)0x7fff001fedba = t328;
    *(uint8_t*)0x7fff001fedb9 = t329;
    *(uint64_t*)0x7fff001fedb8 = v3814;

    // 0x14278d059: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4062;

    // 0x14278d082: mov qword ptr [rbp - 0x108], r13
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x60;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x4;
    *(uint64_t*)0x7fff001fed28 = v3987;

    // 0x14278d0c0: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xdb3bf8fbb0a4183f;

    // 0x14278d0f8: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4252;

    // 0x14278d106: mov qword ptr [rbp - 0xd8], rbx
    *(uint8_t*)0x7fff001fed5f = 0x5;
    *(uint8_t*)0x7fff001fed5e = 0x1f;
    *(uint8_t*)0x7fff001fed5d = 0x14;
    *(uint8_t*)0x7fff001fed5c = 0xac;
    *(uint8_t*)0x7fff001fed5b = 0xca;
    *(uint8_t*)0x7fff001fed5a = 0x34;
    *(uint8_t*)0x7fff001fed59 = 0x5f;
    *(uint64_t*)0x7fff001fed58 = v4281;

    // 0x14278d149: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = 0xc9;
    *(uint8_t*)0x7fff001feda6 = 0x54;
    *(uint8_t*)0x7fff001feda5 = 0x8f;
    *(uint8_t*)0x7fff001feda4 = 0x71;
    *(uint8_t*)0x7fff001feda3 = 0xaf;
    *(uint8_t*)0x7fff001feda2 = 0xd7;
    *(uint8_t*)0x7fff001feda1 = 0x1a;
    *(uint64_t*)0x7fff001feda0 = v3862;

    // 0x14278d15f: mov ecx, edx
    *(bytes<0>*)<sym> = t330;

    // 0x14278d195: mov ecx, edx
    *(bytes<0>*)<sym> = t331;

    // 0x14278d1b4: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t332;
    *(uint8_t*)0x7fff001fed7e = t333;
    *(uint8_t*)0x7fff001fed7d = t334;
    *(uint8_t*)0x7fff001fed7c = t335;
    *(uint8_t*)0x7fff001fed7b = t336;
    *(uint8_t*)0x7fff001fed7a = t337;
    *(uint8_t*)0x7fff001fed79 = t338;
    *(uint64_t*)0x7fff001fed78 = v4494;

    // 0x14278d1de: mov ecx, edx
    *(bytes<0>*)<sym> = t339;

    // 0x14278d1fa: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t340;
    *(uint8_t*)0x7fff001fed86 = t341;
    *(uint8_t*)0x7fff001fed85 = t342;
    *(uint8_t*)0x7fff001fed84 = t343;
    *(uint8_t*)0x7fff001fed83 = t344;
    *(uint8_t*)0x7fff001fed82 = t345;
    *(uint8_t*)0x7fff001fed81 = t346;
    *(uint64_t*)0x7fff001fed80 = v4579;

    // 0x14278d21a: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v4618;

    // 0x14278d238: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = t347;
    *(uint8_t*)0x7fff001fed76 = t348;
    *(uint8_t*)0x7fff001fed75 = t349;
    *(uint8_t*)0x7fff001fed74 = t350;
    *(uint8_t*)0x7fff001fed73 = t351;
    *(uint8_t*)0x7fff001fed72 = t352;
    *(uint8_t*)0x7fff001fed71 = t353;
    *(uint64_t*)0x7fff001fed70 = v4335;

    // 0x14278d258: mov ecx, edx
    *(bytes<0>*)<sym> = t354;

    // 0x14278d264: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v4706;

    // 0x14278d26c: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t355;
    *(uint8_t*)0x7fff001fed8e = t356;
    *(uint8_t*)0x7fff001fed8d = t357;
    *(uint8_t*)0x7fff001fed8c = t358;
    *(uint8_t*)0x7fff001fed8b = t359;
    *(uint8_t*)0x7fff001fed8a = t360;
    *(uint8_t*)0x7fff001fed89 = t361;
    *(uint64_t*)0x7fff001fed88 = v4719;

    // 0x14278d27a: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t362;
    *(uint8_t*)0x7fff001fed66 = t363;
    *(uint8_t*)0x7fff001fed65 = t364;
    *(uint8_t*)0x7fff001fed64 = t365;
    *(uint8_t*)0x7fff001fed63 = t366;
    *(uint8_t*)0x7fff001fed62 = t367;
    *(uint8_t*)0x7fff001fed61 = t368;
    *(uint64_t*)0x7fff001fed60 = v4732;

    // 0x14278d28f: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t369;
    *(uint8_t*)0x7fff001fed46 = t370;
    *(uint8_t*)0x7fff001fed45 = t371;
    *(uint8_t*)0x7fff001fed44 = t372;
    *(uint8_t*)0x7fff001fed43 = t373;
    *(uint8_t*)0x7fff001fed42 = t374;
    *(uint8_t*)0x7fff001fed41 = t375;
    *(uint64_t*)0x7fff001fed40 = v4747;

    // 0x14278d29d: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t376;
    *(uint8_t*)0x7fff001fedce = t377;
    *(uint8_t*)0x7fff001fedcd = t378;
    *(uint8_t*)0x7fff001fedcc = t379;
    *(uint8_t*)0x7fff001fedcb = t380;
    *(uint8_t*)0x7fff001fedca = t381;
    *(uint8_t*)0x7fff001fedc9 = t382;
    *(uint64_t*)0x7fff001fedc8 = v4760;

    // 0x14278d2a8: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t383;
    *(uint8_t*)0x7fff001fed56 = t384;
    *(uint8_t*)0x7fff001fed55 = t385;
    *(uint8_t*)0x7fff001fed54 = t386;
    *(uint8_t*)0x7fff001fed53 = t387;
    *(uint8_t*)0x7fff001fed52 = t388;
    *(uint8_t*)0x7fff001fed51 = t389;
    *(uint64_t*)0x7fff001fed50 = v4773;

    // 0x14278d2b6: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t390;
    *(uint8_t*)0x7fff001fed6e = t391;
    *(uint8_t*)0x7fff001fed6d = t392;
    *(uint8_t*)0x7fff001fed6c = t393;
    *(uint8_t*)0x7fff001fed6b = t394;
    *(uint8_t*)0x7fff001fed6a = t395;
    *(uint8_t*)0x7fff001fed69 = t396;
    *(uint64_t*)0x7fff001fed68 = v4786;

    // 0x14278d2c4: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t397;
    *(uint8_t*)0x7fff001fed4e = t398;
    *(uint8_t*)0x7fff001fed4d = t399;
    *(uint8_t*)0x7fff001fed4c = t400;
    *(uint8_t*)0x7fff001fed4b = t401;
    *(uint8_t*)0x7fff001fed4a = t402;
    *(uint8_t*)0x7fff001fed49 = t403;
    *(uint64_t*)0x7fff001fed48 = v4799;

    // 0x14278d2dd: mov qword ptr [rcx + r11], rdx
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x7f;
    *(uint8_t*)0x7fff001ff024 = 0xff;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x1f;
    *(uint8_t*)0x7fff001ff021 = 0xf0;
    *(uint64_t*)0x7fff001ff020 = v4814;

    // 0x14278d2fd: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t404;
    *(uint8_t*)0x7fff001fed96 = t405;
    *(uint8_t*)0x7fff001fed95 = t406;
    *(uint8_t*)0x7fff001fed94 = t407;
    *(uint8_t*)0x7fff001fed93 = t408;
    *(uint8_t*)0x7fff001fed92 = t409;
    *(uint8_t*)0x7fff001fed91 = t410;
    *(uint64_t*)0x7fff001fed90 = v4863;

    // 0x14278d32d: mov ecx, edx
    *(bytes<0>*)<sym> = t411;

    // 0x14278d332: movzx eax, bl
    *(bytes<0>*)<sym> = t412;
    *(bytes<0>*)<sym> = t413;

    // 0x14278d335: and r11d, eax
    *(bytes<0>*)<sym> = t414;

    // 0x14278d33b: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = t415;
    *(uint8_t*)0x7fff001fee16 = t416;
    *(uint8_t*)0x7fff001fee15 = t417;
    *(uint8_t*)0x7fff001fee14 = t418;
    *(uint8_t*)0x7fff001fee13 = t419;
    *(uint8_t*)0x7fff001fee12 = t420;
    *(uint8_t*)0x7fff001fee11 = t421;
    *(uint64_t*)0x7fff001fee10 = v4935;

    // 0x14278d34f: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = t422;
    *(uint8_t*)0x7fff001fedf6 = t423;
    *(uint8_t*)0x7fff001fedf5 = t424;
    *(uint8_t*)0x7fff001fedf4 = t425;
    *(uint8_t*)0x7fff001fedf3 = t426;
    *(uint8_t*)0x7fff001fedf2 = t427;
    *(uint8_t*)0x7fff001fedf1 = t428;
    *(uint64_t*)0x7fff001fedf0 = v4635;

    // 0x14278d441: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5263;

    // 0x14278d490: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x4751d799112a87;

    // 0x14278d507: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5381;

    // 0x14278d512: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t429;
    *(uint8_t*)0x7fff001fee0e = t430;
    *(uint8_t*)0x7fff001fee0d = t431;
    *(uint8_t*)0x7fff001fee0c = t432;
    *(uint8_t*)0x7fff001fee0b = t433;
    *(uint8_t*)0x7fff001fee0a = t434;
    *(uint8_t*)0x7fff001fee09 = t435;
    *(uint64_t*)0x7fff001fee08 = v5530;

    // 0x14278d567: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t436;
    *(uint8_t*)0x7fff001fedf6 = t437;
    *(uint8_t*)0x7fff001fedf5 = t438;
    *(uint8_t*)0x7fff001fedf4 = t439;
    *(uint8_t*)0x7fff001fedf3 = t440;
    *(uint8_t*)0x7fff001fedf2 = t441;
    *(uint8_t*)0x7fff001fedf1 = t442;
    *(uint64_t*)0x7fff001fedf0 = v5629;

    // 0x14278d587: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t443;
    *(uint8_t*)0x7fff001fee26 = t444;
    *(uint8_t*)0x7fff001fee25 = t445;
    *(uint8_t*)0x7fff001fee24 = t446;
    *(uint8_t*)0x7fff001fee23 = t447;
    *(uint8_t*)0x7fff001fee22 = t448;
    *(uint8_t*)0x7fff001fee21 = t449;
    *(uint64_t*)0x7fff001fee20 = v5684;

    // 0x14278d599: mov qword ptr [rbp - 8], r12
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5722;

    // 0x14278d5a4: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5387;

    // 0x14278d60b: mov qword ptr [rcx + rsi], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0x5e;
    *(uint64_t*)0x7fff001ff008 = v5841;

    // 0x14278d64b: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14278d653: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14278d692: cmp r11d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14278d698: test r10d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14278d6a8: cmp edi, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14278d707: mov qword ptr [rdx], rsi
    *(uint8_t*)0x7fff001fee47 = t450;
    *(uint8_t*)0x7fff001fee46 = t451;
    *(uint8_t*)0x7fff001fee45 = t452;
    *(uint8_t*)0x7fff001fee44 = t453;
    *(uint8_t*)0x7fff001fee43 = t454;
    *(uint8_t*)0x7fff001fee42 = t455;
    *(uint8_t*)0x7fff001fee41 = t456;
    *(uint64_t*)0x7fff001fee40 = v6235;

    // 0x14278d70a: mov qword ptr [rdx + 8], r13
    *(uint8_t*)0x7fff001fee4f = t457;
    *(uint8_t*)0x7fff001fee4e = t458;
    *(uint8_t*)0x7fff001fee4d = t459;
    *(uint8_t*)0x7fff001fee4c = t460;
    *(uint8_t*)0x7fff001fee4b = t461;
    *(uint8_t*)0x7fff001fee4a = t462;
    *(uint8_t*)0x7fff001fee49 = t463;
    *(uint64_t*)0x7fff001fee48 = v5744;

    // 0x14278d718: movzx r9d, dl
    *(bytes<0>*)<sym> = t464;
    *(bytes<0>*)<sym> = t465;

    // 0x14278d731: mov qword ptr [rsi + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t466;
    *(uint8_t*)0x7fff001fee76 = t467;
    *(uint8_t*)0x7fff001fee75 = t468;
    *(uint8_t*)0x7fff001fee74 = t469;
    *(uint8_t*)0x7fff001fee73 = t470;
    *(uint8_t*)0x7fff001fee72 = t471;
    *(uint8_t*)0x7fff001fee71 = t472;
    *(uint64_t*)0x7fff001fee70 = v6302;

    // 0x14278d762: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x73;
    *(uint8_t*)0x7fff001fedee = 0xc2;
    *(uint8_t*)0x7fff001feded = 0xdc;
    *(uint8_t*)0x7fff001fedec = 0xfe;
    *(uint8_t*)0x7fff001fedeb = 0xdb;
    *(uint8_t*)0x7fff001fedea = 0xb4;
    *(uint8_t*)0x7fff001fede9 = 0x43;
    *(uint64_t*)0x7fff001fede8 = v6349;

    // 0x14278d79d: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t473;
    *(uint8_t*)0x7fff001fee06 = t474;
    *(uint8_t*)0x7fff001fee05 = t475;
    *(uint8_t*)0x7fff001fee04 = t476;
    *(uint8_t*)0x7fff001fee03 = t477;
    *(uint8_t*)0x7fff001fee02 = t478;
    *(uint8_t*)0x7fff001fee01 = t479;
    *(uint64_t*)0x7fff001fee00 = v6406;

    // 0x14278d7e7: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6489;

    // 0x14278d830: mov qword ptr [rsi + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = t480;
    *(uint8_t*)0x7fff001fee8e = t481;
    *(uint8_t*)0x7fff001fee8d = t482;
    *(uint8_t*)0x7fff001fee8c = t483;
    *(uint8_t*)0x7fff001fee8b = t484;
    *(uint8_t*)0x7fff001fee8a = t485;
    *(uint8_t*)0x7fff001fee89 = t486;
    *(uint64_t*)0x7fff001fee88 = v6570;

    // 0x14278d857: mov qword ptr [rsi + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t487;
    *(uint8_t*)0x7fff001fee96 = t488;
    *(uint8_t*)0x7fff001fee95 = t489;
    *(uint8_t*)0x7fff001fee94 = t490;
    *(uint8_t*)0x7fff001fee93 = t491;
    *(uint8_t*)0x7fff001fee92 = t492;
    *(uint8_t*)0x7fff001fee91 = t493;
    *(uint64_t*)0x7fff001fee90 = v6601;

    // 0x14278d8b8: mov qword ptr [rsi + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t494;
    *(uint8_t*)0x7fff001fef2e = t495;
    *(uint8_t*)0x7fff001fef2d = t496;
    *(uint8_t*)0x7fff001fef2c = t497;
    *(uint8_t*)0x7fff001fef2b = t498;
    *(uint8_t*)0x7fff001fef2a = t499;
    *(uint8_t*)0x7fff001fef29 = t500;
    *(uint64_t*)0x7fff001fef28 = v6708;

    // 0x14278d8d4: mov qword ptr [rsi + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t501;
    *(uint8_t*)0x7fff001fef36 = t502;
    *(uint8_t*)0x7fff001fef35 = t503;
    *(uint8_t*)0x7fff001fef34 = t504;
    *(uint8_t*)0x7fff001fef33 = t505;
    *(uint8_t*)0x7fff001fef32 = t506;
    *(uint8_t*)0x7fff001fef31 = t507;
    *(uint64_t*)0x7fff001fef30 = v6743;

    // 0x14278d8f8: mov qword ptr [rsi + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t508;
    *(uint8_t*)0x7fff001fef46 = t509;
    *(uint8_t*)0x7fff001fef45 = t510;
    *(uint8_t*)0x7fff001fef44 = t511;
    *(uint8_t*)0x7fff001fef43 = t512;
    *(uint8_t*)0x7fff001fef42 = t513;
    *(uint8_t*)0x7fff001fef41 = t514;
    *(uint64_t*)0x7fff001fef40 = v6781;

    // 0x14278d92f: mov qword ptr [rsi + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t515;
    *(uint8_t*)0x7fff001fef66 = t516;
    *(uint8_t*)0x7fff001fef65 = t517;
    *(uint8_t*)0x7fff001fef64 = t518;
    *(uint8_t*)0x7fff001fef63 = t519;
    *(uint8_t*)0x7fff001fef62 = t520;
    *(uint8_t*)0x7fff001fef61 = t521;
    *(uint64_t*)0x7fff001fef60 = v6834;

    // 0x14278d955: mov qword ptr [rsi + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t522;
    *(uint8_t*)0x7fff001fef96 = t523;
    *(uint8_t*)0x7fff001fef95 = t524;
    *(uint8_t*)0x7fff001fef94 = t525;
    *(uint8_t*)0x7fff001fef93 = t526;
    *(uint8_t*)0x7fff001fef92 = t527;
    *(uint8_t*)0x7fff001fef91 = t528;
    *(uint64_t*)0x7fff001fef90 = v6869;

    // 0x14278d9a2: mov qword ptr [r10 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t529;
    *(uint8_t*)0x7fff001fefb6 = t530;
    *(uint8_t*)0x7fff001fefb5 = t531;
    *(uint8_t*)0x7fff001fefb4 = t532;
    *(uint8_t*)0x7fff001fefb3 = t533;
    *(uint8_t*)0x7fff001fefb2 = t534;
    *(uint8_t*)0x7fff001fefb1 = t535;
    *(uint64_t*)0x7fff001fefb0 = v6980;

    // 0x14278d9ba: mov qword ptr [r10 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v7009;

    // 0x14278d9cc: mov qword ptr [r10 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t536;
    *(uint8_t*)0x7fff001fefe6 = t537;
    *(uint8_t*)0x7fff001fefe5 = t538;
    *(uint8_t*)0x7fff001fefe4 = t539;
    *(uint8_t*)0x7fff001fefe3 = t540;
    *(uint8_t*)0x7fff001fefe2 = t541;
    *(uint8_t*)0x7fff001fefe1 = t542;
    *(uint64_t*)0x7fff001fefe0 = v7030;

    // 0x1404240cd: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0x40;
    *(uint64_t*)0x7fff001fee38 = 0x1404240d2;

    // 0x1404240da: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0x40;
    *(uint64_t*)0x7fff001feff8 = 0x1404240de;

    // 0x140015eca: push r14
    *(uint8_t*)0x7fff001feff7 = t543;
    *(uint8_t*)0x7fff001feff6 = t544;
    *(uint8_t*)0x7fff001feff5 = t545;
    *(uint8_t*)0x7fff001feff4 = t546;
    *(uint8_t*)0x7fff001feff3 = t547;
    *(uint8_t*)0x7fff001feff2 = t548;
    *(uint8_t*)0x7fff001feff1 = t549;
    *(uint64_t*)0x7fff001feff0 = v7191;

    // 0x140015ecc: push rsi
    *(uint8_t*)0x7fff001fefef = t550;
    *(uint8_t*)0x7fff001fefee = t551;
    *(uint8_t*)0x7fff001fefed = t552;
    *(uint8_t*)0x7fff001fefec = t553;
    *(uint8_t*)0x7fff001fefeb = t554;
    *(uint8_t*)0x7fff001fefea = t555;
    *(uint8_t*)0x7fff001fefe9 = t556;
    *(uint64_t*)0x7fff001fefe8 = v7199;

    // 0x140015ecd: push rdi
    *(uint8_t*)0x7fff001fefe7 = t557;
    *(uint8_t*)0x7fff001fefe6 = t558;
    *(uint8_t*)0x7fff001fefe5 = t559;
    *(uint8_t*)0x7fff001fefe4 = t560;
    *(uint8_t*)0x7fff001fefe3 = t561;
    *(uint8_t*)0x7fff001fefe2 = t562;
    *(uint8_t*)0x7fff001fefe1 = t563;
    *(uint64_t*)0x7fff001fefe0 = v7231;

    // 0x140015ece: push rbx
    *(uint8_t*)0x7fff001fefdf = t564;
    *(uint8_t*)0x7fff001fefde = t565;
    *(uint8_t*)0x7fff001fefdd = t566;
    *(uint8_t*)0x7fff001fefdc = t567;
    *(uint8_t*)0x7fff001fefdb = t568;
    *(uint8_t*)0x7fff001fefda = t569;
    *(uint8_t*)0x7fff001fefd9 = t570;
    *(uint64_t*)0x7fff001fefd8 = v7229;

    // 0x140015f1c: mov qword ptr [rsi], r8
    *(uint8_t*)0x7fff001ff057 = t571;
    *(uint8_t*)0x7fff001ff056 = t572;
    *(uint8_t*)0x7fff001ff055 = t573;
    *(uint8_t*)0x7fff001ff054 = t574;
    *(uint8_t*)0x7fff001ff053 = t575;
    *(uint8_t*)0x7fff001ff052 = t576;
    *(uint8_t*)0x7fff001ff051 = t577;
    *(uint64_t*)0x7fff001ff050 = v7185;

    // 0x140015f57: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x1;
    *(uint8_t*)0x7fff001fefa9 = 0x5f;
    *(uint64_t*)0x7fff001fefa8 = 0x140015f59;

    // 0x27967d4d54928648: add byte ptr [rax], al
    *(uint8_t*)0x27967d4d54928648 = t578;
    *(uint8_t*)0x27967d4d54928648 = t578;

    // 0x27967d4d5492864a: add byte ptr [rax], al
    *(uint8_t*)0x27967d4d54928648 = t579;
    *(uint8_t*)0x27967d4d54928648 = t579;

    // 0x27967d4d5492864c: add byte ptr [rax], al
    *(uint8_t*)0x27967d4d54928648 = t580;
    *(uint8_t*)0x27967d4d54928648 = t580;

    // 0x27967d4d5492864e: add byte ptr [rax], al
    *(uint8_t*)0x27967d4d54928648 = t581;
    *(uint8_t*)0x27967d4d54928648 = t581;

    // 0x27967d4d54928650: add byte ptr [rax], al
    *(uint8_t*)0x27967d4d54928648 = t582;
    *(uint8_t*)0x27967d4d54928648 = t582;

    // 0x27967d4d54928652: add byte ptr [rax], al
    *(uint8_t*)0x27967d4d54928648 = t583;
    *(uint8_t*)0x27967d4d54928648 = t583;

    // 0x27967d4d54928654: add byte ptr [rax], al
    *(uint8_t*)0x27967d4d54928648 = t584;
    *(uint8_t*)0x27967d4d54928648 = t584;

    // 0x27967d4d54928656: add byte ptr [rax], al
    *(uint8_t*)0x27967d4d54928648 = t585;
    *(uint8_t*)0x27967d4d54928648 = t585;

    // 0x27967d4d54928658: add byte ptr [rax], al
    *(uint8_t*)0x27967d4d54928648 = t586;
    *(uint8_t*)0x27967d4d54928648 = t586;

    // 0x27967d4d5492865a: add byte ptr [rax], al
    *(uint8_t*)0x27967d4d54928648 = t587;
    *(uint8_t*)0x27967d4d54928648 = t587;

    // 0x27967d4d5492865c: add byte ptr [rax], al
    *(uint8_t*)0x27967d4d54928648 = t588;
    *(uint8_t*)0x27967d4d54928648 = t588;

    // 0x27967d4d5492865e: add byte ptr [rax], al
    *(uint8_t*)0x27967d4d54928648 = t589;
    *(uint8_t*)0x27967d4d54928648 = t589;

    // 0x27967d4d54928660: add byte ptr [rax], al
    *(uint8_t*)0x27967d4d54928648 = t590;
    *(uint8_t*)0x27967d4d54928648 = t590;

    // 0x27967d4d54928662: add byte ptr [rax], al
    *(uint8_t*)0x27967d4d54928648 = t591;
    *(uint8_t*)0x27967d4d54928648 = t591;

    // 0x27967d4d54928664: add byte ptr [rax], al
    *(uint8_t*)0x27967d4d54928648 = t592;
    *(uint8_t*)0x27967d4d54928648 = t592;

    // 0x27967d4d54928666: add byte ptr [rax], al
    *(uint8_t*)0x27967d4d54928648 = t593;
    *(uint8_t*)0x27967d4d54928648 = t593;

    // 0x27967d4d54928668: add byte ptr [rax], al
    *(uint8_t*)0x27967d4d54928648 = t594;
    *(uint8_t*)0x27967d4d54928648 = t594;

    // 0x27967d4d5492866a: add byte ptr [rax], al
    *(uint8_t*)0x27967d4d54928648 = t595;
    *(uint8_t*)0x27967d4d54928648 = t595;

    // 0x27967d4d5492866c: add byte ptr [rax], al
    *(uint8_t*)0x27967d4d54928648 = t596;
    *(uint8_t*)0x27967d4d54928648 = t596;

    // 0x27967d4d5492866e: add byte ptr [rax], al
    *(uint8_t*)0x27967d4d54928648 = t597;
    *(uint8_t*)0x27967d4d54928648 = t597;

    // 0x27967d4d54928670: add byte ptr [rax], al
    *(uint8_t*)0x27967d4d54928648 = t598;
    *(uint8_t*)0x27967d4d54928648 = t598;

    // 0x27967d4d54928672: add byte ptr [rax], al
    *(uint8_t*)0x27967d4d54928648 = t599;
    *(uint8_t*)0x27967d4d54928648 = t599;

    // 0x27967d4d54928674: add byte ptr [rax], al
    *(uint8_t*)0x27967d4d54928648 = t600;
    *(uint8_t*)0x27967d4d54928648 = t600;

    // 0x27967d4d54928676: add byte ptr [rax], al
    *(uint8_t*)0x27967d4d54928648 = t601;
    *(uint8_t*)0x27967d4d54928648 = t601;

    // 0x27967d4d54928678: add byte ptr [rax], al
    *(uint8_t*)0x27967d4d54928648 = t602;
    *(uint8_t*)0x27967d4d54928648 = t602;

    // 0x27967d4d5492867a: add byte ptr [rax], al
    *(uint8_t*)0x27967d4d54928648 = t603;
    *(uint8_t*)0x27967d4d54928648 = t603;

    // 0x27967d4d5492867c: add byte ptr [rax], al
    *(uint8_t*)0x27967d4d54928648 = t604;
    *(uint8_t*)0x27967d4d54928648 = t604;

    // 0x27967d4d5492867e: add byte ptr [rax], al
    *(uint8_t*)0x27967d4d54928648 = t605;
    *(uint8_t*)0x27967d4d54928648 = t605;

    // 0x27967d4d54928680: add byte ptr [rax], al
    *(uint8_t*)0x27967d4d54928648 = t606;
    *(uint8_t*)0x27967d4d54928648 = t606;

    // 0x27967d4d54928682: add byte ptr [rax], al
    *(uint8_t*)0x27967d4d54928648 = t607;
    *(uint8_t*)0x27967d4d54928648 = t607;

    // 0x27967d4d54928684: add byte ptr [rax], al
    *(uint8_t*)0x27967d4d54928648 = t608;
    *(uint8_t*)0x27967d4d54928648 = t608;

    // 0x27967d4d54928686: add byte ptr [rax], al
    *(uint8_t*)0x27967d4d54928648 = t609;
    *(uint8_t*)0x27967d4d54928648 = t609;

    // 0x27967d4d54928688: add byte ptr [rax], al
    *(uint8_t*)0x27967d4d54928648 = t610;
    *(uint8_t*)0x27967d4d54928648 = t610;

    // 0x27967d4d5492868a: add byte ptr [rax], al
    *(uint8_t*)0x27967d4d54928648 = t611;
    *(uint8_t*)0x27967d4d54928648 = t611;

    // 0x27967d4d5492868c: add byte ptr [rax], al
    *(uint8_t*)0x27967d4d54928648 = t612;
    *(uint8_t*)0x27967d4d54928648 = t612;

    // 0x27967d4d5492868e: add byte ptr [rax], al
    *(uint8_t*)0x27967d4d54928648 = t613;
    *(uint8_t*)0x27967d4d54928648 = t613;

    // 0x27967d4d54928690: add byte ptr [rax], al
    *(uint8_t*)0x27967d4d54928648 = t614;
    *(uint8_t*)0x27967d4d54928648 = t614;

    // 0x27967d4d54928692: add byte ptr [rax], al
    *(uint8_t*)0x27967d4d54928648 = t615;
    *(uint8_t*)0x27967d4d54928648 = t615;

    // 0x27967d4d54928694: add byte ptr [rax], al
    *(uint8_t*)0x27967d4d54928648 = t616;
    *(uint8_t*)0x27967d4d54928648 = t616;

    // 0x27967d4d54928696: add byte ptr [rax], al
    *(uint8_t*)0x27967d4d54928648 = t617;
    *(uint8_t*)0x27967d4d54928648 = t617;

    // 0x27967d4d54928698: add byte ptr [rax], al
    *(uint8_t*)0x27967d4d54928648 = t618;
    *(uint8_t*)0x27967d4d54928648 = t618;

    // 0x27967d4d5492869a: add byte ptr [rax], al
    *(uint8_t*)0x27967d4d54928648 = t619;
    *(uint8_t*)0x27967d4d54928648 = t619;

    // 0x27967d4d5492869c: add byte ptr [rax], al
    *(uint8_t*)0x27967d4d54928648 = t620;
    *(uint8_t*)0x27967d4d54928648 = t620;
```
