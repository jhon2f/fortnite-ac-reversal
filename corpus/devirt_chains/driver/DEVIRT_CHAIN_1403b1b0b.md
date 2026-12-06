# Devirtualized pseudocode — chain driver_1403b1b0b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403b1b0b` |
| seed | `0xef3df26dda479bf3` |
| insns_emulated | `3327` |
| expected_insns | `874` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xa7d42dd4771fddfe` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 866 |
| raw mem_writes | 5809 |
| stmts after lifting | 2037 |
| constant-only writes before fold | 892 |
| constant-only writes after fold  | 892 |
| byte-stores coalesced | 101 |
| stmts killed by DCE | 416 |
| CSE duplicate RHS avoided | 60 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 4.08 |

## Final register state (meta.final_regs)

```
   rax = 0xa7d42dd4771fcb8c
   rcx = 0x67ae08bac71d9a01
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x7fff001ff0b0
   rsp = 0x7fff001fefa8
   rip = 0xa7d42dd4771fde00
```

## CSE common sub-expressions

```
    t1 = (v2796 - v2792)
    t2 = (v3808 ^ v3806)
    t3 = (v3810 * v3806)
    t4 = (v3821 >> 0x3c)
    t5 = (v3830 >> 0x20)
    t6 = (v3832 >> (zext<64>(extract<7:0>(v3823)) & 0x3f))
    t7 = (v3848 ^ v3846)
    t8 = (v3850 * v3846)
    t9 = (v3861 >> 0x3c)
   t10 = (v3870 >> 0x20)
   t11 = (v3872 >> (zext<64>(extract<7:0>(v3863)) & 0x3f))
   t12 = (v3839 ^ v3817)
   t13 = (v3886 * v3806)
   t14 = (v3879 ^ v3857)
   t15 = (v3897 * v3846)
   t16 = (v3904 ^ v3893)
   t17 = (v3915 ^ v3908)
   t18 = (v3926 ^ v3924)
   t19 = (v3928 * v3924)
   t20 = (v3939 >> 0x3c)
   t21 = (v3948 >> 0x20)
   t22 = (v3950 >> (zext<64>(extract<7:0>(v3941)) & 0x3f))
   t23 = (v3957 ^ v3935)
   t24 = (v3964 * v3924)
   t25 = (v3971 ^ v3893)
   t26 = (v3982 ^ v3975)
   t27 = (v3993 ^ v3991)
   t28 = (v3995 * v3991)
   t29 = (v4006 >> 0x3c)
   t30 = (v4015 >> 0x20)
   t31 = (v4017 >> (zext<64>(extract<7:0>(v4008)) & 0x3f))
   t32 = (v3984 | v3917)
   t33 = (v4024 ^ v4002)
   t34 = (v4038 * v3991)
   t35 = (v4045 ^ v3893)
   t36 = (v4056 ^ v4049)
   t37 = (v4058 | v4031)
   t38 = concat(0x0, ((v4115 == 1) ? 0x1 : 0x0))
   t39 = (v4121 ^ v4119)
   t40 = (v4123 * v4119)
   t41 = (v4134 >> 0x3c)
   t42 = (v4143 >> 0x20)
   t43 = (v4145 >> (zext<64>(extract<7:0>(v4136)) & 0x3f))
   t44 = zext<?>(v4172)
   t45 = (v4152 ^ v4130)
   t46 = (v4191 * v4119)
   t47 = (v4198 ^ v3893)
   t48 = (v4202 - v4209)
   t49 = (v4225 + v4217)
   t50 = (v4227 * v4173)
   t51 = (v4235 + v4209)
   t52 = (v4249 ^ v4247)
   t53 = (v4251 * v4247)
   t54 = (v4262 >> 0x3c)
   t55 = (v4271 >> 0x20)
   t56 = (v4273 >> (zext<64>(extract<7:0>(v4264)) & 0x3f))
   t57 = (v4280 ^ v4258)
   t58 = (v4296 ^ v4294)
   t59 = (v4298 * v4294)
   t60 = (v4309 >> 0x3c)
   t61 = (v4318 >> 0x20)
   t62 = (v4320 >> (zext<64>(extract<7:0>(v4311)) & 0x3f))
   t63 = (v4287 * v4247)
   t64 = (v4327 ^ v4305)
   t65 = (v4338 * v4294)
   t66 = (v4334 ^ v4345)
   t67 = (v4358 ^ v4356)
   t68 = (v4360 * v4356)
   t69 = (v4371 >> 0x3c)
   t70 = (v4380 >> 0x20)
   t71 = (v4382 >> (zext<64>(extract<7:0>(v4373)) & 0x3f))
   t72 = (v4396 ^ v4349)
   t73 = (v4389 ^ v4367)
   t74 = (v4405 * v4356)
   t75 = (v4412 ^ v4345)
   t76 = (v4423 ^ v4416)
   t77 = (v4425 | v4398)
   t78 = (v4441 ^ v4439)
   t79 = (v4443 * v4439)
   t80 = (v4454 >> 0x3c)
   t81 = (v4463 >> 0x20)
   t82 = (v4465 >> (zext<64>(extract<7:0>(v4456)) & 0x3f))
   t83 = (v4472 ^ v4450)
   t84 = (v4479 * v4439)
   t85 = (v4486 ^ v4345)
   t86 = (v4497 ^ v4490)
   t87 = (v4530 - v4239)
   t88 = (v4499 | v4432)
   t89 = concat(0x0, ((v4562 == 1) ? 0x1 : 0x0))
   t90 = zext<?>(v4568)
   t91 = (v4591 ^ v4589)
   t92 = (v4593 * v4589)
   t93 = (v4604 >> 0x3c)
   t94 = (v4613 >> 0x20)
   t95 = (v4615 >> (zext<64>(extract<7:0>(v4606)) & 0x3f))
   t96 = (v4622 ^ v4600)
   t97 = (v4629 * v4589)
   t98 = (v4636 ^ v4345)
   t99 = (v4658 - v4239)
  t100 = (v4660 - v4553)
  t101 = (v4676 + v4668)
  t102 = (v4690 ^ v4686)
  t103 = (v4692 * v4686)
  t104 = (v4703 >> 0x3c)
  t105 = (v4712 >> 0x20)
  t106 = (v4714 >> (zext<64>(extract<7:0>(v4705)) & 0x3f))
  t107 = (v4721 ^ v4699)
  t108 = (v4737 ^ v4735)
  t109 = (v4739 * v4735)
  t110 = (v4750 >> 0x3c)
  t111 = (v4759 >> 0x20)
  t112 = (v4761 >> (zext<64>(extract<7:0>(v4752)) & 0x3f))
  t113 = (v4728 * v4686)
  t114 = (v4768 ^ v4746)
  t115 = (v4779 * v4735)
  t116 = (v4786 ^ v4775)
  t117 = (v4799 ^ v4797)
  t118 = (v4801 * v4797)
  t119 = (v4812 >> 0x3c)
  t120 = (v4821 >> 0x20)
  t121 = (v4823 >> (zext<64>(extract<7:0>(v4814)) & 0x3f))
  t122 = (v4837 ^ v4790)
  t123 = (v4830 ^ v4808)
  t124 = (v4846 * v4797)
  t125 = (v4853 ^ v4775)
  t126 = (v4864 ^ v4857)
  t127 = (v4866 | v4839)
  t128 = (v4882 ^ v4880)
  t129 = (v4884 * v4880)
  t130 = (v4895 >> 0x3c)
  t131 = (v4904 >> 0x20)
  t132 = (v4906 >> (zext<64>(extract<7:0>(v4897)) & 0x3f))
  t133 = (v4913 ^ v4891)
  t134 = (v4920 * v4880)
  t135 = (v4927 ^ v4775)
  t136 = (v4938 ^ v4931)
  t137 = (v4678 * v4576)
  t138 = (v4553 + v4947)
  t139 = (v4962 + v4239)
  t140 = (v4972 - v4964)
  t141 = (v4940 | v4873)
  t142 = concat(0x0, ((v5011 == 1) ? 0x1 : 0x0))
  t143 = (v4688 ^ v5015)
  t144 = (v5017 * v5015)
  t145 = (v5028 >> 0x3c)
  t146 = (v5037 >> 0x20)
  t147 = (v5039 >> (zext<64>(extract<7:0>(v5030)) & 0x3f))
  t148 = zext<?>(v5053)
  t149 = (v5046 ^ v5024)
  t150 = (v5061 * v5015)
  t151 = (v5068 ^ v4775)
  t152 = (v5072 - v4239)
  t153 = (v5079 - v4553)
  t154 = (v5087 - v4947)
  t155 = (v5095 - v4995)
  t156 = (v5111 + v5103)
  t157 = (v4964 + v3100)
  t158 = (v5121 + v4995)
  t159 = (v5137 + v5129)
  t160 = (v5113 * v5054)
  t161 = (v5139 + v5147)
  t162 = (v5185 - v5192)
  t163 = (v5202 + v5194)
  t164 = (v5212 + v5192)
  t165 = (v5218 - v5216)
  t166 = (v5230 * v5220)
  t167 = (v5236 - v5216)
  t168 = (v5238 - v5232)
  t169 = (v5232 + v5256)
  t170 = (v5216 + v5260)
  t171 = (v5220 - v5260)
  t172 = (v5287 - v5192)
  t173 = (v5289 + v5280)
  t174 = (v5305 + v5297)
  t175 = (v5315 - v5212)
  t176 = (v5317 - v5232)
  t177 = (v5325 - v5256)
  t178 = (v5341 * v5343)
  t179 = (v5262 + v5345)
  t180 = (v5333 - v5345)
  t181 = (v5270 - v5345)
  t182 = (v5349 + v5373)
  t183 = (v5385 - v5373)
  t184 = (v5387 * v5054)
  t185 = (v5395 + v5377)
  t186 = (v5433 - v5426)
  t187 = (v5435 + v5443)
  t188 = (v5343 | v5254)
  t189 = (v5500 | v5228)
  t190 = (v5518 * v5445)
  t191 = zext<?>(v5531)
  t192 = zext<?>(v5534)
  t193 = zext<?>(v5544)
  t194 = zext<?>(v5547)
  t195 = zext<?>(v5555)
  t196 = zext<?>(v5564)
  t197 = zext<?>(v5573)
  t198 = zext<?>(v5581)
  t199 = zext<?>(v5590)
  t200 = zext<?>(v5593)
  t201 = zext<?>(v5602)
  t202 = (v5610 >> 0x18)
  t203 = zext<?>(v5619)
  t204 = zext<?>(v5622)
  t205 = (v5630 >> 0x17)
  t206 = zext<?>(v5639)
  t207 = concat(0x0, (((~(v5656) & ~(v5660)) == 1) ? 0x1 : 0x0))
  t208 = zext<?>(v5672)
  t209 = zext<?>(v5683)
  t210 = zext<?>(v5692)
  t211 = (v5693 << 0x18)
  t212 = (v5603 | v5703)
  t213 = zext<?>(v5717)
  t214 = (v5725 >> 0x30)
  t215 = (v3177 >> 0x2f)
  t216 = zext<?>(v5741)
  t217 = zext<?>(v5749)
  t218 = zext<?>(v5764)
  t219 = concat(0x0, ((v5770 == 1) ? 0x1 : 0x0))
  t220 = zext<?>(v5774)
  t221 = concat(0x0, (((~(v5791) & ~(v5795)) == 1) ? 0x1 : 0x0))
  t222 = zext<?>(v5799)
  t223 = zext<?>(v5807)
  t224 = concat(extract<63:16>(v5727), (extract<15:0>(v5727) + zext<?>(v5817)))
  t225 = zext<?>(v5831)
  t226 = zext<?>(v5840)
  t227 = (v5841 << 0x30)
  t228 = (v5710 & v5856)
  t229 = (v5858 | v5849)
  t230 = (v5426 + v5525)
  t231 = (v5891 - v5883)
  t232 = (v5893 + v5901)
  t233 = (v5445 - v5525)
  t234 = (v5911 - v5921)
  t235 = (v5921 + v5883)
  t236 = (v5941 + v5933)
  t237 = (v5925 * v5951)
  t238 = (v5943 + v5953)
  t239 = (v5985 - v5978)
  t240 = (v5995 + v5987)
  t241 = (v6005 | v5951)
  t242 = (v6007 | v4173)
  t243 = (v6014 | v5500)
  t244 = (v6021 * v5997)
  t245 = (v6034 + v6028)
  t246 = (v6061 & v6074)
  t247 = (v6074 >> 0x21)
  t248 = zext<?>(v6153)
  t249 = (v6166 >> 0x17)
  t250 = zext<?>(v6200)
  t251 = zext<?>(v6208)
  t252 = (v6216 >> 0x18)
  t253 = zext<?>(v6243)
  t254 = concat(0x0, (((~(v6261) & ~(v6265)) == 1) ? 0x1 : 0x0))
  t255 = zext<?>(v6286)
  t256 = zext<?>(v6297)
  t257 = zext<?>(v6321)
  t258 = (v6313 << 0x18)
  t259 = (v6209 | v6329)
  t260 = (v6343 >> 0x30)
  t261 = concat(0x0, (((~(v6384) & ~(v6388)) == 1) ? 0x1 : 0x0))
  t262 = zext<?>(v6392)
  t263 = concat(0x0, ((v6413 == 1) ? 0x1 : 0x0))
  t264 = zext<?>(v6417)
  t265 = zext<?>(v6425)
  t266 = zext<?>(v6558)
  t267 = zext<?>(v6567)
  t268 = (v6336 & v6584)
  t269 = (v6576 << 0x30)
  t270 = (v6586 | v6593)
  t271 = -(v6600)
  t272 = (v6629 * v6618)
  t273 = (v6637 + v6600)
  t274 = (v6676 | v6616)
  t275 = (v6683 | v6690)
  t276 = (v6692 | v6699)
  t277 = (v6701 * v6662)
  t278 = -(v6720)
  t279 = (v6722 * v6690)
  t280 = (v5307 - v6730)
  t281 = (v6742 + v6730)
  t282 = (v6746 + v6720)
  t283 = -(v6746)
  t284 = (v6756 * v6616)
  t285 = (v6764 + v6754)
  t286 = (v6787 - v6789)
  t287 = (v6791 * v6618)
  t288 = (v6799 + v6789)
  t289 = (v6720 - v6833)
  t290 = (v6833 + v6843)
  t291 = (v6877 - v6869)
  t292 = (v6899 * v6699)
  t293 = (v6907 * v6879)
  t294 = (v6843 + v6913)
  t295 = -(v6917)
  t296 = (v6913 + v6935)
  t297 = (v6879 - v6939)
  t298 = (v6939 + v6887)
  t299 = (v6913 + v6887)
  t300 = (v6957 + v6935)
  t301 = (v6973 * v6975)
  t302 = (v6965 + v6977)
  t303 = (v6600 - v6981)
  t304 = (v6949 + v6977)
  t305 = (v7005 - v6977)
  t306 = (v6997 + v7017)
  t307 = (v7007 - v7017)
  t308 = (v7029 * v7037)
  t309 = (v7039 + v7021)
  t310 = (v7064 + v4640)
  t311 = (v6889 - v6909)
  t312 = (v7105 + v7097)
  t313 = (v7097 - v7115)
  t314 = (v7127 + v7119)
  t315 = (v7129 * v6975)
  t316 = (v7119 - v7137)
  t317 = (v7149 + v7141)
  t318 = (v7141 - v7159)
  t319 = (v7171 + v7163)
  t320 = (v7173 * v7037)
  t321 = (v7193 + v6909)
  t322 = (v7201 + v7115)
  t323 = (v7209 + v7137)
  t324 = (v7217 + v7159)
  t325 = (v7225 + v7181)
  t326 = (v7241 + v7233)
  t327 = (v7243 + v5162)
  t328 = (v7427 * v7425)
  t329 = (v7433 >> 0x20)
  t330 = (v7442 >> 0x3c)
  t331 = (v7435 >> (zext<64>(extract<7:0>(v7444)) & 0x3f))
  t332 = (v7451 ^ v7429)
  t333 = (v7458 * v7425)
  t334 = (v7465 ^ v7293)
  t335 = (v7489 * v7469)
  t336 = (v7495 ^ v7293)
  t337 = (v7497 ^ v7491)
  t338 = (v7469 * v7423)
  t339 = (v7515 - v7511)
  t340 = extract<63:56>(v2048)
  t341 = extract<55:48>(v2048)
  t342 = extract<47:40>(v2048)
  t343 = extract<39:32>(v2048)
  t344 = extract<31:24>(v2048)
  t345 = extract<23:16>(v2048)
  t346 = extract<15:8>(v2048)
  t347 = extract<63:56>(v2050)
  t348 = extract<55:48>(v2050)
  t349 = extract<47:40>(v2050)
  t350 = extract<39:32>(v2050)
  t351 = extract<31:24>(v2050)
  t352 = extract<23:16>(v2050)
  t353 = extract<15:8>(v2050)
  t354 = extract<63:56>(v2054)
  t355 = extract<55:48>(v2054)
  t356 = extract<47:40>(v2054)
  t357 = extract<39:32>(v2054)
  t358 = extract<31:24>(v2054)
  t359 = extract<23:16>(v2054)
  t360 = extract<15:8>(v2054)
  t361 = extract<63:56>(v2058)
  t362 = extract<55:48>(v2058)
  t363 = extract<47:40>(v2058)
  t364 = extract<39:32>(v2058)
  t365 = extract<31:24>(v2058)
  t366 = extract<23:16>(v2058)
  t367 = extract<15:8>(v2058)
  t368 = extract<63:56>(v2056)
  t369 = extract<55:48>(v2056)
  t370 = extract<47:40>(v2056)
  t371 = extract<39:32>(v2056)
  t372 = extract<31:24>(v2056)
  t373 = extract<23:16>(v2056)
  t374 = extract<15:8>(v2056)
  t375 = extract<63:56>(v2051)
  t376 = extract<55:48>(v2051)
  t377 = extract<47:40>(v2051)
  t378 = extract<39:32>(v2051)
  t379 = extract<31:24>(v2051)
  t380 = extract<23:16>(v2051)
  t381 = extract<15:8>(v2051)
  t382 = extract<63:56>(v2053)
  t383 = extract<55:48>(v2053)
  t384 = extract<47:40>(v2053)
  t385 = extract<39:32>(v2053)
  t386 = extract<31:24>(v2053)
  t387 = extract<23:16>(v2053)
  t388 = extract<15:8>(v2053)
  t389 = extract<63:56>(v2055)
  t390 = extract<55:48>(v2055)
  t391 = extract<47:40>(v2055)
  t392 = extract<39:32>(v2055)
  t393 = extract<31:24>(v2055)
  t394 = extract<23:16>(v2055)
  t395 = extract<15:8>(v2055)
  t396 = extract<63:56>(v2057)
  t397 = extract<55:48>(v2057)
  t398 = extract<47:40>(v2057)
  t399 = extract<39:32>(v2057)
  t400 = extract<31:24>(v2057)
  t401 = extract<23:16>(v2057)
  t402 = extract<15:8>(v2057)
  t403 = extract<63:56>(v2403)
  t404 = extract<55:48>(v2403)
  t405 = extract<47:40>(v2403)
  t406 = extract<39:32>(v2403)
  t407 = extract<31:24>(v2403)
  t408 = extract<23:16>(v2403)
  t409 = extract<15:8>(v2403)
  t410 = extract<63:56>(v2059)
  t411 = extract<55:48>(v2059)
  t412 = extract<47:40>(v2059)
  t413 = extract<39:32>(v2059)
  t414 = extract<31:24>(v2059)
  t415 = extract<23:16>(v2059)
  t416 = extract<15:8>(v2059)
  t417 = extract<63:56>(v2049)
  t418 = extract<55:48>(v2049)
  t419 = extract<47:40>(v2049)
  t420 = extract<39:32>(v2049)
  t421 = extract<31:24>(v2049)
  t422 = extract<23:16>(v2049)
  t423 = extract<15:8>(v2049)
  t424 = extract<63:56>(v2792)
  t425 = extract<55:48>(v2792)
  t426 = extract<47:40>(v2792)
  t427 = extract<39:32>(v2792)
  t428 = extract<31:24>(v2792)
  t429 = extract<23:16>(v2792)
  t430 = extract<15:8>(v2792)
  t431 = extract<63:56>(v3136)
  t432 = extract<55:48>(v3136)
  t433 = extract<47:40>(v3136)
  t434 = extract<39:32>(v3136)
  t435 = extract<31:24>(v3136)
  t436 = extract<23:16>(v3136)
  t437 = extract<15:8>(v3136)
  t438 = extract<63:56>(v3149)
  t439 = extract<55:48>(v3149)
  t440 = extract<47:40>(v3149)
  t441 = extract<39:32>(v3149)
  t442 = extract<31:24>(v3149)
  t443 = extract<23:16>(v3149)
  t444 = extract<15:8>(v3149)
  t445 = extract<63:56>(v3164)
  t446 = extract<55:48>(v3164)
  t447 = extract<47:40>(v3164)
  t448 = extract<39:32>(v3164)
  t449 = extract<31:24>(v3164)
  t450 = extract<23:16>(v3164)
  t451 = extract<15:8>(v3164)
  t452 = extract<63:56>(v3181)
  t453 = extract<55:48>(v3181)
  t454 = extract<47:40>(v3181)
  t455 = extract<39:32>(v3181)
  t456 = extract<31:24>(v3181)
  t457 = extract<23:16>(v3181)
  t458 = extract<15:8>(v3181)
  t459 = extract<63:56>(v3207)
  t460 = extract<55:48>(v3207)
  t461 = extract<47:40>(v3207)
  t462 = extract<39:32>(v3207)
  t463 = extract<31:24>(v3207)
  t464 = extract<23:16>(v3207)
  t465 = extract<15:8>(v3207)
  t466 = extract<63:56>(v3220)
  t467 = extract<55:48>(v3220)
  t468 = extract<47:40>(v3220)
  t469 = extract<39:32>(v3220)
  t470 = extract<31:24>(v3220)
  t471 = extract<23:16>(v3220)
  t472 = extract<15:8>(v3220)
  t473 = extract<63:56>(v3233)
  t474 = extract<55:48>(v3233)
  t475 = extract<47:40>(v3233)
  t476 = extract<39:32>(v3233)
  t477 = extract<31:24>(v3233)
  t478 = extract<23:16>(v3233)
  t479 = extract<15:8>(v3233)
  t480 = extract<63:56>(v3246)
  t481 = extract<55:48>(v3246)
  t482 = extract<47:40>(v3246)
  t483 = extract<39:32>(v3246)
  t484 = extract<31:24>(v3246)
  t485 = extract<23:16>(v3246)
  t486 = extract<15:8>(v3246)
  t487 = (extract<31:0>(v4117) & 0x1)
  t488 = extract<63:56>(v4173)
  t489 = extract<55:48>(v4173)
  t490 = extract<47:40>(v4173)
  t491 = extract<39:32>(v4173)
  t492 = extract<31:24>(v4172)
  t493 = extract<23:16>(v4172)
  t494 = extract<15:8>(v4172)
  t495 = (extract<31:0>(v4566) & 0x1)
  t496 = extract<63:56>(v4569)
  t497 = extract<55:48>(v4569)
  t498 = extract<47:40>(v4569)
  t499 = extract<39:32>(v4569)
  t500 = extract<31:24>(v4568)
  t501 = extract<23:16>(v4568)
  t502 = extract<15:8>(v4568)
  t503 = extract<63:56>(v4640)
  t504 = extract<55:48>(v4640)
  t505 = extract<47:40>(v4640)
  t506 = extract<39:32>(v4640)
  t507 = extract<31:24>(v4640)
  t508 = extract<23:16>(v4640)
  t509 = extract<15:8>(v4640)
  t510 = (extract<31:0>(v5013) & 0x1)
  t511 = extract<63:56>(v5054)
  t512 = extract<55:48>(v5054)
  t513 = extract<47:40>(v5054)
  t514 = extract<39:32>(v5054)
  t515 = extract<31:24>(v5053)
  t516 = extract<23:16>(v5053)
  t517 = extract<15:8>(v5053)
  t518 = extract<63:56>(v5162)
  t519 = extract<55:48>(v5162)
  t520 = extract<47:40>(v5162)
  t521 = extract<39:32>(v5162)
  t522 = extract<31:24>(v5162)
  t523 = extract<23:16>(v5162)
  t524 = extract<15:8>(v5162)
  t525 = extract<63:56>(v5399)
  t526 = extract<55:48>(v5399)
  t527 = extract<47:40>(v5399)
  t528 = extract<39:32>(v5399)
  t529 = extract<31:24>(v5399)
  t530 = extract<23:16>(v5399)
  t531 = extract<15:8>(v5399)
  t532 = extract<63:56>(v5473)
  t533 = extract<55:48>(v5473)
  t534 = extract<47:40>(v5473)
  t535 = extract<39:32>(v5473)
  t536 = extract<31:24>(v5473)
  t537 = extract<23:16>(v5473)
  t538 = extract<15:8>(v5473)
  t539 = extract<63:56>(v5500)
  t540 = extract<55:48>(v5500)
  t541 = extract<47:40>(v5500)
  t542 = extract<39:32>(v5500)
  t543 = extract<31:24>(v5500)
  t544 = extract<23:16>(v5500)
  t545 = extract<15:8>(v5500)
  t546 = extract<31:0>(v3177)
  t547 = (v5531 & 0xffffff)
  t548 = (v5544 & 0x4f705)
  t549 = (v5547 + v5547)
  t550 = (0x4f705 + extract<31:0>(v3177))
  t551 = (v5564 & 0xffffff)
  t552 = -(v5555)
  t553 = extract<31:0>((v5582 + v3177))
  t554 = (v5590 + 0x4f705)
  t555 = (v5593 & 0xffffff)
  t556 = extract<31:0>(v5612)
  t557 = (v5619 & 0xffffff)
  t558 = (extract<31:0>(v5632) & 0x32c042)
  t559 = (v5602 - v5573)
  t560 = (v5573 - v5534)
  t561 = ((extract<31:0>(v5612) + 0x196021) + zext<?>(v5666))
  t562 = (v5672 - v5639)
  t563 = (v5683 - extract<31:0>(v5662))
  t564 = (v5692 & 0xffffff)
  t565 = (extract<31:0>(v5734) & 0x32e6)
  t566 = (v5672 & 0xffffff)
  t567 = (v5639 | extract<31:0>(v5662))
  t568 = (extract<31:0>(v5772) & extract<31:0>(v5662))
  t569 = (v5717 - v5749)
  t570 = (extract<31:0>(v5797) | v5774)
  t571 = (v5799 | v5741)
  t572 = (v5749 - v5622)
  t573 = (extract<31:0>(v5823) - v5807)
  t574 = (v5831 + 0x1973)
  t575 = extract<63:56>(v5865)
  t576 = extract<55:48>(v5865)
  t577 = extract<47:40>(v5865)
  t578 = extract<39:32>(v5865)
  t579 = extract<31:24>(v5865)
  t580 = extract<23:16>(v5865)
  t581 = extract<15:8>(v5865)
  t582 = extract<63:56>(v5957)
  t583 = extract<55:48>(v5957)
  t584 = extract<47:40>(v5957)
  t585 = extract<39:32>(v5957)
  t586 = extract<31:24>(v5957)
  t587 = extract<23:16>(v5957)
  t588 = extract<15:8>(v5957)
  t589 = extract<63:56>(v6042)
  t590 = extract<55:48>(v6042)
  t591 = extract<47:40>(v6042)
  t592 = extract<39:32>(v6042)
  t593 = extract<31:24>(v6042)
  t594 = extract<23:16>(v6042)
  t595 = extract<15:8>(v6042)
  t596 = extract<31:0>(v6136)
  t597 = (v6153 & 0xffffff)
  t598 = extract<31:0>(v6218)
  t599 = -(v6200)
  t600 = (v6243 + extract<31:0>(v6267))
  t601 = (v6286 & 0xffffff)
  t602 = (0xffffff & v6286)
  t603 = -(v6297)
  t604 = (extract<31:0>(v6218) + extract<31:0>(v6267))
  t605 = (v6392 & 0xffffff)
  t606 = (extract<31:0>(v6415) & extract<31:0>(v6267))
  t607 = (v6417 | extract<31:0>(v6390))
  t608 = extract<63:56>(v6450)
  t609 = extract<55:48>(v6450)
  t610 = extract<47:40>(v6450)
  t611 = extract<39:32>(v6450)
  t612 = extract<31:24>(v6450)
  t613 = extract<23:16>(v6450)
  t614 = extract<15:8>(v6450)
  t615 = extract<63:56>(v6463)
  t616 = extract<55:48>(v6463)
  t617 = extract<47:40>(v6463)
  t618 = extract<39:32>(v6463)
  t619 = extract<31:24>(v6463)
  t620 = extract<23:16>(v6463)
  t621 = extract<15:8>(v6463)
  t622 = extract<63:56>(v6476)
  t623 = extract<55:48>(v6476)
  t624 = extract<47:40>(v6476)
  t625 = extract<39:32>(v6476)
  t626 = extract<31:24>(v6476)
  t627 = extract<23:16>(v6476)
  t628 = extract<15:8>(v6476)
  t629 = extract<63:56>(v6489)
  t630 = extract<55:48>(v6489)
  t631 = extract<47:40>(v6489)
  t632 = extract<39:32>(v6489)
  t633 = extract<31:24>(v6489)
  t634 = extract<23:16>(v6489)
  t635 = extract<15:8>(v6489)
  t636 = extract<31:0>(v6345)
  t637 = (v6558 + v6425)
  t638 = extract<63:56>(v6641)
  t639 = extract<55:48>(v6641)
  t640 = extract<47:40>(v6641)
  t641 = extract<39:32>(v6641)
  t642 = extract<31:24>(v6641)
  t643 = extract<23:16>(v6641)
  t644 = extract<15:8>(v6641)
  t645 = extract<63:56>(v6768)
  t646 = extract<55:48>(v6768)
  t647 = extract<47:40>(v6768)
  t648 = extract<39:32>(v6768)
  t649 = extract<31:24>(v6768)
  t650 = extract<23:16>(v6768)
  t651 = extract<15:8>(v6768)
  t652 = extract<63:56>(v6803)
  t653 = extract<55:48>(v6803)
  t654 = extract<47:40>(v6803)
  t655 = extract<39:32>(v6803)
  t656 = extract<31:24>(v6803)
  t657 = extract<23:16>(v6803)
  t658 = extract<15:8>(v6803)
  t659 = extract<63:56>(v6712)
  t660 = extract<55:48>(v6712)
  t661 = extract<47:40>(v6712)
  t662 = extract<39:32>(v6712)
  t663 = extract<31:24>(v6712)
  t664 = extract<23:16>(v6712)
  t665 = extract<15:8>(v6712)
  t666 = extract<63:56>(v7043)
  t667 = extract<55:48>(v7043)
  t668 = extract<47:40>(v7043)
  t669 = extract<39:32>(v7043)
  t670 = extract<31:24>(v7043)
  t671 = extract<23:16>(v7043)
  t672 = extract<15:8>(v7043)
  t673 = extract<63:56>(v7072)
  t674 = extract<55:48>(v7072)
  t675 = extract<47:40>(v7072)
  t676 = extract<39:32>(v7072)
  t677 = extract<31:24>(v7072)
  t678 = extract<23:16>(v7072)
  t679 = extract<15:8>(v7072)
  t680 = extract<63:56>(v7299)
  t681 = extract<55:48>(v7299)
  t682 = extract<47:40>(v7299)
  t683 = extract<39:32>(v7299)
  t684 = extract<31:24>(v7299)
  t685 = extract<23:16>(v7299)
  t686 = extract<15:8>(v7299)
  t687 = extract<63:56>(v7307)
  t688 = extract<55:48>(v7307)
  t689 = extract<47:40>(v7307)
  t690 = extract<39:32>(v7307)
  t691 = extract<31:24>(v7307)
  t692 = extract<23:16>(v7307)
  t693 = extract<15:8>(v7307)
  t694 = extract<63:56>(v7339)
  t695 = extract<55:48>(v7339)
  t696 = extract<47:40>(v7339)
  t697 = extract<39:32>(v7339)
  t698 = extract<31:24>(v7339)
  t699 = extract<23:16>(v7339)
  t700 = extract<15:8>(v7339)
  t701 = extract<63:56>(v7337)
  t702 = extract<55:48>(v7337)
  t703 = extract<47:40>(v7337)
  t704 = extract<39:32>(v7337)
  t705 = extract<31:24>(v7337)
  t706 = extract<23:16>(v7337)
  t707 = extract<15:8>(v7337)
  t708 = extract<63:56>(v7343)
  t709 = extract<55:48>(v7343)
  t710 = extract<47:40>(v7343)
  t711 = extract<39:32>(v7343)
  t712 = extract<31:24>(v7343)
  t713 = extract<23:16>(v7343)
  t714 = extract<15:8>(v7343)
  t715 = extract<7:0>(v7517)
  t716 = (0x2 * extract<7:0>(v7517))
  t717 = (0x3 * extract<7:0>(v7517))
  t718 = (0x4 * extract<7:0>(v7517))
  t719 = (0x5 * extract<7:0>(v7517))
  t720 = (0x6 * extract<7:0>(v7517))
  t721 = (0x7 * extract<7:0>(v7517))
  t722 = (0x8 * extract<7:0>(v7517))
  t723 = (0x9 * extract<7:0>(v7517))
  t724 = (0xa * extract<7:0>(v7517))
  t725 = (0xb * extract<7:0>(v7517))
  t726 = (0xc * extract<7:0>(v7517))
  t727 = (0xd * extract<7:0>(v7517))
  t728 = (0xe * extract<7:0>(v7517))
  t729 = (0xf * extract<7:0>(v7517))
  t730 = (0x10 * extract<7:0>(v7517))
  t731 = (0x11 * extract<7:0>(v7517))
  t732 = (0x12 * extract<7:0>(v7517))
  t733 = (0x13 * extract<7:0>(v7517))
  t734 = (0x14 * extract<7:0>(v7517))
  t735 = (0x15 * extract<7:0>(v7517))
  t736 = (0x16 * extract<7:0>(v7517))
  t737 = (0x17 * extract<7:0>(v7517))
  t738 = (0x18 * extract<7:0>(v7517))
  t739 = (0x19 * extract<7:0>(v7517))
  t740 = (0x1a * extract<7:0>(v7517))
  t741 = (0x1b * extract<7:0>(v7517))
  t742 = (0x1c * extract<7:0>(v7517))
  t743 = (0x1d * extract<7:0>(v7517))
  t744 = (0x1e * extract<7:0>(v7517))
  t745 = (0x1f * extract<7:0>(v7517))
  t746 = (0x20 * extract<7:0>(v7517))
  t747 = (0x21 * extract<7:0>(v7517))
  t748 = (0x22 * extract<7:0>(v7517))
  t749 = (0x23 * extract<7:0>(v7517))
  t750 = (0x24 * extract<7:0>(v7517))
  t751 = (0x25 * extract<7:0>(v7517))
  t752 = (0x26 * extract<7:0>(v7517))
  t753 = (0x27 * extract<7:0>(v7517))
  t754 = (0x28 * extract<7:0>(v7517))
  t755 = (0x29 * extract<7:0>(v7517))
  t756 = (0x2a * extract<7:0>(v7517))
  t757 = (0x2b * extract<7:0>(v7517))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140079a6a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140595e87: mov rbp, rsp
    rbp = v2770;

    // 0x140595e91: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x140595e99: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x140595ea8: sub rdx, rax
    rdx = t1;

    // 0x140595ec2: mov r8, rdi
    r8 = v2834;

    // 0x140595ef1: or rcx, r8
    rcx = v2836;

    // 0x140595ef4: imul rcx, rdx
    rcx = v2798;

    // 0x140595f22: imul r10, rdi
    r10 = v2921;

    // 0x140595f46: imul rdx, r8
    rdx = v2960;

    // 0x140595f4a: mov r15, r8
    r15 = v2836;

    // 0x140595f80: mov rbx, r8
    rbx = v3032;

    // 0x140595fa3: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x140595fb5: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x140595fbd: imul r8, rbx
    r8 = v3063;

    // 0x140595fc8: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x140595fd1: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x140595fdf: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x140595fe8: mov r13, qword ptr [r12 + 0x88]
    r13 = v2058;

    // 0x140595ff0: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x140595ff8: mov r8, qword ptr [r12 + 0xe8]
    r8 = v2051;

    // 0x140596007: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x140596013: mov r8, qword ptr [r12 + 0xf8]
    r8 = v2053;

    // 0x14059601f: mov r8, qword ptr [r12 + 0x100]
    r8 = v2055;

    // 0x14059602e: mov r8, qword ptr [r12 + 0x158]
    r8 = v2059;

    // 0x14059603d: mov r8, qword ptr [r12 + 0x170]
    r8 = v2049;

    // 0x140596077: imul rcx, rdi
    rcx = v3299;

    // 0x14059609b: imul r9, r15
    r9 = v3338;

    // 0x1405960ac: mov rsi, r11
    rsi = v2794;

    // 0x1405960d5: imul r11, rbx
    r11 = v3379;

    // 0x1405960e6: mov rdx, r14
    rdx = v3162;

    // 0x1405960f0: mov rcx, r14
    rcx = v3436;

    // 0x1405960f7: mov r11, r14
    r11 = v3436;

    // 0x1405960fe: shr r11, cl
    r11 = v3451;

    // 0x140596112: mov r12, rdx
    r12 = v3427;

    // 0x14059611c: mov rcx, r12
    rcx = v3487;

    // 0x140596123: mov r9, r12
    r9 = v3487;

    // 0x140596155: mov rbx, rdx
    rbx = v3427;

    // 0x14059615f: mov rcx, rbx
    rcx = v3566;

    // 0x140596166: mov r15, rbx
    r15 = v3566;

    // 0x140596191: mov r15, rdx
    r15 = v3427;

    // 0x1405961a2: mov rcx, r15
    rcx = v3644;

    // 0x1405961a9: mov r12, r15
    r12 = v3644;

    // 0x1405961dc: mov r15, rdx
    r15 = v3427;

    // 0x1405961e6: mov rcx, r15
    rcx = v3727;

    // 0x1405961ed: mov r12, r15
    r12 = v3727;

    // 0x1405961f4: shr r12, cl
    r12 = v3742;

    // 0x140596229: mov rbx, r13
    rbx = v3177;

    // 0x14059622c: xor rbx, r11
    rbx = t2;

    // 0x14059622f: imul rbx, r11
    rbx = t3;

    // 0x140596233: mov rcx, rbx
    rcx = v3817;

    // 0x140596236: shr rcx, 0x3c
    rcx = t4;

    // 0x14059623a: mov r9, rbx
    r9 = v3817;

    // 0x14059623d: shr r9, 0x20
    r9 = t5;

    // 0x140596241: shr r9, cl
    r9 = t6;

    // 0x14059624e: mov rdx, r13
    rdx = v3177;

    // 0x140596251: xor rdx, r15
    rdx = t7;

    // 0x140596254: imul rdx, r15
    rdx = t8;

    // 0x140596258: mov rcx, rdx
    rcx = v3857;

    // 0x14059625b: shr rcx, 0x3c
    rcx = t9;

    // 0x14059625f: mov r12, rdx
    r12 = v3857;

    // 0x140596262: shr r12, 0x20
    r12 = t10;

    // 0x140596266: shr r12, cl
    r12 = t11;

    // 0x140596269: xor r9, rbx
    r9 = t12;

    // 0x14059626c: imul r9, r11
    r9 = t13;

    // 0x140596270: xor r12, rdx
    r12 = t14;

    // 0x140596273: imul r12, r15
    r12 = t15;

    // 0x140596277: xor r12, r9
    r12 = t16;

    // 0x140596284: xor r11, r12
    r11 = t17;

    // 0x140596291: mov rbx, r13
    rbx = v3177;

    // 0x140596294: xor rbx, rdx
    rbx = t18;

    // 0x140596297: imul rbx, rdx
    rbx = t19;

    // 0x14059629b: mov rcx, rbx
    rcx = v3935;

    // 0x14059629e: shr rcx, 0x3c
    rcx = t20;

    // 0x1405962a2: mov r15, rbx
    r15 = v3935;

    // 0x1405962a5: shr r15, 0x20
    r15 = t21;

    // 0x1405962a9: shr r15, cl
    r15 = t22;

    // 0x1405962ac: xor r15, rbx
    r15 = t23;

    // 0x1405962af: imul r15, rdx
    r15 = t24;

    // 0x1405962b3: xor r15, r9
    r15 = t25;

    // 0x1405962c0: xor rbx, r15
    rbx = t26;

    // 0x1405962cd: mov r15, r13
    r15 = v3177;

    // 0x1405962d0: xor r15, rdx
    r15 = t27;

    // 0x1405962d3: imul r15, rdx
    r15 = t28;

    // 0x1405962d7: mov rcx, r15
    rcx = v4002;

    // 0x1405962da: shr rcx, 0x3c
    rcx = t29;

    // 0x1405962de: mov r12, r15
    r12 = v4002;

    // 0x1405962e1: shr r12, 0x20
    r12 = t30;

    // 0x1405962e5: shr r12, cl
    r12 = t31;

    // 0x1405962e8: or rbx, r11
    rbx = t32;

    // 0x1405962eb: xor r12, r15
    r12 = t33;

    // 0x1405962ee: imul r12, rdx
    r12 = t34;

    // 0x1405962f2: xor r12, r9
    r12 = t35;

    // 0x1405962ff: xor rcx, r12
    rcx = t36;

    // 0x140596318: sub r11, r14
    r11 = v4089;

    // 0x14059631b: imul r11, rax
    r11 = v4091;

    // 0x140596321: or rcx, rbx
    rcx = t37;

    // 0x140596324: sete al
    rax = t38;

    // 0x140596331: mov rbx, r13
    rbx = v3177;

    // 0x140596334: xor rbx, rdx
    rbx = t39;

    // 0x140596337: imul rbx, rdx
    rbx = t40;

    // 0x14059633b: mov rcx, rbx
    rcx = v4130;

    // 0x14059633e: shr rcx, 0x3c
    rcx = t41;

    // 0x140596342: mov r15, rbx
    r15 = v4130;

    // 0x140596345: shr r15, 0x20
    r15 = t42;

    // 0x140596349: shr r15, cl
    r15 = t43;

    // 0x14059635a: and eax, edi
    rax = t44;

    // 0x140596360: xor r15, rbx
    r15 = t45;

    // 0x140596363: imul r15, rdx
    r15 = t46;

    // 0x140596367: xor r15, r9
    r15 = t47;

    // 0x14059636a: add r11, r14
    r11 = v4099;

    // 0x14059636d: sub r15, r11
    r15 = t48;

    // 0x14059637a: add r12, r15
    r12 = t49;

    // 0x14059637d: imul r12, rax
    r12 = t50;

    // 0x140596381: add r12, r11
    r12 = t51;

    // 0x14059638e: mov rdx, r13
    rdx = v3177;

    // 0x140596391: xor rdx, r9
    rdx = t52;

    // 0x140596394: imul rdx, r9
    rdx = t53;

    // 0x140596398: mov rcx, rdx
    rcx = v4258;

    // 0x14059639b: shr rcx, 0x3c
    rcx = t54;

    // 0x14059639f: mov r8, rdx
    r8 = v4258;

    // 0x1405963a2: shr r8, 0x20
    r8 = t55;

    // 0x1405963a6: shr r8, cl
    r8 = t56;

    // 0x1405963a9: xor r8, rdx
    r8 = t57;

    // 0x1405963b6: mov r11, r13
    r11 = v3177;

    // 0x1405963b9: xor r11, rdx
    r11 = t58;

    // 0x1405963bc: imul r11, rdx
    r11 = t59;

    // 0x1405963c0: mov rcx, r11
    rcx = v4305;

    // 0x1405963c3: shr rcx, 0x3c
    rcx = t60;

    // 0x1405963c7: mov rdi, r11
    rdi = v4305;

    // 0x1405963ca: shr rdi, 0x20
    rdi = t61;

    // 0x1405963ce: shr rdi, cl
    rdi = t62;

    // 0x1405963d1: imul r8, r9
    r8 = t63;

    // 0x1405963d5: xor rdi, r11
    rdi = t64;

    // 0x1405963d8: imul rdi, rdx
    rdi = t65;

    // 0x1405963dc: xor r8, rdi
    r8 = t66;

    // 0x1405963e9: mov r9, r13
    r9 = v3177;

    // 0x1405963ec: xor r9, rdx
    r9 = t67;

    // 0x1405963ef: imul r9, rdx
    r9 = t68;

    // 0x1405963f3: mov rcx, r9
    rcx = v4367;

    // 0x1405963f6: shr rcx, 0x3c
    rcx = t69;

    // 0x1405963fa: mov r11, r9
    r11 = v4367;

    // 0x1405963fd: shr r11, 0x20
    r11 = t70;

    // 0x140596401: shr r11, cl
    r11 = t71;

    // 0x14059640e: xor rcx, r8
    rcx = t72;

    // 0x140596411: xor r11, r9
    r11 = t73;

    // 0x140596414: imul r11, rdx
    r11 = t74;

    // 0x140596418: xor r11, rdi
    r11 = t75;

    // 0x140596425: xor r8, r11
    r8 = t76;

    // 0x140596428: or r8, rcx
    r8 = t77;

    // 0x140596435: mov r9, r13
    r9 = v3177;

    // 0x140596438: xor r9, rdx
    r9 = t78;

    // 0x14059643b: imul r9, rdx
    r9 = t79;

    // 0x14059643f: mov rcx, r9
    rcx = v4450;

    // 0x140596442: shr rcx, 0x3c
    rcx = t80;

    // 0x140596446: mov r11, r9
    r11 = v4450;

    // 0x140596449: shr r11, 0x20
    r11 = t81;

    // 0x14059644d: shr r11, cl
    r11 = t82;

    // 0x140596450: xor r11, r9
    r11 = t83;

    // 0x140596453: imul r11, rdx
    r11 = t84;

    // 0x140596457: xor r11, rdi
    r11 = t85;

    // 0x140596464: xor rcx, r11
    rcx = t86;

    // 0x140596467: mov r9, qword ptr [rbp - 8]
    r9 = v2836;

    // 0x140596471: mov r15, rsi
    r15 = v3359;

    // 0x140596482: sub r14, r12
    r14 = t87;

    // 0x14059648c: imul r14, rax
    r14 = v4532;

    // 0x140596490: or rcx, r8
    rcx = t88;

    // 0x140596498: sete al
    rax = t89;

    // 0x14059649b: and eax, r9d
    rax = t90;

    // 0x14059649e: mov rsi, rax
    rsi = v4569;

    // 0x1405964af: mov rdx, r13
    rdx = v3177;

    // 0x1405964b2: xor rdx, rax
    rdx = t91;

    // 0x1405964b5: imul rdx, rax
    rdx = t92;

    // 0x1405964b9: mov rcx, rdx
    rcx = v4600;

    // 0x1405964bc: shr rcx, 0x3c
    rcx = t93;

    // 0x1405964c0: mov r8, rdx
    r8 = v4600;

    // 0x1405964c3: shr r8, 0x20
    r8 = t94;

    // 0x1405964c7: shr r8, cl
    r8 = t95;

    // 0x1405964ca: xor r8, rdx
    r8 = t96;

    // 0x1405964cd: imul r8, rax
    r8 = t97;

    // 0x1405964d1: xor r8, rdi
    r8 = t98;

    // 0x1405964db: mov rcx, r8
    rcx = v4640;

    // 0x1405964de: sub rcx, r12
    rcx = t99;

    // 0x1405964e1: sub rcx, r14
    rcx = t100;

    // 0x1405964ee: add r10, rcx
    r10 = t101;

    // 0x1405964fb: mov rax, qword ptr [rbp - 0x20]
    rax = v3164;

    // 0x1405964ff: mov rdx, rax
    rdx = v4688;

    // 0x140596502: xor rdx, r8
    rdx = t102;

    // 0x140596505: imul rdx, r8
    rdx = t103;

    // 0x140596509: mov rcx, rdx
    rcx = v4699;

    // 0x14059650c: shr rcx, 0x3c
    rcx = t104;

    // 0x140596510: mov rdi, rdx
    rdi = v4699;

    // 0x140596513: shr rdi, 0x20
    rdi = t105;

    // 0x140596517: shr rdi, cl
    rdi = t106;

    // 0x14059651a: xor rdi, rdx
    rdi = t107;

    // 0x140596527: mov r11, rax
    r11 = v4688;

    // 0x14059652a: xor r11, rdx
    r11 = t108;

    // 0x14059652d: imul r11, rdx
    r11 = t109;

    // 0x140596531: mov rcx, r11
    rcx = v4746;

    // 0x140596534: shr rcx, 0x3c
    rcx = t110;

    // 0x140596538: mov r9, r11
    r9 = v4746;

    // 0x14059653b: shr r9, 0x20
    r9 = t111;

    // 0x14059653f: shr r9, cl
    r9 = t112;

    // 0x140596542: imul rdi, r8
    rdi = t113;

    // 0x140596546: xor r9, r11
    r9 = t114;

    // 0x140596549: imul r9, rdx
    r9 = t115;

    // 0x14059654d: xor r9, rdi
    r9 = t116;

    // 0x14059655a: mov r8, rax
    r8 = v4688;

    // 0x14059655d: xor r8, rdx
    r8 = t117;

    // 0x140596560: imul r8, rdx
    r8 = t118;

    // 0x140596564: mov rcx, r8
    rcx = v4808;

    // 0x140596567: shr rcx, 0x3c
    rcx = t119;

    // 0x14059656b: mov rbx, r8
    rbx = v4808;

    // 0x14059656e: shr rbx, 0x20
    rbx = t120;

    // 0x140596572: shr rbx, cl
    rbx = t121;

    // 0x14059657f: xor rcx, r9
    rcx = t122;

    // 0x140596582: xor rbx, r8
    rbx = t123;

    // 0x140596585: imul rbx, rdx
    rbx = t124;

    // 0x140596589: xor rbx, rdi
    rbx = t125;

    // 0x140596596: xor r11, rbx
    r11 = t126;

    // 0x140596599: or r11, rcx
    r11 = t127;

    // 0x1405965a6: mov r8, rax
    r8 = v4688;

    // 0x1405965a9: xor r8, rdx
    r8 = t128;

    // 0x1405965ac: imul r8, rdx
    r8 = t129;

    // 0x1405965b0: mov rcx, r8
    rcx = v4891;

    // 0x1405965b3: shr rcx, 0x3c
    rcx = t130;

    // 0x1405965b7: mov r9, r8
    r9 = v4891;

    // 0x1405965ba: shr r9, 0x20
    r9 = t131;

    // 0x1405965be: shr r9, cl
    r9 = t132;

    // 0x1405965c1: xor r9, r8
    r9 = t133;

    // 0x1405965c4: imul r9, rdx
    r9 = t134;

    // 0x1405965c8: xor r9, rdi
    r9 = t135;

    // 0x1405965d5: xor rcx, r9
    rcx = t136;

    // 0x1405965d8: imul r10, rsi
    r10 = t137;

    // 0x1405965dc: mov rbx, qword ptr [rbp - 0x10]
    rbx = v3034;

    // 0x1405965e5: lea r8, [r14 + r10]
    r8 = t138;

    // 0x1405965e9: add r8, r12
    r8 = t139;

    // 0x1405965f6: sub r9, r8
    r9 = t140;

    // 0x140596600: imul r9, rdx
    r9 = v4974;

    // 0x140596607: or rcx, r11
    rcx = t141;

    // 0x14059660a: sete r15b
    r15 = t142;

    // 0x140596618: xor rax, rsi
    rax = t143;

    // 0x14059661b: imul rax, rsi
    rax = t144;

    // 0x14059661f: mov rcx, rax
    rcx = v5024;

    // 0x140596622: shr rcx, 0x3c
    rcx = t145;

    // 0x140596626: mov r11, rax
    r11 = v5024;

    // 0x140596629: shr r11, 0x20
    r11 = t146;

    // 0x14059662d: shr r11, cl
    r11 = t147;

    // 0x140596630: and r15d, ebx
    r15 = t148;

    // 0x140596633: xor r11, rax
    r11 = t149;

    // 0x140596636: imul r11, rsi
    r11 = t150;

    // 0x14059663a: xor r11, rdi
    r11 = t151;

    // 0x14059663d: sub r11, r12
    r11 = t152;

    // 0x140596640: sub r11, r14
    r11 = t153;

    // 0x140596643: sub r11, r10
    r11 = t154;

    // 0x140596646: sub r11, r9
    r11 = t155;

    // 0x140596653: add rax, r11
    rax = t156;

    // 0x140596656: add r8, qword ptr [rbp - 0x80]
    r8 = t157;

    // 0x14059665a: add r8, r9
    r8 = t158;

    // 0x140596667: add rcx, r8
    rcx = t159;

    // 0x14059666a: imul rax, r15
    rax = t160;

    // 0x140596672: add rcx, rax
    rcx = t161;

    // 0x140596683: mov r14, qword ptr [rbp - 0x48]
    r14 = v3359;

    // 0x14059668a: mov r11, qword ptr [rbp - 0x60]
    r11 = v3207;

    // 0x14059668e: sub rax, r11
    rax = t162;

    // 0x14059669b: add rcx, rax
    rcx = t163;

    // 0x14059669e: imul rcx, qword ptr [rbp - 0x68]
    rcx = v5204;

    // 0x1405966a3: lea rax, [rcx + r11]
    rax = t164;

    // 0x1405966a7: mov r9, qword ptr [rbp - 0x40]
    r9 = v3136;

    // 0x1405966ab: sub r9, rax
    r9 = t165;

    // 0x1405966ae: mov rbx, qword ptr [rbp - 0x38]
    rbx = v4173;

    // 0x1405966b2: mov rsi, rbx
    rsi = v5228;

    // 0x1405966b5: imul rsi, r9
    rsi = t166;

    // 0x1405966b9: mov rdi, qword ptr [rbp - 0x78]
    rdi = v2792;

    // 0x1405966bd: sub rdi, rax
    rdi = t167;

    // 0x1405966c0: sub rdi, rsi
    rdi = t168;

    // 0x1405966c3: mov r8, qword ptr [rbp - 0x50]
    r8 = v4540;

    // 0x1405966c7: imul rdi, r8
    rdi = v5246;

    // 0x1405966cb: lea rdx, [rsi + rdi]
    rdx = t169;

    // 0x1405966cf: add rax, rdx
    rax = t170;

    // 0x1405966d2: sub r9, rdx
    r9 = t171;

    // 0x1405966e2: mov r10, qword ptr [rbp - 0x28]
    r10 = v3071;

    // 0x1405966e6: sub r10, r11
    r10 = t172;

    // 0x1405966e9: add r10, rdx
    r10 = t173;

    // 0x1405966f6: add r12, r10
    r12 = t174;

    // 0x1405966f9: mov rdx, r12
    rdx = v5307;

    // 0x1405966fc: sub rdx, rcx
    rdx = t175;

    // 0x1405966ff: sub rdx, rsi
    rdx = t176;

    // 0x140596702: sub rdx, rdi
    rdx = t177;

    // 0x140596705: mov rcx, r9
    rcx = v5270;

    // 0x140596708: mov rdi, qword ptr [rbp - 0x58]
    rdi = v4569;

    // 0x14059670c: imul rcx, rdi
    rcx = t178;

    // 0x140596710: add rax, rcx
    rax = t179;

    // 0x140596713: sub rdx, rcx
    rdx = t180;

    // 0x140596716: sub r9, rcx
    r9 = t181;

    // 0x140596719: imul rdx, qword ptr [rbp - 8]
    rdx = v5357;

    // 0x14059671e: add rax, rdx
    rax = t182;

    // 0x140596721: mov rcx, r9
    rcx = v5365;

    // 0x140596724: sub rcx, rdx
    rcx = t183;

    // 0x140596727: imul rcx, r15
    rcx = t184;

    // 0x14059672b: add rcx, rax
    rcx = t185;

    // 0x140596732: mov rcx, r14
    rcx = v5183;

    // 0x140596746: mov r14, qword ptr [rbp - 0x30]
    r14 = v3149;

    // 0x14059674a: sub r14, r15
    r14 = t186;

    // 0x140596757: add r14, rcx
    r14 = t187;

    // 0x140596764: or rdi, r8
    rdi = t188;

    // 0x14059676b: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2869;

    // 0x14059676f: or rsi, rax
    rsi = v5455;

    // 0x140596772: or rsi, rdi
    rsi = v5473;

    // 0x140596779: or rsi, rbx
    rsi = t189;

    // 0x14059677c: imul rsi, r14
    rsi = t190;

    // 0x140596786: mov edi, r13d
    rdi = t191;

    // 0x140596789: and edi, r10d
    rdi = t192;

    // 0x140596792: mov ecx, r13d
    rcx = t193;

    // 0x140596795: and ecx, r11d
    rcx = t194;

    // 0x140596798: add ecx, ecx
    rcx = t195;

    // 0x14059679a: add r11d, r13d
    r11 = t196;

    // 0x14059679d: and r11d, r10d
    r11 = t197;

    // 0x1405967a0: neg ecx
    rcx = t198;

    // 0x1405967a2: lea eax, [rcx + r13]
    rax = t199;

    // 0x1405967a6: add eax, 0x4f705
    rax = t200;

    // 0x1405967ab: and eax, r10d
    rax = t201;

    // 0x1405967ae: mov rcx, r13
    rcx = v3177;

    // 0x1405967b1: shr rcx, 0x18
    rcx = t202;

    // 0x1405967b5: mov r9d, ecx
    r9 = t203;

    // 0x1405967b8: and r9d, r10d
    r9 = t204;

    // 0x1405967bb: mov r8, r13
    r8 = v3177;

    // 0x1405967be: shr r8, 0x17
    r8 = t205;

    // 0x1405967c2: and r8d, 0x32c042
    r8 = t206;

    // 0x1405967ce: seta bl
    rbx = t207;

    // 0x1405967d4: adc ecx, 0x196021
    rcx = t208;

    // 0x1405967da: mov edx, ecx
    rdx = t208;

    // 0x1405967dc: sub edx, r8d
    rdx = t209;

    // 0x1405967df: sub edx, ebx
    rdx = t210;

    // 0x1405967e1: mov r11d, edx
    r11 = t210;

    // 0x1405967e4: shl rdx, 0x18
    rdx = t211;

    // 0x1405967e8: or rax, rdx
    rax = t212;

    // 0x1405967eb: and r11d, r10d
    r11 = t213;

    // 0x1405967ee: mov rdi, r13
    rdi = v3177;

    // 0x1405967f1: shr rdi, 0x30
    rdi = t214;

    // 0x1405967f5: shr r13, 0x2f
    r13 = t215;

    // 0x1405967f9: and r13d, 0x32e6
    r13 = t216;

    // 0x140596800: and ecx, r10d
    rcx = t217;

    // 0x140596805: or r8d, ebx
    r8 = t218;

    // 0x140596808: sete dl
    rdx = t219;

    // 0x14059680b: and edx, ebx
    rdx = t220;

    // 0x140596812: seta bl
    rbx = t221;

    // 0x140596815: or ebx, edx
    rbx = t222;

    // 0x140596817: or ebx, r13d
    rbx = t223;

    // 0x14059681d: adc di, 0
    rdi = t224;

    // 0x140596821: sub edi, ebx
    rdi = t225;

    // 0x140596823: add edi, 0x1973
    rdi = t226;

    // 0x140596829: shl rdi, 0x30
    rdi = t227;

    // 0x140596837: and rax, rdx
    rax = t228;

    // 0x14059683a: or rax, rdi
    rax = t229;

    // 0x140596844: add r15, rsi
    r15 = t230;

    // 0x140596847: mov rcx, rax
    rcx = v5865;

    // 0x14059684a: sub rcx, r15
    rcx = t231;

    // 0x140596857: add rcx, rax
    rcx = t232;

    // 0x14059685a: sub r14, rsi
    r14 = t233;

    // 0x14059685d: mov rdi, qword ptr [rbp - 8]
    rdi = v4982;

    // 0x140596861: imul rcx, rdi
    rcx = v5903;

    // 0x140596865: sub r14, rcx
    r14 = t234;

    // 0x140596868: add rcx, r15
    rcx = t235;

    // 0x140596875: add rax, rcx
    rax = t236;

    // 0x140596878: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5054;

    // 0x14059687c: imul r14, rsi
    r14 = t237;

    // 0x140596880: add rax, r14
    rax = t238;

    // 0x140596898: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3181;

    // 0x14059689f: sub rdx, rax
    rdx = t239;

    // 0x1405968ac: add rcx, rdx
    rcx = t240;

    // 0x1405968af: mov rdx, rdi
    rdx = v5919;

    // 0x1405968b2: or rdx, rsi
    rdx = t241;

    // 0x1405968b5: or rdx, qword ptr [rbp - 0x38]
    rdx = t242;

    // 0x1405968b9: or rdx, qword ptr [rbp - 0x18]
    rdx = t243;

    // 0x1405968bd: imul rdx, rcx
    rdx = t244;

    // 0x1405968ce: add rcx, rdx
    rcx = t245;

    // 0x1405968df: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3194;

    // 0x1405968e3: mov rcx, rdx
    rcx = v6063;

    // 0x1405968e9: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3233;

    // 0x1405968f0: and rax, rdi
    rax = t246;

    // 0x1405968f7: mov rcx, rdx
    rcx = v6063;

    // 0x140596901: shr rdi, 0x21
    rdi = t247;

    // 0x14059690e: add rdi, rax
    rdi = v6083;

    // 0x140596913: mov r11, qword ptr [rbp - 0x78]
    r11 = v2792;

    // 0x14059691c: lea r14d, [rdi + r11]
    r14 = t248;

    // 0x140596920: mov r15d, r14d
    r15 = t248;

    // 0x140596923: sub r14d, eax
    r14 = t248;

    // 0x140596926: mov rcx, r11
    rcx = v6136;

    // 0x140596929: shr rcx, 0x17
    rcx = t249;

    // 0x14059692d: mov rax, rdi
    rax = v6126;

    // 0x14059693b: and r15d, r10d
    r15 = t250;

    // 0x14059693e: and r14d, r10d
    r14 = t251;

    // 0x140596941: mov r13, r11
    r13 = v6136;

    // 0x140596944: shr r13, 0x18
    r13 = t252;

    // 0x140596948: mov r8, rdi
    r8 = v6126;

    // 0x140596955: add r8d, r13d
    r8 = t253;

    // 0x14059695d: seta dl
    rdx = t254;

    // 0x14059696a: add r8d, edx
    r8 = t255;

    // 0x14059696d: mov esi, r8d
    rsi = t255;

    // 0x140596970: and esi, r10d
    rsi = t256;

    // 0x140596973: sub r8d, eax
    r8 = t255;

    // 0x140596976: sub r8d, r9d
    r8 = t255;

    // 0x140596979: and r10d, r8d
    r10 = t257;

    // 0x14059697c: shl r8, 0x18
    r8 = t258;

    // 0x140596980: or r14, r8
    r14 = t259;

    // 0x140596983: mov r8, r11
    r8 = v6136;

    // 0x140596986: shr r8, 0x30
    r8 = t260;

    // 0x14059698a: mov r15, rdi
    r15 = v6126;

    // 0x14059699c: seta cl
    rcx = t261;

    // 0x14059699f: add r13d, edx
    r13 = t262;

    // 0x1405969ab: sete bl
    rbx = t263;

    // 0x1405969ae: and ebx, edx
    rbx = t264;

    // 0x1405969b0: or ebx, ecx
    rbx = t265;

    // 0x1405969b7: mov r13, qword ptr [rbp - 0xb8]
    r13 = v2673;

    // 0x1405969be: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5162;

    // 0x1405969c6: mov rsi, qword ptr [rbp - 0x40]
    rsi = v5399;

    // 0x1405969ce: mov rsi, qword ptr [rbp - 0x88]
    rsi = v5957;

    // 0x1405969d9: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6042;

    // 0x1405969fd: add r15d, r8d
    r15 = t266;

    // 0x140596a00: add r15d, ebx
    r15 = t267;

    // 0x140596a03: sub r15d, edx
    r15 = t267;

    // 0x140596a10: and r14, rax
    r14 = t268;

    // 0x140596a13: shl r15, 0x30
    r15 = t269;

    // 0x140596a17: or r14, r15
    r14 = t270;

    // 0x140596a1a: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3002;

    // 0x140596a21: or rdx, qword ptr [rbp - 0x28]
    rdx = v5455;

    // 0x140596a25: mov r10, qword ptr [rbp - 0x10]
    r10 = v5054;

    // 0x140596a29: or rdx, r10
    rdx = v6616;

    // 0x140596a2c: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3194;

    // 0x140596a30: mov rax, rcx
    rax = v6625;

    // 0x140596a33: sub rax, r14
    rax = t271;

    // 0x140596a36: imul rax, rdx
    rax = t272;

    // 0x140596a3a: add rax, r14
    rax = t273;

    // 0x140596a46: sub r11, rax
    r11 = v6136;

    // 0x140596a49: mov rdi, qword ptr [rbp - 8]
    rdi = v4982;

    // 0x140596a4d: mov rcx, rdi
    rcx = v6670;

    // 0x140596a50: mov rsi, qword ptr [rbp - 0x68]
    rsi = v4071;

    // 0x140596a57: or rcx, r10
    rcx = t274;

    // 0x140596a5a: mov rbx, qword ptr [rbp - 0x30]
    rbx = v5473;

    // 0x140596a5e: or rcx, rbx
    rcx = t275;

    // 0x140596a61: mov r8, qword ptr [rbp - 0x38]
    r8 = v4173;

    // 0x140596a65: or rcx, r8
    rcx = t276;

    // 0x140596a68: imul rcx, r11
    rcx = t277;

    // 0x140596a6c: add rcx, rax
    rcx = v6708;

    // 0x140596a6f: mov r9, qword ptr [rbp - 0x60]
    r9 = v3207;

    // 0x140596a73: sub rax, r9
    rax = t278;

    // 0x140596a76: imul rax, rbx
    rax = t279;

    // 0x140596a7a: sub r12, rax
    r12 = t280;

    // 0x140596a7d: imul r12, rdi
    r12 = v6734;

    // 0x140596a81: add r12, rax
    r12 = t281;

    // 0x140596a84: lea rax, [r12 + r9]
    rax = t282;

    // 0x140596a88: neg r12
    r12 = t283;

    // 0x140596a8b: imul r12, r10
    r12 = t284;

    // 0x140596a8f: add r12, rax
    r12 = t285;

    // 0x140596a99: mov rax, qword ptr [rbp - 0xd0]
    rax = v3220;

    // 0x140596aa0: mov rdi, qword ptr [rbp - 0x90]
    rdi = v5865;

    // 0x140596aa7: sub rax, rdi
    rax = t286;

    // 0x140596aaa: imul rax, rdx
    rax = t287;

    // 0x140596aae: add rax, rdi
    rax = t288;

    // 0x140596abf: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3427;

    // 0x140596ac6: sub r9, rdx
    r9 = t289;

    // 0x140596ac9: imul r9, rsi
    r9 = v6835;

    // 0x140596ad7: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v3788;

    // 0x140596aec: add rax, rcx
    rax = v6855;

    // 0x140596aef: imul rax, rsi
    rax = v6857;

    // 0x140596af3: add rdx, r9
    rdx = t290;

    // 0x140596af6: mov r10, qword ptr [rbp - 0xd8]
    r10 = v3246;

    // 0x140596afd: sub r10, rdx
    r10 = t291;

    // 0x140596b00: mov r11, rdx
    r11 = v6869;

    // 0x140596b13: mov rdx, r8
    rdx = v6699;

    // 0x140596b16: imul rsi, r8
    rsi = t292;

    // 0x140596b1a: imul rdx, r10
    rdx = t293;

    // 0x140596b1e: add r9, rdx
    r9 = t294;

    // 0x140596b21: neg r9
    r9 = t295;

    // 0x140596b24: mov r15, qword ptr [rbp - 0x50]
    r15 = v4540;

    // 0x140596b28: imul r9, r15
    r9 = v6925;

    // 0x140596b2c: lea r8, [rdx + r9]
    r8 = t296;

    // 0x140596b30: sub r10, r8
    r10 = t297;

    // 0x140596b33: add r8, r11
    r8 = t298;

    // 0x140596b36: add rdx, r11
    rdx = t299;

    // 0x140596b39: add rdx, r9
    rdx = t300;

    // 0x140596b3c: mov r9, r10
    r9 = v6941;

    // 0x140596b3f: mov r11, qword ptr [rbp - 0x58]
    r11 = v4569;

    // 0x140596b43: imul r9, r11
    r9 = t301;

    // 0x140596b47: add rdx, r9
    rdx = t302;

    // 0x140596b4a: sub r14, rdx
    r14 = t303;

    // 0x140596b4d: add r8, r9
    r8 = t304;

    // 0x140596b50: mov rdx, r10
    rdx = v6941;

    // 0x140596b53: sub rdx, r9
    rdx = t305;

    // 0x140596b56: mov r10, qword ptr [rbp - 8]
    r10 = v4982;

    // 0x140596b5a: imul r14, r10
    r14 = v6989;

    // 0x140596b5e: add r8, r14
    r8 = t306;

    // 0x140596b61: sub rdx, r14
    rdx = t307;

    // 0x140596b64: mov r14, qword ptr [rbp - 0x10]
    r14 = v5054;

    // 0x140596b68: imul rdx, r14
    rdx = t308;

    // 0x140596b6c: add rdx, r8
    rdx = t309;

    // 0x140596b84: add rdx, qword ptr [rbp - 0x98]
    rdx = t310;

    // 0x140596ba0: sub rcx, rsi
    rcx = t311;

    // 0x140596bad: add rdi, rcx
    rdi = t312;

    // 0x140596bb0: imul rdi, r15
    rdi = v7107;

    // 0x140596bb4: sub rcx, rdi
    rcx = t313;

    // 0x140596bc1: add r8, rcx
    r8 = t314;

    // 0x140596bc4: imul r8, r11
    r8 = t315;

    // 0x140596bc8: sub rcx, r8
    rcx = t316;

    // 0x140596bd5: add r9, rcx
    r9 = t317;

    // 0x140596bd8: imul r9, r10
    r9 = v7151;

    // 0x140596bdc: sub rcx, r9
    rcx = t318;

    // 0x140596be9: add r10, rcx
    r10 = t319;

    // 0x140596bec: imul r10, r14
    r10 = t320;

    // 0x140596bf0: add rdx, qword ptr [rbp - 0xe0]
    rdx = v3179;

    // 0x140596bfa: add rdx, rsi
    rdx = t321;

    // 0x140596bfd: add rdx, rdi
    rdx = t322;

    // 0x140596c00: add rdx, r8
    rdx = t323;

    // 0x140596c03: add rdx, r9
    rdx = t324;

    // 0x140596c06: add rdx, r10
    rdx = t325;

    // 0x140596c13: add rax, rdx
    rax = t326;

    // 0x140596c16: add rax, qword ptr [rbp - 0x20]
    rax = t327;

    // 0x140596c1a: mov r12, r13
    r12 = v6448;

    // 0x140596c24: pop rbp
    rbp = v2057;

    // 0x1403d0b57: mov rsp, r12
    rsp = v7259;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6463;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6476;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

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
    r9 = v6489;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6641;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6768;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6803;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6712;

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
    rdx = v7043;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14000fb85: mov rsi, rcx
    rsi = v7287;

    // 0x14000fb92: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x14000fb9c: mov r10, r8
    r10 = v7293;

    // 0x14000fb9f: imul r10, r9
    r10 = t328;

    // 0x14000fba3: mov rbx, r10
    rbx = v7429;

    // 0x14000fba6: shr rbx, 0x20
    rbx = t329;

    // 0x14000fbaa: mov rcx, r10
    rcx = v7429;

    // 0x14000fbad: shr rcx, 0x3c
    rcx = t330;

    // 0x14000fbb1: shr rbx, cl
    rbx = t331;

    // 0x14000fbb4: xor rbx, r10
    rbx = t332;

    // 0x14000fbb7: imul rbx, r9
    rbx = t333;

    // 0x14000fbbb: xor rbx, r8
    rbx = t334;

    // 0x14000fbc1: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x14000fbd4: imul rcx, rbx
    rcx = t335;

    // 0x14000fbe2: xor rdi, r8
    rdi = t336;

    // 0x14000fbe5: xor rdi, rcx
    rdi = t337;

    // 0x14000fbe8: imul rbx, rax
    rbx = t338;

    // 0x14000fbf3: sub rax, rbx
    rax = t339;

    // 0x14000fbf6: mov rcx, rdi
    rcx = v7504;

    // 0x14000fbf9: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t340;
    *(uint8_t*)0x7fff001fee4e = t341;
    *(uint8_t*)0x7fff001fee4d = t342;
    *(uint8_t*)0x7fff001fee4c = t343;
    *(uint8_t*)0x7fff001fee4b = t344;
    *(uint8_t*)0x7fff001fee4a = t345;
    *(uint8_t*)0x7fff001fee49 = t346;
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
    *(uint8_t*)0x7fff001fee77 = t347;
    *(uint8_t*)0x7fff001fee76 = t348;
    *(uint8_t*)0x7fff001fee75 = t349;
    *(uint8_t*)0x7fff001fee74 = t350;
    *(uint8_t*)0x7fff001fee73 = t351;
    *(uint8_t*)0x7fff001fee72 = t352;
    *(uint8_t*)0x7fff001fee71 = t353;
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
    *(uint8_t*)0x7fff001fee97 = t354;
    *(uint8_t*)0x7fff001fee96 = t355;
    *(uint8_t*)0x7fff001fee95 = t356;
    *(uint8_t*)0x7fff001fee94 = t357;
    *(uint8_t*)0x7fff001fee93 = t358;
    *(uint8_t*)0x7fff001fee92 = t359;
    *(uint8_t*)0x7fff001fee91 = t360;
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
    *(uint8_t*)0x7fff001feecf = t361;
    *(uint8_t*)0x7fff001feece = t362;
    *(uint8_t*)0x7fff001feecd = t363;
    *(uint8_t*)0x7fff001feecc = t364;
    *(uint8_t*)0x7fff001feecb = t365;
    *(uint8_t*)0x7fff001feeca = t366;
    *(uint8_t*)0x7fff001feec9 = t367;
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
    *(uint8_t*)0x7fff001fee27 = t368;
    *(uint8_t*)0x7fff001fee26 = t369;
    *(uint8_t*)0x7fff001fee25 = t370;
    *(uint8_t*)0x7fff001fee24 = t371;
    *(uint8_t*)0x7fff001fee23 = t372;
    *(uint8_t*)0x7fff001fee22 = t373;
    *(uint8_t*)0x7fff001fee21 = t374;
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
    *(uint8_t*)0x7fff001fef2f = t375;
    *(uint8_t*)0x7fff001fef2e = t376;
    *(uint8_t*)0x7fff001fef2d = t377;
    *(uint8_t*)0x7fff001fef2c = t378;
    *(uint8_t*)0x7fff001fef2b = t379;
    *(uint8_t*)0x7fff001fef2a = t380;
    *(uint8_t*)0x7fff001fef29 = t381;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t382;
    *(uint8_t*)0x7fff001fef3e = t383;
    *(uint8_t*)0x7fff001fef3d = t384;
    *(uint8_t*)0x7fff001fef3c = t385;
    *(uint8_t*)0x7fff001fef3b = t386;
    *(uint8_t*)0x7fff001fef3a = t387;
    *(uint8_t*)0x7fff001fef39 = t388;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t389;
    *(uint8_t*)0x7fff001fef46 = t390;
    *(uint8_t*)0x7fff001fef45 = t391;
    *(uint8_t*)0x7fff001fef44 = t392;
    *(uint8_t*)0x7fff001fef43 = t393;
    *(uint8_t*)0x7fff001fef42 = t394;
    *(uint8_t*)0x7fff001fef41 = t395;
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
    *(uint8_t*)0x7fff001fef67 = t396;
    *(uint8_t*)0x7fff001fef66 = t397;
    *(uint8_t*)0x7fff001fef65 = t398;
    *(uint8_t*)0x7fff001fef64 = t399;
    *(uint8_t*)0x7fff001fef63 = t400;
    *(uint8_t*)0x7fff001fef62 = t401;
    *(uint8_t*)0x7fff001fef61 = t402;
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
    *(uint8_t*)0x7fff001fef97 = t403;
    *(uint8_t*)0x7fff001fef96 = t404;
    *(uint8_t*)0x7fff001fef95 = t405;
    *(uint8_t*)0x7fff001fef94 = t406;
    *(uint8_t*)0x7fff001fef93 = t407;
    *(uint8_t*)0x7fff001fef92 = t408;
    *(uint8_t*)0x7fff001fef91 = t409;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t410;
    *(uint8_t*)0x7fff001fef9e = t411;
    *(uint8_t*)0x7fff001fef9d = t412;
    *(uint8_t*)0x7fff001fef9c = t413;
    *(uint8_t*)0x7fff001fef9b = t414;
    *(uint8_t*)0x7fff001fef9a = t415;
    *(uint8_t*)0x7fff001fef99 = t416;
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
    *(uint8_t*)0x7fff001fefb7 = t417;
    *(uint8_t*)0x7fff001fefb6 = t418;
    *(uint8_t*)0x7fff001fefb5 = t419;
    *(uint8_t*)0x7fff001fefb4 = t420;
    *(uint8_t*)0x7fff001fefb3 = t421;
    *(uint8_t*)0x7fff001fefb2 = t422;
    *(uint8_t*)0x7fff001fefb1 = t423;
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

    // 0x1403b1b22: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140079a7b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140079a8c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140595e86: push rbp
    *(uint8_t*)0x7fff001fee37 = t396;
    *(uint8_t*)0x7fff001fee36 = t397;
    *(uint8_t*)0x7fff001fee35 = t398;
    *(uint8_t*)0x7fff001fee34 = t399;
    *(uint8_t*)0x7fff001fee33 = t400;
    *(uint8_t*)0x7fff001fee32 = t401;
    *(uint8_t*)0x7fff001fee31 = t402;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140595eab: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t424;
    *(uint8_t*)0x7fff001fedbe = t425;
    *(uint8_t*)0x7fff001fedbd = t426;
    *(uint8_t*)0x7fff001fedbc = t427;
    *(uint8_t*)0x7fff001fedbb = t428;
    *(uint8_t*)0x7fff001fedba = t429;
    *(uint8_t*)0x7fff001fedb9 = t430;
    *(uint64_t*)0x7fff001fedb8 = v2792;

    // 0x140595ebb: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x6517962cbce74072;

    // 0x140595ed1: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x87e23a6b5c9de942;

    // 0x140595ee2: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x87e23a6b5c9de941;

    // 0x140595eed: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2869;

    // 0x140595f4d: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v2836;

    // 0x140595f5e: cmp r11, rsi
    *(bytes<0>*)<sym> = 0xd0351caf1bac281;

    // 0x140595f65: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3002;

    // 0x140595f79: cmp r11, rsi
    *(bytes<0>*)<sym> = 0xd0351caf1bac282;

    // 0x140595fab: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3071;

    // 0x140595fb9: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x8d;
    *(uint8_t*)0x7fff001fedb6 = 0x7;
    *(uint8_t*)0x7fff001fedb5 = 0x88;
    *(uint8_t*)0x7fff001fedb4 = 0xe6;
    *(uint8_t*)0x7fff001fedb3 = 0x9b;
    *(uint8_t*)0x7fff001fedb2 = 0xfc;
    *(uint8_t*)0x7fff001fedb1 = 0x67;
    *(uint64_t*)0x7fff001fedb0 = v3100;

    // 0x140595fc1: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v3034;

    // 0x140595fcd: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t431;
    *(uint8_t*)0x7fff001fedf6 = t432;
    *(uint8_t*)0x7fff001fedf5 = t433;
    *(uint8_t*)0x7fff001fedf4 = t434;
    *(uint8_t*)0x7fff001fedf3 = t435;
    *(uint8_t*)0x7fff001fedf2 = t436;
    *(uint8_t*)0x7fff001fedf1 = t437;
    *(uint64_t*)0x7fff001fedf0 = v3136;

    // 0x140595fd6: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t438;
    *(uint8_t*)0x7fff001fee06 = t439;
    *(uint8_t*)0x7fff001fee05 = t440;
    *(uint8_t*)0x7fff001fee04 = t441;
    *(uint8_t*)0x7fff001fee03 = t442;
    *(uint8_t*)0x7fff001fee02 = t443;
    *(uint8_t*)0x7fff001fee01 = t444;
    *(uint64_t*)0x7fff001fee00 = v3149;

    // 0x140595fe4: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t445;
    *(uint8_t*)0x7fff001fee16 = t446;
    *(uint8_t*)0x7fff001fee15 = t447;
    *(uint8_t*)0x7fff001fee14 = t448;
    *(uint8_t*)0x7fff001fee13 = t449;
    *(uint8_t*)0x7fff001fee12 = t450;
    *(uint8_t*)0x7fff001fee11 = t451;
    *(uint64_t*)0x7fff001fee10 = v3164;

    // 0x140596000: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = t452;
    *(uint8_t*)0x7fff001fed96 = t453;
    *(uint8_t*)0x7fff001fed95 = t454;
    *(uint8_t*)0x7fff001fed94 = t455;
    *(uint8_t*)0x7fff001fed93 = t456;
    *(uint8_t*)0x7fff001fed92 = t457;
    *(uint8_t*)0x7fff001fed91 = t458;
    *(uint64_t*)0x7fff001fed90 = v3181;

    // 0x14059600f: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3194;

    // 0x14059601b: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t459;
    *(uint8_t*)0x7fff001fedd6 = t460;
    *(uint8_t*)0x7fff001fedd5 = t461;
    *(uint8_t*)0x7fff001fedd4 = t462;
    *(uint8_t*)0x7fff001fedd3 = t463;
    *(uint8_t*)0x7fff001fedd2 = t464;
    *(uint8_t*)0x7fff001fedd1 = t465;
    *(uint64_t*)0x7fff001fedd0 = v3207;

    // 0x140596027: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = t466;
    *(uint8_t*)0x7fff001fed66 = t467;
    *(uint8_t*)0x7fff001fed65 = t468;
    *(uint8_t*)0x7fff001fed64 = t469;
    *(uint8_t*)0x7fff001fed63 = t470;
    *(uint8_t*)0x7fff001fed62 = t471;
    *(uint8_t*)0x7fff001fed61 = t472;
    *(uint64_t*)0x7fff001fed60 = v3220;

    // 0x140596036: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t473;
    *(uint8_t*)0x7fff001fed8e = t474;
    *(uint8_t*)0x7fff001fed8d = t475;
    *(uint8_t*)0x7fff001fed8c = t476;
    *(uint8_t*)0x7fff001fed8b = t477;
    *(uint8_t*)0x7fff001fed8a = t478;
    *(uint8_t*)0x7fff001fed89 = t479;
    *(uint64_t*)0x7fff001fed88 = v3233;

    // 0x140596045: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = t480;
    *(uint8_t*)0x7fff001fed5e = t481;
    *(uint8_t*)0x7fff001fed5d = t482;
    *(uint8_t*)0x7fff001fed5c = t483;
    *(uint8_t*)0x7fff001fed5b = t484;
    *(uint8_t*)0x7fff001fed5a = t485;
    *(uint8_t*)0x7fff001fed59 = t486;
    *(uint64_t*)0x7fff001fed58 = v3246;

    // 0x140596060: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x3d;
    *(uint64_t*)0x7fff001fed50 = v3179;

    // 0x14059610b: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v2673;

    // 0x140596194: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x60;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x4;
    *(uint64_t*)0x7fff001fed70 = v3427;

    // 0x14059620b: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xfab7d104457d3a23;

    // 0x140596218: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3788;

    // 0x14059630a: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4071;

    // 0x140596356: mov qword ptr [rcx + r10], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0xfb;
    *(uint64_t*)0x7fff001ff008 = v3417;

    // 0x14059635a: and eax, edi
    *(bytes<0>*)<sym> = t487;

    // 0x14059635c: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t488;
    *(uint8_t*)0x7fff001fedfe = t489;
    *(uint8_t*)0x7fff001fedfd = t490;
    *(uint8_t*)0x7fff001fedfc = t491;
    *(uint8_t*)0x7fff001fedfb = t492;
    *(uint8_t*)0x7fff001fedfa = t493;
    *(uint8_t*)0x7fff001fedf9 = t494;
    *(uint64_t*)0x7fff001fedf8 = v4173;

    // 0x140596474: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0xea;
    *(uint8_t*)0x7fff001fedee = 0xd0;
    *(uint8_t*)0x7fff001feded = 0xac;
    *(uint8_t*)0x7fff001fedec = 0xaa;
    *(uint8_t*)0x7fff001fedeb = 0x15;
    *(uint8_t*)0x7fff001fedea = 0x93;
    *(uint8_t*)0x7fff001fede9 = 0x14;
    *(uint64_t*)0x7fff001fede8 = v3359;

    // 0x140596488: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4540;

    // 0x14059649b: and eax, r9d
    *(bytes<0>*)<sym> = t495;

    // 0x1405964a1: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t496;
    *(uint8_t*)0x7fff001fedde = t497;
    *(uint8_t*)0x7fff001feddd = t498;
    *(uint8_t*)0x7fff001feddc = t499;
    *(uint8_t*)0x7fff001feddb = t500;
    *(uint8_t*)0x7fff001fedda = t501;
    *(uint8_t*)0x7fff001fedd9 = t502;
    *(uint64_t*)0x7fff001fedd8 = v4569;

    // 0x1405964d4: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t503;
    *(uint8_t*)0x7fff001fed9e = t504;
    *(uint8_t*)0x7fff001fed9d = t505;
    *(uint8_t*)0x7fff001fed9c = t506;
    *(uint8_t*)0x7fff001fed9b = t507;
    *(uint8_t*)0x7fff001fed9a = t508;
    *(uint8_t*)0x7fff001fed99 = t509;
    *(uint64_t*)0x7fff001fed98 = v4640;

    // 0x1405965fc: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v4982;

    // 0x140596630: and r15d, ebx
    *(bytes<0>*)<sym> = t510;

    // 0x14059666e: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = t511;
    *(uint8_t*)0x7fff001fee26 = t512;
    *(uint8_t*)0x7fff001fee25 = t513;
    *(uint8_t*)0x7fff001fee24 = t514;
    *(uint8_t*)0x7fff001fee23 = t515;
    *(uint8_t*)0x7fff001fee22 = t516;
    *(uint8_t*)0x7fff001fee21 = t517;
    *(uint64_t*)0x7fff001fee20 = v5054;

    // 0x140596675: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t518;
    *(uint8_t*)0x7fff001fee16 = t519;
    *(uint8_t*)0x7fff001fee15 = t520;
    *(uint8_t*)0x7fff001fee14 = t521;
    *(uint8_t*)0x7fff001fee13 = t522;
    *(uint8_t*)0x7fff001fee12 = t523;
    *(uint8_t*)0x7fff001fee11 = t524;
    *(uint64_t*)0x7fff001fee10 = v5162;

    // 0x14059672e: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t525;
    *(uint8_t*)0x7fff001fedf6 = t526;
    *(uint8_t*)0x7fff001fedf5 = t527;
    *(uint8_t*)0x7fff001fedf4 = t528;
    *(uint8_t*)0x7fff001fedf3 = t529;
    *(uint8_t*)0x7fff001fedf2 = t530;
    *(uint8_t*)0x7fff001fedf1 = t531;
    *(uint64_t*)0x7fff001fedf0 = v5399;

    // 0x140596760: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5455;

    // 0x140596767: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t532;
    *(uint8_t*)0x7fff001fee06 = t533;
    *(uint8_t*)0x7fff001fee05 = t534;
    *(uint8_t*)0x7fff001fee04 = t535;
    *(uint8_t*)0x7fff001fee03 = t536;
    *(uint8_t*)0x7fff001fee02 = t537;
    *(uint8_t*)0x7fff001fee01 = t538;
    *(uint64_t*)0x7fff001fee00 = v5473;

    // 0x140596775: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t539;
    *(uint8_t*)0x7fff001fee1e = t540;
    *(uint8_t*)0x7fff001fee1d = t541;
    *(uint8_t*)0x7fff001fee1c = t542;
    *(uint8_t*)0x7fff001fee1b = t543;
    *(uint8_t*)0x7fff001fee1a = t544;
    *(uint8_t*)0x7fff001fee19 = t545;
    *(uint64_t*)0x7fff001fee18 = v5500;

    // 0x140596786: mov edi, r13d
    *(bytes<0>*)<sym> = t546;

    // 0x140596789: and edi, r10d
    *(bytes<0>*)<sym> = t547;

    // 0x140596792: mov ecx, r13d
    *(bytes<0>*)<sym> = t546;

    // 0x140596795: and ecx, r11d
    *(bytes<0>*)<sym> = t548;

    // 0x140596798: add ecx, ecx
    *(bytes<0>*)<sym> = t549;

    // 0x14059679a: add r11d, r13d
    *(bytes<0>*)<sym> = t550;

    // 0x14059679d: and r11d, r10d
    *(bytes<0>*)<sym> = t551;

    // 0x1405967a0: neg ecx
    *(bytes<0>*)<sym> = t552;

    // 0x1405967a2: lea eax, [rcx + r13]
    *(bytes<0>*)<sym> = t553;

    // 0x1405967a6: add eax, 0x4f705
    *(bytes<0>*)<sym> = t554;

    // 0x1405967ab: and eax, r10d
    *(bytes<0>*)<sym> = t555;

    // 0x1405967b5: mov r9d, ecx
    *(bytes<0>*)<sym> = t556;

    // 0x1405967b8: and r9d, r10d
    *(bytes<0>*)<sym> = t557;

    // 0x1405967c2: and r8d, 0x32c042
    *(bytes<0>*)<sym> = t558;

    // 0x1405967cb: cmp eax, r11d
    *(bytes<0>*)<sym> = t559;

    // 0x1405967d1: cmp r11d, edi
    *(bytes<0>*)<sym> = t560;

    // 0x1405967d4: adc ecx, 0x196021
    *(bytes<0>*)<sym> = t561;

    // 0x1405967dc: sub edx, r8d
    *(bytes<0>*)<sym> = t562;

    // 0x1405967df: sub edx, ebx
    *(bytes<0>*)<sym> = t563;

    // 0x1405967eb: and r11d, r10d
    *(bytes<0>*)<sym> = t564;

    // 0x1405967f9: and r13d, 0x32e6
    *(bytes<0>*)<sym> = t565;

    // 0x140596800: and ecx, r10d
    *(bytes<0>*)<sym> = t566;

    // 0x140596805: or r8d, ebx
    *(bytes<0>*)<sym> = t567;

    // 0x14059680b: and edx, ebx
    *(bytes<0>*)<sym> = t568;

    // 0x14059680f: cmp r11d, ecx
    *(bytes<0>*)<sym> = t569;

    // 0x140596815: or ebx, edx
    *(bytes<0>*)<sym> = t570;

    // 0x140596817: or ebx, r13d
    *(bytes<0>*)<sym> = t571;

    // 0x14059681a: cmp ecx, r9d
    *(bytes<0>*)<sym> = t572;

    // 0x140596821: sub edi, ebx
    *(bytes<0>*)<sym> = t573;

    // 0x140596823: add edi, 0x1973
    *(bytes<0>*)<sym> = t574;

    // 0x14059683d: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t575;
    *(uint8_t*)0x7fff001feda6 = t576;
    *(uint8_t*)0x7fff001feda5 = t577;
    *(uint8_t*)0x7fff001feda4 = t578;
    *(uint8_t*)0x7fff001feda3 = t579;
    *(uint8_t*)0x7fff001feda2 = t580;
    *(uint8_t*)0x7fff001feda1 = t581;
    *(uint64_t*)0x7fff001feda0 = v5865;

    // 0x140596883: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t582;
    *(uint8_t*)0x7fff001fedae = t583;
    *(uint8_t*)0x7fff001fedad = t584;
    *(uint8_t*)0x7fff001fedac = t585;
    *(uint8_t*)0x7fff001fedab = t586;
    *(uint8_t*)0x7fff001fedaa = t587;
    *(uint8_t*)0x7fff001feda9 = t588;
    *(uint64_t*)0x7fff001feda8 = v5957;

    // 0x1405968d1: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t589;
    *(uint8_t*)0x7fff001fee1e = t590;
    *(uint8_t*)0x7fff001fee1d = t591;
    *(uint8_t*)0x7fff001fee1c = t592;
    *(uint8_t*)0x7fff001fee1b = t593;
    *(uint8_t*)0x7fff001fee1a = t594;
    *(uint8_t*)0x7fff001fee19 = t595;
    *(uint64_t*)0x7fff001fee18 = v6042;

    // 0x14059691c: lea r14d, [rdi + r11]
    *(bytes<0>*)<sym> = t596;

    // 0x14059693b: and r15d, r10d
    *(bytes<0>*)<sym> = t597;

    // 0x14059693e: and r14d, r10d
    *(bytes<0>*)<sym> = t597;

    // 0x140596955: add r8d, r13d
    *(bytes<0>*)<sym> = t598;

    // 0x14059695a: cmp esi, r15d
    *(bytes<0>*)<sym> = t599;

    // 0x140596963: cmp r14d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14059696a: add r8d, edx
    *(bytes<0>*)<sym> = t600;

    // 0x140596970: and esi, r10d
    *(bytes<0>*)<sym> = t601;

    // 0x140596979: and r10d, r8d
    *(bytes<0>*)<sym> = t602;

    // 0x14059699a: cmp ebx, esi
    *(bytes<0>*)<sym> = t603;

    // 0x14059699f: add r13d, edx
    *(bytes<0>*)<sym> = t604;

    // 0x1405969a4: test r13d, 0xffffff
    *(bytes<0>*)<sym> = t605;

    // 0x1405969ae: and ebx, edx
    *(bytes<0>*)<sym> = t606;

    // 0x1405969b0: or ebx, ecx
    *(bytes<0>*)<sym> = t607;

    // 0x1405969b4: cmp r10d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405969c2: mov qword ptr [r13], rsi
    *(uint8_t*)0x7fff001fee47 = t608;
    *(uint8_t*)0x7fff001fee46 = t609;
    *(uint8_t*)0x7fff001fee45 = t610;
    *(uint8_t*)0x7fff001fee44 = t611;
    *(uint8_t*)0x7fff001fee43 = t612;
    *(uint8_t*)0x7fff001fee42 = t613;
    *(uint8_t*)0x7fff001fee41 = t614;
    *(uint64_t*)0x7fff001fee40 = v6450;

    // 0x1405969ca: mov qword ptr [r13 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t615;
    *(uint8_t*)0x7fff001fee4e = t616;
    *(uint8_t*)0x7fff001fee4d = t617;
    *(uint8_t*)0x7fff001fee4c = t618;
    *(uint8_t*)0x7fff001fee4b = t619;
    *(uint8_t*)0x7fff001fee4a = t620;
    *(uint8_t*)0x7fff001fee49 = t621;
    *(uint64_t*)0x7fff001fee48 = v6463;

    // 0x1405969d5: mov qword ptr [r13 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t622;
    *(uint8_t*)0x7fff001fee76 = t623;
    *(uint8_t*)0x7fff001fee75 = t624;
    *(uint8_t*)0x7fff001fee74 = t625;
    *(uint8_t*)0x7fff001fee73 = t626;
    *(uint8_t*)0x7fff001fee72 = t627;
    *(uint8_t*)0x7fff001fee71 = t628;
    *(uint64_t*)0x7fff001fee70 = v6476;

    // 0x1405969dd: mov qword ptr [r13 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t629;
    *(uint8_t*)0x7fff001fef2e = t630;
    *(uint8_t*)0x7fff001fef2d = t631;
    *(uint8_t*)0x7fff001fef2c = t632;
    *(uint8_t*)0x7fff001fef2b = t633;
    *(uint8_t*)0x7fff001fef2a = t634;
    *(uint8_t*)0x7fff001fef29 = t635;
    *(uint64_t*)0x7fff001fef28 = v6489;

    // 0x1405969ee: test eax, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405969fd: add r15d, r8d
    *(bytes<0>*)<sym> = t636;

    // 0x140596a00: add r15d, ebx
    *(bytes<0>*)<sym> = t637;

    // 0x140596a3d: mov qword ptr [r13 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t638;
    *(uint8_t*)0x7fff001fef36 = t639;
    *(uint8_t*)0x7fff001fef35 = t640;
    *(uint8_t*)0x7fff001fef34 = t641;
    *(uint8_t*)0x7fff001fef33 = t642;
    *(uint8_t*)0x7fff001fef32 = t643;
    *(uint8_t*)0x7fff001fef31 = t644;
    *(uint64_t*)0x7fff001fef30 = v6641;

    // 0x140596a92: mov qword ptr [r13 + 0xf8], r12
    *(uint8_t*)0x7fff001fef3f = t645;
    *(uint8_t*)0x7fff001fef3e = t646;
    *(uint8_t*)0x7fff001fef3d = t647;
    *(uint8_t*)0x7fff001fef3c = t648;
    *(uint8_t*)0x7fff001fef3b = t649;
    *(uint8_t*)0x7fff001fef3a = t650;
    *(uint8_t*)0x7fff001fef39 = t651;
    *(uint64_t*)0x7fff001fef38 = v6768;

    // 0x140596ab1: mov qword ptr [r13 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t652;
    *(uint8_t*)0x7fff001fef46 = t653;
    *(uint8_t*)0x7fff001fef45 = t654;
    *(uint8_t*)0x7fff001fef44 = t655;
    *(uint8_t*)0x7fff001fef43 = t656;
    *(uint8_t*)0x7fff001fef42 = t657;
    *(uint8_t*)0x7fff001fef41 = t658;
    *(uint64_t*)0x7fff001fef40 = v6803;

    // 0x140596ab8: mov qword ptr [r13 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t659;
    *(uint8_t*)0x7fff001fef66 = t660;
    *(uint8_t*)0x7fff001fef65 = t661;
    *(uint8_t*)0x7fff001fef64 = t662;
    *(uint8_t*)0x7fff001fef63 = t663;
    *(uint8_t*)0x7fff001fef62 = t664;
    *(uint8_t*)0x7fff001fef61 = t665;
    *(uint64_t*)0x7fff001fef60 = v6712;

    // 0x140596b6f: mov qword ptr [r13 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t666;
    *(uint8_t*)0x7fff001fefb6 = t667;
    *(uint8_t*)0x7fff001fefb5 = t668;
    *(uint8_t*)0x7fff001fefb4 = t669;
    *(uint8_t*)0x7fff001fefb3 = t670;
    *(uint8_t*)0x7fff001fefb2 = t671;
    *(uint8_t*)0x7fff001fefb1 = t672;
    *(uint64_t*)0x7fff001fefb0 = v7043;

    // 0x140596b8b: mov qword ptr [r13 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t673;
    *(uint8_t*)0x7fff001fefde = t674;
    *(uint8_t*)0x7fff001fefdd = t675;
    *(uint8_t*)0x7fff001fefdc = t676;
    *(uint8_t*)0x7fff001fefdb = t677;
    *(uint8_t*)0x7fff001fefda = t678;
    *(uint8_t*)0x7fff001fefd9 = t679;
    *(uint64_t*)0x7fff001fefd8 = v7072;

    // 0x1403d0b5a: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xb;
    *(uint64_t*)0x7fff001fee38 = 0x1403d0b5f;

    // 0x1403d0b67: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xb;
    *(uint64_t*)0x7fff001feff8 = 0x1403d0b6b;

    // 0x14000fb7c: push r14
    *(uint8_t*)0x7fff001feff7 = t680;
    *(uint8_t*)0x7fff001feff6 = t681;
    *(uint8_t*)0x7fff001feff5 = t682;
    *(uint8_t*)0x7fff001feff4 = t683;
    *(uint8_t*)0x7fff001feff3 = t684;
    *(uint8_t*)0x7fff001feff2 = t685;
    *(uint8_t*)0x7fff001feff1 = t686;
    *(uint64_t*)0x7fff001feff0 = v7299;

    // 0x14000fb7e: push rsi
    *(uint8_t*)0x7fff001fefef = t687;
    *(uint8_t*)0x7fff001fefee = t688;
    *(uint8_t*)0x7fff001fefed = t689;
    *(uint8_t*)0x7fff001fefec = t690;
    *(uint8_t*)0x7fff001fefeb = t691;
    *(uint8_t*)0x7fff001fefea = t692;
    *(uint8_t*)0x7fff001fefe9 = t693;
    *(uint64_t*)0x7fff001fefe8 = v7307;

    // 0x14000fb7f: push rdi
    *(uint8_t*)0x7fff001fefe7 = t694;
    *(uint8_t*)0x7fff001fefe6 = t695;
    *(uint8_t*)0x7fff001fefe5 = t696;
    *(uint8_t*)0x7fff001fefe4 = t697;
    *(uint8_t*)0x7fff001fefe3 = t698;
    *(uint8_t*)0x7fff001fefe2 = t699;
    *(uint8_t*)0x7fff001fefe1 = t700;
    *(uint64_t*)0x7fff001fefe0 = v7339;

    // 0x14000fb80: push rbx
    *(uint8_t*)0x7fff001fefdf = t701;
    *(uint8_t*)0x7fff001fefde = t702;
    *(uint8_t*)0x7fff001fefdd = t703;
    *(uint8_t*)0x7fff001fefdc = t704;
    *(uint8_t*)0x7fff001fefdb = t705;
    *(uint8_t*)0x7fff001fefda = t706;
    *(uint8_t*)0x7fff001fefd9 = t707;
    *(uint64_t*)0x7fff001fefd8 = v7337;

    // 0x14000fbbe: mov qword ptr [rsi], rdx
    *(uint8_t*)0x7fff001ff0b7 = t708;
    *(uint8_t*)0x7fff001ff0b6 = t709;
    *(uint8_t*)0x7fff001ff0b5 = t710;
    *(uint8_t*)0x7fff001ff0b4 = t711;
    *(uint8_t*)0x7fff001ff0b3 = t712;
    *(uint8_t*)0x7fff001ff0b2 = t713;
    *(uint8_t*)0x7fff001ff0b1 = t714;
    *(uint64_t*)0x7fff001ff0b0 = v7343;

    // 0x14000fbf9: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0xfb;
    *(uint64_t*)0x7fff001fefa8 = 0x14000fbfb;

    // 0xa7d42dd4771fcb8c: add byte ptr [rax], al
    *(uint8_t*)0xa7d42dd4771fcb8c = t715;
    *(uint8_t*)0xa7d42dd4771fcb8c = t715;

    // 0xa7d42dd4771fcb8e: add byte ptr [rax], al
    *(uint8_t*)0xa7d42dd4771fcb8c = t716;
    *(uint8_t*)0xa7d42dd4771fcb8c = t716;

    // 0xa7d42dd4771fcb90: add byte ptr [rax], al
    *(uint8_t*)0xa7d42dd4771fcb8c = t717;
    *(uint8_t*)0xa7d42dd4771fcb8c = t717;

    // 0xa7d42dd4771fcb92: add byte ptr [rax], al
    *(uint8_t*)0xa7d42dd4771fcb8c = t718;
    *(uint8_t*)0xa7d42dd4771fcb8c = t718;

    // 0xa7d42dd4771fcb94: add byte ptr [rax], al
    *(uint8_t*)0xa7d42dd4771fcb8c = t719;
    *(uint8_t*)0xa7d42dd4771fcb8c = t719;

    // 0xa7d42dd4771fcb96: add byte ptr [rax], al
    *(uint8_t*)0xa7d42dd4771fcb8c = t720;
    *(uint8_t*)0xa7d42dd4771fcb8c = t720;

    // 0xa7d42dd4771fcb98: add byte ptr [rax], al
    *(uint8_t*)0xa7d42dd4771fcb8c = t721;
    *(uint8_t*)0xa7d42dd4771fcb8c = t721;

    // 0xa7d42dd4771fcb9a: add byte ptr [rax], al
    *(uint8_t*)0xa7d42dd4771fcb8c = t722;
    *(uint8_t*)0xa7d42dd4771fcb8c = t722;

    // 0xa7d42dd4771fcb9c: add byte ptr [rax], al
    *(uint8_t*)0xa7d42dd4771fcb8c = t723;
    *(uint8_t*)0xa7d42dd4771fcb8c = t723;

    // 0xa7d42dd4771fcb9e: add byte ptr [rax], al
    *(uint8_t*)0xa7d42dd4771fcb8c = t724;
    *(uint8_t*)0xa7d42dd4771fcb8c = t724;

    // 0xa7d42dd4771fcba0: add byte ptr [rax], al
    *(uint8_t*)0xa7d42dd4771fcb8c = t725;
    *(uint8_t*)0xa7d42dd4771fcb8c = t725;

    // 0xa7d42dd4771fcba2: add byte ptr [rax], al
    *(uint8_t*)0xa7d42dd4771fcb8c = t726;
    *(uint8_t*)0xa7d42dd4771fcb8c = t726;

    // 0xa7d42dd4771fcba4: add byte ptr [rax], al
    *(uint8_t*)0xa7d42dd4771fcb8c = t727;
    *(uint8_t*)0xa7d42dd4771fcb8c = t727;

    // 0xa7d42dd4771fcba6: add byte ptr [rax], al
    *(uint8_t*)0xa7d42dd4771fcb8c = t728;
    *(uint8_t*)0xa7d42dd4771fcb8c = t728;

    // 0xa7d42dd4771fcba8: add byte ptr [rax], al
    *(uint8_t*)0xa7d42dd4771fcb8c = t729;
    *(uint8_t*)0xa7d42dd4771fcb8c = t729;

    // 0xa7d42dd4771fcbaa: add byte ptr [rax], al
    *(uint8_t*)0xa7d42dd4771fcb8c = t730;
    *(uint8_t*)0xa7d42dd4771fcb8c = t730;

    // 0xa7d42dd4771fcbac: add byte ptr [rax], al
    *(uint8_t*)0xa7d42dd4771fcb8c = t731;
    *(uint8_t*)0xa7d42dd4771fcb8c = t731;

    // 0xa7d42dd4771fcbae: add byte ptr [rax], al
    *(uint8_t*)0xa7d42dd4771fcb8c = t732;
    *(uint8_t*)0xa7d42dd4771fcb8c = t732;

    // 0xa7d42dd4771fcbb0: add byte ptr [rax], al
    *(uint8_t*)0xa7d42dd4771fcb8c = t733;
    *(uint8_t*)0xa7d42dd4771fcb8c = t733;

    // 0xa7d42dd4771fcbb2: add byte ptr [rax], al
    *(uint8_t*)0xa7d42dd4771fcb8c = t734;
    *(uint8_t*)0xa7d42dd4771fcb8c = t734;

    // 0xa7d42dd4771fcbb4: add byte ptr [rax], al
    *(uint8_t*)0xa7d42dd4771fcb8c = t735;
    *(uint8_t*)0xa7d42dd4771fcb8c = t735;

    // 0xa7d42dd4771fcbb6: add byte ptr [rax], al
    *(uint8_t*)0xa7d42dd4771fcb8c = t736;
    *(uint8_t*)0xa7d42dd4771fcb8c = t736;

    // 0xa7d42dd4771fcbb8: add byte ptr [rax], al
    *(uint8_t*)0xa7d42dd4771fcb8c = t737;
    *(uint8_t*)0xa7d42dd4771fcb8c = t737;

    // 0xa7d42dd4771fcbba: add byte ptr [rax], al
    *(uint8_t*)0xa7d42dd4771fcb8c = t738;
    *(uint8_t*)0xa7d42dd4771fcb8c = t738;

    // 0xa7d42dd4771fcbbc: add byte ptr [rax], al
    *(uint8_t*)0xa7d42dd4771fcb8c = t739;
    *(uint8_t*)0xa7d42dd4771fcb8c = t739;

    // 0xa7d42dd4771fcbbe: add byte ptr [rax], al
    *(uint8_t*)0xa7d42dd4771fcb8c = t740;
    *(uint8_t*)0xa7d42dd4771fcb8c = t740;

    // 0xa7d42dd4771fcbc0: add byte ptr [rax], al
    *(uint8_t*)0xa7d42dd4771fcb8c = t741;
    *(uint8_t*)0xa7d42dd4771fcb8c = t741;

    // 0xa7d42dd4771fcbc2: add byte ptr [rax], al
    *(uint8_t*)0xa7d42dd4771fcb8c = t742;
    *(uint8_t*)0xa7d42dd4771fcb8c = t742;

    // 0xa7d42dd4771fcbc4: add byte ptr [rax], al
    *(uint8_t*)0xa7d42dd4771fcb8c = t743;
    *(uint8_t*)0xa7d42dd4771fcb8c = t743;

    // 0xa7d42dd4771fcbc6: add byte ptr [rax], al
    *(uint8_t*)0xa7d42dd4771fcb8c = t744;
    *(uint8_t*)0xa7d42dd4771fcb8c = t744;

    // 0xa7d42dd4771fcbc8: add byte ptr [rax], al
    *(uint8_t*)0xa7d42dd4771fcb8c = t745;
    *(uint8_t*)0xa7d42dd4771fcb8c = t745;

    // 0xa7d42dd4771fcbca: add byte ptr [rax], al
    *(uint8_t*)0xa7d42dd4771fcb8c = t746;
    *(uint8_t*)0xa7d42dd4771fcb8c = t746;

    // 0xa7d42dd4771fcbcc: add byte ptr [rax], al
    *(uint8_t*)0xa7d42dd4771fcb8c = t747;
    *(uint8_t*)0xa7d42dd4771fcb8c = t747;

    // 0xa7d42dd4771fcbce: add byte ptr [rax], al
    *(uint8_t*)0xa7d42dd4771fcb8c = t748;
    *(uint8_t*)0xa7d42dd4771fcb8c = t748;

    // 0xa7d42dd4771fcbd0: add byte ptr [rax], al
    *(uint8_t*)0xa7d42dd4771fcb8c = t749;
    *(uint8_t*)0xa7d42dd4771fcb8c = t749;

    // 0xa7d42dd4771fcbd2: add byte ptr [rax], al
    *(uint8_t*)0xa7d42dd4771fcb8c = t750;
    *(uint8_t*)0xa7d42dd4771fcb8c = t750;

    // 0xa7d42dd4771fcbd4: add byte ptr [rax], al
    *(uint8_t*)0xa7d42dd4771fcb8c = t751;
    *(uint8_t*)0xa7d42dd4771fcb8c = t751;

    // 0xa7d42dd4771fcbd6: add byte ptr [rax], al
    *(uint8_t*)0xa7d42dd4771fcb8c = t752;
    *(uint8_t*)0xa7d42dd4771fcb8c = t752;

    // 0xa7d42dd4771fcbd8: add byte ptr [rax], al
    *(uint8_t*)0xa7d42dd4771fcb8c = t753;
    *(uint8_t*)0xa7d42dd4771fcb8c = t753;

    // 0xa7d42dd4771fcbda: add byte ptr [rax], al
    *(uint8_t*)0xa7d42dd4771fcb8c = t754;
    *(uint8_t*)0xa7d42dd4771fcb8c = t754;

    // 0xa7d42dd4771fcbdc: add byte ptr [rax], al
    *(uint8_t*)0xa7d42dd4771fcb8c = t755;
    *(uint8_t*)0xa7d42dd4771fcb8c = t755;

    // 0xa7d42dd4771fcbde: add byte ptr [rax], al
    *(uint8_t*)0xa7d42dd4771fcb8c = t756;
    *(uint8_t*)0xa7d42dd4771fcb8c = t756;

    // 0xa7d42dd4771fcbe0: add byte ptr [rax], al
    *(uint8_t*)0xa7d42dd4771fcb8c = t757;
    *(uint8_t*)0xa7d42dd4771fcb8c = t757;
```
