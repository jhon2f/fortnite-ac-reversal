# Devirtualized pseudocode — chain driver_14041f7de

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14041f7de` |
| seed | `0x86f9a3be8448b587` |
| insns_emulated | `3558` |
| expected_insns | `867` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xabde7b18f6db4120` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 843 |
| raw mem_writes | 6315 |
| stmts after lifting | 2038 |
| constant-only writes before fold | 908 |
| constant-only writes after fold  | 908 |
| byte-stores coalesced | 101 |
| stmts killed by DCE | 446 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.57 |

## Final register state (meta.final_regs)

```
   rax = 0x803f9e365bf9699
   rcx = 0x36b67035cf687231
   rdx = 0xabde7b18f6db2ccc
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0xabde7b18f6db4122
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x1)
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
   t90 = concat(extract<63:8>(v4134), (((v4251 == 1) ? 0x1 : 0x0) & 0x1))
   t91 = (v4397 ^ v4110)
   t92 = concat(0x0, ((v4430 == 1) ? 0x1 : 0x0))
   t93 = (v4021 ^ v4436)
   t94 = (v4438 * v4436)
   t95 = (v4449 >> 0x3c)
   t96 = (v4458 >> 0x20)
   t97 = (v4460 >> (zext<64>(extract<7:0>(v4451)) & 0x3f))
   t98 = zext<?>(v4475)
   t99 = zext<?>(v4478)
  t100 = (v4467 ^ v4445)
  t101 = (v4499 * v4436)
  t102 = (v4506 ^ v4110)
  t103 = (v4528 - v4011)
  t104 = (v4530 - v4242)
  t105 = (v4552 ^ v4548)
  t106 = (v4554 * v4548)
  t107 = (v4565 >> 0x3c)
  t108 = (v4574 >> 0x20)
  t109 = (v4576 >> (zext<64>(extract<7:0>(v4567)) & 0x3f))
  t110 = (v4590 + v4538)
  t111 = (v4583 ^ v4561)
  t112 = (v4600 * v4548)
  t113 = (v4613 ^ v4611)
  t114 = (v4615 * v4611)
  t115 = (v4626 >> 0x3c)
  t116 = (v4635 >> 0x20)
  t117 = (v4637 >> (zext<64>(extract<7:0>(v4628)) & 0x3f))
  t118 = (v4644 ^ v4622)
  t119 = (v4651 * v4611)
  t120 = (v4658 ^ v4607)
  t121 = (v4671 ^ v4669)
  t122 = (v4673 * v4669)
  t123 = (v4684 >> 0x3c)
  t124 = (v4693 >> 0x20)
  t125 = (v4695 >> (zext<64>(extract<7:0>(v4686)) & 0x3f))
  t126 = (v4709 ^ v4662)
  t127 = (v4702 ^ v4680)
  t128 = (v4718 * v4669)
  t129 = (v4725 ^ v4607)
  t130 = (v4736 ^ v4729)
  t131 = (v4738 | v4711)
  t132 = (v4754 ^ v4752)
  t133 = (v4756 * v4752)
  t134 = (v4767 >> 0x3c)
  t135 = (v4776 >> 0x20)
  t136 = (v4778 >> (zext<64>(extract<7:0>(v4769)) & 0x3f))
  t137 = (v4785 ^ v4763)
  t138 = (v4792 * v4752)
  t139 = (v4799 ^ v4607)
  t140 = (v4810 ^ v4803)
  t141 = (v4592 * v4486)
  t142 = (v4546 + v4819)
  t143 = (v4836 + v4011)
  t144 = (v4846 - v4838)
  t145 = (v4812 | v4745)
  t146 = concat(0x0, ((v4885 == 1) ? 0x1 : 0x0))
  t147 = (v4893 ^ v4891)
  t148 = (v4895 * v4891)
  t149 = (v4906 >> 0x3c)
  t150 = (v4915 >> 0x20)
  t151 = (v4917 >> (zext<64>(extract<7:0>(v4908)) & 0x3f))
  t152 = zext<?>(v4931)
  t153 = (v4924 ^ v4902)
  t154 = (v4939 * v4891)
  t155 = (v4946 ^ v4607)
  t156 = (v4950 - v4011)
  t157 = (v4968 - v4546)
  t158 = (v4976 - v4819)
  t159 = (v4984 - v4869)
  t160 = (v5000 + v4992)
  t161 = (v4838 + v4297)
  t162 = (v5010 + v4869)
  t163 = (v5026 + v5018)
  t164 = (v5002 * v4932)
  t165 = (v5028 + v5047)
  t166 = (v5113 | v4479)
  t167 = (v5140 | v5142)
  t168 = (v5162 * v5144)
  t169 = (v4932 | v5168)
  t170 = (v5188 - v5164)
  t171 = (v5190 * v5170)
  t172 = (v5164 + v5100)
  t173 = (v5202 + v5198)
  t174 = zext<?>(v5229)
  t175 = zext<?>(v5232)
  t176 = zext<?>(v5240)
  t177 = zext<?>(v5249)
  t178 = zext<?>(v5254)
  t179 = zext<?>(v5262)
  t180 = zext<?>(v5271)
  t181 = zext<?>(v5280)
  t182 = zext<?>(v5289)
  t183 = (v5297 >> 0x18)
  t184 = (v5306 >> 0x17)
  t185 = zext<?>(v5328)
  t186 = concat(0x0, ((v5345 == 1) ? 0x1 : 0x0))
  t187 = concat(0x0, (((~(v5362) & ~(v5366)) == 1) ? 0x1 : 0x0))
  t188 = zext<?>(v5370)
  t189 = zext<?>(v5388)
  t190 = zext<?>(v5397)
  t191 = (v5398 << 0x18)
  t192 = (v5290 | v5408)
  t193 = zext<?>(v5422)
  t194 = zext<?>(v5430)
  t195 = (v5449 >> 0x30)
  t196 = (v5469 >> 0x2f)
  t197 = zext<?>(v5489)
  t198 = zext<?>(v5497)
  t199 = concat(0x0, ((v5512 == 1) ? 0x1 : 0x0))
  t200 = zext<?>(v5516)
  t201 = concat(0x0, ((v5533 == 1) ? 0x1 : 0x0))
  t202 = zext<?>(v5541)
  t203 = concat(0x0, (((~(v5558) & ~(v5562)) == 1) ? 0x1 : 0x0))
  t204 = zext<?>(v5566)
  t205 = zext<?>(v5575)
  t206 = concat(0x0, ((v5596 == 1) ? 0x1 : 0x0))
  t207 = zext<?>(v5600)
  t208 = zext<?>(v5608)
  t209 = zext<?>(v5616)
  t210 = zext<?>(v5625)
  t211 = zext<?>(v5634)
  t212 = zext<?>(v5643)
  t213 = (v5644 << 0x30)
  t214 = (v5415 & v5659)
  t215 = (v5661 | v5652)
  t216 = (v5677 | v5142)
  t217 = (v5681 | v5133)
  t218 = (v5695 - v5668)
  t219 = (v5697 * v5688)
  t220 = (v5705 + v5668)
  t221 = (v5730 - v5732)
  t222 = (v5744 | v4932)
  t223 = (v5751 | v5115)
  t224 = (v5758 | v5679)
  t225 = (v5765 * v5734)
  t226 = (v5772 + v5732)
  t227 = -(v5788)
  t228 = (v5790 * v5675)
  t229 = (v5798 + v5788)
  t230 = (v5709 * v3408)
  t231 = (v5821 + v5092)
  t232 = (v6439 - v6432)
  t233 = (v6441 * v5144)
  t234 = zext<?>(v6455)
  t235 = zext<?>(v6458)
  t236 = zext<?>(v6466)
  t237 = zext<?>(v6475)
  t238 = zext<?>(v6484)
  t239 = zext<?>(v6493)
  t240 = zext<?>(v6502)
  t241 = zext<?>(v6505)
  t242 = zext<?>(v6513)
  t243 = zext<?>(v6523)
  t244 = concat(0x0, ((v6540 == 1) ? 0x1 : 0x0))
  t245 = concat(0x0, (((~(v6557) & ~(v6561)) == 1) ? 0x1 : 0x0))
  t246 = zext<?>(v6567)
  t247 = zext<?>(v6572)
  t248 = zext<?>(v6577)
  t249 = zext<?>(v6585)
  t250 = zext<?>(v6594)
  t251 = zext<?>(v6603)
  t252 = (v6595 << 0x18)
  t253 = (v6514 | v6611)
  t254 = zext<?>(v6627)
  t255 = concat(0x0, ((v6647 == 1) ? 0x1 : 0x0))
  t256 = zext<?>(v6651)
  t257 = concat(0x0, ((v6668 == 1) ? 0x1 : 0x0))
  t258 = zext<?>(v6676)
  t259 = concat(0x0, (((~(v6693) & ~(v6697)) == 1) ? 0x1 : 0x0))
  t260 = zext<?>(v6781)
  t261 = zext<?>(v6790)
  t262 = concat(0x0, ((v6813 == 1) ? 0x1 : 0x0))
  t263 = zext<?>(v6817)
  t264 = zext<?>(v6825)
  t265 = zext<?>(v6833)
  t266 = zext<?>(v6841)
  t267 = zext<?>(v6850)
  t268 = (v6618 & v6859)
  t269 = zext<?>(v6868)
  t270 = (v6869 << 0x30)
  t271 = (v6861 | v6877)
  t272 = (v6884 - v6432)
  t273 = (v6891 - v6449)
  t274 = (v6899 * v5170)
  t275 = (v6907 + v6449)
  t276 = (v6911 + v6432)
  t277 = (v6949 - v6957)
  t278 = (v6967 + v6959)
  t279 = (v6969 * v6977)
  t280 = (v6983 - v6957)
  t281 = (v6985 - v6979)
  t282 = (v7003 + v7001)
  t283 = (v6957 + v6947)
  t284 = (v7013 + v6979)
  t285 = (v7029 + v7021)
  t286 = (v7005 * v7039)
  t287 = (v7031 + v7041)
  t288 = (v7064 + v4510)
  t289 = (v7066 * v4479)
  t290 = (v7092 + v7074)
  t291 = (v7143 * v3932)
  t292 = (v7137 - v7145)
  t293 = (v7157 + v7149)
  t294 = (v7159 * v6977)
  t295 = (v7149 - v7167)
  t296 = (v7179 + v7171)
  t297 = (v7171 - v7189)
  t298 = (v7193 + v7141)
  t299 = (v7201 * v7039)
  t300 = (v7213 + v7145)
  t301 = (v7221 + v7167)
  t302 = (v7229 + v7189)
  t303 = (v7237 + v7209)
  t304 = (v7253 + v7245)
  t305 = (v7255 + v6701)
  t306 = (v7411 * v7409)
  t307 = (v7417 >> 0x20)
  t308 = (v7426 >> 0x3c)
  t309 = (v7419 >> (zext<64>(extract<7:0>(v7428)) & 0x3f))
  t310 = (v7435 ^ v7413)
  t311 = (v7442 * v7409)
  t312 = (v7449 ^ v7353)
  t313 = concat(extract<63:8>(v7347), 0x0)
  t314 = (v7464 * v7453)
  t315 = (v7470 ^ v7353)
  t316 = (v7472 ^ v7466)
  t317 = (v7486 * v7453)
  t318 = (v7492 - v7488)
  t319 = extract<63:56>(v2048)
  t320 = extract<55:48>(v2048)
  t321 = extract<47:40>(v2048)
  t322 = extract<39:32>(v2048)
  t323 = extract<31:24>(v2048)
  t324 = extract<23:16>(v2048)
  t325 = extract<15:8>(v2048)
  t326 = extract<63:56>(v2050)
  t327 = extract<55:48>(v2050)
  t328 = extract<47:40>(v2050)
  t329 = extract<39:32>(v2050)
  t330 = extract<31:24>(v2050)
  t331 = extract<23:16>(v2050)
  t332 = extract<15:8>(v2050)
  t333 = extract<63:56>(v2054)
  t334 = extract<55:48>(v2054)
  t335 = extract<47:40>(v2054)
  t336 = extract<39:32>(v2054)
  t337 = extract<31:24>(v2054)
  t338 = extract<23:16>(v2054)
  t339 = extract<15:8>(v2054)
  t340 = extract<63:56>(v2058)
  t341 = extract<55:48>(v2058)
  t342 = extract<47:40>(v2058)
  t343 = extract<39:32>(v2058)
  t344 = extract<31:24>(v2058)
  t345 = extract<23:16>(v2058)
  t346 = extract<15:8>(v2058)
  t347 = extract<63:56>(v2056)
  t348 = extract<55:48>(v2056)
  t349 = extract<47:40>(v2056)
  t350 = extract<39:32>(v2056)
  t351 = extract<31:24>(v2056)
  t352 = extract<23:16>(v2056)
  t353 = extract<15:8>(v2056)
  t354 = extract<63:56>(v2051)
  t355 = extract<55:48>(v2051)
  t356 = extract<47:40>(v2051)
  t357 = extract<39:32>(v2051)
  t358 = extract<31:24>(v2051)
  t359 = extract<23:16>(v2051)
  t360 = extract<15:8>(v2051)
  t361 = extract<63:56>(v2053)
  t362 = extract<55:48>(v2053)
  t363 = extract<47:40>(v2053)
  t364 = extract<39:32>(v2053)
  t365 = extract<31:24>(v2053)
  t366 = extract<23:16>(v2053)
  t367 = extract<15:8>(v2053)
  t368 = extract<63:56>(v2055)
  t369 = extract<55:48>(v2055)
  t370 = extract<47:40>(v2055)
  t371 = extract<39:32>(v2055)
  t372 = extract<31:24>(v2055)
  t373 = extract<23:16>(v2055)
  t374 = extract<15:8>(v2055)
  t375 = extract<63:56>(v2057)
  t376 = extract<55:48>(v2057)
  t377 = extract<47:40>(v2057)
  t378 = extract<39:32>(v2057)
  t379 = extract<31:24>(v2057)
  t380 = extract<23:16>(v2057)
  t381 = extract<15:8>(v2057)
  t382 = extract<63:56>(v2403)
  t383 = extract<55:48>(v2403)
  t384 = extract<47:40>(v2403)
  t385 = extract<39:32>(v2403)
  t386 = extract<31:24>(v2403)
  t387 = extract<23:16>(v2403)
  t388 = extract<15:8>(v2403)
  t389 = extract<63:56>(v2059)
  t390 = extract<55:48>(v2059)
  t391 = extract<47:40>(v2059)
  t392 = extract<39:32>(v2059)
  t393 = extract<31:24>(v2059)
  t394 = extract<23:16>(v2059)
  t395 = extract<15:8>(v2059)
  t396 = extract<63:56>(v2049)
  t397 = extract<55:48>(v2049)
  t398 = extract<47:40>(v2049)
  t399 = extract<39:32>(v2049)
  t400 = extract<31:24>(v2049)
  t401 = extract<23:16>(v2049)
  t402 = extract<15:8>(v2049)
  t403 = extract<63:56>(v3389)
  t404 = extract<55:48>(v3389)
  t405 = extract<47:40>(v3389)
  t406 = extract<39:32>(v3389)
  t407 = extract<31:24>(v3389)
  t408 = extract<23:16>(v3389)
  t409 = extract<15:8>(v3389)
  t410 = extract<63:56>(v3408)
  t411 = extract<55:48>(v3408)
  t412 = extract<47:40>(v3408)
  t413 = extract<39:32>(v3408)
  t414 = extract<31:24>(v3408)
  t415 = extract<23:16>(v3408)
  t416 = extract<15:8>(v3408)
  t417 = (v3861 - v3868)
  t418 = (0x1 & ((v3799 == 1) ? 0x1 : 0x0))
  t419 = zext<?>(v3889)
  t420 = (extract<31:0>(v3887) & v3890)
  t421 = extract<63:56>(v3932)
  t422 = extract<55:48>(v3932)
  t423 = extract<47:40>(v3932)
  t424 = extract<39:32>(v3932)
  t425 = extract<31:24>(v3931)
  t426 = extract<23:16>(v3931)
  t427 = extract<15:8>(v3931)
  t428 = extract<63:56>(v3961)
  t429 = extract<55:48>(v3961)
  t430 = extract<47:40>(v3961)
  t431 = extract<39:32>(v3961)
  t432 = extract<31:24>(v3961)
  t433 = extract<23:16>(v3961)
  t434 = extract<15:8>(v3961)
  t435 = extract<63:56>(v4310)
  t436 = extract<55:48>(v4310)
  t437 = extract<47:40>(v4310)
  t438 = extract<39:32>(v4310)
  t439 = extract<31:24>(v4310)
  t440 = extract<23:16>(v4310)
  t441 = extract<15:8>(v4310)
  t442 = extract<63:56>(v4323)
  t443 = extract<55:48>(v4323)
  t444 = extract<47:40>(v4323)
  t445 = extract<39:32>(v4323)
  t446 = extract<31:24>(v4323)
  t447 = extract<23:16>(v4323)
  t448 = extract<15:8>(v4323)
  t449 = extract<63:56>(v4338)
  t450 = extract<55:48>(v4338)
  t451 = extract<47:40>(v4338)
  t452 = extract<39:32>(v4338)
  t453 = extract<31:24>(v4338)
  t454 = extract<23:16>(v4338)
  t455 = extract<15:8>(v4338)
  t456 = extract<63:56>(v4351)
  t457 = extract<55:48>(v4351)
  t458 = extract<47:40>(v4351)
  t459 = extract<39:32>(v4351)
  t460 = extract<31:24>(v4351)
  t461 = extract<23:16>(v4351)
  t462 = extract<15:8>(v4351)
  t463 = (v4408 - v4415)
  t464 = (((v4251 == 1) ? 0x1 : 0x0) & 0x1)
  t465 = zext<?>(v4474)
  t466 = (extract<31:0>(v4434) & v4475)
  t467 = extract<63:56>(v4479)
  t468 = extract<55:48>(v4479)
  t469 = extract<47:40>(v4479)
  t470 = extract<39:32>(v4479)
  t471 = extract<31:24>(v4478)
  t472 = extract<23:16>(v4478)
  t473 = extract<15:8>(v4478)
  t474 = extract<63:56>(v4510)
  t475 = extract<55:48>(v4510)
  t476 = extract<47:40>(v4510)
  t477 = extract<39:32>(v4510)
  t478 = extract<31:24>(v4510)
  t479 = extract<23:16>(v4510)
  t480 = extract<15:8>(v4510)
  t481 = (extract<31:0>(v4889) & 0x1)
  t482 = extract<63:56>(v4950)
  t483 = extract<55:48>(v4950)
  t484 = extract<47:40>(v4950)
  t485 = extract<39:32>(v4950)
  t486 = extract<31:24>(v4950)
  t487 = extract<23:16>(v4950)
  t488 = extract<15:8>(v4950)
  t489 = extract<63:56>(v4932)
  t490 = extract<55:48>(v4932)
  t491 = extract<47:40>(v4932)
  t492 = extract<39:32>(v4932)
  t493 = extract<31:24>(v4931)
  t494 = extract<23:16>(v4931)
  t495 = extract<15:8>(v4931)
  t496 = extract<63:56>(v5051)
  t497 = extract<55:48>(v5051)
  t498 = extract<47:40>(v5051)
  t499 = extract<39:32>(v5051)
  t500 = extract<31:24>(v5051)
  t501 = extract<23:16>(v5051)
  t502 = extract<15:8>(v5051)
  t503 = extract<63:56>(v5115)
  t504 = extract<55:48>(v5115)
  t505 = extract<47:40>(v5115)
  t506 = extract<39:32>(v5115)
  t507 = extract<31:24>(v5115)
  t508 = extract<23:16>(v5115)
  t509 = extract<15:8>(v5115)
  t510 = extract<63:56>(v5144)
  t511 = extract<55:48>(v5144)
  t512 = extract<47:40>(v5144)
  t513 = extract<39:32>(v5144)
  t514 = extract<31:24>(v5144)
  t515 = extract<23:16>(v5144)
  t516 = extract<15:8>(v5144)
  t517 = extract<63:56>(v5170)
  t518 = extract<55:48>(v5170)
  t519 = extract<47:40>(v5170)
  t520 = extract<39:32>(v5170)
  t521 = extract<31:24>(v5170)
  t522 = extract<23:16>(v5170)
  t523 = extract<15:8>(v5170)
  t524 = extract<63:56>(v5210)
  t525 = extract<55:48>(v5210)
  t526 = extract<47:40>(v5210)
  t527 = extract<39:32>(v5210)
  t528 = extract<31:24>(v5210)
  t529 = extract<23:16>(v5210)
  t530 = extract<15:8>(v5210)
  t531 = extract<31:0>(v4550)
  t532 = (v5229 & 0x1ddf50)
  t533 = (v5232 + v5232)
  t534 = extract<31:0>((0xffffffffff9ddf50 + v4550))
  t535 = (v5249 & 0xffffff)
  t536 = -(v5240)
  t537 = (v5262 + extract<31:0>(v4550))
  t538 = (v5271 + 0xff9ddf50)
  t539 = (v5280 & 0xffffff)
  t540 = extract<63:56>(v5310)
  t541 = extract<55:48>(v5310)
  t542 = extract<47:40>(v5310)
  t543 = extract<39:32>(v5310)
  t544 = extract<31:24>(v5310)
  t545 = extract<23:16>(v5310)
  t546 = extract<15:8>(v5310)
  t547 = (extract<31:0>(v5310) & 0xffbccb1b)
  t548 = (v5254 - 0x9ddf50)
  t549 = (v5289 - v5254)
  t550 = extract<31:0>((0xffffffffffde658d + (v5351 + v5299)))
  t551 = extract<63:56>(v5299)
  t552 = extract<55:48>(v5299)
  t553 = extract<47:40>(v5299)
  t554 = extract<39:32>(v5299)
  t555 = extract<31:24>(v5299)
  t556 = extract<23:16>(v5299)
  t557 = extract<15:8>(v5299)
  t558 = (v5370 - v5328)
  t559 = (v5388 - extract<31:0>(v5368))
  t560 = (v5370 & 0xffffff)
  t561 = (v5397 & 0xffffff)
  t562 = extract<63:56>(v5308)
  t563 = extract<55:48>(v5308)
  t564 = extract<47:40>(v5308)
  t565 = extract<39:32>(v5308)
  t566 = extract<31:24>(v5308)
  t567 = extract<23:16>(v5308)
  t568 = extract<15:8>(v5308)
  t569 = extract<63:56>(v5451)
  t570 = extract<55:48>(v5451)
  t571 = extract<47:40>(v5451)
  t572 = extract<39:32>(v5451)
  t573 = extract<31:24>(v5451)
  t574 = extract<23:16>(v5451)
  t575 = extract<15:8>(v5451)
  t576 = extract<63:56>(v5471)
  t577 = extract<55:48>(v5471)
  t578 = extract<47:40>(v5471)
  t579 = extract<39:32>(v5471)
  t580 = extract<31:24>(v5471)
  t581 = extract<23:16>(v5471)
  t582 = extract<15:8>(v5471)
  t583 = (extract<31:0>(v5471) & 0x5e13)
  t584 = extract<31:0>((v5351 + v5373))
  t585 = (v5497 & 0xffffff)
  t586 = (extract<31:0>(v5514) & extract<31:0>(v5351))
  t587 = (v5422 - 0xde658d)
  t588 = (extract<31:0>(v5539) | v5516)
  t589 = (v5430 - v5422)
  t590 = (v5328 + extract<31:0>(v5368))
  t591 = -(v5566)
  t592 = (v5575 & 0xffffff)
  t593 = (extract<31:0>(v5598) & extract<31:0>(v5368))
  t594 = (v5600 | extract<31:0>(v5564))
  t595 = (v5608 + v5489)
  t596 = (v5541 + extract<31:0>(v5451))
  t597 = (v5625 - v5616)
  t598 = (v5634 + 0x2f09)
  t599 = extract<63:56>(v5711)
  t600 = extract<55:48>(v5711)
  t601 = extract<47:40>(v5711)
  t602 = extract<39:32>(v5711)
  t603 = extract<31:24>(v5711)
  t604 = extract<23:16>(v5711)
  t605 = extract<15:8>(v5711)
  t606 = extract<63:56>(v5802)
  t607 = extract<55:48>(v5802)
  t608 = extract<47:40>(v5802)
  t609 = extract<39:32>(v5802)
  t610 = extract<31:24>(v5802)
  t611 = extract<23:16>(v5802)
  t612 = extract<15:8>(v5802)
  t613 = extract<63:56>(v5825)
  t614 = extract<55:48>(v5825)
  t615 = extract<47:40>(v5825)
  t616 = extract<39:32>(v5825)
  t617 = extract<31:24>(v5825)
  t618 = extract<23:16>(v5825)
  t619 = extract<15:8>(v5825)
  t620 = extract<31:0>(v6453)
  t621 = (v6455 & 0x6f20cb)
  t622 = (v6458 + v6458)
  t623 = -(v6466)
  t624 = (v6475 + extract<31:0>(v6453))
  t625 = (v6484 + 0xffef20cb)
  t626 = extract<31:0>((0xffffffffffef20cb + v6453))
  t627 = (v6502 & 0xffffff)
  t628 = (v6493 & 0xffffff)
  t629 = (extract<31:0>(v6521) & 0xffbff431)
  t630 = (v6505 - 0xef20cb)
  t631 = (v6513 - v6505)
  t632 = extract<31:0>((v6546 + v6565))
  t633 = extract<31:0>((v6568 + v6570))
  t634 = (v6572 & 0xffffff)
  t635 = (v6572 - v6523)
  t636 = (v6585 - extract<31:0>(v6563))
  t637 = (0xffffff & v6594)
  t638 = (extract<31:0>(v6625) & 0x621e)
  t639 = (v6567 & 0xffffff)
  t640 = (extract<31:0>(v6649) & extract<31:0>(v6546))
  t641 = (v6577 - 0x5ffa18)
  t642 = (extract<31:0>(v6674) | v6651)
  t643 = (v6603 - v6577)
  t644 = extract<63:56>(v6701)
  t645 = extract<55:48>(v6701)
  t646 = extract<47:40>(v6701)
  t647 = extract<39:32>(v6701)
  t648 = extract<31:24>(v6701)
  t649 = extract<23:16>(v6701)
  t650 = extract<15:8>(v6701)
  t651 = extract<63:56>(v6714)
  t652 = extract<55:48>(v6714)
  t653 = extract<47:40>(v6714)
  t654 = extract<39:32>(v6714)
  t655 = extract<31:24>(v6714)
  t656 = extract<23:16>(v6714)
  t657 = extract<15:8>(v6714)
  t658 = extract<63:56>(v6727)
  t659 = extract<55:48>(v6727)
  t660 = extract<47:40>(v6727)
  t661 = extract<39:32>(v6727)
  t662 = extract<31:24>(v6727)
  t663 = extract<23:16>(v6727)
  t664 = extract<15:8>(v6727)
  t665 = extract<63:56>(v5776)
  t666 = extract<55:48>(v5776)
  t667 = extract<47:40>(v5776)
  t668 = extract<39:32>(v5776)
  t669 = extract<31:24>(v5776)
  t670 = extract<23:16>(v5776)
  t671 = extract<15:8>(v5776)
  t672 = extract<63:56>(v6751)
  t673 = extract<55:48>(v6751)
  t674 = extract<47:40>(v6751)
  t675 = extract<39:32>(v6751)
  t676 = extract<31:24>(v6751)
  t677 = extract<23:16>(v6751)
  t678 = extract<15:8>(v6751)
  t679 = extract<63:56>(v6764)
  t680 = extract<55:48>(v6764)
  t681 = extract<47:40>(v6764)
  t682 = extract<39:32>(v6764)
  t683 = extract<31:24>(v6764)
  t684 = extract<23:16>(v6764)
  t685 = extract<15:8>(v6764)
  t686 = (v6523 + extract<31:0>(v6563))
  t687 = -(v6781)
  t688 = (v6790 & 0xffffff)
  t689 = (extract<31:0>(v6815) & extract<31:0>(v6563))
  t690 = (v6817 | extract<31:0>(v6777))
  t691 = (v6825 | v6627)
  t692 = (v6676 + extract<31:0>(v5451))
  t693 = (v6841 - v6833)
  t694 = (v6850 + 0x310f)
  t695 = extract<63:56>(v6919)
  t696 = extract<55:48>(v6919)
  t697 = extract<47:40>(v6919)
  t698 = extract<39:32>(v6919)
  t699 = extract<31:24>(v6919)
  t700 = extract<23:16>(v6919)
  t701 = extract<15:8>(v6919)
  t702 = extract<63:56>(v7045)
  t703 = extract<55:48>(v7045)
  t704 = extract<47:40>(v7045)
  t705 = extract<39:32>(v7045)
  t706 = extract<31:24>(v7045)
  t707 = extract<23:16>(v7045)
  t708 = extract<15:8>(v7045)
  t709 = extract<63:56>(v7100)
  t710 = extract<55:48>(v7100)
  t711 = extract<47:40>(v7100)
  t712 = extract<39:32>(v7100)
  t713 = extract<31:24>(v7100)
  t714 = extract<23:16>(v7100)
  t715 = extract<15:8>(v7100)
  t716 = extract<63:56>(v7317)
  t717 = extract<55:48>(v7317)
  t718 = extract<47:40>(v7317)
  t719 = extract<39:32>(v7317)
  t720 = extract<31:24>(v7317)
  t721 = extract<23:16>(v7317)
  t722 = extract<15:8>(v7317)
  t723 = extract<63:56>(v7347)
  t724 = extract<55:48>(v7347)
  t725 = extract<47:40>(v7347)
  t726 = extract<39:32>(v7347)
  t727 = extract<31:24>(v7347)
  t728 = extract<23:16>(v7347)
  t729 = extract<15:8>(v7347)
  t730 = extract<7:0>(v7488)
  t731 = (0x2 * extract<7:0>(v7488))
  t732 = (0x3 * extract<7:0>(v7488))
  t733 = (0x4 * extract<7:0>(v7488))
  t734 = (0x5 * extract<7:0>(v7488))
  t735 = (0x6 * extract<7:0>(v7488))
  t736 = (0x7 * extract<7:0>(v7488))
  t737 = (0x8 * extract<7:0>(v7488))
  t738 = (0x9 * extract<7:0>(v7488))
  t739 = (0xa * extract<7:0>(v7488))
  t740 = (0xb * extract<7:0>(v7488))
  t741 = (0xc * extract<7:0>(v7488))
  t742 = (0xd * extract<7:0>(v7488))
  t743 = (0xe * extract<7:0>(v7488))
  t744 = (0xf * extract<7:0>(v7488))
  t745 = (0x10 * extract<7:0>(v7488))
  t746 = (0x11 * extract<7:0>(v7488))
  t747 = (0x12 * extract<7:0>(v7488))
  t748 = (0x13 * extract<7:0>(v7488))
  t749 = (0x14 * extract<7:0>(v7488))
  t750 = (0x15 * extract<7:0>(v7488))
  t751 = (0x16 * extract<7:0>(v7488))
  t752 = (0x17 * extract<7:0>(v7488))
  t753 = (0x18 * extract<7:0>(v7488))
  t754 = (0x19 * extract<7:0>(v7488))
  t755 = (0x1a * extract<7:0>(v7488))
  t756 = (0x1b * extract<7:0>(v7488))
  t757 = (0x1c * extract<7:0>(v7488))
  t758 = (0x1d * extract<7:0>(v7488))
  t759 = (0x1e * extract<7:0>(v7488))
  t760 = (0x1f * extract<7:0>(v7488))
  t761 = (0x20 * extract<7:0>(v7488))
  t762 = (0x21 * extract<7:0>(v7488))
  t763 = (0x22 * extract<7:0>(v7488))
  t764 = (0x23 * extract<7:0>(v7488))
  t765 = (0x24 * extract<7:0>(v7488))
  t766 = (0x25 * extract<7:0>(v7488))
  t767 = (0x26 * extract<7:0>(v7488))
  t768 = (0x27 * extract<7:0>(v7488))
  t769 = (0x28 * extract<7:0>(v7488))
  t770 = (0x29 * extract<7:0>(v7488))
  t771 = (0x2a * extract<7:0>(v7488))
  t772 = (0x2b * extract<7:0>(v7488))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401f50e4: mov rax, qword ptr [r12]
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

    // 0x141547066: imul r9, rcx
    r9 = v2922;

    // 0x14154707c: mov rbx, rax
    rbx = v2951;

    // 0x14154707f: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1415470a7: imul r8, rbx
    r8 = v2984;

    // 0x1415470e2: imul r9, rbx
    r9 = v3059;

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

    // 0x1415474c1: imul r10, rax
    r10 = v4221;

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

    // 0x14154758e: movzx ecx, r11b
    rcx = t98;

    // 0x141547592: and edx, ecx
    rdx = t99;

    // 0x141547594: mov r14, rdx
    r14 = v4479;

    // 0x14154759b: xor rbx, rsi
    rbx = t100;

    // 0x14154759e: imul rbx, rax
    rbx = t101;

    // 0x1415475a2: xor rbx, r8
    rbx = t102;

    // 0x1415475ac: mov rsi, rbx
    rsi = v4510;

    // 0x1415475af: sub rsi, r13
    rsi = t103;

    // 0x1415475b2: sub rsi, r10
    rsi = t104;

    // 0x1415475b5: mov r12, r10
    r12 = v4242;

    // 0x1415475c2: mov r10, r9
    r10 = v4336;

    // 0x1415475c5: mov r11, r9
    r11 = v4336;

    // 0x1415475c8: xor r11, r8
    r11 = t105;

    // 0x1415475cb: imul r11, r8
    r11 = t106;

    // 0x1415475cf: mov rcx, r11
    rcx = v4561;

    // 0x1415475d2: shr rcx, 0x3c
    rcx = t107;

    // 0x1415475d6: mov rdx, r11
    rdx = v4561;

    // 0x1415475d9: shr rdx, 0x20
    rdx = t108;

    // 0x1415475dd: shr rdx, cl
    rdx = t109;

    // 0x1415475ea: add r9, rsi
    r9 = t110;

    // 0x1415475ed: xor rdx, r11
    rdx = t111;

    // 0x1415475f0: imul rdx, r8
    rdx = t112;

    // 0x1415475fe: mov r11, r10
    r11 = v4550;

    // 0x141547601: xor r11, r8
    r11 = t113;

    // 0x141547604: imul r11, r8
    r11 = t114;

    // 0x141547608: mov rcx, r11
    rcx = v4622;

    // 0x14154760b: shr rcx, 0x3c
    rcx = t115;

    // 0x14154760f: mov rsi, r11
    rsi = v4622;

    // 0x141547612: shr rsi, 0x20
    rsi = t116;

    // 0x141547616: shr rsi, cl
    rsi = t117;

    // 0x141547619: xor rsi, r11
    rsi = t118;

    // 0x14154761c: imul rsi, r8
    rsi = t119;

    // 0x141547620: xor rsi, rdx
    rsi = t120;

    // 0x14154762d: mov r11, r10
    r11 = v4550;

    // 0x141547630: xor r11, r8
    r11 = t121;

    // 0x141547633: imul r11, r8
    r11 = t122;

    // 0x141547637: mov rcx, r11
    rcx = v4680;

    // 0x14154763a: shr rcx, 0x3c
    rcx = t123;

    // 0x14154763e: mov rbx, r11
    rbx = v4680;

    // 0x141547641: shr rbx, 0x20
    rbx = t124;

    // 0x141547645: shr rbx, cl
    rbx = t125;

    // 0x141547652: xor rcx, rsi
    rcx = t126;

    // 0x141547655: xor rbx, r11
    rbx = t127;

    // 0x141547658: imul rbx, r8
    rbx = t128;

    // 0x14154765c: xor rbx, rdx
    rbx = t129;

    // 0x141547669: xor r11, rbx
    r11 = t130;

    // 0x14154766c: or r11, rcx
    r11 = t131;

    // 0x141547679: mov r8, r10
    r8 = v4550;

    // 0x14154767c: xor r8, rsi
    r8 = t132;

    // 0x14154767f: imul r8, rsi
    r8 = t133;

    // 0x141547683: mov rcx, r8
    rcx = v4763;

    // 0x141547686: shr rcx, 0x3c
    rcx = t134;

    // 0x14154768a: mov rbx, r8
    rbx = v4763;

    // 0x14154768d: shr rbx, 0x20
    rbx = t135;

    // 0x141547691: shr rbx, cl
    rbx = t136;

    // 0x141547694: xor rbx, r8
    rbx = t137;

    // 0x141547697: imul rbx, rsi
    rbx = t138;

    // 0x14154769b: xor rbx, rdx
    rbx = t139;

    // 0x1415476a8: xor rcx, rbx
    rcx = t140;

    // 0x1415476ab: imul r9, r14
    r9 = t141;

    // 0x1415476af: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2953;

    // 0x1415476b5: mov r14, qword ptr [rbp - 0x60]
    r14 = v3146;

    // 0x1415476bc: lea rsi, [r12 + r9]
    rsi = t142;

    // 0x1415476c0: add rsi, r13
    rsi = t143;

    // 0x1415476cd: sub r8, rsi
    r8 = t144;

    // 0x1415476d7: imul r8, rax
    r8 = v4848;

    // 0x1415476dd: or rcx, r11
    rcx = t145;

    // 0x1415476e0: sete bl
    rbx = t146;

    // 0x1415476e3: mov r15, rbx
    r15 = v4887;

    // 0x1415476f0: mov rax, r10
    rax = v4550;

    // 0x1415476f3: xor rax, r11
    rax = t147;

    // 0x1415476f6: imul rax, r11
    rax = t148;

    // 0x1415476fa: mov rcx, rax
    rcx = v4902;

    // 0x1415476fd: shr rcx, 0x3c
    rcx = t149;

    // 0x141547701: mov rbx, rax
    rbx = v4902;

    // 0x141547704: shr rbx, 0x20
    rbx = t150;

    // 0x141547708: shr rbx, cl
    rbx = t151;

    // 0x14154770b: and r15d, edi
    r15 = t152;

    // 0x14154770e: xor rbx, rax
    rbx = t153;

    // 0x141547711: imul rbx, r11
    rbx = t154;

    // 0x141547715: xor rbx, rdx
    rbx = t155;

    // 0x14154771f: sub rbx, r13
    rbx = t156;

    // 0x141547722: sub rbx, r12
    rbx = t157;

    // 0x141547725: sub rbx, r9
    rbx = t158;

    // 0x141547728: sub rbx, r8
    rbx = t159;

    // 0x141547735: add rax, rbx
    rax = t160;

    // 0x141547738: add rsi, qword ptr [rbp - 0x68]
    rsi = t161;

    // 0x14154773c: add rsi, r8
    rsi = t162;

    // 0x141547749: add rcx, rsi
    rcx = t163;

    // 0x141547750: imul rax, r15
    rax = t164;

    // 0x141547754: add rcx, rax
    rcx = t165;

    // 0x141547769: or rcx, qword ptr [rbp - 8]
    rcx = v2878;

    // 0x14154777b: mov rdi, rax
    rdi = v5092;

    // 0x141547782: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4229;

    // 0x141547786: or rdx, qword ptr [rbp - 0x20]
    rdx = t166;

    // 0x14154778e: or rcx, rdx
    rcx = v5115;

    // 0x141547791: mov rax, rcx
    rax = v5133;

    // 0x141547794: mov r14, qword ptr [rbp - 0x50]
    r14 = v3932;

    // 0x141547798: or rax, r14
    rax = t167;

    // 0x14154779f: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3389;

    // 0x1415477a3: imul rsi, rax
    rsi = t168;

    // 0x1415477a7: mov r12, qword ptr [rbp - 0x58]
    r12 = v4856;

    // 0x1415477ab: or r15, r12
    r15 = t169;

    // 0x1415477b2: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3408;

    // 0x1415477b6: sub rdx, rsi
    rdx = t170;

    // 0x1415477b9: imul rdx, r15
    rdx = t171;

    // 0x1415477bd: add rsi, rdi
    rsi = t172;

    // 0x1415477c0: add rsi, rdx
    rsi = t173;

    // 0x1415477c7: mov edx, r10d
    rdx = t174;

    // 0x1415477ca: and edx, 0x1ddf50
    rdx = t175;

    // 0x1415477d0: add edx, edx
    rdx = t176;

    // 0x1415477d2: lea ebx, [r10 - 0x6220b0]
    rbx = t177;

    // 0x1415477df: and ebx, r13d
    rbx = t178;

    // 0x1415477e2: neg edx
    rdx = t179;

    // 0x1415477e4: add edx, r10d
    rdx = t180;

    // 0x1415477e7: add edx, 0xff9ddf50
    rdx = t181;

    // 0x1415477ed: and edx, r13d
    rdx = t182;

    // 0x1415477f0: mov rax, r10
    rax = v4550;

    // 0x1415477f3: shr rax, 0x18
    rax = t183;

    // 0x1415477f7: mov rsi, r10
    rsi = v4550;

    // 0x1415477fa: mov r11, r10
    r11 = v4550;

    // 0x1415477fd: shr rsi, 0x17
    rsi = t184;

    // 0x141547808: and esi, 0xffbccb1b
    rsi = t185;

    // 0x141547817: setb r8b
    r8 = t186;

    // 0x14154781f: seta dil
    rdi = t187;

    // 0x141547823: lea r9d, [r8 + rax - 0x219a73]
    r9 = t188;

    // 0x14154782b: mov r15, rax
    r15 = v5299;

    // 0x141547835: mov ebx, r9d
    rbx = t188;

    // 0x141547838: sub r9d, esi
    r9 = t189;

    // 0x14154783b: sub r9d, edi
    r9 = t190;

    // 0x14154783e: mov r10d, r9d
    r10 = t190;

    // 0x141547841: shl r9, 0x18
    r9 = t191;

    // 0x141547845: or rdx, r9
    rdx = t192;

    // 0x141547848: and ebx, r13d
    rbx = t193;

    // 0x14154784b: and r10d, r13d
    r10 = t194;

    // 0x141547855: mov rax, r11
    rax = v5308;

    // 0x141547858: shr rax, 0x30
    rax = t195;

    // 0x141547863: mov r9, r11
    r9 = v5308;

    // 0x141547866: shr r9, 0x2f
    r9 = t196;

    // 0x141547871: and r9d, 0x5e13
    r9 = t197;

    // 0x141547878: lea r11d, [r8 + r15]
    r11 = t198;

    // 0x141547886: sete r15b
    r15 = t199;

    // 0x14154788a: and r15d, r8d
    r15 = t200;

    // 0x141547896: setb r8b
    r8 = t201;

    // 0x14154789a: or r8d, r15d
    r8 = t202;

    // 0x1415478a3: seta r11b
    r11 = t203;

    // 0x1415478a7: add esi, edi
    rsi = t204;

    // 0x1415478a9: neg esi
    rsi = t205;

    // 0x1415478b3: sete bl
    rbx = t206;

    // 0x1415478b6: and ebx, edi
    rbx = t207;

    // 0x1415478b8: or ebx, r11d
    rbx = t208;

    // 0x1415478bb: add ebx, r9d
    rbx = t209;

    // 0x1415478be: add r8d, eax
    r8 = t210;

    // 0x1415478c1: sub r8d, ebx
    r8 = t211;

    // 0x1415478c4: add r8d, 0x2f09
    r8 = t212;

    // 0x1415478cb: shl r8, 0x30
    r8 = t213;

    // 0x1415478d9: and rdx, rax
    rdx = t214;

    // 0x1415478dc: or rdx, r8
    rdx = t215;

    // 0x1415478df: mov rax, qword ptr [rbp - 8]
    rax = v5170;

    // 0x1415478e3: mov rdi, rax
    rdi = v5675;

    // 0x1415478e6: mov rsi, r14
    rsi = v5142;

    // 0x1415478e9: or rdi, r14
    rdi = t216;

    // 0x1415478ec: or rdi, rcx
    rdi = t217;

    // 0x1415478ef: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4310;

    // 0x1415478f3: sub rcx, rdx
    rcx = t218;

    // 0x1415478f6: imul rcx, rdi
    rcx = t219;

    // 0x1415478fa: mov r8, rdi
    r8 = v5688;

    // 0x1415478fd: add rcx, rdx
    rcx = t220;

    // 0x141547904: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4323;

    // 0x14154790b: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v4364;

    // 0x141547912: sub rcx, rdx
    rcx = t221;

    // 0x141547915: mov r14, r12
    r14 = v5168;

    // 0x14154791c: or r14, qword ptr [rbp - 0x10]
    r14 = t222;

    // 0x141547920: or r14, qword ptr [rbp - 0x28]
    r14 = t223;

    // 0x141547924: or r14, rsi
    r14 = t224;

    // 0x141547927: imul r14, rcx
    r14 = t225;

    // 0x14154792b: add r14, rdx
    r14 = t226;

    // 0x14154792e: mov r15, qword ptr [rbp - 0xd8]
    r15 = v2955;

    // 0x141547938: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4338;

    // 0x14154793c: sub rdx, rcx
    rdx = t227;

    // 0x14154793f: imul rdx, rax
    rdx = t228;

    // 0x141547943: add rdx, rcx
    rdx = t229;

    // 0x14154794a: imul r8, qword ptr [rbp - 0x18]
    r8 = t230;

    // 0x14154794f: add r8, qword ptr [rbp - 0x80]
    r8 = t231;

    // 0x14154795c: mov rsi, r15
    rsi = v5784;

    // 0x141547962: mov rdx, r15
    rdx = v5784;

    // 0x141547973: mov r8, rdi
    r8 = v5871;

    // 0x141547981: add r8, r12
    r8 = v5884;

    // 0x14154798b: mov r11, r10
    r11 = v5896;

    // 0x141547992: add r11, r8
    r11 = v5888;

    // 0x141547a08: mov rdx, rcx
    rdx = v5926;

    // 0x141547ac3: mov r11, qword ptr [rbp - 0xd0]
    r11 = v4351;

    // 0x141547aca: sub r11, r9
    r11 = t232;

    // 0x141547acd: imul r11, qword ptr [rbp - 0x38]
    r11 = t233;

    // 0x141547ad2: mov rcx, qword ptr [rbp - 0x88]
    rcx = v5308;

    // 0x141547ad9: mov eax, ecx
    rax = t234;

    // 0x141547adb: and eax, 0x6f20cb
    rax = t235;

    // 0x141547ae0: add eax, eax
    rax = t236;

    // 0x141547ae2: neg eax
    rax = t237;

    // 0x141547ae4: add eax, ecx
    rax = t238;

    // 0x141547ae6: add eax, 0xffef20cb
    rax = t239;

    // 0x141547aeb: lea esi, [rcx - 0x10df35]
    rsi = t240;

    // 0x141547af1: and esi, r13d
    rsi = t241;

    // 0x141547af4: and eax, r13d
    rax = t242;

    // 0x141547af7: mov r15, qword ptr [rbp - 0xa8]
    r15 = v5310;

    // 0x141547afe: and r15d, 0xffbff431
    r15 = t243;

    // 0x141547b0d: setb dl
    rdx = t244;

    // 0x141547b14: seta cl
    rcx = t245;

    // 0x141547b17: mov rsi, qword ptr [rbp - 0x90]
    rsi = v5299;

    // 0x141547b1e: lea edi, [rdx + rsi]
    rdi = t246;

    // 0x141547b27: lea r10d, [rdi + r8]
    r10 = t247;

    // 0x141547b2b: mov esi, r10d
    rsi = t247;

    // 0x141547b2e: and esi, r13d
    rsi = t248;

    // 0x141547b31: sub r10d, r15d
    r10 = t249;

    // 0x141547b34: sub r10d, ecx
    r10 = t250;

    // 0x141547b37: and r13d, r10d
    r13 = t251;

    // 0x141547b3a: shl r10, 0x18
    r10 = t252;

    // 0x141547b3e: or rax, r10
    rax = t253;

    // 0x141547b41: mov r10, qword ptr [rbp - 0x98]
    r10 = v5471;

    // 0x141547b48: and r10d, 0x621e
    r10 = t254;

    // 0x141547b57: sete bl
    rbx = t255;

    // 0x141547b5a: and ebx, edx
    rbx = t256;

    // 0x141547b61: setb dl
    rdx = t257;

    // 0x141547b64: or edx, ebx
    rdx = t258;

    // 0x141547b6b: mov r12, qword ptr [rbp - 0x70]
    r12 = v2673;

    // 0x141547b6f: mov r13, qword ptr [rbp - 0xc0]
    r13 = v5051;

    // 0x141547b7a: mov rsi, qword ptr [rbp - 0x48]
    rsi = v5210;

    // 0x141547b83: mov rsi, qword ptr [rbp - 0x40]
    rsi = v5711;

    // 0x141547b91: mov rsi, qword ptr [rbp - 0x30]
    rsi = v5802;

    // 0x141547b9d: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5825;

    // 0x141547ba9: seta dil
    rdi = t259;

    // 0x141547bad: mov rsi, r15
    rsi = v6524;

    // 0x141547bb0: add esi, ecx
    rsi = t260;

    // 0x141547bb2: neg esi
    rsi = t261;

    // 0x141547bb4: mov r8, rsi
    r8 = v6791;

    // 0x141547bc0: sete sil
    rsi = t262;

    // 0x141547bc4: and esi, ecx
    rsi = t263;

    // 0x141547bc6: or esi, edi
    rsi = t264;

    // 0x141547bc8: or esi, r10d
    rsi = t265;

    // 0x141547bcb: add edx, dword ptr [rbp - 0xa0]
    rdx = t266;

    // 0x141547bd1: sub edx, esi
    rdx = t267;

    // 0x141547bdd: and rax, rcx
    rax = t268;

    // 0x141547be0: add edx, 0x310f
    rdx = t269;

    // 0x141547be6: shl rdx, 0x30
    rdx = t270;

    // 0x141547bea: or rax, rdx
    rax = t271;

    // 0x141547bed: sub rax, r9
    rax = t272;

    // 0x141547bf0: sub rax, r11
    rax = t273;

    // 0x141547bf3: imul rax, qword ptr [rbp - 8]
    rax = t274;

    // 0x141547bf8: add rax, r11
    rax = t275;

    // 0x141547bfb: add rax, r9
    rax = t276;

    // 0x141547c14: mov rsi, qword ptr [rbp - 0x68]
    rsi = v4297;

    // 0x141547c1b: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3961;

    // 0x141547c22: sub rax, rdx
    rax = t277;

    // 0x141547c2f: add rcx, rax
    rcx = t278;

    // 0x141547c32: mov rbx, qword ptr [rbp - 0x28]
    rbx = v5115;

    // 0x141547c36: imul rcx, rbx
    rcx = t279;

    // 0x141547c3a: mov rax, qword ptr [rbp - 0xc8]
    rax = v4950;

    // 0x141547c41: sub rax, rdx
    rax = t280;

    // 0x141547c44: sub rax, rcx
    rax = t281;

    // 0x141547c47: mov rdi, rax
    rdi = v6993;

    // 0x141547c54: add rax, rdi
    rax = t282;

    // 0x141547c57: add rdx, rsi
    rdx = t283;

    // 0x141547c5a: add rdx, rcx
    rdx = t284;

    // 0x141547c67: add rcx, rdx
    rcx = t285;

    // 0x141547c6a: mov r11, qword ptr [rbp - 0x10]
    r11 = v4932;

    // 0x141547c6e: imul rax, r11
    rax = t286;

    // 0x141547c72: add rcx, rax
    rcx = t287;

    // 0x141547c87: add rax, qword ptr [rbp - 0xe0]
    rax = t288;

    // 0x141547c8e: imul rax, qword ptr [rbp - 0x20]
    rax = t289;

    // 0x141547c93: mov r8, qword ptr [rbp - 0xf0]
    r8 = v2834;

    // 0x141547c9a: mov rdx, rsi
    rdx = v6947;

    // 0x141547cad: add rcx, rax
    rcx = t290;

    // 0x141547cc2: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3767;

    // 0x141547cc6: imul rax, rcx
    rax = v7119;

    // 0x141547cdb: imul r9, rcx
    r9 = v7129;

    // 0x141547ced: imul rdx, qword ptr [rbp - 0x50]
    rdx = t291;

    // 0x141547cf2: sub r9, rdx
    r9 = t292;

    // 0x141547cff: add rsi, r9
    rsi = t293;

    // 0x141547d02: imul rsi, rbx
    rsi = t294;

    // 0x141547d06: sub r9, rsi
    r9 = t295;

    // 0x141547d13: add rdi, r9
    rdi = t296;

    // 0x141547d16: imul rdi, qword ptr [rbp - 0x58]
    rdi = v7181;

    // 0x141547d1b: sub r9, rdi
    r9 = t297;

    // 0x141547d1e: add r9, rcx
    r9 = t298;

    // 0x141547d21: imul r9, r11
    r9 = t299;

    // 0x141547d28: add rax, rdx
    rax = t300;

    // 0x141547d2b: add rax, rsi
    rax = t301;

    // 0x141547d2e: add rax, rdi
    rax = t302;

    // 0x141547d31: add rax, r9
    rax = t303;

    // 0x141547d3e: add rcx, rax
    rcx = t304;

    // 0x141547d41: add rcx, r13
    rcx = t305;

    // 0x141547d4b: pop rbp
    rbp = v2057;

    // 0x1403e9d2b: mov rsp, r12
    rsp = v6699;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6714;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6727;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v5776;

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
    rbp = v6751;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v6764;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6919;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14000fc4a: mov rax, rcx
    rax = v7297;

    // 0x14000fc4d: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14000fc57: mov r9, rdx
    r9 = v7353;

    // 0x14000fc5a: imul r9, r8
    r9 = t306;

    // 0x14000fc5e: mov r10, r9
    r10 = v7413;

    // 0x14000fc61: shr r10, 0x20
    r10 = t307;

    // 0x14000fc65: mov rcx, r9
    rcx = v7413;

    // 0x14000fc68: shr rcx, 0x3c
    rcx = t308;

    // 0x14000fc6c: shr r10, cl
    r10 = t309;

    // 0x14000fc6f: xor r10, r9
    r10 = t310;

    // 0x14000fc72: imul r10, r8
    r10 = t311;

    // 0x14000fc76: xor r10, rdx
    r10 = t312;

    // 0x14000fc79: mov bl, byte ptr [rax + 8]
    rbx = t313;

    // 0x14000fc7c: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x14000fc8f: imul rax, r10
    rax = t314;

    // 0x14000fc9d: xor rcx, rdx
    rcx = t315;

    // 0x14000fca0: xor rcx, rax
    rcx = t316;

    // 0x14000fcad: imul rax, r10
    rax = t317;

    // 0x14000fcb8: sub rdx, rax
    rdx = t318;

    // 0x14000fcbb: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t319;
    *(uint8_t*)0x7fff001fee4e = t320;
    *(uint8_t*)0x7fff001fee4d = t321;
    *(uint8_t*)0x7fff001fee4c = t322;
    *(uint8_t*)0x7fff001fee4b = t323;
    *(uint8_t*)0x7fff001fee4a = t324;
    *(uint8_t*)0x7fff001fee49 = t325;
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
    *(uint8_t*)0x7fff001fee77 = t326;
    *(uint8_t*)0x7fff001fee76 = t327;
    *(uint8_t*)0x7fff001fee75 = t328;
    *(uint8_t*)0x7fff001fee74 = t329;
    *(uint8_t*)0x7fff001fee73 = t330;
    *(uint8_t*)0x7fff001fee72 = t331;
    *(uint8_t*)0x7fff001fee71 = t332;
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
    *(uint8_t*)0x7fff001fee97 = t333;
    *(uint8_t*)0x7fff001fee96 = t334;
    *(uint8_t*)0x7fff001fee95 = t335;
    *(uint8_t*)0x7fff001fee94 = t336;
    *(uint8_t*)0x7fff001fee93 = t337;
    *(uint8_t*)0x7fff001fee92 = t338;
    *(uint8_t*)0x7fff001fee91 = t339;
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
    *(uint8_t*)0x7fff001feecf = t340;
    *(uint8_t*)0x7fff001feece = t341;
    *(uint8_t*)0x7fff001feecd = t342;
    *(uint8_t*)0x7fff001feecc = t343;
    *(uint8_t*)0x7fff001feecb = t344;
    *(uint8_t*)0x7fff001feeca = t345;
    *(uint8_t*)0x7fff001feec9 = t346;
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
    *(uint8_t*)0x7fff001fee27 = t347;
    *(uint8_t*)0x7fff001fee26 = t348;
    *(uint8_t*)0x7fff001fee25 = t349;
    *(uint8_t*)0x7fff001fee24 = t350;
    *(uint8_t*)0x7fff001fee23 = t351;
    *(uint8_t*)0x7fff001fee22 = t352;
    *(uint8_t*)0x7fff001fee21 = t353;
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
    *(uint8_t*)0x7fff001fef2f = t354;
    *(uint8_t*)0x7fff001fef2e = t355;
    *(uint8_t*)0x7fff001fef2d = t356;
    *(uint8_t*)0x7fff001fef2c = t357;
    *(uint8_t*)0x7fff001fef2b = t358;
    *(uint8_t*)0x7fff001fef2a = t359;
    *(uint8_t*)0x7fff001fef29 = t360;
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
    *(uint8_t*)0x7fff001fef3f = t361;
    *(uint8_t*)0x7fff001fef3e = t362;
    *(uint8_t*)0x7fff001fef3d = t363;
    *(uint8_t*)0x7fff001fef3c = t364;
    *(uint8_t*)0x7fff001fef3b = t365;
    *(uint8_t*)0x7fff001fef3a = t366;
    *(uint8_t*)0x7fff001fef39 = t367;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t368;
    *(uint8_t*)0x7fff001fef46 = t369;
    *(uint8_t*)0x7fff001fef45 = t370;
    *(uint8_t*)0x7fff001fef44 = t371;
    *(uint8_t*)0x7fff001fef43 = t372;
    *(uint8_t*)0x7fff001fef42 = t373;
    *(uint8_t*)0x7fff001fef41 = t374;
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
    *(uint8_t*)0x7fff001fef67 = t375;
    *(uint8_t*)0x7fff001fef66 = t376;
    *(uint8_t*)0x7fff001fef65 = t377;
    *(uint8_t*)0x7fff001fef64 = t378;
    *(uint8_t*)0x7fff001fef63 = t379;
    *(uint8_t*)0x7fff001fef62 = t380;
    *(uint8_t*)0x7fff001fef61 = t381;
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
    *(uint8_t*)0x7fff001fef97 = t382;
    *(uint8_t*)0x7fff001fef96 = t383;
    *(uint8_t*)0x7fff001fef95 = t384;
    *(uint8_t*)0x7fff001fef94 = t385;
    *(uint8_t*)0x7fff001fef93 = t386;
    *(uint8_t*)0x7fff001fef92 = t387;
    *(uint8_t*)0x7fff001fef91 = t388;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t389;
    *(uint8_t*)0x7fff001fef9e = t390;
    *(uint8_t*)0x7fff001fef9d = t391;
    *(uint8_t*)0x7fff001fef9c = t392;
    *(uint8_t*)0x7fff001fef9b = t393;
    *(uint8_t*)0x7fff001fef9a = t394;
    *(uint8_t*)0x7fff001fef99 = t395;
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
    *(uint8_t*)0x7fff001fefb7 = t396;
    *(uint8_t*)0x7fff001fefb6 = t397;
    *(uint8_t*)0x7fff001fefb5 = t398;
    *(uint8_t*)0x7fff001fefb4 = t399;
    *(uint8_t*)0x7fff001fefb3 = t400;
    *(uint8_t*)0x7fff001fefb2 = t401;
    *(uint8_t*)0x7fff001fefb1 = t402;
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

    // 0x14041f7f5: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401f50f5: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401f5103: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1401f5118: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x141546fcf: push rbp
    *(uint8_t*)0x7fff001fee37 = t375;
    *(uint8_t*)0x7fff001fee36 = t376;
    *(uint8_t*)0x7fff001fee35 = t377;
    *(uint8_t*)0x7fff001fee34 = t378;
    *(uint8_t*)0x7fff001fee33 = t379;
    *(uint8_t*)0x7fff001fee32 = t380;
    *(uint8_t*)0x7fff001fee31 = t381;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141547001: cmp r14, rax
    *(bytes<0>*)<sym> = 0x59dfb1eb3e9cc88e;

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
    *(bytes<0>*)<sym> = 0x777be277110fdc52;

    // 0x141547036: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x777be277110fdc51;

    // 0x141547041: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v2878;

    // 0x141547076: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x374d756c28b36772;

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
    *(uint8_t*)0x7fff001fedef = t403;
    *(uint8_t*)0x7fff001fedee = t404;
    *(uint8_t*)0x7fff001feded = t405;
    *(uint8_t*)0x7fff001fedec = t406;
    *(uint8_t*)0x7fff001fedeb = t407;
    *(uint8_t*)0x7fff001fedea = t408;
    *(uint8_t*)0x7fff001fede9 = t409;
    *(uint64_t*)0x7fff001fede8 = v3389;

    // 0x14154720b: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t410;
    *(uint8_t*)0x7fff001fee1e = t411;
    *(uint8_t*)0x7fff001fee1d = t412;
    *(uint8_t*)0x7fff001fee1c = t413;
    *(uint8_t*)0x7fff001fee1b = t414;
    *(uint8_t*)0x7fff001fee1a = t415;
    *(uint8_t*)0x7fff001fee19 = t416;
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
    *(uint8_t*)0x7fff001fedd7 = 0xfc;
    *(uint8_t*)0x7fff001fedd6 = 0xfd;
    *(uint8_t*)0x7fff001fedd5 = 0xe9;
    *(uint8_t*)0x7fff001fedd4 = 0x66;
    *(uint8_t*)0x7fff001fedd3 = 0x2;
    *(uint8_t*)0x7fff001fedd2 = 0x4b;
    *(uint8_t*)0x7fff001fedd1 = 0x2e;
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
    *(bytes<0>*)<sym> = t417;

    // 0x141547398: movzx edi, dil
    *(bytes<0>*)<sym> = t418;
    *(bytes<0>*)<sym> = t419;

    // 0x1415473be: and r12d, edi
    *(bytes<0>*)<sym> = t420;

    // 0x1415473c1: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = t421;
    *(uint8_t*)0x7fff001fede6 = t422;
    *(uint8_t*)0x7fff001fede5 = t423;
    *(uint8_t*)0x7fff001fede4 = t424;
    *(uint8_t*)0x7fff001fede3 = t425;
    *(uint8_t*)0x7fff001fede2 = t426;
    *(uint8_t*)0x7fff001fede1 = t427;
    *(uint64_t*)0x7fff001fede0 = v3932;

    // 0x1415473cf: mov qword ptr [rbp - 0xe8], r15
    *(uint8_t*)0x7fff001fed4f = t428;
    *(uint8_t*)0x7fff001fed4e = t429;
    *(uint8_t*)0x7fff001fed4d = t430;
    *(uint8_t*)0x7fff001fed4c = t431;
    *(uint8_t*)0x7fff001fed4b = t432;
    *(uint8_t*)0x7fff001fed4a = t433;
    *(uint8_t*)0x7fff001fed49 = t434;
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
    *(uint8_t*)0x7fff001fedf7 = t435;
    *(uint8_t*)0x7fff001fedf6 = t436;
    *(uint8_t*)0x7fff001fedf5 = t437;
    *(uint8_t*)0x7fff001fedf4 = t438;
    *(uint8_t*)0x7fff001fedf3 = t439;
    *(uint8_t*)0x7fff001fedf2 = t440;
    *(uint8_t*)0x7fff001fedf1 = t441;
    *(uint64_t*)0x7fff001fedf0 = v4310;

    // 0x141547507: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t442;
    *(uint8_t*)0x7fff001fed7e = t443;
    *(uint8_t*)0x7fff001fed7d = t444;
    *(uint8_t*)0x7fff001fed7c = t445;
    *(uint8_t*)0x7fff001fed7b = t446;
    *(uint8_t*)0x7fff001fed7a = t447;
    *(uint8_t*)0x7fff001fed79 = t448;
    *(uint64_t*)0x7fff001fed78 = v4323;

    // 0x14154751c: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t449;
    *(uint8_t*)0x7fff001fee06 = t450;
    *(uint8_t*)0x7fff001fee05 = t451;
    *(uint8_t*)0x7fff001fee04 = t452;
    *(uint8_t*)0x7fff001fee03 = t453;
    *(uint8_t*)0x7fff001fee02 = t454;
    *(uint8_t*)0x7fff001fee01 = t455;
    *(uint64_t*)0x7fff001fee00 = v4338;

    // 0x141547527: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t456;
    *(uint8_t*)0x7fff001fed66 = t457;
    *(uint8_t*)0x7fff001fed65 = t458;
    *(uint8_t*)0x7fff001fed64 = t459;
    *(uint8_t*)0x7fff001fed63 = t460;
    *(uint8_t*)0x7fff001fed62 = t461;
    *(uint8_t*)0x7fff001fed61 = t462;
    *(uint64_t*)0x7fff001fed60 = v4351;

    // 0x141547535: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x3c;
    *(uint8_t*)0x7fff001fed86 = 0x18;
    *(uint8_t*)0x7fff001fed85 = 0x6b;
    *(uint8_t*)0x7fff001fed84 = 0x6f;
    *(uint8_t*)0x7fff001fed83 = 0xdd;
    *(uint8_t*)0x7fff001fed82 = 0x5f;
    *(uint8_t*)0x7fff001fed81 = 0x66;
    *(uint64_t*)0x7fff001fed80 = v4364;

    // 0x141547546: mov qword ptr [rcx + rdx], rbx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0xfc;
    *(uint64_t*)0x7fff001ff008 = v3089;

    // 0x141547563: cmp r12, rax
    *(bytes<0>*)<sym> = t463;

    // 0x14154758e: movzx ecx, r11b
    *(bytes<0>*)<sym> = t464;
    *(bytes<0>*)<sym> = t465;

    // 0x141547592: and edx, ecx
    *(bytes<0>*)<sym> = t466;

    // 0x141547597: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t467;
    *(uint8_t*)0x7fff001fee16 = t468;
    *(uint8_t*)0x7fff001fee15 = t469;
    *(uint8_t*)0x7fff001fee14 = t470;
    *(uint8_t*)0x7fff001fee13 = t471;
    *(uint8_t*)0x7fff001fee12 = t472;
    *(uint8_t*)0x7fff001fee11 = t473;
    *(uint64_t*)0x7fff001fee10 = v4479;

    // 0x1415475a5: mov qword ptr [rbp - 0xe0], rbx
    *(uint8_t*)0x7fff001fed57 = t474;
    *(uint8_t*)0x7fff001fed56 = t475;
    *(uint8_t*)0x7fff001fed55 = t476;
    *(uint8_t*)0x7fff001fed54 = t477;
    *(uint8_t*)0x7fff001fed53 = t478;
    *(uint8_t*)0x7fff001fed52 = t479;
    *(uint8_t*)0x7fff001fed51 = t480;
    *(uint64_t*)0x7fff001fed50 = v4510;

    // 0x1415476d3: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4856;

    // 0x14154770b: and r15d, edi
    *(bytes<0>*)<sym> = t481;

    // 0x141547718: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = t482;
    *(uint8_t*)0x7fff001fed6e = t483;
    *(uint8_t*)0x7fff001fed6d = t484;
    *(uint8_t*)0x7fff001fed6c = t485;
    *(uint8_t*)0x7fff001fed6b = t486;
    *(uint8_t*)0x7fff001fed6a = t487;
    *(uint8_t*)0x7fff001fed69 = t488;
    *(uint64_t*)0x7fff001fed68 = v4950;

    // 0x14154774c: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = t489;
    *(uint8_t*)0x7fff001fee26 = t490;
    *(uint8_t*)0x7fff001fee25 = t491;
    *(uint8_t*)0x7fff001fee24 = t492;
    *(uint8_t*)0x7fff001fee23 = t493;
    *(uint8_t*)0x7fff001fee22 = t494;
    *(uint8_t*)0x7fff001fee21 = t495;
    *(uint64_t*)0x7fff001fee20 = v4932;

    // 0x141547757: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t496;
    *(uint8_t*)0x7fff001fed76 = t497;
    *(uint8_t*)0x7fff001fed75 = t498;
    *(uint8_t*)0x7fff001fed74 = t499;
    *(uint8_t*)0x7fff001fed73 = t500;
    *(uint8_t*)0x7fff001fed72 = t501;
    *(uint8_t*)0x7fff001fed71 = t502;
    *(uint64_t*)0x7fff001fed70 = v5051;

    // 0x14154777e: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x4d;
    *(uint8_t*)0x7fff001fedb6 = 0x25;
    *(uint8_t*)0x7fff001fedb5 = 0xfa;
    *(uint8_t*)0x7fff001fedb4 = 0x1b;
    *(uint8_t*)0x7fff001fedb3 = 0x96;
    *(uint8_t*)0x7fff001fedb2 = 0xb4;
    *(uint8_t*)0x7fff001fedb1 = 0xd7;
    *(uint64_t*)0x7fff001fedb0 = v5092;

    // 0x14154778a: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t503;
    *(uint8_t*)0x7fff001fee0e = t504;
    *(uint8_t*)0x7fff001fee0d = t505;
    *(uint8_t*)0x7fff001fee0c = t506;
    *(uint8_t*)0x7fff001fee0b = t507;
    *(uint8_t*)0x7fff001fee0a = t508;
    *(uint8_t*)0x7fff001fee09 = t509;
    *(uint64_t*)0x7fff001fee08 = v5115;

    // 0x14154779b: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t510;
    *(uint8_t*)0x7fff001fedfe = t511;
    *(uint8_t*)0x7fff001fedfd = t512;
    *(uint8_t*)0x7fff001fedfc = t513;
    *(uint8_t*)0x7fff001fedfb = t514;
    *(uint8_t*)0x7fff001fedfa = t515;
    *(uint8_t*)0x7fff001fedf9 = t516;
    *(uint64_t*)0x7fff001fedf8 = v5144;

    // 0x1415477ae: mov qword ptr [rbp - 8], r15
    *(uint8_t*)0x7fff001fee2f = t517;
    *(uint8_t*)0x7fff001fee2e = t518;
    *(uint8_t*)0x7fff001fee2d = t519;
    *(uint8_t*)0x7fff001fee2c = t520;
    *(uint8_t*)0x7fff001fee2b = t521;
    *(uint8_t*)0x7fff001fee2a = t522;
    *(uint8_t*)0x7fff001fee29 = t523;
    *(uint64_t*)0x7fff001fee28 = v5170;

    // 0x1415477c3: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t524;
    *(uint8_t*)0x7fff001fedee = t525;
    *(uint8_t*)0x7fff001feded = t526;
    *(uint8_t*)0x7fff001fedec = t527;
    *(uint8_t*)0x7fff001fedeb = t528;
    *(uint8_t*)0x7fff001fedea = t529;
    *(uint8_t*)0x7fff001fede9 = t530;
    *(uint64_t*)0x7fff001fede8 = v5210;

    // 0x1415477c7: mov edx, r10d
    *(bytes<0>*)<sym> = t531;

    // 0x1415477ca: and edx, 0x1ddf50
    *(bytes<0>*)<sym> = t532;

    // 0x1415477d0: add edx, edx
    *(bytes<0>*)<sym> = t533;

    // 0x1415477d2: lea ebx, [r10 - 0x6220b0]
    *(bytes<0>*)<sym> = t534;

    // 0x1415477df: and ebx, r13d
    *(bytes<0>*)<sym> = t535;

    // 0x1415477e2: neg edx
    *(bytes<0>*)<sym> = t536;

    // 0x1415477e4: add edx, r10d
    *(bytes<0>*)<sym> = t537;

    // 0x1415477e7: add edx, 0xff9ddf50
    *(bytes<0>*)<sym> = t538;

    // 0x1415477ed: and edx, r13d
    *(bytes<0>*)<sym> = t539;

    // 0x141547801: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t540;
    *(uint8_t*)0x7fff001fed8e = t541;
    *(uint8_t*)0x7fff001fed8d = t542;
    *(uint8_t*)0x7fff001fed8c = t543;
    *(uint8_t*)0x7fff001fed8b = t544;
    *(uint8_t*)0x7fff001fed8a = t545;
    *(uint8_t*)0x7fff001fed89 = t546;
    *(uint64_t*)0x7fff001fed88 = v5310;

    // 0x141547808: and esi, 0xffbccb1b
    *(bytes<0>*)<sym> = t547;

    // 0x141547811: cmp ebx, 0x9ddf50
    *(bytes<0>*)<sym> = t548;

    // 0x14154781d: cmp edx, ebx
    *(bytes<0>*)<sym> = t549;

    // 0x141547823: lea r9d, [r8 + rax - 0x219a73]
    *(bytes<0>*)<sym> = t550;

    // 0x14154782e: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t551;
    *(uint8_t*)0x7fff001feda6 = t552;
    *(uint8_t*)0x7fff001feda5 = t553;
    *(uint8_t*)0x7fff001feda4 = t554;
    *(uint8_t*)0x7fff001feda3 = t555;
    *(uint8_t*)0x7fff001feda2 = t556;
    *(uint8_t*)0x7fff001feda1 = t557;
    *(uint64_t*)0x7fff001feda0 = v5299;

    // 0x141547838: sub r9d, esi
    *(bytes<0>*)<sym> = t558;

    // 0x14154783b: sub r9d, edi
    *(bytes<0>*)<sym> = t559;

    // 0x141547848: and ebx, r13d
    *(bytes<0>*)<sym> = t560;

    // 0x14154784b: and r10d, r13d
    *(bytes<0>*)<sym> = t561;

    // 0x14154784e: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = t562;
    *(uint8_t*)0x7fff001fedae = t563;
    *(uint8_t*)0x7fff001fedad = t564;
    *(uint8_t*)0x7fff001fedac = t565;
    *(uint8_t*)0x7fff001fedab = t566;
    *(uint8_t*)0x7fff001fedaa = t567;
    *(uint8_t*)0x7fff001feda9 = t568;
    *(uint64_t*)0x7fff001feda8 = v5308;

    // 0x14154785c: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t569;
    *(uint8_t*)0x7fff001fed96 = t570;
    *(uint8_t*)0x7fff001fed95 = t571;
    *(uint8_t*)0x7fff001fed94 = t572;
    *(uint8_t*)0x7fff001fed93 = t573;
    *(uint8_t*)0x7fff001fed92 = t574;
    *(uint8_t*)0x7fff001fed91 = t575;
    *(uint64_t*)0x7fff001fed90 = v5451;

    // 0x14154786a: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = t576;
    *(uint8_t*)0x7fff001fed9e = t577;
    *(uint8_t*)0x7fff001fed9d = t578;
    *(uint8_t*)0x7fff001fed9c = t579;
    *(uint8_t*)0x7fff001fed9b = t580;
    *(uint8_t*)0x7fff001fed9a = t581;
    *(uint8_t*)0x7fff001fed99 = t582;
    *(uint64_t*)0x7fff001fed98 = v5471;

    // 0x141547871: and r9d, 0x5e13
    *(bytes<0>*)<sym> = t583;

    // 0x141547878: lea r11d, [r8 + r15]
    *(bytes<0>*)<sym> = t584;

    // 0x14154787f: test r11d, 0xffffff
    *(bytes<0>*)<sym> = t585;

    // 0x14154788a: and r15d, r8d
    *(bytes<0>*)<sym> = t586;

    // 0x141547890: cmp ebx, 0xde658d
    *(bytes<0>*)<sym> = t587;

    // 0x14154789a: or r8d, r15d
    *(bytes<0>*)<sym> = t588;

    // 0x1415478a0: cmp r10d, ebx
    *(bytes<0>*)<sym> = t589;

    // 0x1415478a7: add esi, edi
    *(bytes<0>*)<sym> = t590;

    // 0x1415478a9: neg esi
    *(bytes<0>*)<sym> = t591;

    // 0x1415478ad: test esi, 0xffffff
    *(bytes<0>*)<sym> = t592;

    // 0x1415478b6: and ebx, edi
    *(bytes<0>*)<sym> = t593;

    // 0x1415478b8: or ebx, r11d
    *(bytes<0>*)<sym> = t594;

    // 0x1415478bb: add ebx, r9d
    *(bytes<0>*)<sym> = t595;

    // 0x1415478be: add r8d, eax
    *(bytes<0>*)<sym> = t596;

    // 0x1415478c1: sub r8d, ebx
    *(bytes<0>*)<sym> = t597;

    // 0x1415478c4: add r8d, 0x2f09
    *(bytes<0>*)<sym> = t598;

    // 0x141547900: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t599;
    *(uint8_t*)0x7fff001fedf6 = t600;
    *(uint8_t*)0x7fff001fedf5 = t601;
    *(uint8_t*)0x7fff001fedf4 = t602;
    *(uint8_t*)0x7fff001fedf3 = t603;
    *(uint8_t*)0x7fff001fedf2 = t604;
    *(uint8_t*)0x7fff001fedf1 = t605;
    *(uint64_t*)0x7fff001fedf0 = v5711;

    // 0x141547946: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t606;
    *(uint8_t*)0x7fff001fee06 = t607;
    *(uint8_t*)0x7fff001fee05 = t608;
    *(uint8_t*)0x7fff001fee04 = t609;
    *(uint8_t*)0x7fff001fee03 = t610;
    *(uint8_t*)0x7fff001fee02 = t611;
    *(uint8_t*)0x7fff001fee01 = t612;
    *(uint64_t*)0x7fff001fee00 = v5802;

    // 0x141547953: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t613;
    *(uint8_t*)0x7fff001fee1e = t614;
    *(uint8_t*)0x7fff001fee1d = t615;
    *(uint8_t*)0x7fff001fee1c = t616;
    *(uint8_t*)0x7fff001fee1b = t617;
    *(uint8_t*)0x7fff001fee1a = t618;
    *(uint8_t*)0x7fff001fee19 = t619;
    *(uint64_t*)0x7fff001fee18 = v5825;

    // 0x1415479ce: cmp eax, 0xf725e9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415479d9: cmp r9d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141547a11: cmp r12, r8
    *(bytes<0>*)<sym> = v5884;

    // 0x141547a17: cmp rcx, r8
    *(bytes<0>*)<sym> = v5926;

    // 0x141547a6a: cmp edi, 0xc93be2
    *(bytes<0>*)<sym> = 0x0;

    // 0x141547a77: test edx, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141547a89: cmp r12d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141547a91: test ecx, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141547ad9: mov eax, ecx
    *(bytes<0>*)<sym> = t620;

    // 0x141547adb: and eax, 0x6f20cb
    *(bytes<0>*)<sym> = t621;

    // 0x141547ae0: add eax, eax
    *(bytes<0>*)<sym> = t622;

    // 0x141547ae2: neg eax
    *(bytes<0>*)<sym> = t623;

    // 0x141547ae4: add eax, ecx
    *(bytes<0>*)<sym> = t624;

    // 0x141547ae6: add eax, 0xffef20cb
    *(bytes<0>*)<sym> = t625;

    // 0x141547aeb: lea esi, [rcx - 0x10df35]
    *(bytes<0>*)<sym> = t626;

    // 0x141547af1: and esi, r13d
    *(bytes<0>*)<sym> = t627;

    // 0x141547af4: and eax, r13d
    *(bytes<0>*)<sym> = t628;

    // 0x141547afe: and r15d, 0xffbff431
    *(bytes<0>*)<sym> = t629;

    // 0x141547b07: cmp esi, 0xef20cb
    *(bytes<0>*)<sym> = t630;

    // 0x141547b12: cmp eax, esi
    *(bytes<0>*)<sym> = t631;

    // 0x141547b1e: lea edi, [rdx + rsi]
    *(bytes<0>*)<sym> = t632;

    // 0x141547b27: lea r10d, [rdi + r8]
    *(bytes<0>*)<sym> = t633;

    // 0x141547b2e: and esi, r13d
    *(bytes<0>*)<sym> = t634;

    // 0x141547b31: sub r10d, r15d
    *(bytes<0>*)<sym> = t635;

    // 0x141547b34: sub r10d, ecx
    *(bytes<0>*)<sym> = t636;

    // 0x141547b37: and r13d, r10d
    *(bytes<0>*)<sym> = t637;

    // 0x141547b48: and r10d, 0x621e
    *(bytes<0>*)<sym> = t638;

    // 0x141547b51: test edi, 0xffffff
    *(bytes<0>*)<sym> = t639;

    // 0x141547b5a: and ebx, edx
    *(bytes<0>*)<sym> = t640;

    // 0x141547b5e: cmp esi, r8d
    *(bytes<0>*)<sym> = t641;

    // 0x141547b64: or edx, ebx
    *(bytes<0>*)<sym> = t642;

    // 0x141547b68: cmp r13d, esi
    *(bytes<0>*)<sym> = t643;

    // 0x141547b76: mov qword ptr [r12], r13
    *(uint8_t*)0x7fff001fee47 = t644;
    *(uint8_t*)0x7fff001fee46 = t645;
    *(uint8_t*)0x7fff001fee45 = t646;
    *(uint8_t*)0x7fff001fee44 = t647;
    *(uint8_t*)0x7fff001fee43 = t648;
    *(uint8_t*)0x7fff001fee42 = t649;
    *(uint8_t*)0x7fff001fee41 = t650;
    *(uint64_t*)0x7fff001fee40 = v6701;

    // 0x141547b7e: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t651;
    *(uint8_t*)0x7fff001fee4e = t652;
    *(uint8_t*)0x7fff001fee4d = t653;
    *(uint8_t*)0x7fff001fee4c = t654;
    *(uint8_t*)0x7fff001fee4b = t655;
    *(uint8_t*)0x7fff001fee4a = t656;
    *(uint8_t*)0x7fff001fee49 = t657;
    *(uint64_t*)0x7fff001fee48 = v6714;

    // 0x141547b87: mov qword ptr [r12 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t658;
    *(uint8_t*)0x7fff001fee76 = t659;
    *(uint8_t*)0x7fff001fee75 = t660;
    *(uint8_t*)0x7fff001fee74 = t661;
    *(uint8_t*)0x7fff001fee73 = t662;
    *(uint8_t*)0x7fff001fee72 = t663;
    *(uint8_t*)0x7fff001fee71 = t664;
    *(uint64_t*)0x7fff001fee70 = v6727;

    // 0x141547b8c: mov qword ptr [r12 + 0x50], r14
    *(uint8_t*)0x7fff001fee97 = t665;
    *(uint8_t*)0x7fff001fee96 = t666;
    *(uint8_t*)0x7fff001fee95 = t667;
    *(uint8_t*)0x7fff001fee94 = t668;
    *(uint8_t*)0x7fff001fee93 = t669;
    *(uint8_t*)0x7fff001fee92 = t670;
    *(uint8_t*)0x7fff001fee91 = t671;
    *(uint64_t*)0x7fff001fee90 = v5776;

    // 0x141547b95: mov qword ptr [r12 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t672;
    *(uint8_t*)0x7fff001fef66 = t673;
    *(uint8_t*)0x7fff001fef65 = t674;
    *(uint8_t*)0x7fff001fef64 = t675;
    *(uint8_t*)0x7fff001fef63 = t676;
    *(uint8_t*)0x7fff001fef62 = t677;
    *(uint8_t*)0x7fff001fef61 = t678;
    *(uint64_t*)0x7fff001fef60 = v6751;

    // 0x141547ba1: mov qword ptr [r12 + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t679;
    *(uint8_t*)0x7fff001fef96 = t680;
    *(uint8_t*)0x7fff001fef95 = t681;
    *(uint8_t*)0x7fff001fef94 = t682;
    *(uint8_t*)0x7fff001fef93 = t683;
    *(uint8_t*)0x7fff001fef92 = t684;
    *(uint8_t*)0x7fff001fef91 = t685;
    *(uint64_t*)0x7fff001fef90 = v6764;

    // 0x141547bb0: add esi, ecx
    *(bytes<0>*)<sym> = t686;

    // 0x141547bb2: neg esi
    *(bytes<0>*)<sym> = t687;

    // 0x141547bb9: test r8d, 0xffffff
    *(bytes<0>*)<sym> = t688;

    // 0x141547bc4: and esi, ecx
    *(bytes<0>*)<sym> = t689;

    // 0x141547bc6: or esi, edi
    *(bytes<0>*)<sym> = t690;

    // 0x141547bc8: or esi, r10d
    *(bytes<0>*)<sym> = t691;

    // 0x141547bcb: add edx, dword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = t692;

    // 0x141547bd1: sub edx, esi
    *(bytes<0>*)<sym> = t693;

    // 0x141547be0: add edx, 0x310f
    *(bytes<0>*)<sym> = t694;

    // 0x141547bfe: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t695;
    *(uint8_t*)0x7fff001fefb6 = t696;
    *(uint8_t*)0x7fff001fefb5 = t697;
    *(uint8_t*)0x7fff001fefb4 = t698;
    *(uint8_t*)0x7fff001fefb3 = t699;
    *(uint8_t*)0x7fff001fefb2 = t700;
    *(uint8_t*)0x7fff001fefb1 = t701;
    *(uint64_t*)0x7fff001fefb0 = v6919;

    // 0x141547c75: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t702;
    *(uint8_t*)0x7fff001fefde = t703;
    *(uint8_t*)0x7fff001fefdd = t704;
    *(uint8_t*)0x7fff001fefdc = t705;
    *(uint8_t*)0x7fff001fefdb = t706;
    *(uint8_t*)0x7fff001fefda = t707;
    *(uint8_t*)0x7fff001fefd9 = t708;
    *(uint64_t*)0x7fff001fefd8 = v7045;

    // 0x141547cb0: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t709;
    *(uint8_t*)0x7fff001fefe6 = t710;
    *(uint8_t*)0x7fff001fefe5 = t711;
    *(uint8_t*)0x7fff001fefe4 = t712;
    *(uint8_t*)0x7fff001fefe3 = t713;
    *(uint8_t*)0x7fff001fefe2 = t714;
    *(uint8_t*)0x7fff001fefe1 = t715;
    *(uint64_t*)0x7fff001fefe0 = v7100;

    // 0x1403e9d2e: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x9d;
    *(uint64_t*)0x7fff001fee38 = 0x1403e9d33;

    // 0x1403e9d3b: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x9d;
    *(uint64_t*)0x7fff001feff8 = 0x1403e9d3f;

    // 0x14000fc44: push rsi
    *(uint8_t*)0x7fff001feff7 = t716;
    *(uint8_t*)0x7fff001feff6 = t717;
    *(uint8_t*)0x7fff001feff5 = t718;
    *(uint8_t*)0x7fff001feff4 = t719;
    *(uint8_t*)0x7fff001feff3 = t720;
    *(uint8_t*)0x7fff001feff2 = t721;
    *(uint8_t*)0x7fff001feff1 = t722;
    *(uint64_t*)0x7fff001feff0 = v7317;

    // 0x14000fc45: push rbx
    *(uint8_t*)0x7fff001fefef = t723;
    *(uint8_t*)0x7fff001fefee = t724;
    *(uint8_t*)0x7fff001fefed = t725;
    *(uint8_t*)0x7fff001fefec = t726;
    *(uint8_t*)0x7fff001fefeb = t727;
    *(uint8_t*)0x7fff001fefea = t728;
    *(uint8_t*)0x7fff001fefe9 = t729;
    *(uint64_t*)0x7fff001fefe8 = v7347;

    // 0x14000fcbb: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0xfc;
    *(uint64_t*)0x7fff001fefb8 = 0x14000fcbd;

    // 0xabde7b18f6db2ccc: add byte ptr [rax], al
    *(uint8_t*)0x803f9e365bf9699 = t730;
    *(uint8_t*)0x803f9e365bf9699 = t730;

    // 0xabde7b18f6db2cce: add byte ptr [rax], al
    *(uint8_t*)0x803f9e365bf9699 = t731;
    *(uint8_t*)0x803f9e365bf9699 = t731;

    // 0xabde7b18f6db2cd0: add byte ptr [rax], al
    *(uint8_t*)0x803f9e365bf9699 = t732;
    *(uint8_t*)0x803f9e365bf9699 = t732;

    // 0xabde7b18f6db2cd2: add byte ptr [rax], al
    *(uint8_t*)0x803f9e365bf9699 = t733;
    *(uint8_t*)0x803f9e365bf9699 = t733;

    // 0xabde7b18f6db2cd4: add byte ptr [rax], al
    *(uint8_t*)0x803f9e365bf9699 = t734;
    *(uint8_t*)0x803f9e365bf9699 = t734;

    // 0xabde7b18f6db2cd6: add byte ptr [rax], al
    *(uint8_t*)0x803f9e365bf9699 = t735;
    *(uint8_t*)0x803f9e365bf9699 = t735;

    // 0xabde7b18f6db2cd8: add byte ptr [rax], al
    *(uint8_t*)0x803f9e365bf9699 = t736;
    *(uint8_t*)0x803f9e365bf9699 = t736;

    // 0xabde7b18f6db2cda: add byte ptr [rax], al
    *(uint8_t*)0x803f9e365bf9699 = t737;
    *(uint8_t*)0x803f9e365bf9699 = t737;

    // 0xabde7b18f6db2cdc: add byte ptr [rax], al
    *(uint8_t*)0x803f9e365bf9699 = t738;
    *(uint8_t*)0x803f9e365bf9699 = t738;

    // 0xabde7b18f6db2cde: add byte ptr [rax], al
    *(uint8_t*)0x803f9e365bf9699 = t739;
    *(uint8_t*)0x803f9e365bf9699 = t739;

    // 0xabde7b18f6db2ce0: add byte ptr [rax], al
    *(uint8_t*)0x803f9e365bf9699 = t740;
    *(uint8_t*)0x803f9e365bf9699 = t740;

    // 0xabde7b18f6db2ce2: add byte ptr [rax], al
    *(uint8_t*)0x803f9e365bf9699 = t741;
    *(uint8_t*)0x803f9e365bf9699 = t741;

    // 0xabde7b18f6db2ce4: add byte ptr [rax], al
    *(uint8_t*)0x803f9e365bf9699 = t742;
    *(uint8_t*)0x803f9e365bf9699 = t742;

    // 0xabde7b18f6db2ce6: add byte ptr [rax], al
    *(uint8_t*)0x803f9e365bf9699 = t743;
    *(uint8_t*)0x803f9e365bf9699 = t743;

    // 0xabde7b18f6db2ce8: add byte ptr [rax], al
    *(uint8_t*)0x803f9e365bf9699 = t744;
    *(uint8_t*)0x803f9e365bf9699 = t744;

    // 0xabde7b18f6db2cea: add byte ptr [rax], al
    *(uint8_t*)0x803f9e365bf9699 = t745;
    *(uint8_t*)0x803f9e365bf9699 = t745;

    // 0xabde7b18f6db2cec: add byte ptr [rax], al
    *(uint8_t*)0x803f9e365bf9699 = t746;
    *(uint8_t*)0x803f9e365bf9699 = t746;

    // 0xabde7b18f6db2cee: add byte ptr [rax], al
    *(uint8_t*)0x803f9e365bf9699 = t747;
    *(uint8_t*)0x803f9e365bf9699 = t747;

    // 0xabde7b18f6db2cf0: add byte ptr [rax], al
    *(uint8_t*)0x803f9e365bf9699 = t748;
    *(uint8_t*)0x803f9e365bf9699 = t748;

    // 0xabde7b18f6db2cf2: add byte ptr [rax], al
    *(uint8_t*)0x803f9e365bf9699 = t749;
    *(uint8_t*)0x803f9e365bf9699 = t749;

    // 0xabde7b18f6db2cf4: add byte ptr [rax], al
    *(uint8_t*)0x803f9e365bf9699 = t750;
    *(uint8_t*)0x803f9e365bf9699 = t750;

    // 0xabde7b18f6db2cf6: add byte ptr [rax], al
    *(uint8_t*)0x803f9e365bf9699 = t751;
    *(uint8_t*)0x803f9e365bf9699 = t751;

    // 0xabde7b18f6db2cf8: add byte ptr [rax], al
    *(uint8_t*)0x803f9e365bf9699 = t752;
    *(uint8_t*)0x803f9e365bf9699 = t752;

    // 0xabde7b18f6db2cfa: add byte ptr [rax], al
    *(uint8_t*)0x803f9e365bf9699 = t753;
    *(uint8_t*)0x803f9e365bf9699 = t753;

    // 0xabde7b18f6db2cfc: add byte ptr [rax], al
    *(uint8_t*)0x803f9e365bf9699 = t754;
    *(uint8_t*)0x803f9e365bf9699 = t754;

    // 0xabde7b18f6db2cfe: add byte ptr [rax], al
    *(uint8_t*)0x803f9e365bf9699 = t755;
    *(uint8_t*)0x803f9e365bf9699 = t755;

    // 0xabde7b18f6db2d00: add byte ptr [rax], al
    *(uint8_t*)0x803f9e365bf9699 = t756;
    *(uint8_t*)0x803f9e365bf9699 = t756;

    // 0xabde7b18f6db2d02: add byte ptr [rax], al
    *(uint8_t*)0x803f9e365bf9699 = t757;
    *(uint8_t*)0x803f9e365bf9699 = t757;

    // 0xabde7b18f6db2d04: add byte ptr [rax], al
    *(uint8_t*)0x803f9e365bf9699 = t758;
    *(uint8_t*)0x803f9e365bf9699 = t758;

    // 0xabde7b18f6db2d06: add byte ptr [rax], al
    *(uint8_t*)0x803f9e365bf9699 = t759;
    *(uint8_t*)0x803f9e365bf9699 = t759;

    // 0xabde7b18f6db2d08: add byte ptr [rax], al
    *(uint8_t*)0x803f9e365bf9699 = t760;
    *(uint8_t*)0x803f9e365bf9699 = t760;

    // 0xabde7b18f6db2d0a: add byte ptr [rax], al
    *(uint8_t*)0x803f9e365bf9699 = t761;
    *(uint8_t*)0x803f9e365bf9699 = t761;

    // 0xabde7b18f6db2d0c: add byte ptr [rax], al
    *(uint8_t*)0x803f9e365bf9699 = t762;
    *(uint8_t*)0x803f9e365bf9699 = t762;

    // 0xabde7b18f6db2d0e: add byte ptr [rax], al
    *(uint8_t*)0x803f9e365bf9699 = t763;
    *(uint8_t*)0x803f9e365bf9699 = t763;

    // 0xabde7b18f6db2d10: add byte ptr [rax], al
    *(uint8_t*)0x803f9e365bf9699 = t764;
    *(uint8_t*)0x803f9e365bf9699 = t764;

    // 0xabde7b18f6db2d12: add byte ptr [rax], al
    *(uint8_t*)0x803f9e365bf9699 = t765;
    *(uint8_t*)0x803f9e365bf9699 = t765;

    // 0xabde7b18f6db2d14: add byte ptr [rax], al
    *(uint8_t*)0x803f9e365bf9699 = t766;
    *(uint8_t*)0x803f9e365bf9699 = t766;

    // 0xabde7b18f6db2d16: add byte ptr [rax], al
    *(uint8_t*)0x803f9e365bf9699 = t767;
    *(uint8_t*)0x803f9e365bf9699 = t767;

    // 0xabde7b18f6db2d18: add byte ptr [rax], al
    *(uint8_t*)0x803f9e365bf9699 = t768;
    *(uint8_t*)0x803f9e365bf9699 = t768;

    // 0xabde7b18f6db2d1a: add byte ptr [rax], al
    *(uint8_t*)0x803f9e365bf9699 = t769;
    *(uint8_t*)0x803f9e365bf9699 = t769;

    // 0xabde7b18f6db2d1c: add byte ptr [rax], al
    *(uint8_t*)0x803f9e365bf9699 = t770;
    *(uint8_t*)0x803f9e365bf9699 = t770;

    // 0xabde7b18f6db2d1e: add byte ptr [rax], al
    *(uint8_t*)0x803f9e365bf9699 = t771;
    *(uint8_t*)0x803f9e365bf9699 = t771;

    // 0xabde7b18f6db2d20: add byte ptr [rax], al
    *(uint8_t*)0x803f9e365bf9699 = t772;
    *(uint8_t*)0x803f9e365bf9699 = t772;
```
