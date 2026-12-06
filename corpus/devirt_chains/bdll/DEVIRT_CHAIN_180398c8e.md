# Devirtualized pseudocode — chain bdll_180398c8e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180398c8e` |
| seed | `0xdf71ab098b73e5f1` |
| insns_emulated | `10000` |
| expected_insns | `1098` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1c99cba73e58a410` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1026 |
| raw mem_writes | 18971 |
| stmts after lifting | 19997 |
| constant-only writes before fold | 18905 |
| constant-only writes after fold  | 18905 |
| byte-stores coalesced | 129 |
| stmts killed by DCE | 18383 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.48 |

## Final register state (meta.final_regs)

```
   rax = 0x1c99cba73e585f00
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1c99cba73e58a412
```

## CSE common sub-expressions

```
    t1 = (v2902 - v2792)
    t2 = (v2915 - v2798)
    t3 = (v2942 + v2934)
    t4 = (v2997 - v2952)
    t5 = (v3013 + v3005)
    t6 = (v2798 + v2792)
    t7 = (v3040 + v2952)
    t8 = (v3451 ^ v3449)
    t9 = (v3453 * v3449)
   t10 = (v3464 >> 0x3c)
   t11 = (v3473 >> 0x20)
   t12 = (v3475 >> (zext<64>(extract<7:0>(v3466)) & 0x3f))
   t13 = (v3491 ^ v3489)
   t14 = (v3493 * v3489)
   t15 = (v3504 >> 0x3c)
   t16 = (v3513 >> 0x20)
   t17 = (v3515 >> (zext<64>(extract<7:0>(v3506)) & 0x3f))
   t18 = (v3482 ^ v3460)
   t19 = (v3529 * v3449)
   t20 = (v3522 ^ v3500)
   t21 = (v3540 * v3489)
   t22 = (v3547 ^ v3536)
   t23 = (v3558 ^ v3551)
   t24 = (v3569 ^ v3567)
   t25 = (v3571 * v3567)
   t26 = (v3582 >> 0x3c)
   t27 = (v3591 >> 0x20)
   t28 = (v3593 >> (zext<64>(extract<7:0>(v3584)) & 0x3f))
   t29 = (v3600 ^ v3578)
   t30 = (v3607 * v3567)
   t31 = (v3614 ^ v3536)
   t32 = (v3625 ^ v3618)
   t33 = (v3627 | v3560)
   t34 = concat(extract<63:8>(v3618), ((v3688 == 1) ? 0x1 : 0x0))
   t35 = (v3694 ^ v3692)
   t36 = (v3696 * v3692)
   t37 = (v3707 >> 0x3c)
   t38 = (v3716 >> 0x20)
   t39 = (v3718 >> (zext<64>(extract<7:0>(v3709)) & 0x3f))
   t40 = (v3725 ^ v3703)
   t41 = (v3732 * v3692)
   t42 = concat(0x0, (0x1 & ((v3688 == 1) ? 0x1 : 0x0)))
   t43 = (v3739 ^ v3536)
   t44 = concat(0x0, ((v3765 == 1) ? 0x1 : 0x0))
   t45 = zext<?>(v3772)
   t46 = zext<?>(v3775)
   t47 = (v3447 ^ v3796)
   t48 = (v3798 * v3796)
   t49 = (v3809 >> 0x3c)
   t50 = (v3818 >> 0x20)
   t51 = (v3820 >> (zext<64>(extract<7:0>(v3811)) & 0x3f))
   t52 = (v3827 ^ v3805)
   t53 = (v3834 * v3796)
   t54 = (v3841 ^ v3536)
   t55 = (v3845 - v3852)
   t56 = (v3868 + v3860)
   t57 = (v3870 * v3783)
   t58 = (v3878 + v3852)
   t59 = concat(extract<63:8>(v3536), 0x1)
   t60 = zext<?>(v3994)
   t61 = concat(extract<63:8>(v3995), 0x1)
   t62 = (v4004 - v3882)
   t63 = concat(extract<63:8>(v3618), 0x0)
   t64 = (v4347 - v3882)
   t65 = (v4351 - v4027)
   t66 = (v4378 + v4359)
   t67 = (v4394 ^ v4392)
   t68 = (v4396 * v4392)
   t69 = (v4407 >> 0x3c)
   t70 = (v4416 >> 0x20)
   t71 = (v4418 >> (zext<64>(extract<7:0>(v4409)) & 0x3f))
   t72 = (v4425 ^ v4403)
   t73 = (v4441 ^ v4439)
   t74 = (v4443 * v4439)
   t75 = (v4454 >> 0x3c)
   t76 = (v4463 >> 0x20)
   t77 = (v4465 >> (zext<64>(extract<7:0>(v4456)) & 0x3f))
   t78 = (v4432 * v4392)
   t79 = (v4472 ^ v4450)
   t80 = (v4483 * v4439)
   t81 = (v4490 ^ v4479)
   t82 = (v4503 ^ v4501)
   t83 = (v4505 * v4501)
   t84 = (v4516 >> 0x3c)
   t85 = (v4525 >> 0x20)
   t86 = (v4527 >> (zext<64>(extract<7:0>(v4518)) & 0x3f))
   t87 = (v4541 ^ v4494)
   t88 = (v4534 ^ v4512)
   t89 = (v4550 * v4501)
   t90 = (v4557 ^ v4479)
   t91 = (v4568 ^ v4561)
   t92 = (v4570 | v4543)
   t93 = (v4586 ^ v4584)
   t94 = (v4588 * v4584)
   t95 = (v4599 >> 0x3c)
   t96 = (v4608 >> 0x20)
   t97 = (v4610 >> (zext<64>(extract<7:0>(v4601)) & 0x3f))
   t98 = (v4617 ^ v4595)
   t99 = (v4624 * v4584)
  t100 = (v4631 ^ v4479)
  t101 = (v4642 ^ v4635)
  t102 = (v4668 + v4349)
  t103 = (v4689 - v4670)
  t104 = (v4644 | v4577)
  t105 = concat(0x0, ((v4741 == 1) ? 0x1 : 0x0))
  t106 = (v4952 - v4945)
  t107 = (v4962 + v4954)
  t108 = (v4985 - v4972)
  t109 = (v5001 + v4993)
  t110 = (v4945 + v2792)
  t111 = (v5011 + v4972)
  t112 = (v4390 ^ v5110)
  t113 = (v5112 * v5110)
  t114 = (v5123 >> 0x3c)
  t115 = (v5132 >> 0x20)
  t116 = (v5134 >> (zext<64>(extract<7:0>(v5125)) & 0x3f))
  t117 = (v5141 ^ v5119)
  t118 = (v5148 * v5110)
  t119 = (v5155 ^ v4479)
  t120 = (v5166 - v4349)
  t121 = (v5168 - v4027)
  t122 = (v5200 + v5192)
  t123 = (v5284 | v3776)
  t124 = (v5291 * v4905)
  t125 = (v5328 * v5326)
  t126 = (v5334 * v5309)
  t127 = (v5322 * v5340)
  t128 = (v5336 + v5342)
  t129 = (v5326 * v5309)
  t130 = (v5371 + v5375)
  t131 = (v5391 * v5309)
  t132 = (v5393 + v5375)
  t133 = (v5159 - v5405)
  t134 = (v5469 - v5423)
  t135 = (v5528 + v5520)
  t136 = (v5548 * v3776)
  t137 = (v5538 - v5556)
  t138 = (v5579 + v5571)
  t139 = (v5571 - v5589)
  t140 = (v5605 + v5597)
  t141 = (v5629 + v5621)
  t142 = (v5651 + v5643)
  t143 = (v5711 + v4879)
  t144 = (v5731 + v5729)
  t145 = (v5282 | v3776)
  t146 = (v5831 * v5816)
  t147 = (v5863 * v5865)
  t148 = (v5871 * v5865)
  t149 = (v5879 * v5877)
  t150 = (v5881 + v5867)
  t151 = (v5873 * v5893)
  t152 = (v5899 * v5865)
  t153 = (v5901 + v5895)
  t154 = (v5865 * v5877)
  t155 = (v5917 + v5895)
  t156 = (v5970 * v4905)
  t157 = (v5330 + v5977)
  t158 = (v6075 + v5556)
  t159 = (v6083 + v5589)
  t160 = (v6123 + v6115)
  t161 = (v6125 + (v4907 + v5741))
  t162 = (v6180 - v6186)
  t163 = (v6231 ^ v6229)
  t164 = (v6233 * v6229)
  t165 = (v6244 >> 0x3c)
  t166 = (v6253 >> 0x20)
  t167 = (v6255 >> (zext<64>(extract<7:0>(v6246)) & 0x3f))
  t168 = (v6262 ^ v6240)
  t169 = (v6273 * v6229)
  t170 = (v6286 ^ v6284)
  t171 = (v6288 * v6284)
  t172 = (v6299 >> 0x3c)
  t173 = (v6308 >> 0x20)
  t174 = (v6310 >> (zext<64>(extract<7:0>(v6301)) & 0x3f))
  t175 = (v6317 ^ v6295)
  t176 = (v6324 * v6284)
  t177 = (v6331 ^ v6280)
  t178 = (v6342 ^ v6335)
  t179 = (v6353 ^ v6351)
  t180 = (v6355 * v6351)
  t181 = (v6366 >> 0x3c)
  t182 = (v6375 >> 0x20)
  t183 = (v6377 >> (zext<64>(extract<7:0>(v6368)) & 0x3f))
  t184 = (v6384 ^ v6362)
  t185 = (v6391 * v6351)
  t186 = (v6398 ^ v6280)
  t187 = (v6409 ^ v6402)
  t188 = (v6411 | v6344)
  t189 = concat(0x0, ((v6430 == 1) ? 0x1 : 0x0))
  t190 = (v6436 ^ v6434)
  t191 = (v6438 * v6434)
  t192 = (v6449 >> 0x3c)
  t193 = (v6458 >> 0x20)
  t194 = (v6460 >> (zext<64>(extract<7:0>(v6451)) & 0x3f))
  t195 = (v6467 ^ v6445)
  t196 = (v6487 * v6434)
  t197 = (v6494 ^ v6280)
  t198 = concat(0x0, ((v6513 == 1) ? 0x1 : 0x0))
  t199 = zext<?>(v6545)
  t200 = (v6553 * v6546)
  t201 = (v6555 + v2234)
  t202 = (v6182 ^ v6810)
  t203 = (v6812 * v6810)
  t204 = (v6823 >> 0x3c)
  t205 = (v6832 >> 0x20)
  t206 = (v6834 >> (zext<64>(extract<7:0>(v6825)) & 0x3f))
  t207 = (v6841 ^ v6819)
  t208 = (v6848 * v6810)
  t209 = (v6895 ^ v6280)
  t210 = (v7062 + v6899)
  t211 = (v7064 * v6559)
  t212 = (v7085 - v7072)
  t213 = (v7272 - v7072)
  t214 = (v7274 - v7095)
  t215 = (v7290 + v7282)
  t216 = (v7072 + v6474)
  t217 = (v7300 + v7095)
  t218 = (v7345 - v7337)
  t219 = (v7355 + v7347)
  t220 = (v7447 - v7449)
  t221 = (v7482 - v7379)
  t222 = (v7492 + v7484)
  t223 = zext<?>(v7535)
  t224 = (v7538 - v7536)
  t225 = (v7571 | v7099)
  t226 = (v7598 * v7580)
  t227 = (v7604 + v7600)
  t228 = (v7606 * v6643)
  t229 = (0x1b6d1 + (v8004 + v7320))
  t230 = (v8172 * v7580)
  t231 = (v8178 + v8174)
  t232 = (v8180 * v6669)
  t233 = (v8203 + v6899)
  t234 = (v8205 * v8213)
  t235 = (v7265 - v8215)
  t236 = (v8227 + v8219)
  t237 = (v8215 + v6474)
  t238 = (v8245 + v8237)
  t239 = (v8280 * v8213)
  t240 = (v8286 + v8282)
  t241 = (v8282 - v8296)
  t242 = (v8300 + v8004)
  t243 = (v8296 + v6572)
  t244 = (v8336 + v8328)
  t245 = (v8338 + v8006)
  t246 = extract<63:56>(v2059)
  t247 = extract<55:48>(v2059)
  t248 = extract<47:40>(v2059)
  t249 = extract<39:32>(v2059)
  t250 = extract<31:24>(v2059)
  t251 = extract<23:16>(v2059)
  t252 = extract<15:8>(v2059)
  t253 = extract<63:56>(v2050)
  t254 = extract<55:48>(v2050)
  t255 = extract<47:40>(v2050)
  t256 = extract<39:32>(v2050)
  t257 = extract<31:24>(v2050)
  t258 = extract<23:16>(v2050)
  t259 = extract<15:8>(v2050)
  t260 = extract<63:56>(v2056)
  t261 = extract<55:48>(v2056)
  t262 = extract<47:40>(v2056)
  t263 = extract<39:32>(v2056)
  t264 = extract<31:24>(v2056)
  t265 = extract<23:16>(v2056)
  t266 = extract<15:8>(v2056)
  t267 = extract<63:56>(v2048)
  t268 = extract<55:48>(v2048)
  t269 = extract<47:40>(v2048)
  t270 = extract<39:32>(v2048)
  t271 = extract<31:24>(v2048)
  t272 = extract<23:16>(v2048)
  t273 = extract<15:8>(v2048)
  t274 = extract<63:56>(v2049)
  t275 = extract<55:48>(v2049)
  t276 = extract<47:40>(v2049)
  t277 = extract<39:32>(v2049)
  t278 = extract<31:24>(v2049)
  t279 = extract<23:16>(v2049)
  t280 = extract<15:8>(v2049)
  t281 = extract<63:56>(v2055)
  t282 = extract<55:48>(v2055)
  t283 = extract<47:40>(v2055)
  t284 = extract<39:32>(v2055)
  t285 = extract<31:24>(v2055)
  t286 = extract<23:16>(v2055)
  t287 = extract<15:8>(v2055)
  t288 = extract<63:56>(v2054)
  t289 = extract<55:48>(v2054)
  t290 = extract<47:40>(v2054)
  t291 = extract<39:32>(v2054)
  t292 = extract<31:24>(v2054)
  t293 = extract<23:16>(v2054)
  t294 = extract<15:8>(v2054)
  t295 = extract<63:56>(v2051)
  t296 = extract<55:48>(v2051)
  t297 = extract<47:40>(v2051)
  t298 = extract<39:32>(v2051)
  t299 = extract<31:24>(v2051)
  t300 = extract<23:16>(v2051)
  t301 = extract<15:8>(v2051)
  t302 = extract<63:56>(v2247)
  t303 = extract<55:48>(v2247)
  t304 = extract<47:40>(v2247)
  t305 = extract<39:32>(v2247)
  t306 = extract<31:24>(v2247)
  t307 = extract<23:16>(v2247)
  t308 = extract<15:8>(v2247)
  t309 = extract<63:56>(v2058)
  t310 = extract<55:48>(v2058)
  t311 = extract<47:40>(v2058)
  t312 = extract<39:32>(v2058)
  t313 = extract<31:24>(v2058)
  t314 = extract<23:16>(v2058)
  t315 = extract<15:8>(v2058)
  t316 = extract<63:56>(v2053)
  t317 = extract<55:48>(v2053)
  t318 = extract<47:40>(v2053)
  t319 = extract<39:32>(v2053)
  t320 = extract<31:24>(v2053)
  t321 = extract<23:16>(v2053)
  t322 = extract<15:8>(v2053)
  t323 = extract<63:56>(v2057)
  t324 = extract<55:48>(v2057)
  t325 = extract<47:40>(v2057)
  t326 = extract<39:32>(v2057)
  t327 = extract<31:24>(v2057)
  t328 = extract<23:16>(v2057)
  t329 = extract<15:8>(v2057)
  t330 = extract<63:56>(v2792)
  t331 = extract<55:48>(v2792)
  t332 = extract<47:40>(v2792)
  t333 = extract<39:32>(v2792)
  t334 = extract<31:24>(v2792)
  t335 = extract<23:16>(v2792)
  t336 = extract<15:8>(v2792)
  t337 = extract<63:56>(v2915)
  t338 = extract<55:48>(v2915)
  t339 = extract<47:40>(v2915)
  t340 = extract<39:32>(v2915)
  t341 = extract<31:24>(v2915)
  t342 = extract<23:16>(v2915)
  t343 = extract<15:8>(v2915)
  t344 = extract<63:56>(v3056)
  t345 = extract<55:48>(v3056)
  t346 = extract<47:40>(v3056)
  t347 = extract<39:32>(v3056)
  t348 = extract<31:24>(v3056)
  t349 = extract<23:16>(v3056)
  t350 = extract<15:8>(v3056)
  t351 = (v3750 - v3757)
  t352 = (0x1 & ((v3688 == 1) ? 0x1 : 0x0))
  t353 = zext<?>(v3771)
  t354 = (extract<31:0>(v3769) & v3772)
  t355 = extract<63:56>(v3776)
  t356 = extract<55:48>(v3776)
  t357 = extract<47:40>(v3776)
  t358 = extract<39:32>(v3776)
  t359 = extract<31:24>(v3775)
  t360 = extract<23:16>(v3775)
  t361 = extract<15:8>(v3775)
  t362 = extract<31:0>(v3992)
  t363 = extract<63:56>(v4027)
  t364 = extract<55:48>(v4027)
  t365 = extract<47:40>(v4027)
  t366 = extract<39:32>(v4027)
  t367 = extract<31:24>(v4027)
  t368 = extract<23:16>(v4027)
  t369 = extract<15:8>(v4027)
  t370 = extract<63:56>(v4670)
  t371 = extract<55:48>(v4670)
  t372 = extract<47:40>(v4670)
  t373 = extract<39:32>(v4670)
  t374 = extract<31:24>(v4670)
  t375 = extract<23:16>(v4670)
  t376 = extract<15:8>(v4670)
  t377 = extract<63:56>(v4847)
  t378 = extract<55:48>(v4847)
  t379 = extract<47:40>(v4847)
  t380 = extract<39:32>(v4847)
  t381 = extract<31:24>(v4847)
  t382 = extract<23:16>(v4847)
  t383 = extract<15:8>(v4847)
  t384 = extract<63:56>(v4862)
  t385 = extract<55:48>(v4862)
  t386 = extract<47:40>(v4862)
  t387 = extract<39:32>(v4862)
  t388 = extract<31:24>(v4862)
  t389 = extract<23:16>(v4862)
  t390 = extract<15:8>(v4862)
  t391 = extract<63:56>(v4892)
  t392 = extract<55:48>(v4892)
  t393 = extract<47:40>(v4892)
  t394 = extract<39:32>(v4892)
  t395 = extract<31:24>(v4892)
  t396 = extract<23:16>(v4892)
  t397 = extract<15:8>(v4892)
  t398 = extract<63:56>(v5202)
  t399 = extract<55:48>(v5202)
  t400 = extract<47:40>(v5202)
  t401 = extract<39:32>(v5202)
  t402 = extract<31:24>(v5202)
  t403 = extract<23:16>(v5202)
  t404 = extract<15:8>(v5202)
  t405 = extract<63:56>(v5291)
  t406 = extract<55:48>(v5291)
  t407 = extract<47:40>(v5291)
  t408 = extract<39:32>(v5291)
  t409 = extract<31:24>(v5291)
  t410 = extract<23:16>(v5291)
  t411 = extract<15:8>(v5291)
  t412 = extract<63:56>(v4905)
  t413 = extract<55:48>(v4905)
  t414 = extract<47:40>(v4905)
  t415 = extract<39:32>(v4905)
  t416 = extract<31:24>(v4905)
  t417 = extract<23:16>(v4905)
  t418 = extract<15:8>(v4905)
  t419 = extract<63:56>(v5556)
  t420 = extract<55:48>(v5556)
  t421 = extract<47:40>(v5556)
  t422 = extract<39:32>(v5556)
  t423 = extract<31:24>(v5556)
  t424 = extract<23:16>(v5556)
  t425 = extract<15:8>(v5556)
  t426 = extract<63:56>((v4907 + v5741))
  t427 = extract<55:48>((v4907 + v5741))
  t428 = extract<47:40>((v4907 + v5741))
  t429 = extract<39:32>((v4907 + v5741))
  t430 = extract<31:24>((v4907 + v5741))
  t431 = extract<23:16>((v4907 + v5741))
  t432 = extract<15:8>((v4907 + v5741))
  t433 = (v4907 + v5741)
  t434 = extract<63:56>(v5741)
  t435 = extract<55:48>(v5741)
  t436 = extract<47:40>(v5741)
  t437 = extract<39:32>(v5741)
  t438 = extract<31:24>(v5741)
  t439 = extract<23:16>(v5741)
  t440 = extract<15:8>(v5741)
  t441 = extract<63:56>(v5779)
  t442 = extract<55:48>(v5779)
  t443 = extract<47:40>(v5779)
  t444 = extract<39:32>(v5779)
  t445 = extract<31:24>(v5779)
  t446 = extract<23:16>(v5779)
  t447 = extract<15:8>(v5779)
  t448 = extract<63:56>(v5792)
  t449 = extract<55:48>(v5792)
  t450 = extract<47:40>(v5792)
  t451 = extract<39:32>(v5792)
  t452 = extract<31:24>(v5792)
  t453 = extract<23:16>(v5792)
  t454 = extract<15:8>(v5792)
  t455 = extract<63:56>(v5842)
  t456 = extract<55:48>(v5842)
  t457 = extract<47:40>(v5842)
  t458 = extract<39:32>(v5842)
  t459 = extract<31:24>(v5842)
  t460 = extract<23:16>(v5842)
  t461 = extract<15:8>(v5842)
  t462 = extract<63:56>(v5949)
  t463 = extract<55:48>(v5949)
  t464 = extract<47:40>(v5949)
  t465 = extract<39:32>(v5949)
  t466 = extract<31:24>(v5949)
  t467 = extract<23:16>(v5949)
  t468 = extract<15:8>(v5949)
  t469 = extract<63:56>(v6005)
  t470 = extract<55:48>(v6005)
  t471 = extract<47:40>(v6005)
  t472 = extract<39:32>(v6005)
  t473 = extract<31:24>(v6005)
  t474 = extract<23:16>(v6005)
  t475 = extract<15:8>(v6005)
  t476 = extract<63:56>(v6151)
  t477 = extract<55:48>(v6151)
  t478 = extract<47:40>(v6151)
  t479 = extract<39:32>(v6151)
  t480 = extract<31:24>(v6151)
  t481 = extract<23:16>(v6151)
  t482 = extract<15:8>(v6151)
  t483 = extract<63:56>(v6474)
  t484 = extract<55:48>(v6474)
  t485 = extract<47:40>(v6474)
  t486 = extract<39:32>(v6474)
  t487 = extract<31:24>(v6474)
  t488 = extract<23:16>(v6474)
  t489 = extract<15:8>(v6474)
  t490 = (v6498 - v6505)
  t491 = extract<63:56>(v6515)
  t492 = extract<55:48>(v6515)
  t493 = extract<47:40>(v6515)
  t494 = extract<39:32>(v6515)
  t495 = extract<31:24>(v6515)
  t496 = extract<23:16>(v6515)
  t497 = extract<15:8>(v6515)
  t498 = extract<63:56>(v6528)
  t499 = extract<55:48>(v6528)
  t500 = extract<47:40>(v6528)
  t501 = extract<39:32>(v6528)
  t502 = extract<31:24>(v6528)
  t503 = extract<23:16>(v6528)
  t504 = extract<15:8>(v6528)
  t505 = (extract<31:0>(v6543) & extract<31:0>(v6432))
  t506 = extract<63:56>(v6546)
  t507 = extract<55:48>(v6546)
  t508 = extract<47:40>(v6546)
  t509 = extract<39:32>(v6546)
  t510 = extract<31:24>(v6545)
  t511 = extract<23:16>(v6545)
  t512 = extract<15:8>(v6545)
  t513 = extract<63:56>(v6572)
  t514 = extract<55:48>(v6572)
  t515 = extract<47:40>(v6572)
  t516 = extract<39:32>(v6572)
  t517 = extract<31:24>(v6572)
  t518 = extract<23:16>(v6572)
  t519 = extract<15:8>(v6572)
  t520 = extract<63:56>(v6591)
  t521 = extract<55:48>(v6591)
  t522 = extract<47:40>(v6591)
  t523 = extract<39:32>(v6591)
  t524 = extract<31:24>(v6591)
  t525 = extract<23:16>(v6591)
  t526 = extract<15:8>(v6591)
  t527 = extract<63:56>(v6604)
  t528 = extract<55:48>(v6604)
  t529 = extract<47:40>(v6604)
  t530 = extract<39:32>(v6604)
  t531 = extract<31:24>(v6604)
  t532 = extract<23:16>(v6604)
  t533 = extract<15:8>(v6604)
  t534 = extract<63:56>(v6630)
  t535 = extract<55:48>(v6630)
  t536 = extract<47:40>(v6630)
  t537 = extract<39:32>(v6630)
  t538 = extract<31:24>(v6630)
  t539 = extract<23:16>(v6630)
  t540 = extract<15:8>(v6630)
  t541 = extract<63:56>(v6643)
  t542 = extract<55:48>(v6643)
  t543 = extract<47:40>(v6643)
  t544 = extract<39:32>(v6643)
  t545 = extract<31:24>(v6643)
  t546 = extract<23:16>(v6643)
  t547 = extract<15:8>(v6643)
  t548 = extract<63:56>(v6669)
  t549 = extract<55:48>(v6669)
  t550 = extract<47:40>(v6669)
  t551 = extract<39:32>(v6669)
  t552 = extract<31:24>(v6669)
  t553 = extract<23:16>(v6669)
  t554 = extract<15:8>(v6669)
  t555 = extract<63:56>(v6182)
  t556 = extract<55:48>(v6182)
  t557 = extract<47:40>(v6182)
  t558 = extract<39:32>(v6182)
  t559 = extract<31:24>(v6182)
  t560 = extract<23:16>(v6182)
  t561 = extract<15:8>(v6182)
  t562 = extract<63:56>(v6899)
  t563 = extract<55:48>(v6899)
  t564 = extract<47:40>(v6899)
  t565 = extract<39:32>(v6899)
  t566 = extract<31:24>(v6899)
  t567 = extract<23:16>(v6899)
  t568 = extract<15:8>(v6899)
  t569 = extract<63:56>(v7463)
  t570 = extract<55:48>(v7463)
  t571 = extract<47:40>(v7463)
  t572 = extract<39:32>(v7463)
  t573 = extract<31:24>(v7463)
  t574 = extract<23:16>(v7463)
  t575 = extract<15:8>(v7463)
  t576 = extract<31:0>(v6669)
  t577 = extract<63:56>(v7552)
  t578 = extract<55:48>(v7552)
  t579 = extract<47:40>(v7552)
  t580 = extract<39:32>(v7552)
  t581 = extract<63:56>(v7580)
  t582 = extract<55:48>(v7580)
  t583 = extract<47:40>(v7580)
  t584 = extract<39:32>(v7580)
  t585 = extract<31:24>(v7580)
  t586 = extract<23:16>(v7580)
  t587 = extract<15:8>(v7580)
  t588 = extract<63:56>(v7614)
  t589 = extract<55:48>(v7614)
  t590 = extract<47:40>(v7614)
  t591 = extract<39:32>(v7614)
  t592 = extract<31:24>(v7614)
  t593 = extract<23:16>(v7614)
  t594 = extract<15:8>(v7614)
  t595 = extract<63:56>(v8006)
  t596 = extract<55:48>(v8006)
  t597 = extract<47:40>(v8006)
  t598 = extract<39:32>(v8006)
  t599 = extract<31:24>(v8006)
  t600 = extract<23:16>(v8006)
  t601 = extract<15:8>(v8006)
  t602 = extract<63:56>(v8032)
  t603 = extract<55:48>(v8032)
  t604 = extract<47:40>(v8032)
  t605 = extract<39:32>(v8032)
  t606 = extract<31:24>(v8032)
  t607 = extract<23:16>(v8032)
  t608 = extract<15:8>(v8032)
  t609 = extract<63:56>(v8058)
  t610 = extract<55:48>(v8058)
  t611 = extract<47:40>(v8058)
  t612 = extract<39:32>(v8058)
  t613 = extract<63:56>(v8104)
  t614 = extract<55:48>(v8104)
  t615 = extract<47:40>(v8104)
  t616 = extract<39:32>(v8104)
  t617 = extract<31:24>(v8104)
  t618 = extract<23:16>(v8104)
  t619 = extract<15:8>(v8104)
  t620 = extract<63:56>(v8188)
  t621 = extract<55:48>(v8188)
  t622 = extract<47:40>(v8188)
  t623 = extract<39:32>(v8188)
  t624 = extract<31:24>(v8188)
  t625 = extract<23:16>(v8188)
  t626 = extract<15:8>(v8188)
  t627 = extract<63:56>(v8261)
  t628 = extract<55:48>(v8261)
  t629 = extract<47:40>(v8261)
  t630 = extract<39:32>(v8261)
  t631 = extract<31:24>(v8261)
  t632 = extract<23:16>(v8261)
  t633 = extract<15:8>(v8261)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18108ba42: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180550f81: mov rbp, rsp
    rbp = v2770;

    // 0x180550f8b: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2247;

    // 0x180550f93: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x180551007: sub rcx, r8
    rcx = t1;

    // 0x18055100e: sub rcx, r10
    rcx = t2;

    // 0x18055101b: add rsi, rcx
    rsi = t3;

    // 0x18055101e: imul rsi, rax
    rsi = v2944;

    // 0x180551035: mov rax, rdi
    rax = v2973;

    // 0x18055104f: sub rcx, rsi
    rcx = t4;

    // 0x18055105c: add rdi, rcx
    rdi = t5;

    // 0x18055105f: mov r15, qword ptr [r12 + 0x170]
    r15 = v2411;

    // 0x18055106f: add r10, r8
    r10 = t6;

    // 0x180551072: add r10, rsi
    r10 = t7;

    // 0x180551075: add r10, rdi
    r10 = v3048;

    // 0x180551086: mov rdi, r15
    rdi = v3023;

    // 0x180551089: xor rdi, rsi
    rdi = v3075;

    // 0x180551090: mov rcx, rdi
    rcx = v3086;

    // 0x180551097: mov r8, rdi
    r8 = v3086;

    // 0x18055109e: shr r8, cl
    r8 = v3101;

    // 0x1805510a4: mov r11, r8
    r11 = v3115;

    // 0x1805510b1: mov r9, r15
    r9 = v3023;

    // 0x1805510b4: xor r9, r8
    r9 = v3124;

    // 0x1805510bb: mov rcx, r9
    rcx = v3135;

    // 0x1805510c2: mov rdi, r9
    rdi = v3135;

    // 0x1805510e1: mov r8, r15
    r8 = v3023;

    // 0x1805510e4: xor r8, rsi
    r8 = v3179;

    // 0x1805510eb: mov rcx, r8
    rcx = v3190;

    // 0x1805510f2: mov r9, r8
    r9 = v3190;

    // 0x18055111d: mov r9, r15
    r9 = v3023;

    // 0x180551120: xor r9, rsi
    r9 = v3246;

    // 0x180551127: mov rcx, r9
    rcx = v3257;

    // 0x18055112e: mov r10, r9
    r10 = v3257;

    // 0x180551175: mov r9, r15
    r9 = v3023;

    // 0x180551178: xor r9, r8
    r9 = v3357;

    // 0x18055117f: mov rcx, r9
    rcx = v3368;

    // 0x180551186: mov r10, r9
    r10 = v3368;

    // 0x1805511b5: mov rdi, qword ptr [r12 + 0xb8]
    rdi = v2054;

    // 0x1805511c7: mov r10, rdi
    r10 = v3447;

    // 0x1805511ca: xor r10, r9
    r10 = t8;

    // 0x1805511cd: imul r10, r9
    r10 = t9;

    // 0x1805511d1: mov rcx, r10
    rcx = v3460;

    // 0x1805511d4: shr rcx, 0x3c
    rcx = t10;

    // 0x1805511d8: mov r8, r10
    r8 = v3460;

    // 0x1805511db: shr r8, 0x20
    r8 = t11;

    // 0x1805511df: shr r8, cl
    r8 = t12;

    // 0x1805511ec: mov rbx, rdi
    rbx = v3447;

    // 0x1805511ef: xor rbx, r11
    rbx = t13;

    // 0x1805511f2: imul rbx, r11
    rbx = t14;

    // 0x1805511f6: mov rcx, rbx
    rcx = v3500;

    // 0x1805511f9: shr rcx, 0x3c
    rcx = t15;

    // 0x1805511fd: mov r14, rbx
    r14 = v3500;

    // 0x180551200: shr r14, 0x20
    r14 = t16;

    // 0x180551204: shr r14, cl
    r14 = t17;

    // 0x180551207: xor r8, r10
    r8 = t18;

    // 0x18055120a: imul r8, r9
    r8 = t19;

    // 0x18055120e: xor r14, rbx
    r14 = t20;

    // 0x180551211: imul r14, r11
    r14 = t21;

    // 0x180551215: xor r14, r8
    r14 = t22;

    // 0x180551222: xor r10, r14
    r10 = t23;

    // 0x18055122f: mov r11, rdi
    r11 = v3447;

    // 0x180551232: xor r11, r9
    r11 = t24;

    // 0x180551235: imul r11, r9
    r11 = t25;

    // 0x180551239: mov rcx, r11
    rcx = v3578;

    // 0x18055123c: shr rcx, 0x3c
    rcx = t26;

    // 0x180551240: mov rbx, r11
    rbx = v3578;

    // 0x180551243: shr rbx, 0x20
    rbx = t27;

    // 0x180551247: shr rbx, cl
    rbx = t28;

    // 0x18055124a: xor rbx, r11
    rbx = t29;

    // 0x18055124d: imul rbx, r9
    rbx = t30;

    // 0x180551251: xor rbx, r8
    rbx = t31;

    // 0x18055125e: xor rcx, rbx
    rcx = t32;

    // 0x18055127f: sub r9, rsi
    r9 = v3669;

    // 0x180551282: imul r9, rax
    r9 = v3671;

    // 0x180551286: or rcx, r10
    rcx = t33;

    // 0x180551289: sete bl
    rbx = t34;

    // 0x180551296: mov r11, rdi
    r11 = v3447;

    // 0x180551299: xor r11, r10
    r11 = t35;

    // 0x18055129c: imul r11, r10
    r11 = t36;

    // 0x1805512a0: mov rcx, r11
    rcx = v3703;

    // 0x1805512a3: shr rcx, 0x3c
    rcx = t37;

    // 0x1805512a7: mov r14, r11
    r14 = v3703;

    // 0x1805512aa: shr r14, 0x20
    r14 = t38;

    // 0x1805512ae: shr r14, cl
    r14 = t39;

    // 0x1805512b1: xor r14, r11
    r14 = t40;

    // 0x1805512b4: imul r14, r10
    r14 = t41;

    // 0x1805512b8: and dl, bl
    rdx = t42;

    // 0x1805512ba: xor r14, r8
    r14 = t43;

    // 0x1805512d0: sete r10b
    r10 = t44;

    // 0x1805512d4: movzx ecx, dl
    rcx = t45;

    // 0x1805512d7: and r10d, ecx
    r10 = t46;

    // 0x1805512da: mov rax, r10
    rax = v3776;

    // 0x1805512eb: xor rdi, rdx
    rdi = t47;

    // 0x1805512ee: imul rdi, rdx
    rdi = t48;

    // 0x1805512f2: mov rcx, rdi
    rcx = v3805;

    // 0x1805512f5: shr rcx, 0x3c
    rcx = t49;

    // 0x1805512f9: mov r10, rdi
    r10 = v3805;

    // 0x1805512fc: shr r10, 0x20
    r10 = t50;

    // 0x180551300: shr r10, cl
    r10 = t51;

    // 0x180551303: xor r10, rdi
    r10 = t52;

    // 0x180551306: imul r10, rdx
    r10 = t53;

    // 0x18055130a: xor r10, r8
    r10 = t54;

    // 0x18055130d: add r9, rsi
    r9 = v3679;

    // 0x180551310: sub r10, r9
    r10 = t55;

    // 0x18055131d: add r12, r10
    r12 = t56;

    // 0x180551320: imul r12, rax
    r12 = t57;

    // 0x180551324: add r12, r9
    r12 = t58;

    // 0x180551331: mov r9, r15
    r9 = v3023;

    // 0x180551334: xor r9, rdi
    r9 = v3890;

    // 0x18055133b: mov rcx, r9
    rcx = v3901;

    // 0x180551342: mov rsi, r9
    rsi = v3901;

    // 0x180551356: mov r11, r15
    r11 = v3023;

    // 0x180551359: xor r11, r10
    r11 = v3930;

    // 0x180551360: mov rcx, r11
    rcx = v3941;

    // 0x180551367: mov rdx, r11
    rdx = v3941;

    // 0x18055137f: mov r8b, byte ptr [rbp - 0x10]
    r8 = t59;

    // 0x180551383: mov ecx, r8d
    rcx = t60;

    // 0x180551386: and cl, r13b
    rcx = t61;

    // 0x180551393: sub r10, r12
    r10 = t62;

    // 0x18055139d: imul r10, rax
    r10 = v4006;

    // 0x1805513c2: mov r9, r15
    r9 = v3023;

    // 0x1805513c5: xor r9, rsi
    r9 = v4056;

    // 0x1805513cc: mov rcx, r9
    rcx = v4067;

    // 0x1805513d3: mov r11, r9
    r11 = v4067;

    // 0x180551400: sete bl
    rbx = t63;

    // 0x180551414: mov rdi, r15
    rdi = v3023;

    // 0x180551417: xor rdi, rsi
    rdi = v4152;

    // 0x18055141e: mov rcx, rdi
    rcx = v4174;

    // 0x180551425: mov r9, rdi
    r9 = v4174;

    // 0x180551436: and bl, r8b
    rbx = t63;

    // 0x180551454: mov r9, rcx
    r9 = v4254;

    // 0x180551461: mov rsi, r15
    rsi = v3023;

    // 0x180551464: xor rsi, rax
    rsi = v4258;

    // 0x18055146b: mov rcx, rsi
    rcx = v4269;

    // 0x180551472: mov r11, rsi
    r11 = v4269;

    // 0x180551497: mov rax, r11
    rax = v4329;

    // 0x18055149a: mov r13, r12
    r13 = v3882;

    // 0x18055149d: sub rax, r12
    rax = t64;

    // 0x1805514a0: sub rax, r10
    rax = t65;

    // 0x1805514b1: add r15, rax
    r15 = t66;

    // 0x1805514b4: mov rax, qword ptr [rbp - 0x50]
    rax = v2673;

    // 0x1805514b8: mov rsi, qword ptr [rax + 8]
    rsi = v2059;

    // 0x1805514c6: mov rbx, rsi
    rbx = v4390;

    // 0x1805514c9: xor rbx, r11
    rbx = t67;

    // 0x1805514cc: imul rbx, r11
    rbx = t68;

    // 0x1805514d0: mov rcx, rbx
    rcx = v4403;

    // 0x1805514d3: shr rcx, 0x3c
    rcx = t69;

    // 0x1805514d7: mov rax, rbx
    rax = v4403;

    // 0x1805514da: shr rax, 0x20
    rax = t70;

    // 0x1805514de: shr rax, cl
    rax = t71;

    // 0x1805514e1: xor rax, rbx
    rax = t72;

    // 0x1805514ee: mov rdx, rsi
    rdx = v4390;

    // 0x1805514f1: xor rdx, r12
    rdx = t73;

    // 0x1805514f4: imul rdx, r12
    rdx = t74;

    // 0x1805514f8: mov rcx, rdx
    rcx = v4450;

    // 0x1805514fb: shr rcx, 0x3c
    rcx = t75;

    // 0x1805514ff: mov rbx, rdx
    rbx = v4450;

    // 0x180551502: shr rbx, 0x20
    rbx = t76;

    // 0x180551506: shr rbx, cl
    rbx = t77;

    // 0x180551509: imul rax, r11
    rax = t78;

    // 0x18055150d: xor rbx, rdx
    rbx = t79;

    // 0x180551510: imul rbx, r12
    rbx = t80;

    // 0x180551514: xor rbx, rax
    rbx = t81;

    // 0x180551521: mov r11, rsi
    r11 = v4390;

    // 0x180551524: xor r11, rdx
    r11 = t82;

    // 0x180551527: imul r11, rdx
    r11 = t83;

    // 0x18055152b: mov rcx, r11
    rcx = v4512;

    // 0x18055152e: shr rcx, 0x3c
    rcx = t84;

    // 0x180551532: mov r12, r11
    r12 = v4512;

    // 0x180551535: shr r12, 0x20
    r12 = t85;

    // 0x180551539: shr r12, cl
    r12 = t86;

    // 0x180551546: xor rcx, rbx
    rcx = t87;

    // 0x180551549: xor r12, r11
    r12 = t88;

    // 0x18055154c: imul r12, rdx
    r12 = t89;

    // 0x180551550: xor r12, rax
    r12 = t90;

    // 0x18055155d: xor r11, r12
    r11 = t91;

    // 0x180551560: or r11, rcx
    r11 = t92;

    // 0x18055156d: mov rbx, rsi
    rbx = v4390;

    // 0x180551570: xor rbx, rdx
    rbx = t93;

    // 0x180551573: imul rbx, rdx
    rbx = t94;

    // 0x180551577: mov rcx, rbx
    rcx = v4595;

    // 0x18055157a: shr rcx, 0x3c
    rcx = t95;

    // 0x18055157e: mov r12, rbx
    r12 = v4595;

    // 0x180551581: shr r12, 0x20
    r12 = t96;

    // 0x180551585: shr r12, cl
    r12 = t97;

    // 0x180551588: xor r12, rbx
    r12 = t98;

    // 0x18055158b: imul r12, rdx
    r12 = t99;

    // 0x18055158f: xor r12, rax
    r12 = t100;

    // 0x18055159c: xor rcx, r12
    rcx = t101;

    // 0x1805515a3: mov r9, qword ptr [rbp - 0xd0]
    r9 = v2973;

    // 0x1805515ad: mov r8, qword ptr [rbp - 0x88]
    r8 = v2794;

    // 0x1805515b7: lea rbx, [r10 + r15]
    rbx = v4027;

    // 0x1805515bb: add rbx, r13
    rbx = t102;

    // 0x1805515cf: sub r12, rbx
    r12 = t103;

    // 0x1805515d9: mov r10, rdx
    r10 = v4699;

    // 0x1805515ec: or rcx, r11
    rcx = t104;

    // 0x1805515ef: sete dl
    rdx = t105;

    // 0x1805515f2: or rdi, qword ptr [rbp - 0x20]
    rdi = v4252;

    // 0x1805515f6: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4130;

    // 0x1805515fa: or rcx, rdi
    rcx = v4752;

    // 0x18055160a: mov rcx, rdx
    rcx = v4768;

    // 0x18055160d: or rcx, r10
    rcx = v4705;

    // 0x180551614: or r14, rcx
    r14 = v4761;

    // 0x180551621: imul rcx, r14
    rcx = v4813;

    // 0x18055163c: imul rcx, r14
    rcx = v4829;

    // 0x18055164d: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2673;

    // 0x180551651: imul rdx, qword ptr [rcx + 0x38]
    rdx = v2050;

    // 0x18055165d: imul rdi, qword ptr [rcx + 0x80]
    rdi = v2049;

    // 0x180551673: mov rdx, qword ptr [rcx]
    rdx = v2710;

    // 0x18055167a: mov rdx, qword ptr [rcx + 0xa0]
    rdx = v2055;

    // 0x180551688: mov r11, qword ptr [rcx + 0x178]
    r11 = v2057;

    // 0x18055168f: mov rdx, qword ptr [rcx + 0x50]
    rdx = v2234;

    // 0x1805516a1: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3056;

    // 0x1805516b6: mov rdi, qword ptr [rbp - 8]
    rdi = v2915;

    // 0x1805516ba: sub rdi, rcx
    rdi = t106;

    // 0x1805516c7: add rdx, rdi
    rdx = t107;

    // 0x1805516ca: imul rdx, qword ptr [rbp - 0x40]
    rdx = v4964;

    // 0x1805516df: sub rdi, rdx
    rdi = t108;

    // 0x1805516ec: add r10, rdi
    r10 = t109;

    // 0x1805516ef: add rcx, qword ptr [rbp - 0x70]
    rcx = t110;

    // 0x1805516f3: add rcx, rdx
    rcx = t111;

    // 0x1805516fa: add rcx, r10
    rcx = v5019;

    // 0x180551738: add rdi, r10
    rdi = v5081;

    // 0x180551753: xor rsi, rdx
    rsi = t112;

    // 0x180551756: imul rsi, rdx
    rsi = t113;

    // 0x18055175a: mov rcx, rsi
    rcx = v5119;

    // 0x18055175d: shr rcx, 0x3c
    rcx = t114;

    // 0x180551761: mov r10, rsi
    r10 = v5119;

    // 0x180551764: shr r10, 0x20
    r10 = t115;

    // 0x180551768: shr r10, cl
    r10 = t116;

    // 0x18055176b: xor r10, rsi
    r10 = t117;

    // 0x18055176e: imul r10, rdx
    r10 = t118;

    // 0x180551772: xor r10, rax
    r10 = t119;

    // 0x180551775: mov rax, r10
    rax = v5159;

    // 0x180551778: sub rax, r13
    rax = t120;

    // 0x18055177b: sub rax, qword ptr [rbp - 0x80]
    rax = t121;

    // 0x18055177f: sub rax, r15
    rax = v5176;

    // 0x180551782: sub rax, r12
    rax = v5184;

    // 0x18055178f: add rcx, rax
    rcx = t122;

    // 0x1805517a4: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3429;

    // 0x1805517b6: sub r13, r14
    r13 = v5237;

    // 0x1805517b9: mov rbx, qword ptr [rbp - 0x30]
    rbx = v3651;

    // 0x1805517bd: imul r13, rbx
    r13 = v5239;

    // 0x1805517d9: add r8, rax
    r8 = v5259;

    // 0x1805517dc: imul r8, rbx
    r8 = v5261;

    // 0x1805517e0: mov r12, qword ptr [rbp - 0x28]
    r12 = v4014;

    // 0x1805517e4: or rbx, r12
    rbx = v5247;

    // 0x1805517e7: mov rdx, rbx
    rdx = v5275;

    // 0x1805517ea: or rbx, rsi
    rbx = v5275;

    // 0x1805517ed: or rbx, qword ptr [rbp - 0x58]
    rbx = t123;

    // 0x1805517f5: mov rdi, r11
    rdi = v4905;

    // 0x1805517fc: imul rbx, r11
    rbx = t124;

    // 0x18055180a: mov r9, rbx
    r9 = v5322;

    // 0x18055180d: imul r9, r11
    r9 = t125;

    // 0x18055181b: imul rcx, rdi
    rcx = t126;

    // 0x180551829: imul rbx, rsi
    rbx = t127;

    // 0x18055182d: add rcx, rbx
    rcx = t128;

    // 0x180551830: mov rsi, qword ptr [rbp - 0x10]
    rsi = v4300;

    // 0x18055183c: imul r11, rdi
    r11 = t129;

    // 0x180551840: sub rbx, rcx
    rbx = v5342;

    // 0x180551843: add r11, rbx
    r11 = t130;

    // 0x180551850: imul r15, rdi
    r15 = t131;

    // 0x180551854: add r15, rbx
    r15 = t132;

    // 0x180551857: add r13, r14
    r13 = v5249;

    // 0x180551867: imul rbx, r12
    rbx = v5415;

    // 0x18055186b: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v4329;

    // 0x180551889: lea rsi, [rbx + r14]
    rsi = v5423;

    // 0x180551890: sub r10, r13
    r10 = t133;

    // 0x180551893: sub r10, rbx
    r10 = t134;

    // 0x180551896: sub r10, r14
    r10 = v5477;

    // 0x1805518a6: mov rdi, qword ptr [rbp - 0x98]
    rdi = v4699;

    // 0x1805518b5: sub r10, rcx
    r10 = v5485;

    // 0x1805518c2: add r14, r10
    r14 = t135;

    // 0x1805518d5: imul rcx, qword ptr [rbp - 0x58]
    rcx = t136;

    // 0x1805518de: sub rax, rcx
    rax = t137;

    // 0x1805518eb: add r13, rax
    r13 = t138;

    // 0x1805518ee: imul r13, r12
    r13 = v5581;

    // 0x1805518f6: sub rax, r13
    rax = t139;

    // 0x180551903: add rbx, rax
    rbx = t140;

    // 0x180551906: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4300;

    // 0x18055190e: sub rax, rbx
    rax = v5597;

    // 0x18055191b: add r10, rax
    r10 = t141;

    // 0x180551922: sub rax, r10
    rax = v5621;

    // 0x18055192f: add r12, rax
    r12 = t142;

    // 0x180551932: mov rax, qword ptr [rbp - 0xb8]
    rax = v4768;

    // 0x180551939: mov rdi, qword ptr [rbp - 8]
    rdi = v5202;

    // 0x180551941: sub r15, r11
    r15 = v5397;

    // 0x180551958: mov rax, qword ptr [rbp - 0xc0]
    rax = v4670;

    // 0x18055195f: add rax, qword ptr [rbp - 0x60]
    rax = t143;

    // 0x180551963: add rax, qword ptr [rbp - 0x90]
    rax = v5713;

    // 0x18055196a: mov r12, rax
    r12 = v5721;

    // 0x180551977: add rax, r12
    rax = t144;

    // 0x18055197a: add rax, rdi
    rax = v5733;

    // 0x180551981: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2673;

    // 0x180551988: mov rax, qword ptr [rbp - 0xb0]
    rax = v4847;

    // 0x180551993: mov rax, qword ptr [rbp - 0xa8]
    rax = v4862;

    // 0x1805519a1: or rdx, qword ptr [rbp - 0x58]
    rdx = t145;

    // 0x1805519a5: mov rax, qword ptr [rbp - 0xd8]
    rax = v3023;

    // 0x1805519ac: mov r12, qword ptr [rbp - 0xa0]
    r12 = v4892;

    // 0x1805519b3: sub r12, rax
    r12 = v5814;

    // 0x1805519b6: or rdx, qword ptr [rbp - 0x18]
    rdx = v5805;

    // 0x1805519ba: or rdx, rcx
    rdx = v5824;

    // 0x1805519bd: imul rdx, r12
    rdx = t146;

    // 0x1805519c1: add rdx, rax
    rdx = v5838;

    // 0x1805519d9: mov rax, qword ptr [rbp - 0x70]
    rax = v2792;

    // 0x1805519dd: imul rdx, rax
    rdx = t147;

    // 0x1805519e1: mov r12, qword ptr [rbp - 0x40]
    r12 = v5291;

    // 0x1805519e5: imul r12, rax
    r12 = t148;

    // 0x1805519f3: mov rcx, r12
    rcx = v5873;

    // 0x1805519f6: imul rcx, r14
    rcx = t149;

    // 0x1805519fa: add rcx, rdx
    rcx = t150;

    // 0x180551a07: imul r12, rdx
    r12 = t151;

    // 0x180551a15: imul rdx, rax
    rdx = t152;

    // 0x180551a19: add rdx, r12
    rdx = t153;

    // 0x180551a21: imul rax, r14
    rax = t154;

    // 0x180551a25: add rax, r12
    rax = t155;

    // 0x180551a28: add rcx, rdx
    rcx = v5885;

    // 0x180551a2b: sub rax, rdx
    rax = v5921;

    // 0x180551a33: add rax, rcx
    rax = v5929;

    // 0x180551a4a: imul rax, qword ptr [rbp - 0x78]
    rax = t156;

    // 0x180551a4f: add r9, rax
    r9 = t157;

    // 0x180551a52: add r9, qword ptr [rbp - 0x48]
    r9 = v5981;

    // 0x180551a56: add r9, r11
    r9 = v5989;

    // 0x180551a59: add r15, r9
    r15 = v5997;

    // 0x180551a67: add rsi, qword ptr [rbp - 0x38]
    rsi = v6024;

    // 0x180551a78: add rax, qword ptr [rbp - 0x28]
    rax = v6042;

    // 0x180551a92: add r8, rax
    r8 = v5269;

    // 0x180551a95: add r8, qword ptr [rbp - 0x30]
    r8 = t158;

    // 0x180551a99: add r8, r13
    r8 = t159;

    // 0x180551a9c: add r8, rbx
    r8 = v6091;

    // 0x180551a9f: add r8, r10
    r8 = v6099;

    // 0x180551aa2: add r8, qword ptr [rbp - 8]
    r8 = v6107;

    // 0x180551ab0: add rax, r8
    rax = t160;

    // 0x180551ab3: add rax, qword ptr [rbp - 0x20]
    rax = t161;

    // 0x180551ab7: mov r12, rdi
    r12 = v5766;

    // 0x180551ac1: pop rbp
    rbp = v2057;

    // 0x18123c2ca: mov rbp, rsp
    rbp = v6156;

    // 0x18123c2d4: mov r13, r12
    r13 = v6141;

    // 0x18123c2d7: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x18123c2dc: mov rsi, qword ptr [r12 + 0xb8]
    rsi = v2054;

    // 0x18123c2e4: mov r12, qword ptr [r12 + 0x198]
    r12 = v6050;

    // 0x18123c2f3: sub rax, r8
    rax = t162;

    // 0x18123c325: mov r10, rsi
    r10 = v6182;

    // 0x18123c328: xor r10, r9
    r10 = t163;

    // 0x18123c32b: imul r10, r9
    r10 = t164;

    // 0x18123c32f: mov rcx, r10
    rcx = v6240;

    // 0x18123c332: shr rcx, 0x3c
    rcx = t165;

    // 0x18123c336: mov rdx, r10
    rdx = v6240;

    // 0x18123c339: shr rdx, 0x20
    rdx = t166;

    // 0x18123c33d: shr rdx, cl
    rdx = t167;

    // 0x18123c340: imul rax, r11
    rax = v6188;

    // 0x18123c344: xor rdx, r10
    rdx = t168;

    // 0x18123c347: imul rdx, r9
    rdx = t169;

    // 0x18123c355: mov r10, rsi
    r10 = v6182;

    // 0x18123c358: xor r10, r9
    r10 = t170;

    // 0x18123c35b: imul r10, r9
    r10 = t171;

    // 0x18123c35f: mov rcx, r10
    rcx = v6295;

    // 0x18123c362: shr rcx, 0x3c
    rcx = t172;

    // 0x18123c366: mov rbx, r10
    rbx = v6295;

    // 0x18123c369: shr rbx, 0x20
    rbx = t173;

    // 0x18123c36d: shr rbx, cl
    rbx = t174;

    // 0x18123c370: xor rbx, r10
    rbx = t175;

    // 0x18123c373: imul rbx, r9
    rbx = t176;

    // 0x18123c377: xor rbx, rdx
    rbx = t177;

    // 0x18123c384: xor r9, rbx
    r9 = t178;

    // 0x18123c391: mov rbx, rsi
    rbx = v6182;

    // 0x18123c394: xor rbx, r10
    rbx = t179;

    // 0x18123c397: imul rbx, r10
    rbx = t180;

    // 0x18123c39b: mov rcx, rbx
    rcx = v6362;

    // 0x18123c39e: shr rcx, 0x3c
    rcx = t181;

    // 0x18123c3a2: mov r14, rbx
    r14 = v6362;

    // 0x18123c3a5: shr r14, 0x20
    r14 = t182;

    // 0x18123c3a9: shr r14, cl
    r14 = t183;

    // 0x18123c3ac: xor r14, rbx
    r14 = t184;

    // 0x18123c3af: imul r14, r10
    r14 = t185;

    // 0x18123c3b3: xor r14, rdx
    r14 = t186;

    // 0x18123c3c0: xor rcx, r14
    rcx = t187;

    // 0x18123c3c5: or rcx, r9
    rcx = t188;

    // 0x18123c3c8: sete bl
    rbx = t189;

    // 0x18123c3d5: mov r10, rsi
    r10 = v6182;

    // 0x18123c3d8: xor r10, r9
    r10 = t190;

    // 0x18123c3db: imul r10, r9
    r10 = t191;

    // 0x18123c3df: mov rcx, r10
    rcx = v6445;

    // 0x18123c3e2: shr rcx, 0x3c
    rcx = t192;

    // 0x18123c3e6: mov r14, r10
    r14 = v6445;

    // 0x18123c3e9: shr r14, 0x20
    r14 = t193;

    // 0x18123c3ed: shr r14, cl
    r14 = t194;

    // 0x18123c3f0: mov rcx, qword ptr [r13]
    rcx = v5741;

    // 0x18123c3f8: xor r14, r10
    r14 = t195;

    // 0x18123c3fb: imul r14, r9
    r14 = t196;

    // 0x18123c3ff: xor r14, rdx
    r14 = t197;

    // 0x18123c40f: mov rcx, qword ptr [r13 + 0x38]
    rcx = v5779;

    // 0x18123c417: mov rcx, qword ptr [r13 + 0x78]
    rcx = v2048;

    // 0x18123c425: sete r9b
    r9 = t198;

    // 0x18123c429: and r9d, ebx
    r9 = t199;

    // 0x18123c436: imul rcx, r9
    rcx = t200;

    // 0x18123c43a: mov r15, r9
    r15 = v6546;

    // 0x18123c441: add rcx, qword ptr [r13 + 0x50]
    rcx = t201;

    // 0x18123c449: mov rcx, qword ptr [r13 + 0x80]
    rcx = v5792;

    // 0x18123c454: mov rcx, qword ptr [r13 + 0xa0]
    rcx = v5842;

    // 0x18123c45f: mov rbx, qword ptr [r13 + 0xc0]
    rbx = v2398;

    // 0x18123c46a: mov rcx, qword ptr [r13 + 0xc8]
    rcx = v2051;

    // 0x18123c475: mov rcx, qword ptr [r13 + 0xf0]
    rcx = v5949;

    // 0x18123c480: mov rcx, qword ptr [r13 + 0x170]
    rcx = v2411;

    // 0x18123c48b: mov rcx, qword ptr [r13 + 0x178]
    rcx = v6005;

    // 0x18123c4a4: mov r9, rax
    r9 = v6682;

    // 0x18123c4b1: mov r10, rax
    r10 = v6682;

    // 0x18123c4c6: add rcx, r10
    rcx = v6736;

    // 0x18123c4d6: mov r10, rbx
    r10 = v6617;

    // 0x18123c4ec: imul rcx, r11
    rcx = v6744;

    // 0x18123c4f4: imul r9, r11
    r9 = v6781;

    // 0x18123c506: xor rsi, r9
    rsi = t202;

    // 0x18123c509: imul rsi, r9
    rsi = t203;

    // 0x18123c50d: mov rcx, rsi
    rcx = v6819;

    // 0x18123c510: shr rcx, 0x3c
    rcx = t204;

    // 0x18123c514: mov rdi, rsi
    rdi = v6819;

    // 0x18123c517: shr rdi, 0x20
    rdi = t205;

    // 0x18123c51b: shr rdi, cl
    rdi = t206;

    // 0x18123c51e: xor rdi, rsi
    rdi = t207;

    // 0x18123c52b: mov r10, rax
    r10 = v6682;

    // 0x18123c52e: xor r10, rsi
    r10 = v6855;

    // 0x18123c535: mov rcx, r10
    rcx = v6866;

    // 0x18123c53c: mov r8, r10
    r8 = v6866;

    // 0x18123c546: imul rdi, r9
    rdi = t208;

    // 0x18123c54a: xor rdi, rdx
    rdi = t209;

    // 0x18123c562: mov r9, rax
    r9 = v6682;

    // 0x18123c565: xor r9, rsi
    r9 = v6928;

    // 0x18123c56c: mov rcx, r9
    rcx = v6939;

    // 0x18123c573: mov rdx, r9
    rdx = v6939;

    // 0x18123c591: mov r9, rax
    r9 = v6682;

    // 0x18123c594: xor r9, rsi
    r9 = v6986;

    // 0x18123c59b: mov rcx, r9
    rcx = v6997;

    // 0x18123c5a2: mov r10, r9
    r10 = v6997;

    // 0x18123c5da: add rbx, rdi
    rbx = t210;

    // 0x18123c5dd: imul rbx, r15
    rbx = t211;

    // 0x18123c5f1: sub r10, rbx
    r10 = t212;

    // 0x18123c5f4: imul r10, rsi
    r10 = v7087;

    // 0x18123c5f8: mov rdi, rsi
    rdi = v7078;

    // 0x18123c60f: mov r9, rax
    r9 = v6682;

    // 0x18123c612: xor r9, rsi
    r9 = v7121;

    // 0x18123c619: mov rcx, r9
    rcx = v7132;

    // 0x18123c620: mov r15, r9
    r15 = v7132;

    // 0x18123c649: mov rsi, rdx
    rsi = v7203;

    // 0x18123c656: xor rax, rdx
    rax = v7207;

    // 0x18123c65d: mov rcx, rax
    rcx = v7216;

    // 0x18123c664: mov r9, rax
    r9 = v7216;

    // 0x18123c67e: mov rax, r9
    rax = v7265;

    // 0x18123c681: sub rax, rbx
    rax = t213;

    // 0x18123c684: sub rax, r10
    rax = t214;

    // 0x18123c691: add rcx, rax
    rcx = t215;

    // 0x18123c694: add rbx, qword ptr [rbp - 0x40]
    rbx = t216;

    // 0x18123c698: add rbx, r10
    rbx = t217;

    // 0x18123c69f: add rbx, rcx
    rbx = v7308;

    // 0x18123c6b3: mov rdx, qword ptr [rbp - 0x68]
    rdx = v6515;

    // 0x18123c6b7: sub rdx, rcx
    rdx = t218;

    // 0x18123c6c4: add rax, rdx
    rax = t219;

    // 0x18123c6d4: mov r8, rdx
    r8 = v7367;

    // 0x18123c6f8: or r11, rsi
    r11 = v7247;

    // 0x18123c6ff: add r8, rax
    r8 = v7375;

    // 0x18123c706: mov rax, qword ptr [rbp - 0x28]
    rax = v6528;

    // 0x18123c70a: mov rdx, qword ptr [rbp - 8]
    rdx = v6604;

    // 0x18123c70e: sub rax, rdx
    rax = t220;

    // 0x18123c715: add rax, rdx
    rax = v7449;

    // 0x18123c71c: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6591;

    // 0x18123c720: sub rdx, rcx
    rdx = t221;

    // 0x18123c72d: add rax, rdx
    rax = t222;

    // 0x18123c741: add rdx, rax
    rdx = v7512;

    // 0x18123c748: mov eax, dword ptr [rbp - 0x48]
    rax = t223;

    // 0x18123c74b: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6630;

    // 0x18123c74f: sub rcx, rax
    rcx = t224;

    // 0x18123c756: add rcx, rax
    rcx = v7536;

    // 0x18123c75d: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6546;

    // 0x18123c761: or rcx, rdi
    rcx = t225;

    // 0x18123c764: or rcx, rsi
    rcx = v7573;

    // 0x18123c775: imul rax, rcx
    rax = t226;

    // 0x18123c783: add rcx, rax
    rcx = t227;

    // 0x18123c786: imul rcx, qword ptr [rbp - 0x18]
    rcx = t228;

    // 0x18123c797: add rax, rax
    rax = v7631;

    // 0x18123c7a4: add rcx, r14
    rcx = v7646;

    // 0x18123c7a7: mov rdx, rcx
    rdx = v7648;

    // 0x18123c7aa: sub rcx, rax
    rcx = v7648;

    // 0x18123c7ba: mov r10, r14
    r10 = v6793;

    // 0x18123c7cc: mov rax, rdx
    rax = v7668;

    // 0x18123c7ec: mov rax, r10
    rax = v7746;

    // 0x18123c7fb: mov rdx, rax
    rdx = v7763;

    // 0x18123c80f: mov r8, rcx
    r8 = v7795;

    // 0x18123c827: mov rsi, rdi
    rsi = v7820;

    // 0x18123c883: mov rdx, r14
    rdx = v7869;

    // 0x18123c88a: mov rcx, r12
    rcx = v7850;

    // 0x18123c8ab: lea rax, [r10 + rbx + 0x1b6d1]
    rax = t229;

    // 0x18123c8b7: mov r8, qword ptr [rbp - 0x20]
    r8 = v7428;

    // 0x18123c8bf: mov r8, qword ptr [rbp - 0x28]
    r8 = v7463;

    // 0x18123c8c7: mov r8, qword ptr [rbp - 8]
    r8 = v7516;

    // 0x18123c8d2: mov r8, qword ptr [rbp - 0x30]
    r8 = v7552;

    // 0x18123c8ee: mov rdx, qword ptr [rbp - 0x18]
    rdx = v7614;

    // 0x18123c906: mov rdx, qword ptr [rbp - 0x78]
    rdx = v6656;

    // 0x18123c911: add rdx, rcx
    rdx = v8132;

    // 0x18123c925: imul rcx, qword ptr [rbp - 0x10]
    rcx = t230;

    // 0x18123c934: add rdx, rcx
    rdx = t231;

    // 0x18123c937: imul rdx, qword ptr [rbp - 0x48]
    rdx = t232;

    // 0x18123c94d: add rcx, qword ptr [rbp - 0x70]
    rcx = t233;

    // 0x18123c951: mov rdi, qword ptr [rbp - 0x38]
    rdi = v6546;

    // 0x18123c955: imul rcx, rdi
    rcx = t234;

    // 0x18123c959: sub r9, rcx
    r9 = t235;

    // 0x18123c966: add rdx, r9
    rdx = t236;

    // 0x18123c969: add rcx, qword ptr [rbp - 0x40]
    rcx = t237;

    // 0x18123c977: add rsi, rcx
    rsi = t238;

    // 0x18123c97a: mov r8, qword ptr [rbp - 0x50]
    r8 = v7247;

    // 0x18123c982: add rsi, rdx
    rsi = v8247;

    // 0x18123c996: imul rcx, rdi
    rcx = t239;

    // 0x18123c9a4: add rdx, rcx
    rdx = t240;

    // 0x18123c9a7: imul rdx, qword ptr [rbp - 0x58]
    rdx = v8288;

    // 0x18123c9ac: sub rcx, rdx
    rcx = t241;

    // 0x18123c9af: add rcx, r10
    rcx = t242;

    // 0x18123c9b6: add rdx, qword ptr [rbp - 0x80]
    rdx = t243;

    // 0x18123c9ba: add rdx, rcx
    rdx = v8320;

    // 0x18123c9c7: add rcx, rdx
    rcx = t244;

    // 0x18123c9ca: add rcx, rax
    rcx = t245;

    // 0x18123c9cd: mov r12, r13
    r12 = v6178;

    // 0x18123c9d7: pop rbp
    rbp = v6151;

    // 0x18040988c: mov rsp, r12
    rsp = v8354;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v8019;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8032;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v8045;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v5842;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v8058;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v8104;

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
    rax = v8153;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v8188;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x18040989c: call rax
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t246;
    *(uint8_t*)0x7fff001fee4e = t247;
    *(uint8_t*)0x7fff001fee4d = t248;
    *(uint8_t*)0x7fff001fee4c = t249;
    *(uint8_t*)0x7fff001fee4b = t250;
    *(uint8_t*)0x7fff001fee4a = t251;
    *(uint8_t*)0x7fff001fee49 = t252;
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
    *(uint8_t*)0x7fff001fee7f = t253;
    *(uint8_t*)0x7fff001fee7e = t254;
    *(uint8_t*)0x7fff001fee7d = t255;
    *(uint8_t*)0x7fff001fee7c = t256;
    *(uint8_t*)0x7fff001fee7b = t257;
    *(uint8_t*)0x7fff001fee7a = t258;
    *(uint8_t*)0x7fff001fee79 = t259;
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
    *(uint8_t*)0x7fff001fee27 = t260;
    *(uint8_t*)0x7fff001fee26 = t261;
    *(uint8_t*)0x7fff001fee25 = t262;
    *(uint8_t*)0x7fff001fee24 = t263;
    *(uint8_t*)0x7fff001fee23 = t264;
    *(uint8_t*)0x7fff001fee22 = t265;
    *(uint8_t*)0x7fff001fee21 = t266;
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
    *(uint8_t*)0x7fff001feebf = t267;
    *(uint8_t*)0x7fff001feebe = t268;
    *(uint8_t*)0x7fff001feebd = t269;
    *(uint8_t*)0x7fff001feebc = t270;
    *(uint8_t*)0x7fff001feebb = t271;
    *(uint8_t*)0x7fff001feeba = t272;
    *(uint8_t*)0x7fff001feeb9 = t273;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t274;
    *(uint8_t*)0x7fff001feec6 = t275;
    *(uint8_t*)0x7fff001feec5 = t276;
    *(uint8_t*)0x7fff001feec4 = t277;
    *(uint8_t*)0x7fff001feec3 = t278;
    *(uint8_t*)0x7fff001feec2 = t279;
    *(uint8_t*)0x7fff001feec1 = t280;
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
    *(uint8_t*)0x7fff001feee7 = t281;
    *(uint8_t*)0x7fff001feee6 = t282;
    *(uint8_t*)0x7fff001feee5 = t283;
    *(uint8_t*)0x7fff001feee4 = t284;
    *(uint8_t*)0x7fff001feee3 = t285;
    *(uint8_t*)0x7fff001feee2 = t286;
    *(uint8_t*)0x7fff001feee1 = t287;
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
    *(uint8_t*)0x7fff001feeff = t288;
    *(uint8_t*)0x7fff001feefe = t289;
    *(uint8_t*)0x7fff001feefd = t290;
    *(uint8_t*)0x7fff001feefc = t291;
    *(uint8_t*)0x7fff001feefb = t292;
    *(uint8_t*)0x7fff001feefa = t293;
    *(uint8_t*)0x7fff001feef9 = t294;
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
    *(uint8_t*)0x7fff001fef0f = t295;
    *(uint8_t*)0x7fff001fef0e = t296;
    *(uint8_t*)0x7fff001fef0d = t297;
    *(uint8_t*)0x7fff001fef0c = t298;
    *(uint8_t*)0x7fff001fef0b = t299;
    *(uint8_t*)0x7fff001fef0a = t300;
    *(uint8_t*)0x7fff001fef09 = t301;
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
    *(uint8_t*)0x7fff001fef37 = t302;
    *(uint8_t*)0x7fff001fef36 = t303;
    *(uint8_t*)0x7fff001fef35 = t304;
    *(uint8_t*)0x7fff001fef34 = t305;
    *(uint8_t*)0x7fff001fef33 = t306;
    *(uint8_t*)0x7fff001fef32 = t307;
    *(uint8_t*)0x7fff001fef31 = t308;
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
    *(uint8_t*)0x7fff001fef67 = t309;
    *(uint8_t*)0x7fff001fef66 = t310;
    *(uint8_t*)0x7fff001fef65 = t311;
    *(uint8_t*)0x7fff001fef64 = t312;
    *(uint8_t*)0x7fff001fef63 = t313;
    *(uint8_t*)0x7fff001fef62 = t314;
    *(uint8_t*)0x7fff001fef61 = t315;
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
    *(uint8_t*)0x7fff001fef7f = t316;
    *(uint8_t*)0x7fff001fef7e = t317;
    *(uint8_t*)0x7fff001fef7d = t318;
    *(uint8_t*)0x7fff001fef7c = t319;
    *(uint8_t*)0x7fff001fef7b = t320;
    *(uint8_t*)0x7fff001fef7a = t321;
    *(uint8_t*)0x7fff001fef79 = t322;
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
    *(uint8_t*)0x7fff001fefbf = t323;
    *(uint8_t*)0x7fff001fefbe = t324;
    *(uint8_t*)0x7fff001fefbd = t325;
    *(uint8_t*)0x7fff001fefbc = t326;
    *(uint8_t*)0x7fff001fefbb = t327;
    *(uint8_t*)0x7fff001fefba = t328;
    *(uint8_t*)0x7fff001fefb9 = t329;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x180398ca5: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18108ba53: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18108ba64: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180550f80: push rbp
    *(uint8_t*)0x7fff001fee37 = t323;
    *(uint8_t*)0x7fff001fee36 = t324;
    *(uint8_t*)0x7fff001fee35 = t325;
    *(uint8_t*)0x7fff001fee34 = t326;
    *(uint8_t*)0x7fff001fee33 = t327;
    *(uint8_t*)0x7fff001fee32 = t328;
    *(uint8_t*)0x7fff001fee31 = t329;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180550fb4: cmp r13, rax
    *(bytes<0>*)<sym> = 0x144b975e38a74b47;

    // 0x180550fba: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2822;

    // 0x180550fc8: cmp r13, rax
    *(bytes<0>*)<sym> = 0x144b975e38a74b48;

    // 0x180550fdd: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x6c727df8e371bf00;

    // 0x180550fed: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x6c727df8e371beff;

    // 0x180550ff8: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v2889;

    // 0x180551003: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t330;
    *(uint8_t*)0x7fff001fedc6 = t331;
    *(uint8_t*)0x7fff001fedc5 = t332;
    *(uint8_t*)0x7fff001fedc4 = t333;
    *(uint8_t*)0x7fff001fedc3 = t334;
    *(uint8_t*)0x7fff001fedc2 = t335;
    *(uint8_t*)0x7fff001fedc1 = t336;
    *(uint64_t*)0x7fff001fedc0 = v2792;

    // 0x18055100a: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t337;
    *(uint8_t*)0x7fff001fee2e = t338;
    *(uint8_t*)0x7fff001fee2d = t339;
    *(uint8_t*)0x7fff001fee2c = t340;
    *(uint8_t*)0x7fff001fee2b = t341;
    *(uint8_t*)0x7fff001fee2a = t342;
    *(uint8_t*)0x7fff001fee29 = t343;
    *(uint64_t*)0x7fff001fee28 = v2915;

    // 0x18055102e: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xf9d8d3271dcaa6fc;

    // 0x180551038: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v2973;

    // 0x180551067: mov qword ptr [rbp - 0x50], r12
    *(uint64_t*)0x7fff001fede0 = v2673;

    // 0x180551078: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = t344;
    *(uint8_t*)0x7fff001fedfe = t345;
    *(uint8_t*)0x7fff001fedfd = t346;
    *(uint8_t*)0x7fff001fedfc = t347;
    *(uint8_t*)0x7fff001fedfb = t348;
    *(uint8_t*)0x7fff001fedfa = t349;
    *(uint8_t*)0x7fff001fedf9 = t350;
    *(uint64_t*)0x7fff001fedf8 = v3056;

    // 0x180551152: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v3313;

    // 0x1805511a4: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x79321a55d2a189e4;

    // 0x1805511b1: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3429;

    // 0x180551265: mov qword ptr [rbp - 0x88], r13
    *(uint8_t*)0x7fff001fedaf = 0xd8;
    *(uint8_t*)0x7fff001fedae = 0xaa;
    *(uint8_t*)0x7fff001fedad = 0x5e;
    *(uint8_t*)0x7fff001fedac = 0x1e;
    *(uint8_t*)0x7fff001fedab = 0x42;
    *(uint8_t*)0x7fff001fedaa = 0xe7;
    *(uint8_t*)0x7fff001feda9 = 0x68;
    *(uint64_t*)0x7fff001feda8 = v2794;

    // 0x180551271: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3651;

    // 0x1805512c7: cmp r14, rcx
    *(bytes<0>*)<sym> = t351;

    // 0x1805512d4: movzx ecx, dl
    *(bytes<0>*)<sym> = t352;
    *(bytes<0>*)<sym> = t353;

    // 0x1805512d7: and r10d, ecx
    *(bytes<0>*)<sym> = t354;

    // 0x1805512dd: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = t355;
    *(uint8_t*)0x7fff001fedde = t356;
    *(uint8_t*)0x7fff001feddd = t357;
    *(uint8_t*)0x7fff001feddc = t358;
    *(uint8_t*)0x7fff001feddb = t359;
    *(uint8_t*)0x7fff001fedda = t360;
    *(uint8_t*)0x7fff001fedd9 = t361;
    *(uint64_t*)0x7fff001fedd8 = v3776;

    // 0x180551383: mov ecx, r8d
    *(bytes<0>*)<sym> = t362;

    // 0x180551399: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4014;

    // 0x1805513f9: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4130;

    // 0x18055140d: mov qword ptr [rbp - 0xd8], r15
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3023;

    // 0x18055144a: cmp r9, rax
    *(bytes<0>*)<sym> = 0xa87efb09e87b2149;

    // 0x180551482: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v4300;

    // 0x180551490: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = 0xd0;
    *(uint8_t*)0x7fff001fed6e = 0x82;
    *(uint8_t*)0x7fff001fed6d = 0xeb;
    *(uint8_t*)0x7fff001fed6c = 0x4;
    *(uint8_t*)0x7fff001fed6b = 0x20;
    *(uint8_t*)0x7fff001fed6a = 0x92;
    *(uint8_t*)0x7fff001fed69 = 0xbb;
    *(uint64_t*)0x7fff001fed68 = v4329;

    // 0x1805514a3: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = t363;
    *(uint8_t*)0x7fff001fedb6 = t364;
    *(uint8_t*)0x7fff001fedb5 = t365;
    *(uint8_t*)0x7fff001fedb4 = t366;
    *(uint8_t*)0x7fff001fedb3 = t367;
    *(uint8_t*)0x7fff001fedb2 = t368;
    *(uint8_t*)0x7fff001fedb1 = t369;
    *(uint64_t*)0x7fff001fedb0 = v4027;

    // 0x1805515be: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = t370;
    *(uint8_t*)0x7fff001fed76 = t371;
    *(uint8_t*)0x7fff001fed75 = t372;
    *(uint8_t*)0x7fff001fed74 = t373;
    *(uint8_t*)0x7fff001fed73 = t374;
    *(uint8_t*)0x7fff001fed72 = t375;
    *(uint8_t*)0x7fff001fed71 = t376;
    *(uint64_t*)0x7fff001fed70 = v4670;

    // 0x1805515dc: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4699;

    // 0x1805515e3: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4701;

    // 0x180551603: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4768;

    // 0x180551610: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4788;

    // 0x180551656: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t377;
    *(uint8_t*)0x7fff001fed86 = t378;
    *(uint8_t*)0x7fff001fed85 = t379;
    *(uint8_t*)0x7fff001fed84 = t380;
    *(uint8_t*)0x7fff001fed83 = t381;
    *(uint8_t*)0x7fff001fed82 = t382;
    *(uint8_t*)0x7fff001fed81 = t383;
    *(uint64_t*)0x7fff001fed80 = v4847;

    // 0x180551665: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t384;
    *(uint8_t*)0x7fff001fed8e = t385;
    *(uint8_t*)0x7fff001fed8d = t386;
    *(uint8_t*)0x7fff001fed8c = t387;
    *(uint8_t*)0x7fff001fed8b = t388;
    *(uint8_t*)0x7fff001fed8a = t389;
    *(uint8_t*)0x7fff001fed89 = t390;
    *(uint64_t*)0x7fff001fed88 = v4862;

    // 0x180551676: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v4879;

    // 0x180551681: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t391;
    *(uint8_t*)0x7fff001fed96 = t392;
    *(uint8_t*)0x7fff001fed95 = t393;
    *(uint8_t*)0x7fff001fed94 = t394;
    *(uint8_t*)0x7fff001fed93 = t395;
    *(uint8_t*)0x7fff001fed92 = t396;
    *(uint8_t*)0x7fff001fed91 = t397;
    *(uint64_t*)0x7fff001fed90 = v4892;

    // 0x180551693: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v4907;

    // 0x1805516a5: movups xmmword ptr [rcx + rdx], xmm0
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint8_t*)0x7fff001fed48 = 0x0;
    *(uint128_t*)0x7fff001fed40 = 0x0;

    // 0x180551745: mov qword ptr [rdx + rcx], rdi
    *(uint8_t*)0x7fff001fed47 = 0xc3;
    *(uint8_t*)0x7fff001fed46 = 0xe0;
    *(uint8_t*)0x7fff001fed45 = 0xfd;
    *(uint8_t*)0x7fff001fed44 = 0x8b;
    *(uint8_t*)0x7fff001fed43 = 0xc6;
    *(uint8_t*)0x7fff001fed42 = 0xee;
    *(uint8_t*)0x7fff001fed41 = 0x59;
    *(uint64_t*)0x7fff001fed40 = v5089;

    // 0x180551792: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t398;
    *(uint8_t*)0x7fff001fee2e = t399;
    *(uint8_t*)0x7fff001fee2d = t400;
    *(uint8_t*)0x7fff001fee2c = t401;
    *(uint8_t*)0x7fff001fee2b = t402;
    *(uint8_t*)0x7fff001fee2a = t403;
    *(uint8_t*)0x7fff001fee29 = t404;
    *(uint64_t*)0x7fff001fee28 = v5202;

    // 0x1805517f1: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = t405;
    *(uint8_t*)0x7fff001fedf6 = t406;
    *(uint8_t*)0x7fff001fedf5 = t407;
    *(uint8_t*)0x7fff001fedf4 = t408;
    *(uint8_t*)0x7fff001fedf3 = t409;
    *(uint8_t*)0x7fff001fedf2 = t410;
    *(uint8_t*)0x7fff001fedf1 = t411;
    *(uint64_t*)0x7fff001fedf0 = v5291;

    // 0x1805517f8: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = t412;
    *(uint8_t*)0x7fff001fedbe = t413;
    *(uint8_t*)0x7fff001fedbd = t414;
    *(uint8_t*)0x7fff001fedbc = t415;
    *(uint8_t*)0x7fff001fedbb = t416;
    *(uint8_t*)0x7fff001fedba = t417;
    *(uint8_t*)0x7fff001fedb9 = t418;
    *(uint64_t*)0x7fff001fedb8 = v4905;

    // 0x180551838: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v5356;

    // 0x1805518b1: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v5505;

    // 0x1805518da: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t419;
    *(uint8_t*)0x7fff001fee06 = t420;
    *(uint8_t*)0x7fff001fee05 = t421;
    *(uint8_t*)0x7fff001fee04 = t422;
    *(uint8_t*)0x7fff001fee03 = t423;
    *(uint8_t*)0x7fff001fee02 = t424;
    *(uint8_t*)0x7fff001fee01 = t425;
    *(uint64_t*)0x7fff001fee00 = v5556;

    // 0x18055194c: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v5681;

    // 0x180551954: mov qword ptr [rbp - 8], r12
    *(uint64_t*)0x7fff001fee28 = v5696;

    // 0x18055197d: add qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t426;
    *(uint8_t*)0x7fff001fee16 = t427;
    *(uint8_t*)0x7fff001fee15 = t428;
    *(uint8_t*)0x7fff001fee14 = t429;
    *(uint8_t*)0x7fff001fee13 = t430;
    *(uint8_t*)0x7fff001fee12 = t431;
    *(uint8_t*)0x7fff001fee11 = t432;
    *(uint64_t*)0x7fff001fee10 = t433;

    // 0x180551985: mov qword ptr [rdi], rax
    *(uint8_t*)0x7fff001fee47 = t434;
    *(uint8_t*)0x7fff001fee46 = t435;
    *(uint8_t*)0x7fff001fee45 = t436;
    *(uint8_t*)0x7fff001fee44 = t437;
    *(uint8_t*)0x7fff001fee43 = t438;
    *(uint8_t*)0x7fff001fee42 = t439;
    *(uint8_t*)0x7fff001fee41 = t440;
    *(uint64_t*)0x7fff001fee40 = v5741;

    // 0x18055198f: mov qword ptr [rdi + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t441;
    *(uint8_t*)0x7fff001fee7e = t442;
    *(uint8_t*)0x7fff001fee7d = t443;
    *(uint8_t*)0x7fff001fee7c = t444;
    *(uint8_t*)0x7fff001fee7b = t445;
    *(uint8_t*)0x7fff001fee7a = t446;
    *(uint8_t*)0x7fff001fee79 = t447;
    *(uint64_t*)0x7fff001fee78 = v5779;

    // 0x18055199a: mov qword ptr [rdi + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t448;
    *(uint8_t*)0x7fff001feec6 = t449;
    *(uint8_t*)0x7fff001feec5 = t450;
    *(uint8_t*)0x7fff001feec4 = t451;
    *(uint8_t*)0x7fff001feec3 = t452;
    *(uint8_t*)0x7fff001feec2 = t453;
    *(uint8_t*)0x7fff001feec1 = t454;
    *(uint64_t*)0x7fff001feec0 = v5792;

    // 0x1805519c4: mov qword ptr [rdi + 0xa0], rdx
    *(uint8_t*)0x7fff001feee7 = t455;
    *(uint8_t*)0x7fff001feee6 = t456;
    *(uint8_t*)0x7fff001feee5 = t457;
    *(uint8_t*)0x7fff001feee4 = t458;
    *(uint8_t*)0x7fff001feee3 = t459;
    *(uint8_t*)0x7fff001feee2 = t460;
    *(uint8_t*)0x7fff001feee1 = t461;
    *(uint64_t*)0x7fff001feee0 = v5842;

    // 0x180551a36: mov qword ptr [rdi + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t462;
    *(uint8_t*)0x7fff001fef36 = t463;
    *(uint8_t*)0x7fff001fef35 = t464;
    *(uint8_t*)0x7fff001fef34 = t465;
    *(uint8_t*)0x7fff001fef33 = t466;
    *(uint8_t*)0x7fff001fef32 = t467;
    *(uint8_t*)0x7fff001fef31 = t468;
    *(uint64_t*)0x7fff001fef30 = v5949;

    // 0x180551a5c: mov qword ptr [rdi + 0x178], r15
    *(uint8_t*)0x7fff001fefbf = t469;
    *(uint8_t*)0x7fff001fefbe = t470;
    *(uint8_t*)0x7fff001fefbd = t471;
    *(uint8_t*)0x7fff001fefbc = t472;
    *(uint8_t*)0x7fff001fefbb = t473;
    *(uint8_t*)0x7fff001fefba = t474;
    *(uint8_t*)0x7fff001fefb9 = t475;
    *(uint64_t*)0x7fff001fefb8 = v6005;

    // 0x180551a7c: mov qword ptr [rdi + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v6050;

    // 0x18123c2c9: push rbp
    *(uint8_t*)0x7fff001fee37 = t476;
    *(uint8_t*)0x7fff001fee36 = t477;
    *(uint8_t*)0x7fff001fee35 = t478;
    *(uint8_t*)0x7fff001fee34 = t479;
    *(uint8_t*)0x7fff001fee33 = t480;
    *(uint8_t*)0x7fff001fee32 = t481;
    *(uint8_t*)0x7fff001fee31 = t482;
    *(uint64_t*)0x7fff001fee30 = v6151;

    // 0x18123c300: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xb63b164ceb1ba7df;

    // 0x18123c314: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xb63b164ceb1ba7e0;

    // 0x18123c3f4: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t483;
    *(uint8_t*)0x7fff001fedf6 = t484;
    *(uint8_t*)0x7fff001fedf5 = t485;
    *(uint8_t*)0x7fff001fedf4 = t486;
    *(uint8_t*)0x7fff001fedf3 = t487;
    *(uint8_t*)0x7fff001fedf2 = t488;
    *(uint8_t*)0x7fff001fedf1 = t489;
    *(uint64_t*)0x7fff001fedf0 = v6474;

    // 0x18123c40c: cmp r14, rcx
    *(bytes<0>*)<sym> = t490;

    // 0x18123c413: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t491;
    *(uint8_t*)0x7fff001fedce = t492;
    *(uint8_t*)0x7fff001fedcd = t493;
    *(uint8_t*)0x7fff001fedcc = t494;
    *(uint8_t*)0x7fff001fedcb = t495;
    *(uint8_t*)0x7fff001fedca = t496;
    *(uint8_t*)0x7fff001fedc9 = t497;
    *(uint64_t*)0x7fff001fedc8 = v6515;

    // 0x18123c41b: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t498;
    *(uint8_t*)0x7fff001fee0e = t499;
    *(uint8_t*)0x7fff001fee0d = t500;
    *(uint8_t*)0x7fff001fee0c = t501;
    *(uint8_t*)0x7fff001fee0b = t502;
    *(uint8_t*)0x7fff001fee0a = t503;
    *(uint8_t*)0x7fff001fee09 = t504;
    *(uint64_t*)0x7fff001fee08 = v6528;

    // 0x18123c429: and r9d, ebx
    *(bytes<0>*)<sym> = t505;

    // 0x18123c43d: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = t506;
    *(uint8_t*)0x7fff001fedfe = t507;
    *(uint8_t*)0x7fff001fedfd = t508;
    *(uint8_t*)0x7fff001fedfc = t509;
    *(uint8_t*)0x7fff001fedfb = t510;
    *(uint8_t*)0x7fff001fedfa = t511;
    *(uint8_t*)0x7fff001fedf9 = t512;
    *(uint64_t*)0x7fff001fedf8 = v6546;

    // 0x18123c445: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t513;
    *(uint8_t*)0x7fff001fedb6 = t514;
    *(uint8_t*)0x7fff001fedb5 = t515;
    *(uint8_t*)0x7fff001fedb4 = t516;
    *(uint8_t*)0x7fff001fedb3 = t517;
    *(uint8_t*)0x7fff001fedb2 = t518;
    *(uint8_t*)0x7fff001fedb1 = t519;
    *(uint64_t*)0x7fff001fedb0 = v6572;

    // 0x18123c450: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t520;
    *(uint8_t*)0x7fff001fee26 = t521;
    *(uint8_t*)0x7fff001fee25 = t522;
    *(uint8_t*)0x7fff001fee24 = t523;
    *(uint8_t*)0x7fff001fee23 = t524;
    *(uint8_t*)0x7fff001fee22 = t525;
    *(uint8_t*)0x7fff001fee21 = t526;
    *(uint64_t*)0x7fff001fee20 = v6591;

    // 0x18123c45b: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t527;
    *(uint8_t*)0x7fff001fee2e = t528;
    *(uint8_t*)0x7fff001fee2d = t529;
    *(uint8_t*)0x7fff001fee2c = t530;
    *(uint8_t*)0x7fff001fee2b = t531;
    *(uint8_t*)0x7fff001fee2a = t532;
    *(uint8_t*)0x7fff001fee29 = t533;
    *(uint64_t*)0x7fff001fee28 = v6604;

    // 0x18123c466: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xf0;
    *(uint64_t*)0x7fff001fedd0 = v6617;

    // 0x18123c471: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t534;
    *(uint8_t*)0x7fff001fee06 = t535;
    *(uint8_t*)0x7fff001fee05 = t536;
    *(uint8_t*)0x7fff001fee04 = t537;
    *(uint8_t*)0x7fff001fee03 = t538;
    *(uint8_t*)0x7fff001fee02 = t539;
    *(uint8_t*)0x7fff001fee01 = t540;
    *(uint64_t*)0x7fff001fee00 = v6630;

    // 0x18123c47c: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t541;
    *(uint8_t*)0x7fff001fee1e = t542;
    *(uint8_t*)0x7fff001fee1d = t543;
    *(uint8_t*)0x7fff001fee1c = t544;
    *(uint8_t*)0x7fff001fee1b = t545;
    *(uint8_t*)0x7fff001fee1a = t546;
    *(uint8_t*)0x7fff001fee19 = t547;
    *(uint64_t*)0x7fff001fee18 = v6643;

    // 0x18123c487: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6656;

    // 0x18123c492: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t548;
    *(uint8_t*)0x7fff001fedee = t549;
    *(uint8_t*)0x7fff001feded = t550;
    *(uint8_t*)0x7fff001fedec = t551;
    *(uint8_t*)0x7fff001fedeb = t552;
    *(uint8_t*)0x7fff001fedea = t553;
    *(uint8_t*)0x7fff001fede9 = t554;
    *(uint64_t*)0x7fff001fede8 = v6669;

    // 0x18123c4b8: cmp rcx, r9
    *(bytes<0>*)<sym> = v6697;

    // 0x18123c4f8: mov qword ptr [r9 + r8], rsi
    *(uint8_t*)0x7fff001ff027 = t555;
    *(uint8_t*)0x7fff001ff026 = t556;
    *(uint8_t*)0x7fff001ff025 = t557;
    *(uint8_t*)0x7fff001ff024 = t558;
    *(uint8_t*)0x7fff001ff023 = t559;
    *(uint8_t*)0x7fff001ff022 = t560;
    *(uint8_t*)0x7fff001ff021 = t561;
    *(uint64_t*)0x7fff001ff020 = v6182;

    // 0x18123c54d: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t562;
    *(uint8_t*)0x7fff001fedc6 = t563;
    *(uint8_t*)0x7fff001fedc5 = t564;
    *(uint8_t*)0x7fff001fedc4 = t565;
    *(uint8_t*)0x7fff001fedc3 = t566;
    *(uint8_t*)0x7fff001fedc2 = t567;
    *(uint8_t*)0x7fff001fedc1 = t568;
    *(uint64_t*)0x7fff001fedc0 = v6899;

    // 0x18123c5fb: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7078;

    // 0x18123c643: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xf602e6cd27bd8e83;

    // 0x18123c6f4: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7247;

    // 0x18123c702: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x7f;
    *(uint8_t*)0x7fff001fee14 = 0xff;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x1f;
    *(uint8_t*)0x7fff001fee11 = 0xf0;
    *(uint64_t*)0x7fff001fee10 = v7428;

    // 0x18123c718: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t569;
    *(uint8_t*)0x7fff001fee0e = t570;
    *(uint8_t*)0x7fff001fee0d = t571;
    *(uint8_t*)0x7fff001fee0c = t572;
    *(uint8_t*)0x7fff001fee0b = t573;
    *(uint8_t*)0x7fff001fee0a = t574;
    *(uint8_t*)0x7fff001fee09 = t575;
    *(uint64_t*)0x7fff001fee08 = v7463;

    // 0x18123c744: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v7516;

    // 0x18123c748: mov eax, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t576;

    // 0x18123c759: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t577;
    *(uint8_t*)0x7fff001fee06 = t578;
    *(uint8_t*)0x7fff001fee05 = t579;
    *(uint8_t*)0x7fff001fee04 = t580;
    *(uint8_t*)0x7fff001fee03 = t552;
    *(uint8_t*)0x7fff001fee02 = t553;
    *(uint8_t*)0x7fff001fee01 = t554;
    *(uint64_t*)0x7fff001fee00 = v7552;

    // 0x18123c767: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t581;
    *(uint8_t*)0x7fff001fee26 = t582;
    *(uint8_t*)0x7fff001fee25 = t583;
    *(uint8_t*)0x7fff001fee24 = t584;
    *(uint8_t*)0x7fff001fee23 = t585;
    *(uint8_t*)0x7fff001fee22 = t586;
    *(uint8_t*)0x7fff001fee21 = t587;
    *(uint64_t*)0x7fff001fee20 = v7580;

    // 0x18123c78b: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t588;
    *(uint8_t*)0x7fff001fee1e = t589;
    *(uint8_t*)0x7fff001fee1d = t590;
    *(uint8_t*)0x7fff001fee1c = t591;
    *(uint8_t*)0x7fff001fee1b = t592;
    *(uint8_t*)0x7fff001fee1a = t593;
    *(uint8_t*)0x7fff001fee19 = t594;
    *(uint64_t*)0x7fff001fee18 = v7614;

    // 0x18123c7d3: cmp eax, 0x3064447
    *(bytes<0>*)<sym> = 0x0;

    // 0x18123c7df: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18123c893: cmp r15, r8
    *(bytes<0>*)<sym> = 0xf62e276000000000;

    // 0x18123c89e: cmp r8, r12
    *(bytes<0>*)<sym> = 0xffc07fa080000000;

    // 0x18123c8b3: mov qword ptr [r13], rax
    *(uint8_t*)0x7fff001fee47 = t595;
    *(uint8_t*)0x7fff001fee46 = t596;
    *(uint8_t*)0x7fff001fee45 = t597;
    *(uint8_t*)0x7fff001fee44 = t598;
    *(uint8_t*)0x7fff001fee43 = t599;
    *(uint8_t*)0x7fff001fee42 = t600;
    *(uint8_t*)0x7fff001fee41 = t601;
    *(uint64_t*)0x7fff001fee40 = v8006;

    // 0x18123c8bb: mov qword ptr [r13 + 0x38], r8
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x7f;
    *(uint8_t*)0x7fff001fee7c = 0xff;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x1f;
    *(uint8_t*)0x7fff001fee79 = 0xf0;
    *(uint64_t*)0x7fff001fee78 = v8019;

    // 0x18123c8c3: mov qword ptr [r13 + 0x78], r8
    *(uint8_t*)0x7fff001feebf = t602;
    *(uint8_t*)0x7fff001feebe = t603;
    *(uint8_t*)0x7fff001feebd = t604;
    *(uint8_t*)0x7fff001feebc = t605;
    *(uint8_t*)0x7fff001feebb = t606;
    *(uint8_t*)0x7fff001feeba = t607;
    *(uint8_t*)0x7fff001feeb9 = t608;
    *(uint64_t*)0x7fff001feeb8 = v8032;

    // 0x18123c8cb: mov qword ptr [r13 + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v8045;

    // 0x18123c8d6: mov qword ptr [r13 + 0xc8], r8
    *(uint8_t*)0x7fff001fef0f = t609;
    *(uint8_t*)0x7fff001fef0e = t610;
    *(uint8_t*)0x7fff001fef0d = t611;
    *(uint8_t*)0x7fff001fef0c = t612;
    *(uint8_t*)0x7fff001fef0b = t552;
    *(uint8_t*)0x7fff001fef0a = t553;
    *(uint8_t*)0x7fff001fef09 = t554;
    *(uint64_t*)0x7fff001fef08 = v8058;

    // 0x18123c8e6: cmp edx, 0x3a64bf7
    *(bytes<0>*)<sym> = 0xfed664c7;

    // 0x18123c8f2: mov qword ptr [r13 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t613;
    *(uint8_t*)0x7fff001fef36 = t614;
    *(uint8_t*)0x7fff001fef35 = t615;
    *(uint8_t*)0x7fff001fef34 = t616;
    *(uint8_t*)0x7fff001fef33 = t617;
    *(uint8_t*)0x7fff001fef32 = t618;
    *(uint8_t*)0x7fff001fef31 = t619;
    *(uint64_t*)0x7fff001fef30 = v8104;

    // 0x18123c914: mov qword ptr [r13 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x1c;
    *(uint8_t*)0x7fff001fefb6 = 0x99;
    *(uint8_t*)0x7fff001fefb5 = 0xcb;
    *(uint8_t*)0x7fff001fefb4 = 0xa7;
    *(uint8_t*)0x7fff001fefb3 = 0x3e;
    *(uint8_t*)0x7fff001fefb2 = 0x58;
    *(uint8_t*)0x7fff001fefb1 = 0x5f;
    *(uint64_t*)0x7fff001fefb0 = v8153;

    // 0x18123c93c: mov qword ptr [r13 + 0x178], rdx
    *(uint8_t*)0x7fff001fefbf = t620;
    *(uint8_t*)0x7fff001fefbe = t621;
    *(uint8_t*)0x7fff001fefbd = t622;
    *(uint8_t*)0x7fff001fefbc = t623;
    *(uint8_t*)0x7fff001fefbb = t624;
    *(uint8_t*)0x7fff001fefba = t625;
    *(uint8_t*)0x7fff001fefb9 = t626;
    *(uint64_t*)0x7fff001fefb8 = v8188;

    // 0x18123c985: mov qword ptr [r13 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t627;
    *(uint8_t*)0x7fff001fefde = t628;
    *(uint8_t*)0x7fff001fefdd = t629;
    *(uint8_t*)0x7fff001fefdc = t630;
    *(uint8_t*)0x7fff001fefdb = t631;
    *(uint8_t*)0x7fff001fefda = t632;
    *(uint8_t*)0x7fff001fefd9 = t633;
    *(uint64_t*)0x7fff001fefd8 = v8261;

    // 0x18040988f: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x98;
    *(uint64_t*)0x7fff001fee38 = 0x180409894;

    // 0x18040989c: call rax
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x98;
    *(uint64_t*)0x7fff001feff8 = 0x18040989e;

    // 0x1c99cba73e58a410: add byte ptr [rax], al
    *(uint8_t*)0x1c99cba73e585f00 = 0x0;
```
