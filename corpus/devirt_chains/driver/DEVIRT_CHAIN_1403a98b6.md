# Devirtualized pseudocode — chain driver_1403a98b6

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403a98b6` |
| seed | `0x9b9f654fae78a6f9` |
| insns_emulated | `3357` |
| expected_insns | `867` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xf21311ea2786f56c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 845 |
| raw mem_writes | 5930 |
| stmts after lifting | 2063 |
| constant-only writes before fold | 965 |
| constant-only writes after fold  | 965 |
| byte-stores coalesced | 105 |
| stmts killed by DCE | 471 |
| CSE duplicate RHS avoided | 56 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.57 |

## Final register state (meta.final_regs)

```
   rax = 0xf21311ea2786e2b0
   rcx = 0x83eb63d792a5652b
   rdx = 0x995ec93be2f725e9
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xf21311ea2786f56e
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x0)
    t2 = (v3387 + v3379)
    t3 = (v3379 + v2403)
    t4 = (v3551 ^ v3549)
    t5 = (v3553 * v3549)
    t6 = (v3564 >> 0x3c)
    t7 = (v3573 >> 0x20)
    t8 = (v3575 >> (zext<64>(extract<7:0>(v3566)) & 0x3f))
    t9 = (v3582 ^ v3560)
   t10 = (v3609 ^ v3596)
   t11 = (v3611 * v3596)
   t12 = (v3622 >> 0x3c)
   t13 = (v3631 >> 0x20)
   t14 = (v3633 >> (zext<64>(extract<7:0>(v3624)) & 0x3f))
   t15 = (v3589 * v3549)
   t16 = (v3640 ^ v3618)
   t17 = (v3651 * v3596)
   t18 = (v3658 ^ v3647)
   t19 = (v3671 ^ v3669)
   t20 = (v3673 * v3669)
   t21 = (v3684 >> 0x3c)
   t22 = (v3693 >> 0x20)
   t23 = (v3695 >> (zext<64>(extract<7:0>(v3686)) & 0x3f))
   t24 = (v3709 ^ v3662)
   t25 = (v3702 ^ v3680)
   t26 = (v3718 * v3669)
   t27 = (v3725 ^ v3647)
   t28 = (v3736 ^ v3729)
   t29 = (v3738 | v3711)
   t30 = concat(extract<63:8>(v3794), ((v3799 == 1) ? 0x1 : 0x0))
   t31 = (v3805 ^ v3803)
   t32 = (v3807 * v3803)
   t33 = (v3818 >> 0x3c)
   t34 = (v3827 >> 0x20)
   t35 = (v3829 >> (zext<64>(extract<7:0>(v3820)) & 0x3f))
   t36 = (v3836 ^ v3814)
   t37 = (v3843 * v3803)
   t38 = concat(0x0, (0x1 & ((v3799 == 1) ? 0x1 : 0x0)))
   t39 = (v3850 ^ v3647)
   t40 = concat(0x0, ((v3883 == 1) ? 0x1 : 0x0))
   t41 = zext<?>(v3890)
   t42 = (v3547 ^ v3893)
   t43 = (v3895 * v3893)
   t44 = (v3906 >> 0x3c)
   t45 = (v3915 >> 0x20)
   t46 = (v3917 >> (zext<64>(extract<7:0>(v3908)) & 0x3f))
   t47 = zext<?>(v3931)
   t48 = (v3924 ^ v3902)
   t49 = (v3950 * v3893)
   t50 = (v3957 ^ v3647)
   t51 = (v3987 - v3979)
   t52 = (v3997 + v3989)
   t53 = (v3999 * v3932)
   t54 = (v4007 + v3979)
   t55 = (v4025 ^ v4023)
   t56 = (v4027 * v4023)
   t57 = (v4038 >> 0x3c)
   t58 = (v4047 >> 0x20)
   t59 = (v4049 >> (zext<64>(extract<7:0>(v4040)) & 0x3f))
   t60 = (v4065 ^ v4063)
   t61 = (v4067 * v4063)
   t62 = (v4078 >> 0x3c)
   t63 = (v4087 >> 0x20)
   t64 = (v4089 >> (zext<64>(extract<7:0>(v4080)) & 0x3f))
   t65 = (v4056 ^ v4034)
   t66 = (v4103 * v4023)
   t67 = (v4096 ^ v4074)
   t68 = (v4114 * v4063)
   t69 = (v4121 ^ v4110)
   t70 = (v4132 ^ v4125)
   t71 = (v4143 ^ v4141)
   t72 = (v4145 * v4141)
   t73 = (v4156 >> 0x3c)
   t74 = (v4165 >> 0x20)
   t75 = (v4167 >> (zext<64>(extract<7:0>(v4158)) & 0x3f))
   t76 = (v4174 ^ v4152)
   t77 = (v4181 * v4141)
   t78 = (v4188 ^ v4110)
   t79 = (v4199 ^ v4192)
   t80 = (v4219 - v4011)
   t81 = (v4201 | v4134)
   t82 = concat(extract<63:8>(v4134), ((v4251 == 1) ? 0x1 : 0x0))
   t83 = (v4257 ^ v4255)
   t84 = (v4259 * v4255)
   t85 = (v4270 >> 0x3c)
   t86 = (v4279 >> 0x20)
   t87 = (v4281 >> (zext<64>(extract<7:0>(v4272)) & 0x3f))
   t88 = (v4288 ^ v4266)
   t89 = (v4390 * v4255)
   t90 = concat(extract<63:8>(v4134), 0x0)
   t91 = (v4397 ^ v4110)
   t92 = concat(0x0, ((v4430 == 1) ? 0x1 : 0x0))
   t93 = (v4021 ^ v4436)
   t94 = (v4438 * v4436)
   t95 = (v4449 >> 0x3c)
   t96 = (v4458 >> 0x20)
   t97 = (v4460 >> (zext<64>(extract<7:0>(v4451)) & 0x3f))
   t98 = (v4467 ^ v4445)
   t99 = (v4496 * v4436)
  t100 = (v4503 ^ v4110)
  t101 = (v4525 - v4011)
  t102 = (v4549 ^ v4545)
  t103 = (v4551 * v4545)
  t104 = (v4562 >> 0x3c)
  t105 = (v4571 >> 0x20)
  t106 = (v4573 >> (zext<64>(extract<7:0>(v4564)) & 0x3f))
  t107 = (v4587 + v4535)
  t108 = (v4580 ^ v4558)
  t109 = (v4597 * v4545)
  t110 = (v4610 ^ v4608)
  t111 = (v4612 * v4608)
  t112 = (v4623 >> 0x3c)
  t113 = (v4632 >> 0x20)
  t114 = (v4634 >> (zext<64>(extract<7:0>(v4625)) & 0x3f))
  t115 = (v4641 ^ v4619)
  t116 = (v4648 * v4608)
  t117 = (v4655 ^ v4604)
  t118 = (v4668 ^ v4666)
  t119 = (v4670 * v4666)
  t120 = (v4681 >> 0x3c)
  t121 = (v4690 >> 0x20)
  t122 = (v4692 >> (zext<64>(extract<7:0>(v4683)) & 0x3f))
  t123 = (v4706 ^ v4659)
  t124 = (v4699 ^ v4677)
  t125 = (v4715 * v4666)
  t126 = (v4722 ^ v4604)
  t127 = (v4733 ^ v4726)
  t128 = (v4735 | v4708)
  t129 = (v4751 ^ v4749)
  t130 = (v4753 * v4749)
  t131 = (v4764 >> 0x3c)
  t132 = (v4773 >> 0x20)
  t133 = (v4775 >> (zext<64>(extract<7:0>(v4766)) & 0x3f))
  t134 = (v4782 ^ v4760)
  t135 = (v4789 * v4749)
  t136 = (v4796 ^ v4604)
  t137 = (v4807 ^ v4800)
  t138 = (v4843 - v4835)
  t139 = (v4809 | v4742)
  t140 = concat(0x0, ((v4882 == 1) ? 0x1 : 0x0))
  t141 = (v4890 ^ v4888)
  t142 = (v4892 * v4888)
  t143 = (v4903 >> 0x3c)
  t144 = (v4912 >> 0x20)
  t145 = (v4914 >> (zext<64>(extract<7:0>(v4905)) & 0x3f))
  t146 = (v4921 ^ v4899)
  t147 = (v4935 * v4888)
  t148 = (v4942 ^ v4604)
  t149 = (v4946 - v4011)
  t150 = (v4996 + v4988)
  t151 = (v4835 + v4297)
  t152 = (v5022 + v5014)
  t153 = (v5158 * v5140)
  t154 = (v5184 - v5160)
  t155 = (v5160 + v5096)
  t156 = zext<?>(v5225)
  t157 = zext<?>(v5228)
  t158 = zext<?>(v5236)
  t159 = zext<?>(v5245)
  t160 = zext<?>(v5250)
  t161 = zext<?>(v5258)
  t162 = zext<?>(v5267)
  t163 = zext<?>(v5276)
  t164 = zext<?>(v5285)
  t165 = (v5293 >> 0x18)
  t166 = (v5302 >> 0x17)
  t167 = zext<?>(v5324)
  t168 = concat(0x0, ((v5341 == 1) ? 0x1 : 0x0))
  t169 = concat(0x0, (((~(v5358) & ~(v5362)) == 1) ? 0x1 : 0x0))
  t170 = zext<?>(v5366)
  t171 = zext<?>(v5384)
  t172 = zext<?>(v5393)
  t173 = (v5394 << 0x18)
  t174 = (v5286 | v5404)
  t175 = zext<?>(v5418)
  t176 = zext<?>(v5426)
  t177 = (v5445 >> 0x30)
  t178 = (v5465 >> 0x2f)
  t179 = zext<?>(v5485)
  t180 = zext<?>(v5493)
  t181 = concat(0x0, ((v5508 == 1) ? 0x1 : 0x0))
  t182 = zext<?>(v5512)
  t183 = concat(0x0, ((v5529 == 1) ? 0x1 : 0x0))
  t184 = zext<?>(v5537)
  t185 = concat(0x0, (((~(v5554) & ~(v5558)) == 1) ? 0x1 : 0x0))
  t186 = zext<?>(v5562)
  t187 = zext<?>(v5571)
  t188 = concat(0x0, ((v5592 == 1) ? 0x1 : 0x0))
  t189 = zext<?>(v5596)
  t190 = zext<?>(v5604)
  t191 = zext<?>(v5612)
  t192 = zext<?>(v5621)
  t193 = zext<?>(v5630)
  t194 = zext<?>(v5639)
  t195 = (v5640 << 0x30)
  t196 = (v5411 & v5655)
  t197 = (v5657 | v5648)
  t198 = (v5691 - v5664)
  t199 = (v5693 * v5684)
  t200 = (v5701 + v5664)
  t201 = (v5726 - v5728)
  t202 = (v5754 | v5675)
  t203 = (v5761 * v5730)
  t204 = (v5768 + v5728)
  t205 = -(v5784)
  t206 = (v5705 * v3408)
  t207 = (v5817 + v5088)
  t208 = (v6435 - v6428)
  t209 = (v6437 * v5140)
  t210 = zext<?>(v6451)
  t211 = zext<?>(v6454)
  t212 = zext<?>(v6462)
  t213 = zext<?>(v6471)
  t214 = zext<?>(v6480)
  t215 = zext<?>(v6489)
  t216 = zext<?>(v6498)
  t217 = zext<?>(v6501)
  t218 = zext<?>(v6509)
  t219 = zext<?>(v6519)
  t220 = concat(0x0, ((v6536 == 1) ? 0x1 : 0x0))
  t221 = concat(0x0, (((~(v6553) & ~(v6557)) == 1) ? 0x1 : 0x0))
  t222 = zext<?>(v6563)
  t223 = zext<?>(v6568)
  t224 = zext<?>(v6573)
  t225 = zext<?>(v6581)
  t226 = zext<?>(v6590)
  t227 = zext<?>(v6599)
  t228 = (v6591 << 0x18)
  t229 = (v6510 | v6607)
  t230 = zext<?>(v6623)
  t231 = concat(0x0, ((v6643 == 1) ? 0x1 : 0x0))
  t232 = zext<?>(v6647)
  t233 = concat(0x0, ((v6664 == 1) ? 0x1 : 0x0))
  t234 = zext<?>(v6672)
  t235 = concat(0x0, (((~(v6689) & ~(v6693)) == 1) ? 0x1 : 0x0))
  t236 = zext<?>(v6777)
  t237 = zext<?>(v6786)
  t238 = concat(0x0, ((v6809 == 1) ? 0x1 : 0x0))
  t239 = zext<?>(v6813)
  t240 = zext<?>(v6821)
  t241 = zext<?>(v6829)
  t242 = zext<?>(v6837)
  t243 = zext<?>(v6846)
  t244 = (v6614 & v6855)
  t245 = zext<?>(v6864)
  t246 = (v6865 << 0x30)
  t247 = (v6857 | v6873)
  t248 = (v6880 - v6428)
  t249 = (v6887 - v6445)
  t250 = (v6907 + v6428)
  t251 = (v6945 - v6953)
  t252 = (v6963 + v6955)
  t253 = (v6979 - v6953)
  t254 = (v6999 + v6997)
  t255 = (v6953 + v6943)
  t256 = (v7025 + v7017)
  t257 = (v7060 + v4507)
  t258 = (v7139 * v3932)
  t259 = (v7133 - v7141)
  t260 = (v7153 + v7145)
  t261 = (v7175 + v7167)
  t262 = (v7189 + v7137)
  t263 = (v7209 + v7141)
  t264 = (v7249 + v7241)
  t265 = (v7251 + v6697)
  t266 = (v7433 * v7431)
  t267 = (v7439 >> 0x20)
  t268 = (v7448 >> 0x3c)
  t269 = (v7441 >> (zext<64>(extract<7:0>(v7450)) & 0x3f))
  t270 = (v7457 ^ v7435)
  t271 = (v7464 * v7431)
  t272 = (v7471 ^ v7299)
  t273 = (v7495 * v7475)
  t274 = (v7501 ^ v7299)
  t275 = (v7503 ^ v7497)
  t276 = (v7475 * v7429)
  t277 = (v7521 - v7517)
  t278 = extract<63:56>(v2048)
  t279 = extract<55:48>(v2048)
  t280 = extract<47:40>(v2048)
  t281 = extract<39:32>(v2048)
  t282 = extract<31:24>(v2048)
  t283 = extract<23:16>(v2048)
  t284 = extract<15:8>(v2048)
  t285 = extract<63:56>(v2050)
  t286 = extract<55:48>(v2050)
  t287 = extract<47:40>(v2050)
  t288 = extract<39:32>(v2050)
  t289 = extract<31:24>(v2050)
  t290 = extract<23:16>(v2050)
  t291 = extract<15:8>(v2050)
  t292 = extract<63:56>(v2054)
  t293 = extract<55:48>(v2054)
  t294 = extract<47:40>(v2054)
  t295 = extract<39:32>(v2054)
  t296 = extract<31:24>(v2054)
  t297 = extract<23:16>(v2054)
  t298 = extract<15:8>(v2054)
  t299 = extract<63:56>(v2058)
  t300 = extract<55:48>(v2058)
  t301 = extract<47:40>(v2058)
  t302 = extract<39:32>(v2058)
  t303 = extract<31:24>(v2058)
  t304 = extract<23:16>(v2058)
  t305 = extract<15:8>(v2058)
  t306 = extract<63:56>(v2056)
  t307 = extract<55:48>(v2056)
  t308 = extract<47:40>(v2056)
  t309 = extract<39:32>(v2056)
  t310 = extract<31:24>(v2056)
  t311 = extract<23:16>(v2056)
  t312 = extract<15:8>(v2056)
  t313 = extract<63:56>(v2051)
  t314 = extract<55:48>(v2051)
  t315 = extract<47:40>(v2051)
  t316 = extract<39:32>(v2051)
  t317 = extract<31:24>(v2051)
  t318 = extract<23:16>(v2051)
  t319 = extract<15:8>(v2051)
  t320 = extract<63:56>(v2053)
  t321 = extract<55:48>(v2053)
  t322 = extract<47:40>(v2053)
  t323 = extract<39:32>(v2053)
  t324 = extract<31:24>(v2053)
  t325 = extract<23:16>(v2053)
  t326 = extract<15:8>(v2053)
  t327 = extract<63:56>(v2055)
  t328 = extract<55:48>(v2055)
  t329 = extract<47:40>(v2055)
  t330 = extract<39:32>(v2055)
  t331 = extract<31:24>(v2055)
  t332 = extract<23:16>(v2055)
  t333 = extract<15:8>(v2055)
  t334 = extract<63:56>(v2057)
  t335 = extract<55:48>(v2057)
  t336 = extract<47:40>(v2057)
  t337 = extract<39:32>(v2057)
  t338 = extract<31:24>(v2057)
  t339 = extract<23:16>(v2057)
  t340 = extract<15:8>(v2057)
  t341 = extract<63:56>(v2403)
  t342 = extract<55:48>(v2403)
  t343 = extract<47:40>(v2403)
  t344 = extract<39:32>(v2403)
  t345 = extract<31:24>(v2403)
  t346 = extract<23:16>(v2403)
  t347 = extract<15:8>(v2403)
  t348 = extract<63:56>(v2059)
  t349 = extract<55:48>(v2059)
  t350 = extract<47:40>(v2059)
  t351 = extract<39:32>(v2059)
  t352 = extract<31:24>(v2059)
  t353 = extract<23:16>(v2059)
  t354 = extract<15:8>(v2059)
  t355 = extract<63:56>(v2049)
  t356 = extract<55:48>(v2049)
  t357 = extract<47:40>(v2049)
  t358 = extract<39:32>(v2049)
  t359 = extract<31:24>(v2049)
  t360 = extract<23:16>(v2049)
  t361 = extract<15:8>(v2049)
  t362 = extract<63:56>(v3389)
  t363 = extract<55:48>(v3389)
  t364 = extract<47:40>(v3389)
  t365 = extract<39:32>(v3389)
  t366 = extract<31:24>(v3389)
  t367 = extract<23:16>(v3389)
  t368 = extract<15:8>(v3389)
  t369 = extract<63:56>(v3408)
  t370 = extract<55:48>(v3408)
  t371 = extract<47:40>(v3408)
  t372 = extract<39:32>(v3408)
  t373 = extract<31:24>(v3408)
  t374 = extract<23:16>(v3408)
  t375 = extract<15:8>(v3408)
  t376 = (v3861 - v3868)
  t377 = (0x1 & ((v3799 == 1) ? 0x1 : 0x0))
  t378 = zext<?>(v3889)
  t379 = (extract<31:0>(v3887) & v3890)
  t380 = extract<63:56>(v3932)
  t381 = extract<55:48>(v3932)
  t382 = extract<47:40>(v3932)
  t383 = extract<39:32>(v3932)
  t384 = extract<31:24>(v3931)
  t385 = extract<23:16>(v3931)
  t386 = extract<15:8>(v3931)
  t387 = extract<63:56>(v3961)
  t388 = extract<55:48>(v3961)
  t389 = extract<47:40>(v3961)
  t390 = extract<39:32>(v3961)
  t391 = extract<31:24>(v3961)
  t392 = extract<23:16>(v3961)
  t393 = extract<15:8>(v3961)
  t394 = extract<63:56>(v4310)
  t395 = extract<55:48>(v4310)
  t396 = extract<47:40>(v4310)
  t397 = extract<39:32>(v4310)
  t398 = extract<31:24>(v4310)
  t399 = extract<23:16>(v4310)
  t400 = extract<15:8>(v4310)
  t401 = extract<63:56>(v4323)
  t402 = extract<55:48>(v4323)
  t403 = extract<47:40>(v4323)
  t404 = extract<39:32>(v4323)
  t405 = extract<31:24>(v4323)
  t406 = extract<23:16>(v4323)
  t407 = extract<15:8>(v4323)
  t408 = extract<63:56>(v4338)
  t409 = extract<55:48>(v4338)
  t410 = extract<47:40>(v4338)
  t411 = extract<39:32>(v4338)
  t412 = extract<31:24>(v4338)
  t413 = extract<23:16>(v4338)
  t414 = extract<15:8>(v4338)
  t415 = extract<63:56>(v4351)
  t416 = extract<55:48>(v4351)
  t417 = extract<47:40>(v4351)
  t418 = extract<39:32>(v4351)
  t419 = extract<31:24>(v4351)
  t420 = extract<23:16>(v4351)
  t421 = extract<15:8>(v4351)
  t422 = (v4408 - v4415)
  t423 = extract<63:56>(v4507)
  t424 = extract<55:48>(v4507)
  t425 = extract<47:40>(v4507)
  t426 = extract<39:32>(v4507)
  t427 = extract<31:24>(v4507)
  t428 = extract<23:16>(v4507)
  t429 = extract<15:8>(v4507)
  t430 = extract<63:56>(v4946)
  t431 = extract<55:48>(v4946)
  t432 = extract<47:40>(v4946)
  t433 = extract<39:32>(v4946)
  t434 = extract<31:24>(v4946)
  t435 = extract<23:16>(v4946)
  t436 = extract<15:8>(v4946)
  t437 = extract<63:56>(v5047)
  t438 = extract<55:48>(v5047)
  t439 = extract<47:40>(v5047)
  t440 = extract<39:32>(v5047)
  t441 = extract<31:24>(v5047)
  t442 = extract<23:16>(v5047)
  t443 = extract<15:8>(v5047)
  t444 = extract<63:56>(v5140)
  t445 = extract<55:48>(v5140)
  t446 = extract<47:40>(v5140)
  t447 = extract<39:32>(v5140)
  t448 = extract<63:56>(v5206)
  t449 = extract<55:48>(v5206)
  t450 = extract<47:40>(v5206)
  t451 = extract<39:32>(v5206)
  t452 = extract<31:24>(v5206)
  t453 = extract<23:16>(v5206)
  t454 = extract<15:8>(v5206)
  t455 = extract<31:0>(v4547)
  t456 = (v5225 & 0x1ddf50)
  t457 = (v5228 + v5228)
  t458 = extract<31:0>((0xffffffffff9ddf50 + v4547))
  t459 = (v5245 & 0xffffff)
  t460 = -(v5236)
  t461 = (v5258 + extract<31:0>(v4547))
  t462 = (v5267 + 0xff9ddf50)
  t463 = (v5276 & 0xffffff)
  t464 = extract<63:56>(v5306)
  t465 = extract<55:48>(v5306)
  t466 = extract<47:40>(v5306)
  t467 = extract<39:32>(v5306)
  t468 = extract<31:24>(v5306)
  t469 = extract<23:16>(v5306)
  t470 = extract<15:8>(v5306)
  t471 = (extract<31:0>(v5306) & 0xffbccb1b)
  t472 = (v5250 - 0x9ddf50)
  t473 = (v5285 - v5250)
  t474 = extract<31:0>((0xffffffffffde658d + (v5347 + v5295)))
  t475 = extract<63:56>(v5295)
  t476 = extract<55:48>(v5295)
  t477 = extract<47:40>(v5295)
  t478 = extract<39:32>(v5295)
  t479 = extract<31:24>(v5295)
  t480 = extract<23:16>(v5295)
  t481 = extract<15:8>(v5295)
  t482 = (v5366 - v5324)
  t483 = (v5384 - extract<31:0>(v5364))
  t484 = (v5366 & 0xffffff)
  t485 = (v5393 & 0xffffff)
  t486 = extract<63:56>(v5304)
  t487 = extract<55:48>(v5304)
  t488 = extract<47:40>(v5304)
  t489 = extract<39:32>(v5304)
  t490 = extract<31:24>(v5304)
  t491 = extract<23:16>(v5304)
  t492 = extract<15:8>(v5304)
  t493 = extract<63:56>(v5447)
  t494 = extract<55:48>(v5447)
  t495 = extract<47:40>(v5447)
  t496 = extract<39:32>(v5447)
  t497 = extract<31:24>(v5447)
  t498 = extract<23:16>(v5447)
  t499 = extract<15:8>(v5447)
  t500 = extract<63:56>(v5467)
  t501 = extract<55:48>(v5467)
  t502 = extract<47:40>(v5467)
  t503 = extract<39:32>(v5467)
  t504 = extract<31:24>(v5467)
  t505 = extract<23:16>(v5467)
  t506 = extract<15:8>(v5467)
  t507 = (extract<31:0>(v5467) & 0x5e13)
  t508 = extract<31:0>((v5347 + v5369))
  t509 = (v5493 & 0xffffff)
  t510 = (extract<31:0>(v5510) & extract<31:0>(v5347))
  t511 = (v5418 - 0xde658d)
  t512 = (extract<31:0>(v5535) | v5512)
  t513 = (v5426 - v5418)
  t514 = (v5324 + extract<31:0>(v5364))
  t515 = -(v5562)
  t516 = (v5571 & 0xffffff)
  t517 = (extract<31:0>(v5594) & extract<31:0>(v5364))
  t518 = (v5596 | extract<31:0>(v5560))
  t519 = (v5604 + v5485)
  t520 = (v5537 + extract<31:0>(v5447))
  t521 = (v5621 - v5612)
  t522 = (v5630 + 0x2f09)
  t523 = extract<63:56>(v5707)
  t524 = extract<55:48>(v5707)
  t525 = extract<47:40>(v5707)
  t526 = extract<39:32>(v5707)
  t527 = extract<31:24>(v5707)
  t528 = extract<23:16>(v5707)
  t529 = extract<15:8>(v5707)
  t530 = extract<63:56>(v5798)
  t531 = extract<55:48>(v5798)
  t532 = extract<47:40>(v5798)
  t533 = extract<39:32>(v5798)
  t534 = extract<31:24>(v5798)
  t535 = extract<23:16>(v5798)
  t536 = extract<15:8>(v5798)
  t537 = extract<63:56>(v5821)
  t538 = extract<55:48>(v5821)
  t539 = extract<47:40>(v5821)
  t540 = extract<39:32>(v5821)
  t541 = extract<31:24>(v5821)
  t542 = extract<23:16>(v5821)
  t543 = extract<15:8>(v5821)
  t544 = extract<31:0>(v6449)
  t545 = (v6451 & 0x6f20cb)
  t546 = (v6454 + v6454)
  t547 = -(v6462)
  t548 = (v6471 + extract<31:0>(v6449))
  t549 = (v6480 + 0xffef20cb)
  t550 = extract<31:0>((0xffffffffffef20cb + v6449))
  t551 = (v6498 & 0xffffff)
  t552 = (v6489 & 0xffffff)
  t553 = (extract<31:0>(v6517) & 0xffbff431)
  t554 = (v6501 - 0xef20cb)
  t555 = (v6509 - v6501)
  t556 = extract<31:0>((v6542 + v6561))
  t557 = extract<31:0>((v6564 + v6566))
  t558 = (v6568 & 0xffffff)
  t559 = (v6568 - v6519)
  t560 = (v6581 - extract<31:0>(v6559))
  t561 = (0xffffff & v6590)
  t562 = (extract<31:0>(v6621) & 0x621e)
  t563 = (v6563 & 0xffffff)
  t564 = (extract<31:0>(v6645) & extract<31:0>(v6542))
  t565 = (v6573 - 0x5ffa18)
  t566 = (extract<31:0>(v6670) | v6647)
  t567 = (v6599 - v6573)
  t568 = extract<63:56>(v6697)
  t569 = extract<55:48>(v6697)
  t570 = extract<47:40>(v6697)
  t571 = extract<39:32>(v6697)
  t572 = extract<31:24>(v6697)
  t573 = extract<23:16>(v6697)
  t574 = extract<15:8>(v6697)
  t575 = extract<63:56>(v6710)
  t576 = extract<55:48>(v6710)
  t577 = extract<47:40>(v6710)
  t578 = extract<39:32>(v6710)
  t579 = extract<31:24>(v6710)
  t580 = extract<23:16>(v6710)
  t581 = extract<15:8>(v6710)
  t582 = extract<63:56>(v6723)
  t583 = extract<55:48>(v6723)
  t584 = extract<47:40>(v6723)
  t585 = extract<39:32>(v6723)
  t586 = extract<31:24>(v6723)
  t587 = extract<23:16>(v6723)
  t588 = extract<15:8>(v6723)
  t589 = extract<63:56>(v5772)
  t590 = extract<55:48>(v5772)
  t591 = extract<47:40>(v5772)
  t592 = extract<39:32>(v5772)
  t593 = extract<31:24>(v5772)
  t594 = extract<23:16>(v5772)
  t595 = extract<15:8>(v5772)
  t596 = extract<63:56>(v6747)
  t597 = extract<55:48>(v6747)
  t598 = extract<47:40>(v6747)
  t599 = extract<39:32>(v6747)
  t600 = extract<31:24>(v6747)
  t601 = extract<23:16>(v6747)
  t602 = extract<15:8>(v6747)
  t603 = extract<63:56>(v6760)
  t604 = extract<55:48>(v6760)
  t605 = extract<47:40>(v6760)
  t606 = extract<39:32>(v6760)
  t607 = extract<31:24>(v6760)
  t608 = extract<23:16>(v6760)
  t609 = extract<15:8>(v6760)
  t610 = (v6519 + extract<31:0>(v6559))
  t611 = -(v6777)
  t612 = (v6786 & 0xffffff)
  t613 = (extract<31:0>(v6811) & extract<31:0>(v6559))
  t614 = (v6813 | extract<31:0>(v6773))
  t615 = (v6821 | v6623)
  t616 = (v6672 + extract<31:0>(v5447))
  t617 = (v6837 - v6829)
  t618 = (v6846 + 0x310f)
  t619 = extract<63:56>(v6915)
  t620 = extract<55:48>(v6915)
  t621 = extract<47:40>(v6915)
  t622 = extract<39:32>(v6915)
  t623 = extract<31:24>(v6915)
  t624 = extract<23:16>(v6915)
  t625 = extract<15:8>(v6915)
  t626 = extract<63:56>(v7041)
  t627 = extract<55:48>(v7041)
  t628 = extract<47:40>(v7041)
  t629 = extract<39:32>(v7041)
  t630 = extract<31:24>(v7041)
  t631 = extract<23:16>(v7041)
  t632 = extract<15:8>(v7041)
  t633 = extract<63:56>(v7305)
  t634 = extract<55:48>(v7305)
  t635 = extract<47:40>(v7305)
  t636 = extract<39:32>(v7305)
  t637 = extract<31:24>(v7305)
  t638 = extract<23:16>(v7305)
  t639 = extract<15:8>(v7305)
  t640 = extract<63:56>(v7313)
  t641 = extract<55:48>(v7313)
  t642 = extract<47:40>(v7313)
  t643 = extract<39:32>(v7313)
  t644 = extract<31:24>(v7313)
  t645 = extract<23:16>(v7313)
  t646 = extract<15:8>(v7313)
  t647 = extract<63:56>(v7345)
  t648 = extract<55:48>(v7345)
  t649 = extract<47:40>(v7345)
  t650 = extract<39:32>(v7345)
  t651 = extract<31:24>(v7345)
  t652 = extract<23:16>(v7345)
  t653 = extract<15:8>(v7345)
  t654 = extract<63:56>(v7343)
  t655 = extract<55:48>(v7343)
  t656 = extract<47:40>(v7343)
  t657 = extract<39:32>(v7343)
  t658 = extract<31:24>(v7343)
  t659 = extract<23:16>(v7343)
  t660 = extract<15:8>(v7343)
  t661 = extract<63:56>(v7349)
  t662 = extract<55:48>(v7349)
  t663 = extract<47:40>(v7349)
  t664 = extract<39:32>(v7349)
  t665 = extract<31:24>(v7349)
  t666 = extract<23:16>(v7349)
  t667 = extract<15:8>(v7349)
  t668 = extract<7:0>(v7523)
  t669 = (0x2 * extract<7:0>(v7523))
  t670 = (0x3 * extract<7:0>(v7523))
  t671 = (0x4 * extract<7:0>(v7523))
  t672 = (0x5 * extract<7:0>(v7523))
  t673 = (0x6 * extract<7:0>(v7523))
  t674 = (0x7 * extract<7:0>(v7523))
  t675 = (0x8 * extract<7:0>(v7523))
  t676 = (0x9 * extract<7:0>(v7523))
  t677 = (0xa * extract<7:0>(v7523))
  t678 = (0xb * extract<7:0>(v7523))
  t679 = (0xc * extract<7:0>(v7523))
  t680 = (0xd * extract<7:0>(v7523))
  t681 = (0xe * extract<7:0>(v7523))
  t682 = (0xf * extract<7:0>(v7523))
  t683 = (0x10 * extract<7:0>(v7523))
  t684 = (0x11 * extract<7:0>(v7523))
  t685 = (0x12 * extract<7:0>(v7523))
  t686 = (0x13 * extract<7:0>(v7523))
  t687 = (0x14 * extract<7:0>(v7523))
  t688 = (0x15 * extract<7:0>(v7523))
  t689 = (0x16 * extract<7:0>(v7523))
  t690 = (0x17 * extract<7:0>(v7523))
  t691 = (0x18 * extract<7:0>(v7523))
  t692 = (0x19 * extract<7:0>(v7523))
  t693 = (0x1a * extract<7:0>(v7523))
  t694 = (0x1b * extract<7:0>(v7523))
  t695 = (0x1c * extract<7:0>(v7523))
  t696 = (0x1d * extract<7:0>(v7523))
  t697 = (0x1e * extract<7:0>(v7523))
  t698 = (0x1f * extract<7:0>(v7523))
  t699 = (0x20 * extract<7:0>(v7523))
  t700 = (0x21 * extract<7:0>(v7523))
  t701 = (0x22 * extract<7:0>(v7523))
  t702 = (0x23 * extract<7:0>(v7523))
  t703 = (0x24 * extract<7:0>(v7523))
  t704 = (0x25 * extract<7:0>(v7523))
  t705 = (0x26 * extract<7:0>(v7523))
  t706 = (0x27 * extract<7:0>(v7523))
  t707 = (0x28 * extract<7:0>(v7523))
  t708 = (0x29 * extract<7:0>(v7523))
  t709 = (0x2a * extract<7:0>(v7523))
  t710 = (0x2b * extract<7:0>(v7523))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1426c8260: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141546fd0: mov rbp, rsp
    rbp = v2783;

    // 0x141546fda: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x141546fe2: mov r14, qword ptr [r12 + 0x1a0]
    r14 = v2744;

    // 0x141547004: seta bl
    rbx = t1;

    // 0x14154700a: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2390;

    // 0x14154707c: mov rbx, rax
    rbx = v2951;

    // 0x14154707f: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x141547097: sub rcx, r9
    rcx = v2966;

    // 0x1415470b2: add rdx, r9
    rdx = v3007;

    // 0x1415470b5: add rdx, r8
    rdx = v3015;

    // 0x1415470f6: add rbx, r9
    rbx = v3081;

    // 0x141547103: mov r11, rax
    r11 = v2955;

    // 0x141547106: xor r11, r9
    r11 = v3097;

    // 0x14154710d: mov rcx, r11
    rcx = v3108;

    // 0x141547114: mov r8, r11
    r8 = v3108;

    // 0x14154712b: mov r13, r14
    r13 = v2807;

    // 0x141547131: mov r10, rcx
    r10 = v3148;

    // 0x141547149: mov r9, rax
    r9 = v2955;

    // 0x14154714c: xor r9, rsi
    r9 = v3180;

    // 0x141547153: mov rcx, r9
    rcx = v3191;

    // 0x14154715a: mov r11, r9
    r11 = v3191;

    // 0x141547178: mov r15, rax
    r15 = v2955;

    // 0x14154717b: xor r15, r14
    r15 = v3238;

    // 0x141547182: mov rcx, r15
    rcx = v3249;

    // 0x141547189: mov rsi, r15
    rsi = v3249;

    // 0x1415471b4: mov r14, rax
    r14 = v2955;

    // 0x1415471be: xor r14, r11
    r14 = v3306;

    // 0x1415471c5: mov rcx, r14
    rcx = v3328;

    // 0x1415471cc: mov r15, r14
    r15 = v3328;

    // 0x1415471f7: mov r10, qword ptr [r12 + 8]
    r10 = v2048;

    // 0x1415471fc: add r10, rsi
    r10 = t2;

    // 0x141547203: add rsi, qword ptr [r12 + 0x150]
    rsi = t3;

    // 0x141547233: mov r14, rax
    r14 = v2955;

    // 0x141547236: xor r14, rsi
    r14 = v3459;

    // 0x14154723d: mov rcx, r14
    rcx = v3470;

    // 0x141547244: mov r15, r14
    r15 = v3470;

    // 0x141547272: mov r9, qword ptr [r12 + 0x158]
    r9 = v2059;

    // 0x141547284: mov r14, r9
    r14 = v3547;

    // 0x141547287: xor r14, r11
    r14 = t4;

    // 0x14154728a: imul r14, r11
    r14 = t5;

    // 0x14154728e: mov rcx, r14
    rcx = v3560;

    // 0x141547291: shr rcx, 0x3c
    rcx = t6;

    // 0x141547295: mov r8, r14
    r8 = v3560;

    // 0x141547298: shr r8, 0x20
    r8 = t7;

    // 0x14154729c: shr r8, cl
    r8 = t8;

    // 0x14154729f: xor r8, r14
    r8 = t9;

    // 0x1415472b0: mov r12, r9
    r12 = v3547;

    // 0x1415472b3: xor r12, r15
    r12 = t10;

    // 0x1415472b6: imul r12, r15
    r12 = t11;

    // 0x1415472ba: mov rcx, r12
    rcx = v3618;

    // 0x1415472bd: shr rcx, 0x3c
    rcx = t12;

    // 0x1415472c1: mov r14, r12
    r14 = v3618;

    // 0x1415472c4: shr r14, 0x20
    r14 = t13;

    // 0x1415472c8: shr r14, cl
    r14 = t14;

    // 0x1415472cb: imul r8, r11
    r8 = t15;

    // 0x1415472cf: xor r14, r12
    r14 = t16;

    // 0x1415472d2: imul r14, r15
    r14 = t17;

    // 0x1415472d6: xor r14, r8
    r14 = t18;

    // 0x1415472e3: mov r15, r9
    r15 = v3547;

    // 0x1415472e6: xor r15, r11
    r15 = t19;

    // 0x1415472e9: imul r15, r11
    r15 = t20;

    // 0x1415472ed: mov rcx, r15
    rcx = v3680;

    // 0x1415472f0: shr rcx, 0x3c
    rcx = t21;

    // 0x1415472f4: mov r12, r15
    r12 = v3680;

    // 0x1415472f7: shr r12, 0x20
    r12 = t22;

    // 0x1415472fb: shr r12, cl
    r12 = t23;

    // 0x141547308: xor rcx, r14
    rcx = t24;

    // 0x14154730b: xor r12, r15
    r12 = t25;

    // 0x14154730e: imul r12, r11
    r12 = t26;

    // 0x141547312: xor r12, r8
    r12 = t27;

    // 0x14154731f: xor r14, r12
    r14 = t28;

    // 0x141547325: mov rax, r13
    rax = v3146;

    // 0x141547341: sub r11, rsi
    r11 = v3780;

    // 0x141547344: imul r11, r15
    r11 = v3782;

    // 0x141547348: or r14, rcx
    r14 = t29;

    // 0x14154734b: sete r14b
    r14 = t30;

    // 0x141547359: mov r12, r9
    r12 = v3547;

    // 0x14154735c: xor r12, r15
    r12 = t31;

    // 0x14154735f: imul r12, r15
    r12 = t32;

    // 0x141547363: mov rcx, r12
    rcx = v3814;

    // 0x141547366: shr rcx, 0x3c
    rcx = t33;

    // 0x14154736a: mov r13, r12
    r13 = v3814;

    // 0x14154736d: shr r13, 0x20
    r13 = t34;

    // 0x141547371: shr r13, cl
    r13 = t35;

    // 0x141547374: xor r13, r12
    r13 = t36;

    // 0x141547377: imul r13, r15
    r13 = t37;

    // 0x14154737b: and dil, r14b
    rdi = t38;

    // 0x14154737e: xor r13, r8
    r13 = t39;

    // 0x141547391: sete r14b
    r14 = t40;

    // 0x141547395: mov r12, r14
    r12 = v3885;

    // 0x141547398: movzx edi, dil
    rdi = t41;

    // 0x1415473a6: xor r9, r14
    r9 = t42;

    // 0x1415473a9: imul r9, r14
    r9 = t43;

    // 0x1415473ad: mov rcx, r9
    rcx = v3902;

    // 0x1415473b0: shr rcx, 0x3c
    rcx = t44;

    // 0x1415473b4: mov r15, r9
    r15 = v3902;

    // 0x1415473b7: shr r15, 0x20
    r15 = t45;

    // 0x1415473bb: shr r15, cl
    r15 = t46;

    // 0x1415473be: and r12d, edi
    r12 = t47;

    // 0x1415473c5: xor r15, r9
    r15 = t48;

    // 0x1415473c8: imul r15, r14
    r15 = t49;

    // 0x1415473cc: xor r15, r8
    r15 = t50;

    // 0x1415473d6: add r11, rsi
    r11 = v3790;

    // 0x1415473d9: mov rcx, r15
    rcx = v3961;

    // 0x1415473dc: sub rcx, r11
    rcx = t51;

    // 0x1415473e9: add r13, rcx
    r13 = t52;

    // 0x1415473ec: imul r13, r12
    r13 = t53;

    // 0x1415473f0: add r13, r11
    r13 = t54;

    // 0x1415473f3: mov r9, qword ptr [rbp - 0x70]
    r9 = v2673;

    // 0x1415473f7: mov rsi, qword ptr [r9 + 0xe8]
    rsi = v2051;

    // 0x141547408: mov r11, rsi
    r11 = v4021;

    // 0x14154740b: xor r11, rdi
    r11 = t55;

    // 0x14154740e: imul r11, rdi
    r11 = t56;

    // 0x141547412: mov rcx, r11
    rcx = v4034;

    // 0x141547415: shr rcx, 0x3c
    rcx = t57;

    // 0x141547419: mov r8, r11
    r8 = v4034;

    // 0x14154741c: shr r8, 0x20
    r8 = t58;

    // 0x141547420: shr r8, cl
    r8 = t59;

    // 0x14154742d: mov r15, rsi
    r15 = v4021;

    // 0x141547430: xor r15, r14
    r15 = t60;

    // 0x141547433: imul r15, r14
    r15 = t61;

    // 0x141547437: mov rcx, r15
    rcx = v4074;

    // 0x14154743a: shr rcx, 0x3c
    rcx = t62;

    // 0x14154743e: mov r12, r15
    r12 = v4074;

    // 0x141547441: shr r12, 0x20
    r12 = t63;

    // 0x141547445: shr r12, cl
    r12 = t64;

    // 0x141547448: xor r8, r11
    r8 = t65;

    // 0x14154744b: imul r8, rdi
    r8 = t66;

    // 0x14154744f: xor r12, r15
    r12 = t67;

    // 0x141547452: imul r12, r14
    r12 = t68;

    // 0x141547456: xor r12, r8
    r12 = t69;

    // 0x141547463: xor r11, r12
    r11 = t70;

    // 0x141547470: mov r14, rsi
    r14 = v4021;

    // 0x141547473: xor r14, rdi
    r14 = t71;

    // 0x141547476: imul r14, rdi
    r14 = t72;

    // 0x14154747a: mov rcx, r14
    rcx = v4152;

    // 0x14154747d: shr rcx, 0x3c
    rcx = t73;

    // 0x141547481: mov r15, r14
    r15 = v4152;

    // 0x141547484: shr r15, 0x20
    r15 = t74;

    // 0x141547488: shr r15, cl
    r15 = t75;

    // 0x14154748b: xor r15, r14
    r15 = t76;

    // 0x14154748e: imul r15, rdi
    r15 = t77;

    // 0x141547492: xor r15, r8
    r15 = t78;

    // 0x14154749f: xor rcx, r15
    rcx = t79;

    // 0x1415474b6: sub r10, r13
    r10 = t80;

    // 0x1415474c5: or rcx, r11
    rcx = t81;

    // 0x1415474c8: sete r11b
    r11 = t82;

    // 0x1415474d6: mov r15, rsi
    r15 = v4021;

    // 0x1415474d9: xor r15, r14
    r15 = t83;

    // 0x1415474dc: imul r15, r14
    r15 = t84;

    // 0x1415474e0: mov rcx, r15
    rcx = v4266;

    // 0x1415474e3: shr rcx, 0x3c
    rcx = t85;

    // 0x1415474e7: mov r12, r15
    r12 = v4266;

    // 0x1415474ea: shr r12, 0x20
    r12 = t86;

    // 0x1415474ee: shr r12, cl
    r12 = t87;

    // 0x1415474f1: mov rax, r9
    rax = v4019;

    // 0x1415474f4: mov rcx, qword ptr [r9]
    rcx = v2710;

    // 0x1415474fb: mov rcx, qword ptr [r9 + 0x30]
    rcx = v2050;

    // 0x141547503: mov rcx, qword ptr [r9 + 0x50]
    rcx = v2054;

    // 0x14154750e: mov r9, qword ptr [r9 + 0x88]
    r9 = v2058;

    // 0x141547515: mov rcx, qword ptr [rax + 0x120]
    rcx = v2057;

    // 0x141547520: mov rcx, qword ptr [rax + 0x170]
    rcx = v2049;

    // 0x14154752e: mov rax, qword ptr [rax + 0x198]
    rax = v2729;

    // 0x14154754a: xor r12, r15
    r12 = t88;

    // 0x14154754d: imul r12, r14
    r12 = t89;

    // 0x141547551: and r11b, dil
    r11 = t90;

    // 0x141547554: xor r12, r8
    r12 = t91;

    // 0x141547566: sete cl
    rcx = t92;

    // 0x141547569: mov rdx, rcx
    rdx = v4432;

    // 0x141547576: xor rsi, rax
    rsi = t93;

    // 0x141547579: imul rsi, rax
    rsi = t94;

    // 0x14154757d: mov rcx, rsi
    rcx = v4445;

    // 0x141547580: shr rcx, 0x3c
    rcx = t95;

    // 0x141547584: mov rbx, rsi
    rbx = v4445;

    // 0x141547587: shr rbx, 0x20
    rbx = t96;

    // 0x14154758b: shr rbx, cl
    rbx = t97;

    // 0x141547594: mov r14, rdx
    r14 = v4476;

    // 0x14154759b: xor rbx, rsi
    rbx = t98;

    // 0x14154759e: imul rbx, rax
    rbx = t99;

    // 0x1415475a2: xor rbx, r8
    rbx = t100;

    // 0x1415475ac: mov rsi, rbx
    rsi = v4507;

    // 0x1415475af: sub rsi, r13
    rsi = t101;

    // 0x1415475b2: sub rsi, r10
    rsi = v4527;

    // 0x1415475b5: mov r12, r10
    r12 = v4242;

    // 0x1415475c2: mov r10, r9
    r10 = v4336;

    // 0x1415475c5: mov r11, r9
    r11 = v4336;

    // 0x1415475c8: xor r11, r8
    r11 = t102;

    // 0x1415475cb: imul r11, r8
    r11 = t103;

    // 0x1415475cf: mov rcx, r11
    rcx = v4558;

    // 0x1415475d2: shr rcx, 0x3c
    rcx = t104;

    // 0x1415475d6: mov rdx, r11
    rdx = v4558;

    // 0x1415475d9: shr rdx, 0x20
    rdx = t105;

    // 0x1415475dd: shr rdx, cl
    rdx = t106;

    // 0x1415475ea: add r9, rsi
    r9 = t107;

    // 0x1415475ed: xor rdx, r11
    rdx = t108;

    // 0x1415475f0: imul rdx, r8
    rdx = t109;

    // 0x1415475fe: mov r11, r10
    r11 = v4547;

    // 0x141547601: xor r11, r8
    r11 = t110;

    // 0x141547604: imul r11, r8
    r11 = t111;

    // 0x141547608: mov rcx, r11
    rcx = v4619;

    // 0x14154760b: shr rcx, 0x3c
    rcx = t112;

    // 0x14154760f: mov rsi, r11
    rsi = v4619;

    // 0x141547612: shr rsi, 0x20
    rsi = t113;

    // 0x141547616: shr rsi, cl
    rsi = t114;

    // 0x141547619: xor rsi, r11
    rsi = t115;

    // 0x14154761c: imul rsi, r8
    rsi = t116;

    // 0x141547620: xor rsi, rdx
    rsi = t117;

    // 0x14154762d: mov r11, r10
    r11 = v4547;

    // 0x141547630: xor r11, r8
    r11 = t118;

    // 0x141547633: imul r11, r8
    r11 = t119;

    // 0x141547637: mov rcx, r11
    rcx = v4677;

    // 0x14154763a: shr rcx, 0x3c
    rcx = t120;

    // 0x14154763e: mov rbx, r11
    rbx = v4677;

    // 0x141547641: shr rbx, 0x20
    rbx = t121;

    // 0x141547645: shr rbx, cl
    rbx = t122;

    // 0x141547652: xor rcx, rsi
    rcx = t123;

    // 0x141547655: xor rbx, r11
    rbx = t124;

    // 0x141547658: imul rbx, r8
    rbx = t125;

    // 0x14154765c: xor rbx, rdx
    rbx = t126;

    // 0x141547669: xor r11, rbx
    r11 = t127;

    // 0x14154766c: or r11, rcx
    r11 = t128;

    // 0x141547679: mov r8, r10
    r8 = v4547;

    // 0x14154767c: xor r8, rsi
    r8 = t129;

    // 0x14154767f: imul r8, rsi
    r8 = t130;

    // 0x141547683: mov rcx, r8
    rcx = v4760;

    // 0x141547686: shr rcx, 0x3c
    rcx = t131;

    // 0x14154768a: mov rbx, r8
    rbx = v4760;

    // 0x14154768d: shr rbx, 0x20
    rbx = t132;

    // 0x141547691: shr rbx, cl
    rbx = t133;

    // 0x141547694: xor rbx, r8
    rbx = t134;

    // 0x141547697: imul rbx, rsi
    rbx = t135;

    // 0x14154769b: xor rbx, rdx
    rbx = t136;

    // 0x1415476a8: xor rcx, rbx
    rcx = t137;

    // 0x1415476af: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2953;

    // 0x1415476b5: mov r14, qword ptr [rbp - 0x60]
    r14 = v3146;

    // 0x1415476c0: add rsi, r13
    rsi = v4011;

    // 0x1415476cd: sub r8, rsi
    r8 = t138;

    // 0x1415476dd: or rcx, r11
    rcx = t139;

    // 0x1415476e0: sete bl
    rbx = t140;

    // 0x1415476e3: mov r15, rbx
    r15 = v4884;

    // 0x1415476f0: mov rax, r10
    rax = v4547;

    // 0x1415476f3: xor rax, r11
    rax = t141;

    // 0x1415476f6: imul rax, r11
    rax = t142;

    // 0x1415476fa: mov rcx, rax
    rcx = v4899;

    // 0x1415476fd: shr rcx, 0x3c
    rcx = t143;

    // 0x141547701: mov rbx, rax
    rbx = v4899;

    // 0x141547704: shr rbx, 0x20
    rbx = t144;

    // 0x141547708: shr rbx, cl
    rbx = t145;

    // 0x14154770e: xor rbx, rax
    rbx = t146;

    // 0x141547711: imul rbx, r11
    rbx = t147;

    // 0x141547715: xor rbx, rdx
    rbx = t148;

    // 0x14154771f: sub rbx, r13
    rbx = t149;

    // 0x141547722: sub rbx, r12
    rbx = v4964;

    // 0x141547725: sub rbx, r9
    rbx = v4972;

    // 0x141547728: sub rbx, r8
    rbx = v4980;

    // 0x141547735: add rax, rbx
    rax = t150;

    // 0x141547738: add rsi, qword ptr [rbp - 0x68]
    rsi = t151;

    // 0x14154773c: add rsi, r8
    rsi = v5006;

    // 0x141547749: add rcx, rsi
    rcx = t152;

    // 0x141547754: add rcx, rax
    rcx = v5024;

    // 0x141547769: or rcx, qword ptr [rbp - 8]
    rcx = v2878;

    // 0x14154777b: mov rdi, rax
    rdi = v5088;

    // 0x141547782: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4229;

    // 0x141547786: or rdx, qword ptr [rbp - 0x20]
    rdx = v4476;

    // 0x14154778e: or rcx, rdx
    rcx = v5111;

    // 0x141547791: mov rax, rcx
    rax = v5129;

    // 0x141547794: mov r14, qword ptr [rbp - 0x50]
    r14 = v3932;

    // 0x141547798: or rax, r14
    rax = v5138;

    // 0x14154779f: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3389;

    // 0x1415477a3: imul rsi, rax
    rsi = t153;

    // 0x1415477a7: mov r12, qword ptr [rbp - 0x58]
    r12 = v4853;

    // 0x1415477ab: or r15, r12
    r15 = v5164;

    // 0x1415477b2: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3408;

    // 0x1415477b6: sub rdx, rsi
    rdx = t154;

    // 0x1415477bd: add rsi, rdi
    rsi = t155;

    // 0x1415477c0: add rsi, rdx
    rsi = v5198;

    // 0x1415477c7: mov edx, r10d
    rdx = t156;

    // 0x1415477ca: and edx, 0x1ddf50
    rdx = t157;

    // 0x1415477d0: add edx, edx
    rdx = t158;

    // 0x1415477d2: lea ebx, [r10 - 0x6220b0]
    rbx = t159;

    // 0x1415477df: and ebx, r13d
    rbx = t160;

    // 0x1415477e2: neg edx
    rdx = t161;

    // 0x1415477e4: add edx, r10d
    rdx = t162;

    // 0x1415477e7: add edx, 0xff9ddf50
    rdx = t163;

    // 0x1415477ed: and edx, r13d
    rdx = t164;

    // 0x1415477f0: mov rax, r10
    rax = v4547;

    // 0x1415477f3: shr rax, 0x18
    rax = t165;

    // 0x1415477f7: mov rsi, r10
    rsi = v4547;

    // 0x1415477fa: mov r11, r10
    r11 = v4547;

    // 0x1415477fd: shr rsi, 0x17
    rsi = t166;

    // 0x141547808: and esi, 0xffbccb1b
    rsi = t167;

    // 0x141547817: setb r8b
    r8 = t168;

    // 0x14154781f: seta dil
    rdi = t169;

    // 0x141547823: lea r9d, [r8 + rax - 0x219a73]
    r9 = t170;

    // 0x14154782b: mov r15, rax
    r15 = v5295;

    // 0x141547835: mov ebx, r9d
    rbx = t170;

    // 0x141547838: sub r9d, esi
    r9 = t171;

    // 0x14154783b: sub r9d, edi
    r9 = t172;

    // 0x14154783e: mov r10d, r9d
    r10 = t172;

    // 0x141547841: shl r9, 0x18
    r9 = t173;

    // 0x141547845: or rdx, r9
    rdx = t174;

    // 0x141547848: and ebx, r13d
    rbx = t175;

    // 0x14154784b: and r10d, r13d
    r10 = t176;

    // 0x141547855: mov rax, r11
    rax = v5304;

    // 0x141547858: shr rax, 0x30
    rax = t177;

    // 0x141547863: mov r9, r11
    r9 = v5304;

    // 0x141547866: shr r9, 0x2f
    r9 = t178;

    // 0x141547871: and r9d, 0x5e13
    r9 = t179;

    // 0x141547878: lea r11d, [r8 + r15]
    r11 = t180;

    // 0x141547886: sete r15b
    r15 = t181;

    // 0x14154788a: and r15d, r8d
    r15 = t182;

    // 0x141547896: setb r8b
    r8 = t183;

    // 0x14154789a: or r8d, r15d
    r8 = t184;

    // 0x1415478a3: seta r11b
    r11 = t185;

    // 0x1415478a7: add esi, edi
    rsi = t186;

    // 0x1415478a9: neg esi
    rsi = t187;

    // 0x1415478b3: sete bl
    rbx = t188;

    // 0x1415478b6: and ebx, edi
    rbx = t189;

    // 0x1415478b8: or ebx, r11d
    rbx = t190;

    // 0x1415478bb: add ebx, r9d
    rbx = t191;

    // 0x1415478be: add r8d, eax
    r8 = t192;

    // 0x1415478c1: sub r8d, ebx
    r8 = t193;

    // 0x1415478c4: add r8d, 0x2f09
    r8 = t194;

    // 0x1415478cb: shl r8, 0x30
    r8 = t195;

    // 0x1415478d9: and rdx, rax
    rdx = t196;

    // 0x1415478dc: or rdx, r8
    rdx = t197;

    // 0x1415478df: mov rax, qword ptr [rbp - 8]
    rax = v5166;

    // 0x1415478e3: mov rdi, rax
    rdi = v5671;

    // 0x1415478e6: mov rsi, r14
    rsi = v5138;

    // 0x1415478e9: or rdi, r14
    rdi = v5138;

    // 0x1415478ec: or rdi, rcx
    rdi = v5677;

    // 0x1415478ef: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4310;

    // 0x1415478f3: sub rcx, rdx
    rcx = t198;

    // 0x1415478f6: imul rcx, rdi
    rcx = t199;

    // 0x1415478fa: mov r8, rdi
    r8 = v5684;

    // 0x1415478fd: add rcx, rdx
    rcx = t200;

    // 0x141547904: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4323;

    // 0x14154790b: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v4364;

    // 0x141547912: sub rcx, rdx
    rcx = t201;

    // 0x141547915: mov r14, r12
    r14 = v5164;

    // 0x141547918: or r14, qword ptr [rbp - 0x78]
    r14 = v3767;

    // 0x14154791c: or r14, qword ptr [rbp - 0x10]
    r14 = v5740;

    // 0x141547920: or r14, qword ptr [rbp - 0x28]
    r14 = v5747;

    // 0x141547924: or r14, rsi
    r14 = t202;

    // 0x141547927: imul r14, rcx
    r14 = t203;

    // 0x14154792b: add r14, rdx
    r14 = t204;

    // 0x14154792e: mov r15, qword ptr [rbp - 0xd8]
    r15 = v2955;

    // 0x141547938: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4338;

    // 0x14154793c: sub rdx, rcx
    rdx = t205;

    // 0x141547943: add rdx, rcx
    rdx = v5784;

    // 0x14154794a: imul r8, qword ptr [rbp - 0x18]
    r8 = t206;

    // 0x14154794f: add r8, qword ptr [rbp - 0x80]
    r8 = t207;

    // 0x14154795c: mov rsi, r15
    rsi = v5780;

    // 0x141547962: mov rdx, r15
    rdx = v5780;

    // 0x141547973: mov r8, rdi
    r8 = v5867;

    // 0x141547981: add r8, r12
    r8 = v5880;

    // 0x14154798b: mov r11, r10
    r11 = v5892;

    // 0x141547992: add r11, r8
    r11 = v5884;

    // 0x141547a08: mov rdx, rcx
    rdx = v5922;

    // 0x141547ac3: mov r11, qword ptr [rbp - 0xd0]
    r11 = v4351;

    // 0x141547aca: sub r11, r9
    r11 = t208;

    // 0x141547acd: imul r11, qword ptr [rbp - 0x38]
    r11 = t209;

    // 0x141547ad2: mov rcx, qword ptr [rbp - 0x88]
    rcx = v5304;

    // 0x141547ad9: mov eax, ecx
    rax = t210;

    // 0x141547adb: and eax, 0x6f20cb
    rax = t211;

    // 0x141547ae0: add eax, eax
    rax = t212;

    // 0x141547ae2: neg eax
    rax = t213;

    // 0x141547ae4: add eax, ecx
    rax = t214;

    // 0x141547ae6: add eax, 0xffef20cb
    rax = t215;

    // 0x141547aeb: lea esi, [rcx - 0x10df35]
    rsi = t216;

    // 0x141547af1: and esi, r13d
    rsi = t217;

    // 0x141547af4: and eax, r13d
    rax = t218;

    // 0x141547af7: mov r15, qword ptr [rbp - 0xa8]
    r15 = v5306;

    // 0x141547afe: and r15d, 0xffbff431
    r15 = t219;

    // 0x141547b0d: setb dl
    rdx = t220;

    // 0x141547b14: seta cl
    rcx = t221;

    // 0x141547b17: mov rsi, qword ptr [rbp - 0x90]
    rsi = v5295;

    // 0x141547b1e: lea edi, [rdx + rsi]
    rdi = t222;

    // 0x141547b27: lea r10d, [rdi + r8]
    r10 = t223;

    // 0x141547b2b: mov esi, r10d
    rsi = t223;

    // 0x141547b2e: and esi, r13d
    rsi = t224;

    // 0x141547b31: sub r10d, r15d
    r10 = t225;

    // 0x141547b34: sub r10d, ecx
    r10 = t226;

    // 0x141547b37: and r13d, r10d
    r13 = t227;

    // 0x141547b3a: shl r10, 0x18
    r10 = t228;

    // 0x141547b3e: or rax, r10
    rax = t229;

    // 0x141547b41: mov r10, qword ptr [rbp - 0x98]
    r10 = v5467;

    // 0x141547b48: and r10d, 0x621e
    r10 = t230;

    // 0x141547b57: sete bl
    rbx = t231;

    // 0x141547b5a: and ebx, edx
    rbx = t232;

    // 0x141547b61: setb dl
    rdx = t233;

    // 0x141547b64: or edx, ebx
    rdx = t234;

    // 0x141547b6b: mov r12, qword ptr [rbp - 0x70]
    r12 = v2673;

    // 0x141547b6f: mov r13, qword ptr [rbp - 0xc0]
    r13 = v5047;

    // 0x141547b7a: mov rsi, qword ptr [rbp - 0x48]
    rsi = v5206;

    // 0x141547b83: mov rsi, qword ptr [rbp - 0x40]
    rsi = v5707;

    // 0x141547b91: mov rsi, qword ptr [rbp - 0x30]
    rsi = v5798;

    // 0x141547b9d: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5821;

    // 0x141547ba9: seta dil
    rdi = t235;

    // 0x141547bad: mov rsi, r15
    rsi = v6520;

    // 0x141547bb0: add esi, ecx
    rsi = t236;

    // 0x141547bb2: neg esi
    rsi = t237;

    // 0x141547bb4: mov r8, rsi
    r8 = v6787;

    // 0x141547bc0: sete sil
    rsi = t238;

    // 0x141547bc4: and esi, ecx
    rsi = t239;

    // 0x141547bc6: or esi, edi
    rsi = t240;

    // 0x141547bc8: or esi, r10d
    rsi = t241;

    // 0x141547bcb: add edx, dword ptr [rbp - 0xa0]
    rdx = t242;

    // 0x141547bd1: sub edx, esi
    rdx = t243;

    // 0x141547bdd: and rax, rcx
    rax = t244;

    // 0x141547be0: add edx, 0x310f
    rdx = t245;

    // 0x141547be6: shl rdx, 0x30
    rdx = t246;

    // 0x141547bea: or rax, rdx
    rax = t247;

    // 0x141547bed: sub rax, r9
    rax = t248;

    // 0x141547bf0: sub rax, r11
    rax = t249;

    // 0x141547bf8: add rax, r11
    rax = v6445;

    // 0x141547bfb: add rax, r9
    rax = t250;

    // 0x141547c14: mov rsi, qword ptr [rbp - 0x68]
    rsi = v4297;

    // 0x141547c1b: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3961;

    // 0x141547c22: sub rax, rdx
    rax = t251;

    // 0x141547c2f: add rcx, rax
    rcx = t252;

    // 0x141547c32: mov rbx, qword ptr [rbp - 0x28]
    rbx = v5111;

    // 0x141547c3a: mov rax, qword ptr [rbp - 0xc8]
    rax = v4946;

    // 0x141547c41: sub rax, rdx
    rax = t253;

    // 0x141547c44: sub rax, rcx
    rax = v6981;

    // 0x141547c47: mov rdi, rax
    rdi = v6989;

    // 0x141547c54: add rax, rdi
    rax = t254;

    // 0x141547c57: add rdx, rsi
    rdx = t255;

    // 0x141547c5a: add rdx, rcx
    rdx = v7009;

    // 0x141547c67: add rcx, rdx
    rcx = t256;

    // 0x141547c6a: mov r11, qword ptr [rbp - 0x10]
    r11 = v4928;

    // 0x141547c72: add rcx, rax
    rcx = v7027;

    // 0x141547c87: add rax, qword ptr [rbp - 0xe0]
    rax = t257;

    // 0x141547c93: mov r8, qword ptr [rbp - 0xf0]
    r8 = v2834;

    // 0x141547c9a: mov rdx, rsi
    rdx = v6943;

    // 0x141547cad: add rcx, rax
    rcx = v7088;

    // 0x141547cc2: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3767;

    // 0x141547cc6: imul rax, rcx
    rax = v7115;

    // 0x141547cdb: imul r9, rcx
    r9 = v7125;

    // 0x141547ced: imul rdx, qword ptr [rbp - 0x50]
    rdx = t258;

    // 0x141547cf2: sub r9, rdx
    r9 = t259;

    // 0x141547cff: add rsi, r9
    rsi = t260;

    // 0x141547d06: sub r9, rsi
    r9 = v7145;

    // 0x141547d13: add rdi, r9
    rdi = t261;

    // 0x141547d1b: sub r9, rdi
    r9 = v7167;

    // 0x141547d1e: add r9, rcx
    r9 = t262;

    // 0x141547d28: add rax, rdx
    rax = t263;

    // 0x141547d2b: add rax, rsi
    rax = v7217;

    // 0x141547d2e: add rax, rdi
    rax = v7225;

    // 0x141547d31: add rax, r9
    rax = v7233;

    // 0x141547d3e: add rcx, rax
    rcx = t264;

    // 0x141547d41: add rcx, r13
    rcx = t265;

    // 0x141547d4b: pop rbp
    rbp = v2057;

    // 0x1404200c6: mov rsp, r12
    rsp = v6695;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6710;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6723;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v5772;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v2406;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6747;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v6760;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6915;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14000fb85: mov rsi, rcx
    rsi = v7293;

    // 0x14000fb92: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x14000fb9c: mov r10, r8
    r10 = v7299;

    // 0x14000fb9f: imul r10, r9
    r10 = t266;

    // 0x14000fba3: mov rbx, r10
    rbx = v7435;

    // 0x14000fba6: shr rbx, 0x20
    rbx = t267;

    // 0x14000fbaa: mov rcx, r10
    rcx = v7435;

    // 0x14000fbad: shr rcx, 0x3c
    rcx = t268;

    // 0x14000fbb1: shr rbx, cl
    rbx = t269;

    // 0x14000fbb4: xor rbx, r10
    rbx = t270;

    // 0x14000fbb7: imul rbx, r9
    rbx = t271;

    // 0x14000fbbb: xor rbx, r8
    rbx = t272;

    // 0x14000fbc1: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x14000fbd4: imul rcx, rbx
    rcx = t273;

    // 0x14000fbe2: xor rdi, r8
    rdi = t274;

    // 0x14000fbe5: xor rdi, rcx
    rdi = t275;

    // 0x14000fbe8: imul rbx, rax
    rbx = t276;

    // 0x14000fbf3: sub rax, rbx
    rax = t277;

    // 0x14000fbf6: mov rcx, rdi
    rcx = v7510;

    // 0x14000fbf9: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t278;
    *(uint8_t*)0x7fff001fee4e = t279;
    *(uint8_t*)0x7fff001fee4d = t280;
    *(uint8_t*)0x7fff001fee4c = t281;
    *(uint8_t*)0x7fff001fee4b = t282;
    *(uint8_t*)0x7fff001fee4a = t283;
    *(uint8_t*)0x7fff001fee49 = t284;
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
    *(uint8_t*)0x7fff001fee77 = t285;
    *(uint8_t*)0x7fff001fee76 = t286;
    *(uint8_t*)0x7fff001fee75 = t287;
    *(uint8_t*)0x7fff001fee74 = t288;
    *(uint8_t*)0x7fff001fee73 = t289;
    *(uint8_t*)0x7fff001fee72 = t290;
    *(uint8_t*)0x7fff001fee71 = t291;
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
    *(uint8_t*)0x7fff001fee97 = t292;
    *(uint8_t*)0x7fff001fee96 = t293;
    *(uint8_t*)0x7fff001fee95 = t294;
    *(uint8_t*)0x7fff001fee94 = t295;
    *(uint8_t*)0x7fff001fee93 = t296;
    *(uint8_t*)0x7fff001fee92 = t297;
    *(uint8_t*)0x7fff001fee91 = t298;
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
    *(uint8_t*)0x7fff001feecf = t299;
    *(uint8_t*)0x7fff001feece = t300;
    *(uint8_t*)0x7fff001feecd = t301;
    *(uint8_t*)0x7fff001feecc = t302;
    *(uint8_t*)0x7fff001feecb = t303;
    *(uint8_t*)0x7fff001feeca = t304;
    *(uint8_t*)0x7fff001feec9 = t305;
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
    *(uint8_t*)0x7fff001fee27 = t306;
    *(uint8_t*)0x7fff001fee26 = t307;
    *(uint8_t*)0x7fff001fee25 = t308;
    *(uint8_t*)0x7fff001fee24 = t309;
    *(uint8_t*)0x7fff001fee23 = t310;
    *(uint8_t*)0x7fff001fee22 = t311;
    *(uint8_t*)0x7fff001fee21 = t312;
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
    *(uint8_t*)0x7fff001fef2f = t313;
    *(uint8_t*)0x7fff001fef2e = t314;
    *(uint8_t*)0x7fff001fef2d = t315;
    *(uint8_t*)0x7fff001fef2c = t316;
    *(uint8_t*)0x7fff001fef2b = t317;
    *(uint8_t*)0x7fff001fef2a = t318;
    *(uint8_t*)0x7fff001fef29 = t319;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t320;
    *(uint8_t*)0x7fff001fef3e = t321;
    *(uint8_t*)0x7fff001fef3d = t322;
    *(uint8_t*)0x7fff001fef3c = t323;
    *(uint8_t*)0x7fff001fef3b = t324;
    *(uint8_t*)0x7fff001fef3a = t325;
    *(uint8_t*)0x7fff001fef39 = t326;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t327;
    *(uint8_t*)0x7fff001fef46 = t328;
    *(uint8_t*)0x7fff001fef45 = t329;
    *(uint8_t*)0x7fff001fef44 = t330;
    *(uint8_t*)0x7fff001fef43 = t331;
    *(uint8_t*)0x7fff001fef42 = t332;
    *(uint8_t*)0x7fff001fef41 = t333;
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
    *(uint8_t*)0x7fff001fef67 = t334;
    *(uint8_t*)0x7fff001fef66 = t335;
    *(uint8_t*)0x7fff001fef65 = t336;
    *(uint8_t*)0x7fff001fef64 = t337;
    *(uint8_t*)0x7fff001fef63 = t338;
    *(uint8_t*)0x7fff001fef62 = t339;
    *(uint8_t*)0x7fff001fef61 = t340;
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
    *(uint8_t*)0x7fff001fef97 = t341;
    *(uint8_t*)0x7fff001fef96 = t342;
    *(uint8_t*)0x7fff001fef95 = t343;
    *(uint8_t*)0x7fff001fef94 = t344;
    *(uint8_t*)0x7fff001fef93 = t345;
    *(uint8_t*)0x7fff001fef92 = t346;
    *(uint8_t*)0x7fff001fef91 = t347;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t348;
    *(uint8_t*)0x7fff001fef9e = t349;
    *(uint8_t*)0x7fff001fef9d = t350;
    *(uint8_t*)0x7fff001fef9c = t351;
    *(uint8_t*)0x7fff001fef9b = t352;
    *(uint8_t*)0x7fff001fef9a = t353;
    *(uint8_t*)0x7fff001fef99 = t354;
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
    *(uint8_t*)0x7fff001fefb7 = t355;
    *(uint8_t*)0x7fff001fefb6 = t356;
    *(uint8_t*)0x7fff001fefb5 = t357;
    *(uint8_t*)0x7fff001fefb4 = t358;
    *(uint8_t*)0x7fff001fefb3 = t359;
    *(uint8_t*)0x7fff001fefb2 = t360;
    *(uint8_t*)0x7fff001fefb1 = t361;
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

    // 0x1403a98cd: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1426c8271: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1426c827f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1426c8294: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x141546fcf: push rbp
    *(uint8_t*)0x7fff001fee37 = t334;
    *(uint8_t*)0x7fff001fee36 = t335;
    *(uint8_t*)0x7fff001fee35 = t336;
    *(uint8_t*)0x7fff001fee34 = t337;
    *(uint8_t*)0x7fff001fee33 = t338;
    *(uint8_t*)0x7fff001fee32 = t339;
    *(uint8_t*)0x7fff001fee31 = t340;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141547001: cmp r14, rax
    *(bytes<0>*)<sym> = 0xfeb92bfea771cfcc;

    // 0x141547012: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x40;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x3d;
    *(uint64_t*)0x7fff001fed40 = v2834;

    // 0x141547025: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x1c555c8a79e4e390;

    // 0x141547036: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x1c555c8a79e4e38f;

    // 0x141547041: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v2878;

    // 0x141547076: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xdc26ef7f91886eb0;

    // 0x1415470ab: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v2953;

    // 0x141547134: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3148;

    // 0x1415471b7: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v2955;

    // 0x1415471ff: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = t362;
    *(uint8_t*)0x7fff001fedee = t363;
    *(uint8_t*)0x7fff001feded = t364;
    *(uint8_t*)0x7fff001fedec = t365;
    *(uint8_t*)0x7fff001fedeb = t366;
    *(uint8_t*)0x7fff001fedea = t367;
    *(uint8_t*)0x7fff001fede9 = t368;
    *(uint64_t*)0x7fff001fede8 = v3389;

    // 0x14154720b: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t369;
    *(uint8_t*)0x7fff001fee1e = t370;
    *(uint8_t*)0x7fff001fee1d = t371;
    *(uint8_t*)0x7fff001fee1c = t372;
    *(uint8_t*)0x7fff001fee1b = t373;
    *(uint8_t*)0x7fff001fee1a = t374;
    *(uint8_t*)0x7fff001fee19 = t375;
    *(uint64_t*)0x7fff001fee18 = v3408;

    // 0x141547264: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xb669adca85720a47;

    // 0x1415472ac: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v2673;

    // 0x141547328: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = 0xa1;
    *(uint8_t*)0x7fff001fedd6 = 0xd7;
    *(uint8_t*)0x7fff001fedd5 = 0x63;
    *(uint8_t*)0x7fff001fedd4 = 0x79;
    *(uint8_t*)0x7fff001fedd3 = 0x6b;
    *(uint8_t*)0x7fff001fedd2 = 0x20;
    *(uint8_t*)0x7fff001fedd1 = 0x36;
    *(uint64_t*)0x7fff001fedd0 = v3146;

    // 0x141547333: mov qword ptr [rbp - 0x78], r15
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3767;

    // 0x14154738e: cmp r13, rcx
    *(bytes<0>*)<sym> = t376;

    // 0x141547398: movzx edi, dil
    *(bytes<0>*)<sym> = t377;
    *(bytes<0>*)<sym> = t378;

    // 0x1415473be: and r12d, edi
    *(bytes<0>*)<sym> = t379;

    // 0x1415473c1: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = t380;
    *(uint8_t*)0x7fff001fede6 = t381;
    *(uint8_t*)0x7fff001fede5 = t382;
    *(uint8_t*)0x7fff001fede4 = t383;
    *(uint8_t*)0x7fff001fede3 = t384;
    *(uint8_t*)0x7fff001fede2 = t385;
    *(uint8_t*)0x7fff001fede1 = t386;
    *(uint64_t*)0x7fff001fede0 = v3932;

    // 0x1415473cf: mov qword ptr [rbp - 0xe8], r15
    *(uint8_t*)0x7fff001fed4f = t387;
    *(uint8_t*)0x7fff001fed4e = t388;
    *(uint8_t*)0x7fff001fed4d = t389;
    *(uint8_t*)0x7fff001fed4c = t390;
    *(uint8_t*)0x7fff001fed4b = t391;
    *(uint8_t*)0x7fff001fed4a = t392;
    *(uint8_t*)0x7fff001fed49 = t393;
    *(uint64_t*)0x7fff001fed48 = v3961;

    // 0x1415474bd: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4229;

    // 0x1415474f7: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x95;
    *(uint8_t*)0x7fff001fedce = 0x92;
    *(uint8_t*)0x7fff001fedcd = 0xca;
    *(uint8_t*)0x7fff001fedcc = 0x62;
    *(uint8_t*)0x7fff001fedcb = 0x21;
    *(uint8_t*)0x7fff001fedca = 0x67;
    *(uint8_t*)0x7fff001fedc9 = 0x88;
    *(uint64_t*)0x7fff001fedc8 = v4297;

    // 0x1415474ff: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t394;
    *(uint8_t*)0x7fff001fedf6 = t395;
    *(uint8_t*)0x7fff001fedf5 = t396;
    *(uint8_t*)0x7fff001fedf4 = t397;
    *(uint8_t*)0x7fff001fedf3 = t398;
    *(uint8_t*)0x7fff001fedf2 = t399;
    *(uint8_t*)0x7fff001fedf1 = t400;
    *(uint64_t*)0x7fff001fedf0 = v4310;

    // 0x141547507: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t401;
    *(uint8_t*)0x7fff001fed7e = t402;
    *(uint8_t*)0x7fff001fed7d = t403;
    *(uint8_t*)0x7fff001fed7c = t404;
    *(uint8_t*)0x7fff001fed7b = t405;
    *(uint8_t*)0x7fff001fed7a = t406;
    *(uint8_t*)0x7fff001fed79 = t407;
    *(uint64_t*)0x7fff001fed78 = v4323;

    // 0x14154751c: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t408;
    *(uint8_t*)0x7fff001fee06 = t409;
    *(uint8_t*)0x7fff001fee05 = t410;
    *(uint8_t*)0x7fff001fee04 = t411;
    *(uint8_t*)0x7fff001fee03 = t412;
    *(uint8_t*)0x7fff001fee02 = t413;
    *(uint8_t*)0x7fff001fee01 = t414;
    *(uint64_t*)0x7fff001fee00 = v4338;

    // 0x141547527: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t415;
    *(uint8_t*)0x7fff001fed66 = t416;
    *(uint8_t*)0x7fff001fed65 = t417;
    *(uint8_t*)0x7fff001fed64 = t418;
    *(uint8_t*)0x7fff001fed63 = t419;
    *(uint8_t*)0x7fff001fed62 = t420;
    *(uint8_t*)0x7fff001fed61 = t421;
    *(uint64_t*)0x7fff001fed60 = v4351;

    // 0x141547535: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0xb4;
    *(uint8_t*)0x7fff001fed86 = 0x87;
    *(uint8_t*)0x7fff001fed85 = 0x3c;
    *(uint8_t*)0x7fff001fed84 = 0x89;
    *(uint8_t*)0x7fff001fed83 = 0x8e;
    *(uint8_t*)0x7fff001fed82 = 0x62;
    *(uint8_t*)0x7fff001fed81 = 0xd6;
    *(uint64_t*)0x7fff001fed80 = v4364;

    // 0x141547546: mov qword ptr [rcx + rdx], rbx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0xfb;
    *(uint64_t*)0x7fff001ff008 = v3089;

    // 0x141547563: cmp r12, rax
    *(bytes<0>*)<sym> = t422;

    // 0x141547597: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4476;

    // 0x1415475a5: mov qword ptr [rbp - 0xe0], rbx
    *(uint8_t*)0x7fff001fed57 = t423;
    *(uint8_t*)0x7fff001fed56 = t424;
    *(uint8_t*)0x7fff001fed55 = t425;
    *(uint8_t*)0x7fff001fed54 = t426;
    *(uint8_t*)0x7fff001fed53 = t427;
    *(uint8_t*)0x7fff001fed52 = t428;
    *(uint8_t*)0x7fff001fed51 = t429;
    *(uint64_t*)0x7fff001fed50 = v4507;

    // 0x1415476d3: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4853;

    // 0x141547718: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = t430;
    *(uint8_t*)0x7fff001fed6e = t431;
    *(uint8_t*)0x7fff001fed6d = t432;
    *(uint8_t*)0x7fff001fed6c = t433;
    *(uint8_t*)0x7fff001fed6b = t434;
    *(uint8_t*)0x7fff001fed6a = t435;
    *(uint8_t*)0x7fff001fed69 = t436;
    *(uint64_t*)0x7fff001fed68 = v4946;

    // 0x14154774c: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4928;

    // 0x141547757: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t437;
    *(uint8_t*)0x7fff001fed76 = t438;
    *(uint8_t*)0x7fff001fed75 = t439;
    *(uint8_t*)0x7fff001fed74 = t440;
    *(uint8_t*)0x7fff001fed73 = t441;
    *(uint8_t*)0x7fff001fed72 = t442;
    *(uint8_t*)0x7fff001fed71 = t443;
    *(uint64_t*)0x7fff001fed70 = v5047;

    // 0x14154777e: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xf0;
    *(uint64_t*)0x7fff001fedb0 = v5088;

    // 0x14154778a: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5111;

    // 0x14154779b: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t444;
    *(uint8_t*)0x7fff001fedfe = t445;
    *(uint8_t*)0x7fff001fedfd = t446;
    *(uint8_t*)0x7fff001fedfc = t447;
    *(uint8_t*)0x7fff001fedfb = t384;
    *(uint8_t*)0x7fff001fedfa = t385;
    *(uint8_t*)0x7fff001fedf9 = t386;
    *(uint64_t*)0x7fff001fedf8 = v5140;

    // 0x1415477ae: mov qword ptr [rbp - 8], r15
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5166;

    // 0x1415477c3: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t448;
    *(uint8_t*)0x7fff001fedee = t449;
    *(uint8_t*)0x7fff001feded = t450;
    *(uint8_t*)0x7fff001fedec = t451;
    *(uint8_t*)0x7fff001fedeb = t452;
    *(uint8_t*)0x7fff001fedea = t453;
    *(uint8_t*)0x7fff001fede9 = t454;
    *(uint64_t*)0x7fff001fede8 = v5206;

    // 0x1415477c7: mov edx, r10d
    *(bytes<0>*)<sym> = t455;

    // 0x1415477ca: and edx, 0x1ddf50
    *(bytes<0>*)<sym> = t456;

    // 0x1415477d0: add edx, edx
    *(bytes<0>*)<sym> = t457;

    // 0x1415477d2: lea ebx, [r10 - 0x6220b0]
    *(bytes<0>*)<sym> = t458;

    // 0x1415477df: and ebx, r13d
    *(bytes<0>*)<sym> = t459;

    // 0x1415477e2: neg edx
    *(bytes<0>*)<sym> = t460;

    // 0x1415477e4: add edx, r10d
    *(bytes<0>*)<sym> = t461;

    // 0x1415477e7: add edx, 0xff9ddf50
    *(bytes<0>*)<sym> = t462;

    // 0x1415477ed: and edx, r13d
    *(bytes<0>*)<sym> = t463;

    // 0x141547801: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t464;
    *(uint8_t*)0x7fff001fed8e = t465;
    *(uint8_t*)0x7fff001fed8d = t466;
    *(uint8_t*)0x7fff001fed8c = t467;
    *(uint8_t*)0x7fff001fed8b = t468;
    *(uint8_t*)0x7fff001fed8a = t469;
    *(uint8_t*)0x7fff001fed89 = t470;
    *(uint64_t*)0x7fff001fed88 = v5306;

    // 0x141547808: and esi, 0xffbccb1b
    *(bytes<0>*)<sym> = t471;

    // 0x141547811: cmp ebx, 0x9ddf50
    *(bytes<0>*)<sym> = t472;

    // 0x14154781d: cmp edx, ebx
    *(bytes<0>*)<sym> = t473;

    // 0x141547823: lea r9d, [r8 + rax - 0x219a73]
    *(bytes<0>*)<sym> = t474;

    // 0x14154782e: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t475;
    *(uint8_t*)0x7fff001feda6 = t476;
    *(uint8_t*)0x7fff001feda5 = t477;
    *(uint8_t*)0x7fff001feda4 = t478;
    *(uint8_t*)0x7fff001feda3 = t479;
    *(uint8_t*)0x7fff001feda2 = t480;
    *(uint8_t*)0x7fff001feda1 = t481;
    *(uint64_t*)0x7fff001feda0 = v5295;

    // 0x141547838: sub r9d, esi
    *(bytes<0>*)<sym> = t482;

    // 0x14154783b: sub r9d, edi
    *(bytes<0>*)<sym> = t483;

    // 0x141547848: and ebx, r13d
    *(bytes<0>*)<sym> = t484;

    // 0x14154784b: and r10d, r13d
    *(bytes<0>*)<sym> = t485;

    // 0x14154784e: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = t486;
    *(uint8_t*)0x7fff001fedae = t487;
    *(uint8_t*)0x7fff001fedad = t488;
    *(uint8_t*)0x7fff001fedac = t489;
    *(uint8_t*)0x7fff001fedab = t490;
    *(uint8_t*)0x7fff001fedaa = t491;
    *(uint8_t*)0x7fff001feda9 = t492;
    *(uint64_t*)0x7fff001feda8 = v5304;

    // 0x14154785c: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t493;
    *(uint8_t*)0x7fff001fed96 = t494;
    *(uint8_t*)0x7fff001fed95 = t495;
    *(uint8_t*)0x7fff001fed94 = t496;
    *(uint8_t*)0x7fff001fed93 = t497;
    *(uint8_t*)0x7fff001fed92 = t498;
    *(uint8_t*)0x7fff001fed91 = t499;
    *(uint64_t*)0x7fff001fed90 = v5447;

    // 0x14154786a: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = t500;
    *(uint8_t*)0x7fff001fed9e = t501;
    *(uint8_t*)0x7fff001fed9d = t502;
    *(uint8_t*)0x7fff001fed9c = t503;
    *(uint8_t*)0x7fff001fed9b = t504;
    *(uint8_t*)0x7fff001fed9a = t505;
    *(uint8_t*)0x7fff001fed99 = t506;
    *(uint64_t*)0x7fff001fed98 = v5467;

    // 0x141547871: and r9d, 0x5e13
    *(bytes<0>*)<sym> = t507;

    // 0x141547878: lea r11d, [r8 + r15]
    *(bytes<0>*)<sym> = t508;

    // 0x14154787f: test r11d, 0xffffff
    *(bytes<0>*)<sym> = t509;

    // 0x14154788a: and r15d, r8d
    *(bytes<0>*)<sym> = t510;

    // 0x141547890: cmp ebx, 0xde658d
    *(bytes<0>*)<sym> = t511;

    // 0x14154789a: or r8d, r15d
    *(bytes<0>*)<sym> = t512;

    // 0x1415478a0: cmp r10d, ebx
    *(bytes<0>*)<sym> = t513;

    // 0x1415478a7: add esi, edi
    *(bytes<0>*)<sym> = t514;

    // 0x1415478a9: neg esi
    *(bytes<0>*)<sym> = t515;

    // 0x1415478ad: test esi, 0xffffff
    *(bytes<0>*)<sym> = t516;

    // 0x1415478b6: and ebx, edi
    *(bytes<0>*)<sym> = t517;

    // 0x1415478b8: or ebx, r11d
    *(bytes<0>*)<sym> = t518;

    // 0x1415478bb: add ebx, r9d
    *(bytes<0>*)<sym> = t519;

    // 0x1415478be: add r8d, eax
    *(bytes<0>*)<sym> = t520;

    // 0x1415478c1: sub r8d, ebx
    *(bytes<0>*)<sym> = t521;

    // 0x1415478c4: add r8d, 0x2f09
    *(bytes<0>*)<sym> = t522;

    // 0x141547900: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t523;
    *(uint8_t*)0x7fff001fedf6 = t524;
    *(uint8_t*)0x7fff001fedf5 = t525;
    *(uint8_t*)0x7fff001fedf4 = t526;
    *(uint8_t*)0x7fff001fedf3 = t527;
    *(uint8_t*)0x7fff001fedf2 = t528;
    *(uint8_t*)0x7fff001fedf1 = t529;
    *(uint64_t*)0x7fff001fedf0 = v5707;

    // 0x141547946: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t530;
    *(uint8_t*)0x7fff001fee06 = t531;
    *(uint8_t*)0x7fff001fee05 = t532;
    *(uint8_t*)0x7fff001fee04 = t533;
    *(uint8_t*)0x7fff001fee03 = t534;
    *(uint8_t*)0x7fff001fee02 = t535;
    *(uint8_t*)0x7fff001fee01 = t536;
    *(uint64_t*)0x7fff001fee00 = v5798;

    // 0x141547953: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t537;
    *(uint8_t*)0x7fff001fee1e = t538;
    *(uint8_t*)0x7fff001fee1d = t539;
    *(uint8_t*)0x7fff001fee1c = t540;
    *(uint8_t*)0x7fff001fee1b = t541;
    *(uint8_t*)0x7fff001fee1a = t542;
    *(uint8_t*)0x7fff001fee19 = t543;
    *(uint64_t*)0x7fff001fee18 = v5821;

    // 0x1415479ce: cmp eax, 0xf725e9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415479d9: cmp r9d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141547a11: cmp r12, r8
    *(bytes<0>*)<sym> = v5880;

    // 0x141547a17: cmp rcx, r8
    *(bytes<0>*)<sym> = v5922;

    // 0x141547a6a: cmp edi, 0xc93be2
    *(bytes<0>*)<sym> = 0x0;

    // 0x141547a77: test edx, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141547a89: cmp r12d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141547a91: test ecx, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141547ad9: mov eax, ecx
    *(bytes<0>*)<sym> = t544;

    // 0x141547adb: and eax, 0x6f20cb
    *(bytes<0>*)<sym> = t545;

    // 0x141547ae0: add eax, eax
    *(bytes<0>*)<sym> = t546;

    // 0x141547ae2: neg eax
    *(bytes<0>*)<sym> = t547;

    // 0x141547ae4: add eax, ecx
    *(bytes<0>*)<sym> = t548;

    // 0x141547ae6: add eax, 0xffef20cb
    *(bytes<0>*)<sym> = t549;

    // 0x141547aeb: lea esi, [rcx - 0x10df35]
    *(bytes<0>*)<sym> = t550;

    // 0x141547af1: and esi, r13d
    *(bytes<0>*)<sym> = t551;

    // 0x141547af4: and eax, r13d
    *(bytes<0>*)<sym> = t552;

    // 0x141547afe: and r15d, 0xffbff431
    *(bytes<0>*)<sym> = t553;

    // 0x141547b07: cmp esi, 0xef20cb
    *(bytes<0>*)<sym> = t554;

    // 0x141547b12: cmp eax, esi
    *(bytes<0>*)<sym> = t555;

    // 0x141547b1e: lea edi, [rdx + rsi]
    *(bytes<0>*)<sym> = t556;

    // 0x141547b27: lea r10d, [rdi + r8]
    *(bytes<0>*)<sym> = t557;

    // 0x141547b2e: and esi, r13d
    *(bytes<0>*)<sym> = t558;

    // 0x141547b31: sub r10d, r15d
    *(bytes<0>*)<sym> = t559;

    // 0x141547b34: sub r10d, ecx
    *(bytes<0>*)<sym> = t560;

    // 0x141547b37: and r13d, r10d
    *(bytes<0>*)<sym> = t561;

    // 0x141547b48: and r10d, 0x621e
    *(bytes<0>*)<sym> = t562;

    // 0x141547b51: test edi, 0xffffff
    *(bytes<0>*)<sym> = t563;

    // 0x141547b5a: and ebx, edx
    *(bytes<0>*)<sym> = t564;

    // 0x141547b5e: cmp esi, r8d
    *(bytes<0>*)<sym> = t565;

    // 0x141547b64: or edx, ebx
    *(bytes<0>*)<sym> = t566;

    // 0x141547b68: cmp r13d, esi
    *(bytes<0>*)<sym> = t567;

    // 0x141547b76: mov qword ptr [r12], r13
    *(uint8_t*)0x7fff001fee47 = t568;
    *(uint8_t*)0x7fff001fee46 = t569;
    *(uint8_t*)0x7fff001fee45 = t570;
    *(uint8_t*)0x7fff001fee44 = t571;
    *(uint8_t*)0x7fff001fee43 = t572;
    *(uint8_t*)0x7fff001fee42 = t573;
    *(uint8_t*)0x7fff001fee41 = t574;
    *(uint64_t*)0x7fff001fee40 = v6697;

    // 0x141547b7e: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t575;
    *(uint8_t*)0x7fff001fee4e = t576;
    *(uint8_t*)0x7fff001fee4d = t577;
    *(uint8_t*)0x7fff001fee4c = t578;
    *(uint8_t*)0x7fff001fee4b = t579;
    *(uint8_t*)0x7fff001fee4a = t580;
    *(uint8_t*)0x7fff001fee49 = t581;
    *(uint64_t*)0x7fff001fee48 = v6710;

    // 0x141547b87: mov qword ptr [r12 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t582;
    *(uint8_t*)0x7fff001fee76 = t583;
    *(uint8_t*)0x7fff001fee75 = t584;
    *(uint8_t*)0x7fff001fee74 = t585;
    *(uint8_t*)0x7fff001fee73 = t586;
    *(uint8_t*)0x7fff001fee72 = t587;
    *(uint8_t*)0x7fff001fee71 = t588;
    *(uint64_t*)0x7fff001fee70 = v6723;

    // 0x141547b8c: mov qword ptr [r12 + 0x50], r14
    *(uint8_t*)0x7fff001fee97 = t589;
    *(uint8_t*)0x7fff001fee96 = t590;
    *(uint8_t*)0x7fff001fee95 = t591;
    *(uint8_t*)0x7fff001fee94 = t592;
    *(uint8_t*)0x7fff001fee93 = t593;
    *(uint8_t*)0x7fff001fee92 = t594;
    *(uint8_t*)0x7fff001fee91 = t595;
    *(uint64_t*)0x7fff001fee90 = v5772;

    // 0x141547b95: mov qword ptr [r12 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t596;
    *(uint8_t*)0x7fff001fef66 = t597;
    *(uint8_t*)0x7fff001fef65 = t598;
    *(uint8_t*)0x7fff001fef64 = t599;
    *(uint8_t*)0x7fff001fef63 = t600;
    *(uint8_t*)0x7fff001fef62 = t601;
    *(uint8_t*)0x7fff001fef61 = t602;
    *(uint64_t*)0x7fff001fef60 = v6747;

    // 0x141547ba1: mov qword ptr [r12 + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t603;
    *(uint8_t*)0x7fff001fef96 = t604;
    *(uint8_t*)0x7fff001fef95 = t605;
    *(uint8_t*)0x7fff001fef94 = t606;
    *(uint8_t*)0x7fff001fef93 = t607;
    *(uint8_t*)0x7fff001fef92 = t608;
    *(uint8_t*)0x7fff001fef91 = t609;
    *(uint64_t*)0x7fff001fef90 = v6760;

    // 0x141547bb0: add esi, ecx
    *(bytes<0>*)<sym> = t610;

    // 0x141547bb2: neg esi
    *(bytes<0>*)<sym> = t611;

    // 0x141547bb9: test r8d, 0xffffff
    *(bytes<0>*)<sym> = t612;

    // 0x141547bc4: and esi, ecx
    *(bytes<0>*)<sym> = t613;

    // 0x141547bc6: or esi, edi
    *(bytes<0>*)<sym> = t614;

    // 0x141547bc8: or esi, r10d
    *(bytes<0>*)<sym> = t615;

    // 0x141547bcb: add edx, dword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = t616;

    // 0x141547bd1: sub edx, esi
    *(bytes<0>*)<sym> = t617;

    // 0x141547be0: add edx, 0x310f
    *(bytes<0>*)<sym> = t618;

    // 0x141547bfe: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t619;
    *(uint8_t*)0x7fff001fefb6 = t620;
    *(uint8_t*)0x7fff001fefb5 = t621;
    *(uint8_t*)0x7fff001fefb4 = t622;
    *(uint8_t*)0x7fff001fefb3 = t623;
    *(uint8_t*)0x7fff001fefb2 = t624;
    *(uint8_t*)0x7fff001fefb1 = t625;
    *(uint64_t*)0x7fff001fefb0 = v6915;

    // 0x141547c75: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t626;
    *(uint8_t*)0x7fff001fefde = t627;
    *(uint8_t*)0x7fff001fefdd = t628;
    *(uint8_t*)0x7fff001fefdc = t629;
    *(uint8_t*)0x7fff001fefdb = t630;
    *(uint8_t*)0x7fff001fefda = t631;
    *(uint8_t*)0x7fff001fefd9 = t632;
    *(uint64_t*)0x7fff001fefd8 = v7041;

    // 0x141547cb0: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v7096;

    // 0x1404200c9: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0x0;
    *(uint64_t*)0x7fff001fee38 = 0x1404200ce;

    // 0x1404200d6: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0x0;
    *(uint64_t*)0x7fff001feff8 = 0x1404200da;

    // 0x14000fb7c: push r14
    *(uint8_t*)0x7fff001feff7 = t633;
    *(uint8_t*)0x7fff001feff6 = t634;
    *(uint8_t*)0x7fff001feff5 = t635;
    *(uint8_t*)0x7fff001feff4 = t636;
    *(uint8_t*)0x7fff001feff3 = t637;
    *(uint8_t*)0x7fff001feff2 = t638;
    *(uint8_t*)0x7fff001feff1 = t639;
    *(uint64_t*)0x7fff001feff0 = v7305;

    // 0x14000fb7e: push rsi
    *(uint8_t*)0x7fff001fefef = t640;
    *(uint8_t*)0x7fff001fefee = t641;
    *(uint8_t*)0x7fff001fefed = t642;
    *(uint8_t*)0x7fff001fefec = t643;
    *(uint8_t*)0x7fff001fefeb = t644;
    *(uint8_t*)0x7fff001fefea = t645;
    *(uint8_t*)0x7fff001fefe9 = t646;
    *(uint64_t*)0x7fff001fefe8 = v7313;

    // 0x14000fb7f: push rdi
    *(uint8_t*)0x7fff001fefe7 = t647;
    *(uint8_t*)0x7fff001fefe6 = t648;
    *(uint8_t*)0x7fff001fefe5 = t649;
    *(uint8_t*)0x7fff001fefe4 = t650;
    *(uint8_t*)0x7fff001fefe3 = t651;
    *(uint8_t*)0x7fff001fefe2 = t652;
    *(uint8_t*)0x7fff001fefe1 = t653;
    *(uint64_t*)0x7fff001fefe0 = v7345;

    // 0x14000fb80: push rbx
    *(uint8_t*)0x7fff001fefdf = t654;
    *(uint8_t*)0x7fff001fefde = t655;
    *(uint8_t*)0x7fff001fefdd = t656;
    *(uint8_t*)0x7fff001fefdc = t657;
    *(uint8_t*)0x7fff001fefdb = t658;
    *(uint8_t*)0x7fff001fefda = t659;
    *(uint8_t*)0x7fff001fefd9 = t660;
    *(uint64_t*)0x7fff001fefd8 = v7343;

    // 0x14000fbbe: mov qword ptr [rsi], rdx
    *(uint8_t*)0x7fff001ff03f = t661;
    *(uint8_t*)0x7fff001ff03e = t662;
    *(uint8_t*)0x7fff001ff03d = t663;
    *(uint8_t*)0x7fff001ff03c = t664;
    *(uint8_t*)0x7fff001ff03b = t665;
    *(uint8_t*)0x7fff001ff03a = t666;
    *(uint8_t*)0x7fff001ff039 = t667;
    *(uint64_t*)0x7fff001ff038 = v7349;

    // 0x14000fbf9: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0xfb;
    *(uint64_t*)0x7fff001fefa8 = 0x14000fbfb;

    // 0xf21311ea2786e2b0: add byte ptr [rax], al
    *(uint8_t*)0xf21311ea2786e2b0 = t668;
    *(uint8_t*)0xf21311ea2786e2b0 = t668;

    // 0xf21311ea2786e2b2: add byte ptr [rax], al
    *(uint8_t*)0xf21311ea2786e2b0 = t669;
    *(uint8_t*)0xf21311ea2786e2b0 = t669;

    // 0xf21311ea2786e2b4: add byte ptr [rax], al
    *(uint8_t*)0xf21311ea2786e2b0 = t670;
    *(uint8_t*)0xf21311ea2786e2b0 = t670;

    // 0xf21311ea2786e2b6: add byte ptr [rax], al
    *(uint8_t*)0xf21311ea2786e2b0 = t671;
    *(uint8_t*)0xf21311ea2786e2b0 = t671;

    // 0xf21311ea2786e2b8: add byte ptr [rax], al
    *(uint8_t*)0xf21311ea2786e2b0 = t672;
    *(uint8_t*)0xf21311ea2786e2b0 = t672;

    // 0xf21311ea2786e2ba: add byte ptr [rax], al
    *(uint8_t*)0xf21311ea2786e2b0 = t673;
    *(uint8_t*)0xf21311ea2786e2b0 = t673;

    // 0xf21311ea2786e2bc: add byte ptr [rax], al
    *(uint8_t*)0xf21311ea2786e2b0 = t674;
    *(uint8_t*)0xf21311ea2786e2b0 = t674;

    // 0xf21311ea2786e2be: add byte ptr [rax], al
    *(uint8_t*)0xf21311ea2786e2b0 = t675;
    *(uint8_t*)0xf21311ea2786e2b0 = t675;

    // 0xf21311ea2786e2c0: add byte ptr [rax], al
    *(uint8_t*)0xf21311ea2786e2b0 = t676;
    *(uint8_t*)0xf21311ea2786e2b0 = t676;

    // 0xf21311ea2786e2c2: add byte ptr [rax], al
    *(uint8_t*)0xf21311ea2786e2b0 = t677;
    *(uint8_t*)0xf21311ea2786e2b0 = t677;

    // 0xf21311ea2786e2c4: add byte ptr [rax], al
    *(uint8_t*)0xf21311ea2786e2b0 = t678;
    *(uint8_t*)0xf21311ea2786e2b0 = t678;

    // 0xf21311ea2786e2c6: add byte ptr [rax], al
    *(uint8_t*)0xf21311ea2786e2b0 = t679;
    *(uint8_t*)0xf21311ea2786e2b0 = t679;

    // 0xf21311ea2786e2c8: add byte ptr [rax], al
    *(uint8_t*)0xf21311ea2786e2b0 = t680;
    *(uint8_t*)0xf21311ea2786e2b0 = t680;

    // 0xf21311ea2786e2ca: add byte ptr [rax], al
    *(uint8_t*)0xf21311ea2786e2b0 = t681;
    *(uint8_t*)0xf21311ea2786e2b0 = t681;

    // 0xf21311ea2786e2cc: add byte ptr [rax], al
    *(uint8_t*)0xf21311ea2786e2b0 = t682;
    *(uint8_t*)0xf21311ea2786e2b0 = t682;

    // 0xf21311ea2786e2ce: add byte ptr [rax], al
    *(uint8_t*)0xf21311ea2786e2b0 = t683;
    *(uint8_t*)0xf21311ea2786e2b0 = t683;

    // 0xf21311ea2786e2d0: add byte ptr [rax], al
    *(uint8_t*)0xf21311ea2786e2b0 = t684;
    *(uint8_t*)0xf21311ea2786e2b0 = t684;

    // 0xf21311ea2786e2d2: add byte ptr [rax], al
    *(uint8_t*)0xf21311ea2786e2b0 = t685;
    *(uint8_t*)0xf21311ea2786e2b0 = t685;

    // 0xf21311ea2786e2d4: add byte ptr [rax], al
    *(uint8_t*)0xf21311ea2786e2b0 = t686;
    *(uint8_t*)0xf21311ea2786e2b0 = t686;

    // 0xf21311ea2786e2d6: add byte ptr [rax], al
    *(uint8_t*)0xf21311ea2786e2b0 = t687;
    *(uint8_t*)0xf21311ea2786e2b0 = t687;

    // 0xf21311ea2786e2d8: add byte ptr [rax], al
    *(uint8_t*)0xf21311ea2786e2b0 = t688;
    *(uint8_t*)0xf21311ea2786e2b0 = t688;

    // 0xf21311ea2786e2da: add byte ptr [rax], al
    *(uint8_t*)0xf21311ea2786e2b0 = t689;
    *(uint8_t*)0xf21311ea2786e2b0 = t689;

    // 0xf21311ea2786e2dc: add byte ptr [rax], al
    *(uint8_t*)0xf21311ea2786e2b0 = t690;
    *(uint8_t*)0xf21311ea2786e2b0 = t690;

    // 0xf21311ea2786e2de: add byte ptr [rax], al
    *(uint8_t*)0xf21311ea2786e2b0 = t691;
    *(uint8_t*)0xf21311ea2786e2b0 = t691;

    // 0xf21311ea2786e2e0: add byte ptr [rax], al
    *(uint8_t*)0xf21311ea2786e2b0 = t692;
    *(uint8_t*)0xf21311ea2786e2b0 = t692;

    // 0xf21311ea2786e2e2: add byte ptr [rax], al
    *(uint8_t*)0xf21311ea2786e2b0 = t693;
    *(uint8_t*)0xf21311ea2786e2b0 = t693;

    // 0xf21311ea2786e2e4: add byte ptr [rax], al
    *(uint8_t*)0xf21311ea2786e2b0 = t694;
    *(uint8_t*)0xf21311ea2786e2b0 = t694;

    // 0xf21311ea2786e2e6: add byte ptr [rax], al
    *(uint8_t*)0xf21311ea2786e2b0 = t695;
    *(uint8_t*)0xf21311ea2786e2b0 = t695;

    // 0xf21311ea2786e2e8: add byte ptr [rax], al
    *(uint8_t*)0xf21311ea2786e2b0 = t696;
    *(uint8_t*)0xf21311ea2786e2b0 = t696;

    // 0xf21311ea2786e2ea: add byte ptr [rax], al
    *(uint8_t*)0xf21311ea2786e2b0 = t697;
    *(uint8_t*)0xf21311ea2786e2b0 = t697;

    // 0xf21311ea2786e2ec: add byte ptr [rax], al
    *(uint8_t*)0xf21311ea2786e2b0 = t698;
    *(uint8_t*)0xf21311ea2786e2b0 = t698;

    // 0xf21311ea2786e2ee: add byte ptr [rax], al
    *(uint8_t*)0xf21311ea2786e2b0 = t699;
    *(uint8_t*)0xf21311ea2786e2b0 = t699;

    // 0xf21311ea2786e2f0: add byte ptr [rax], al
    *(uint8_t*)0xf21311ea2786e2b0 = t700;
    *(uint8_t*)0xf21311ea2786e2b0 = t700;

    // 0xf21311ea2786e2f2: add byte ptr [rax], al
    *(uint8_t*)0xf21311ea2786e2b0 = t701;
    *(uint8_t*)0xf21311ea2786e2b0 = t701;

    // 0xf21311ea2786e2f4: add byte ptr [rax], al
    *(uint8_t*)0xf21311ea2786e2b0 = t702;
    *(uint8_t*)0xf21311ea2786e2b0 = t702;

    // 0xf21311ea2786e2f6: add byte ptr [rax], al
    *(uint8_t*)0xf21311ea2786e2b0 = t703;
    *(uint8_t*)0xf21311ea2786e2b0 = t703;

    // 0xf21311ea2786e2f8: add byte ptr [rax], al
    *(uint8_t*)0xf21311ea2786e2b0 = t704;
    *(uint8_t*)0xf21311ea2786e2b0 = t704;

    // 0xf21311ea2786e2fa: add byte ptr [rax], al
    *(uint8_t*)0xf21311ea2786e2b0 = t705;
    *(uint8_t*)0xf21311ea2786e2b0 = t705;

    // 0xf21311ea2786e2fc: add byte ptr [rax], al
    *(uint8_t*)0xf21311ea2786e2b0 = t706;
    *(uint8_t*)0xf21311ea2786e2b0 = t706;

    // 0xf21311ea2786e2fe: add byte ptr [rax], al
    *(uint8_t*)0xf21311ea2786e2b0 = t707;
    *(uint8_t*)0xf21311ea2786e2b0 = t707;

    // 0xf21311ea2786e300: add byte ptr [rax], al
    *(uint8_t*)0xf21311ea2786e2b0 = t708;
    *(uint8_t*)0xf21311ea2786e2b0 = t708;

    // 0xf21311ea2786e302: add byte ptr [rax], al
    *(uint8_t*)0xf21311ea2786e2b0 = t709;
    *(uint8_t*)0xf21311ea2786e2b0 = t709;

    // 0xf21311ea2786e304: add byte ptr [rax], al
    *(uint8_t*)0xf21311ea2786e2b0 = t710;
    *(uint8_t*)0xf21311ea2786e2b0 = t710;
```
