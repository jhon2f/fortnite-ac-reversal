# Devirtualized pseudocode — chain driver_14042fe89

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14042fe89` |
| seed | `0x781fe0aa6ecbd32f` |
| insns_emulated | `3457` |
| expected_insns | `874` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x13b2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 837 |
| raw mem_writes | 6073 |
| stmts after lifting | 1952 |
| constant-only writes before fold | 926 |
| constant-only writes after fold  | 926 |
| byte-stores coalesced | 94 |
| stmts killed by DCE | 428 |
| CSE duplicate RHS avoided | 60 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.68 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x5a
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x13b4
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
   t90 = (v4590 ^ v4588)
   t91 = (v4592 * v4588)
   t92 = (v4603 >> 0x3c)
   t93 = (v4612 >> 0x20)
   t94 = (v4614 >> (zext<64>(extract<7:0>(v4605)) & 0x3f))
   t95 = (v4621 ^ v4599)
   t96 = (v4628 * v4588)
   t97 = (v4635 ^ v4345)
   t98 = (v4657 - v4239)
   t99 = (v4675 + v4667)
  t100 = (v4689 ^ v4685)
  t101 = (v4691 * v4685)
  t102 = (v4702 >> 0x3c)
  t103 = (v4711 >> 0x20)
  t104 = (v4713 >> (zext<64>(extract<7:0>(v4704)) & 0x3f))
  t105 = (v4720 ^ v4698)
  t106 = (v4736 ^ v4734)
  t107 = (v4738 * v4734)
  t108 = (v4749 >> 0x3c)
  t109 = (v4758 >> 0x20)
  t110 = (v4760 >> (zext<64>(extract<7:0>(v4751)) & 0x3f))
  t111 = (v4727 * v4685)
  t112 = (v4767 ^ v4745)
  t113 = (v4778 * v4734)
  t114 = (v4785 ^ v4774)
  t115 = (v4798 ^ v4796)
  t116 = (v4800 * v4796)
  t117 = (v4811 >> 0x3c)
  t118 = (v4820 >> 0x20)
  t119 = (v4822 >> (zext<64>(extract<7:0>(v4813)) & 0x3f))
  t120 = (v4836 ^ v4789)
  t121 = (v4829 ^ v4807)
  t122 = (v4845 * v4796)
  t123 = (v4852 ^ v4774)
  t124 = (v4863 ^ v4856)
  t125 = (v4865 | v4838)
  t126 = (v4881 ^ v4879)
  t127 = (v4883 * v4879)
  t128 = (v4894 >> 0x3c)
  t129 = (v4903 >> 0x20)
  t130 = (v4905 >> (zext<64>(extract<7:0>(v4896)) & 0x3f))
  t131 = (v4912 ^ v4890)
  t132 = (v4919 * v4879)
  t133 = (v4926 ^ v4774)
  t134 = (v4937 ^ v4930)
  t135 = (v4971 - v4963)
  t136 = (v4939 | v4872)
  t137 = concat(0x0, ((v5010 == 1) ? 0x1 : 0x0))
  t138 = (v4687 ^ v5014)
  t139 = (v5016 * v5014)
  t140 = (v5027 >> 0x3c)
  t141 = (v5036 >> 0x20)
  t142 = (v5038 >> (zext<64>(extract<7:0>(v5029)) & 0x3f))
  t143 = (v5045 ^ v5023)
  t144 = (v5059 * v5014)
  t145 = (v5066 ^ v4774)
  t146 = (v5070 - v4239)
  t147 = (v5109 + v5101)
  t148 = (v4963 + v3100)
  t149 = (v5135 + v5127)
  t150 = (v5183 - v5190)
  t151 = (v5200 + v5192)
  t152 = (v5210 + v5190)
  t153 = (v5216 - v5214)
  t154 = (v5228 * v5218)
  t155 = (v5234 - v5214)
  t156 = (v5236 - v5230)
  t157 = (v5214 + v5258)
  t158 = (v5218 - v5258)
  t159 = (v5285 - v5190)
  t160 = (v5287 + v5278)
  t161 = (v5303 + v5295)
  t162 = (v5313 - v5210)
  t163 = (v5315 - v5230)
  t164 = (v5431 - v5424)
  t165 = (v5433 + v5441)
  t166 = (v5516 * v5443)
  t167 = zext<?>(v5529)
  t168 = zext<?>(v5532)
  t169 = zext<?>(v5542)
  t170 = zext<?>(v5545)
  t171 = zext<?>(v5553)
  t172 = zext<?>(v5562)
  t173 = zext<?>(v5571)
  t174 = zext<?>(v5579)
  t175 = zext<?>(v5588)
  t176 = zext<?>(v5591)
  t177 = zext<?>(v5600)
  t178 = (v5608 >> 0x18)
  t179 = zext<?>(v5617)
  t180 = zext<?>(v5620)
  t181 = (v5628 >> 0x17)
  t182 = zext<?>(v5637)
  t183 = concat(0x0, (((~(v5654) & ~(v5658)) == 1) ? 0x1 : 0x0))
  t184 = zext<?>(v5670)
  t185 = zext<?>(v5681)
  t186 = zext<?>(v5690)
  t187 = (v5691 << 0x18)
  t188 = (v5601 | v5701)
  t189 = zext<?>(v5715)
  t190 = (v5723 >> 0x30)
  t191 = (v3177 >> 0x2f)
  t192 = zext<?>(v5739)
  t193 = zext<?>(v5747)
  t194 = zext<?>(v5762)
  t195 = concat(0x0, ((v5768 == 1) ? 0x1 : 0x0))
  t196 = zext<?>(v5772)
  t197 = concat(0x0, (((~(v5789) & ~(v5793)) == 1) ? 0x1 : 0x0))
  t198 = zext<?>(v5797)
  t199 = zext<?>(v5805)
  t200 = concat(extract<63:16>(v5725), (extract<15:0>(v5725) + zext<?>(v5815)))
  t201 = zext<?>(v5829)
  t202 = zext<?>(v5838)
  t203 = (v5839 << 0x30)
  t204 = (v5708 & v5854)
  t205 = (v5856 | v5847)
  t206 = (v5424 + v5523)
  t207 = (v5889 - v5881)
  t208 = (v5891 + v5899)
  t209 = (v5443 - v5523)
  t210 = (v5939 + v5931)
  t211 = (v5983 - v5976)
  t212 = (v5993 + v5985)
  t213 = (v6019 * v5995)
  t214 = (v6059 & v6072)
  t215 = (v6072 >> 0x21)
  t216 = zext<?>(v6151)
  t217 = (v6164 >> 0x17)
  t218 = zext<?>(v6198)
  t219 = zext<?>(v6206)
  t220 = (v6214 >> 0x18)
  t221 = zext<?>(v6241)
  t222 = concat(0x0, (((~(v6259) & ~(v6263)) == 1) ? 0x1 : 0x0))
  t223 = zext<?>(v6284)
  t224 = zext<?>(v6295)
  t225 = zext<?>(v6319)
  t226 = (v6311 << 0x18)
  t227 = (v6207 | v6327)
  t228 = (v6341 >> 0x30)
  t229 = concat(0x0, (((~(v6382) & ~(v6386)) == 1) ? 0x1 : 0x0))
  t230 = zext<?>(v6390)
  t231 = concat(0x0, ((v6411 == 1) ? 0x1 : 0x0))
  t232 = zext<?>(v6415)
  t233 = zext<?>(v6423)
  t234 = zext<?>(v6556)
  t235 = zext<?>(v6565)
  t236 = (v6334 & v6582)
  t237 = (v6574 << 0x30)
  t238 = (v6584 | v6591)
  t239 = -(v6598)
  t240 = (v6635 + v6598)
  t241 = (v6690 | v6697)
  t242 = (v6699 * v6660)
  t243 = -(v6718)
  t244 = (v6785 - v6787)
  t245 = (v6797 + v6787)
  t246 = (v6718 - v6831)
  t247 = (v6831 + v6841)
  t248 = (v6875 - v6867)
  t249 = (v6897 * v6697)
  t250 = (v6905 * v6877)
  t251 = (v6841 + v6911)
  t252 = -(v6915)
  t253 = (v6877 - v6937)
  t254 = (v6937 + v6885)
  t255 = (v6911 + v6885)
  t256 = (v6598 - v6979)
  t257 = (v7062 + v4639)
  t258 = (v6887 - v6907)
  t259 = (v7103 + v7095)
  t260 = (v7125 + v7117)
  t261 = (v7147 + v7139)
  t262 = (v7169 + v7161)
  t263 = (v7191 + v6907)
  t264 = (v7239 + v7231)
  t265 = (v7241 + v5160)
  t266 = extract<63:56>(v2048)
  t267 = extract<55:48>(v2048)
  t268 = extract<47:40>(v2048)
  t269 = extract<39:32>(v2048)
  t270 = extract<31:24>(v2048)
  t271 = extract<23:16>(v2048)
  t272 = extract<15:8>(v2048)
  t273 = extract<63:56>(v2050)
  t274 = extract<55:48>(v2050)
  t275 = extract<47:40>(v2050)
  t276 = extract<39:32>(v2050)
  t277 = extract<31:24>(v2050)
  t278 = extract<23:16>(v2050)
  t279 = extract<15:8>(v2050)
  t280 = extract<63:56>(v2054)
  t281 = extract<55:48>(v2054)
  t282 = extract<47:40>(v2054)
  t283 = extract<39:32>(v2054)
  t284 = extract<31:24>(v2054)
  t285 = extract<23:16>(v2054)
  t286 = extract<15:8>(v2054)
  t287 = extract<63:56>(v2058)
  t288 = extract<55:48>(v2058)
  t289 = extract<47:40>(v2058)
  t290 = extract<39:32>(v2058)
  t291 = extract<31:24>(v2058)
  t292 = extract<23:16>(v2058)
  t293 = extract<15:8>(v2058)
  t294 = extract<63:56>(v2056)
  t295 = extract<55:48>(v2056)
  t296 = extract<47:40>(v2056)
  t297 = extract<39:32>(v2056)
  t298 = extract<31:24>(v2056)
  t299 = extract<23:16>(v2056)
  t300 = extract<15:8>(v2056)
  t301 = extract<63:56>(v2051)
  t302 = extract<55:48>(v2051)
  t303 = extract<47:40>(v2051)
  t304 = extract<39:32>(v2051)
  t305 = extract<31:24>(v2051)
  t306 = extract<23:16>(v2051)
  t307 = extract<15:8>(v2051)
  t308 = extract<63:56>(v2053)
  t309 = extract<55:48>(v2053)
  t310 = extract<47:40>(v2053)
  t311 = extract<39:32>(v2053)
  t312 = extract<31:24>(v2053)
  t313 = extract<23:16>(v2053)
  t314 = extract<15:8>(v2053)
  t315 = extract<63:56>(v2055)
  t316 = extract<55:48>(v2055)
  t317 = extract<47:40>(v2055)
  t318 = extract<39:32>(v2055)
  t319 = extract<31:24>(v2055)
  t320 = extract<23:16>(v2055)
  t321 = extract<15:8>(v2055)
  t322 = extract<63:56>(v2057)
  t323 = extract<55:48>(v2057)
  t324 = extract<47:40>(v2057)
  t325 = extract<39:32>(v2057)
  t326 = extract<31:24>(v2057)
  t327 = extract<23:16>(v2057)
  t328 = extract<15:8>(v2057)
  t329 = extract<63:56>(v2403)
  t330 = extract<55:48>(v2403)
  t331 = extract<47:40>(v2403)
  t332 = extract<39:32>(v2403)
  t333 = extract<31:24>(v2403)
  t334 = extract<23:16>(v2403)
  t335 = extract<15:8>(v2403)
  t336 = extract<63:56>(v2059)
  t337 = extract<55:48>(v2059)
  t338 = extract<47:40>(v2059)
  t339 = extract<39:32>(v2059)
  t340 = extract<31:24>(v2059)
  t341 = extract<23:16>(v2059)
  t342 = extract<15:8>(v2059)
  t343 = extract<63:56>(v2049)
  t344 = extract<55:48>(v2049)
  t345 = extract<47:40>(v2049)
  t346 = extract<39:32>(v2049)
  t347 = extract<31:24>(v2049)
  t348 = extract<23:16>(v2049)
  t349 = extract<15:8>(v2049)
  t350 = extract<63:56>(v2792)
  t351 = extract<55:48>(v2792)
  t352 = extract<47:40>(v2792)
  t353 = extract<39:32>(v2792)
  t354 = extract<31:24>(v2792)
  t355 = extract<23:16>(v2792)
  t356 = extract<15:8>(v2792)
  t357 = extract<63:56>(v3136)
  t358 = extract<55:48>(v3136)
  t359 = extract<47:40>(v3136)
  t360 = extract<39:32>(v3136)
  t361 = extract<31:24>(v3136)
  t362 = extract<23:16>(v3136)
  t363 = extract<15:8>(v3136)
  t364 = extract<63:56>(v3149)
  t365 = extract<55:48>(v3149)
  t366 = extract<47:40>(v3149)
  t367 = extract<39:32>(v3149)
  t368 = extract<31:24>(v3149)
  t369 = extract<23:16>(v3149)
  t370 = extract<15:8>(v3149)
  t371 = extract<63:56>(v3164)
  t372 = extract<55:48>(v3164)
  t373 = extract<47:40>(v3164)
  t374 = extract<39:32>(v3164)
  t375 = extract<31:24>(v3164)
  t376 = extract<23:16>(v3164)
  t377 = extract<15:8>(v3164)
  t378 = extract<63:56>(v3181)
  t379 = extract<55:48>(v3181)
  t380 = extract<47:40>(v3181)
  t381 = extract<39:32>(v3181)
  t382 = extract<31:24>(v3181)
  t383 = extract<23:16>(v3181)
  t384 = extract<15:8>(v3181)
  t385 = extract<63:56>(v3207)
  t386 = extract<55:48>(v3207)
  t387 = extract<47:40>(v3207)
  t388 = extract<39:32>(v3207)
  t389 = extract<31:24>(v3207)
  t390 = extract<23:16>(v3207)
  t391 = extract<15:8>(v3207)
  t392 = extract<63:56>(v3220)
  t393 = extract<55:48>(v3220)
  t394 = extract<47:40>(v3220)
  t395 = extract<39:32>(v3220)
  t396 = extract<31:24>(v3220)
  t397 = extract<23:16>(v3220)
  t398 = extract<15:8>(v3220)
  t399 = extract<63:56>(v3233)
  t400 = extract<55:48>(v3233)
  t401 = extract<47:40>(v3233)
  t402 = extract<39:32>(v3233)
  t403 = extract<31:24>(v3233)
  t404 = extract<23:16>(v3233)
  t405 = extract<15:8>(v3233)
  t406 = extract<63:56>(v3246)
  t407 = extract<55:48>(v3246)
  t408 = extract<47:40>(v3246)
  t409 = extract<39:32>(v3246)
  t410 = extract<31:24>(v3246)
  t411 = extract<23:16>(v3246)
  t412 = extract<15:8>(v3246)
  t413 = (extract<31:0>(v4117) & 0x1)
  t414 = extract<63:56>(v4173)
  t415 = extract<55:48>(v4173)
  t416 = extract<47:40>(v4173)
  t417 = extract<39:32>(v4173)
  t418 = extract<31:24>(v4172)
  t419 = extract<23:16>(v4172)
  t420 = extract<15:8>(v4172)
  t421 = extract<63:56>(v4639)
  t422 = extract<55:48>(v4639)
  t423 = extract<47:40>(v4639)
  t424 = extract<39:32>(v4639)
  t425 = extract<31:24>(v4639)
  t426 = extract<23:16>(v4639)
  t427 = extract<15:8>(v4639)
  t428 = extract<63:56>(v5160)
  t429 = extract<55:48>(v5160)
  t430 = extract<47:40>(v5160)
  t431 = extract<39:32>(v5160)
  t432 = extract<31:24>(v5160)
  t433 = extract<23:16>(v5160)
  t434 = extract<15:8>(v5160)
  t435 = extract<63:56>(v5397)
  t436 = extract<55:48>(v5397)
  t437 = extract<47:40>(v5397)
  t438 = extract<39:32>(v5397)
  t439 = extract<31:24>(v5397)
  t440 = extract<23:16>(v5397)
  t441 = extract<15:8>(v5397)
  t442 = extract<31:0>(v3177)
  t443 = (v5529 & 0xffffff)
  t444 = (v5542 & 0x4f705)
  t445 = (v5545 + v5545)
  t446 = (0x4f705 + extract<31:0>(v3177))
  t447 = (v5562 & 0xffffff)
  t448 = -(v5553)
  t449 = extract<31:0>((v5580 + v3177))
  t450 = (v5588 + 0x4f705)
  t451 = (v5591 & 0xffffff)
  t452 = extract<31:0>(v5610)
  t453 = (v5617 & 0xffffff)
  t454 = (extract<31:0>(v5630) & 0x32c042)
  t455 = (v5600 - v5571)
  t456 = (v5571 - v5532)
  t457 = ((extract<31:0>(v5610) + 0x196021) + zext<?>(v5664))
  t458 = (v5670 - v5637)
  t459 = (v5681 - extract<31:0>(v5660))
  t460 = (v5690 & 0xffffff)
  t461 = (extract<31:0>(v5732) & 0x32e6)
  t462 = (v5670 & 0xffffff)
  t463 = (v5637 | extract<31:0>(v5660))
  t464 = (extract<31:0>(v5770) & extract<31:0>(v5660))
  t465 = (v5715 - v5747)
  t466 = (extract<31:0>(v5795) | v5772)
  t467 = (v5797 | v5739)
  t468 = (v5747 - v5620)
  t469 = (extract<31:0>(v5821) - v5805)
  t470 = (v5829 + 0x1973)
  t471 = extract<63:56>(v5863)
  t472 = extract<55:48>(v5863)
  t473 = extract<47:40>(v5863)
  t474 = extract<39:32>(v5863)
  t475 = extract<31:24>(v5863)
  t476 = extract<23:16>(v5863)
  t477 = extract<15:8>(v5863)
  t478 = extract<63:56>(v5955)
  t479 = extract<55:48>(v5955)
  t480 = extract<47:40>(v5955)
  t481 = extract<39:32>(v5955)
  t482 = extract<31:24>(v5955)
  t483 = extract<23:16>(v5955)
  t484 = extract<15:8>(v5955)
  t485 = extract<63:56>(v6040)
  t486 = extract<55:48>(v6040)
  t487 = extract<47:40>(v6040)
  t488 = extract<39:32>(v6040)
  t489 = extract<31:24>(v6040)
  t490 = extract<23:16>(v6040)
  t491 = extract<15:8>(v6040)
  t492 = extract<31:0>(v6134)
  t493 = (v6151 & 0xffffff)
  t494 = extract<31:0>(v6216)
  t495 = -(v6198)
  t496 = (v6241 + extract<31:0>(v6265))
  t497 = (v6284 & 0xffffff)
  t498 = (0xffffff & v6284)
  t499 = -(v6295)
  t500 = (extract<31:0>(v6216) + extract<31:0>(v6265))
  t501 = (v6390 & 0xffffff)
  t502 = (extract<31:0>(v6413) & extract<31:0>(v6265))
  t503 = (v6415 | extract<31:0>(v6388))
  t504 = extract<63:56>(v6448)
  t505 = extract<55:48>(v6448)
  t506 = extract<47:40>(v6448)
  t507 = extract<39:32>(v6448)
  t508 = extract<31:24>(v6448)
  t509 = extract<23:16>(v6448)
  t510 = extract<15:8>(v6448)
  t511 = extract<63:56>(v6461)
  t512 = extract<55:48>(v6461)
  t513 = extract<47:40>(v6461)
  t514 = extract<39:32>(v6461)
  t515 = extract<31:24>(v6461)
  t516 = extract<23:16>(v6461)
  t517 = extract<15:8>(v6461)
  t518 = extract<63:56>(v6474)
  t519 = extract<55:48>(v6474)
  t520 = extract<47:40>(v6474)
  t521 = extract<39:32>(v6474)
  t522 = extract<31:24>(v6474)
  t523 = extract<23:16>(v6474)
  t524 = extract<15:8>(v6474)
  t525 = extract<63:56>(v6487)
  t526 = extract<55:48>(v6487)
  t527 = extract<47:40>(v6487)
  t528 = extract<39:32>(v6487)
  t529 = extract<31:24>(v6487)
  t530 = extract<23:16>(v6487)
  t531 = extract<15:8>(v6487)
  t532 = extract<31:0>(v6343)
  t533 = (v6556 + v6423)
  t534 = extract<63:56>(v6639)
  t535 = extract<55:48>(v6639)
  t536 = extract<47:40>(v6639)
  t537 = extract<39:32>(v6639)
  t538 = extract<31:24>(v6639)
  t539 = extract<23:16>(v6639)
  t540 = extract<15:8>(v6639)
  t541 = extract<63:56>(v6766)
  t542 = extract<55:48>(v6766)
  t543 = extract<47:40>(v6766)
  t544 = extract<39:32>(v6766)
  t545 = extract<31:24>(v6766)
  t546 = extract<23:16>(v6766)
  t547 = extract<15:8>(v6766)
  t548 = extract<63:56>(v6801)
  t549 = extract<55:48>(v6801)
  t550 = extract<47:40>(v6801)
  t551 = extract<39:32>(v6801)
  t552 = extract<31:24>(v6801)
  t553 = extract<23:16>(v6801)
  t554 = extract<15:8>(v6801)
  t555 = extract<63:56>(v6710)
  t556 = extract<55:48>(v6710)
  t557 = extract<47:40>(v6710)
  t558 = extract<39:32>(v6710)
  t559 = extract<31:24>(v6710)
  t560 = extract<23:16>(v6710)
  t561 = extract<15:8>(v6710)
  t562 = extract<63:56>(v7041)
  t563 = extract<55:48>(v7041)
  t564 = extract<47:40>(v7041)
  t565 = extract<39:32>(v7041)
  t566 = extract<31:24>(v7041)
  t567 = extract<23:16>(v7041)
  t568 = extract<15:8>(v7041)
  t569 = extract<63:56>(v7070)
  t570 = extract<55:48>(v7070)
  t571 = extract<47:40>(v7070)
  t572 = extract<39:32>(v7070)
  t573 = extract<31:24>(v7070)
  t574 = extract<23:16>(v7070)
  t575 = extract<15:8>(v7070)
  t576 = extract<7:0>(v7317)
  t577 = (0x2 * extract<7:0>(v7317))
  t578 = (0x3 * extract<7:0>(v7317))
  t579 = (0x4 * extract<7:0>(v7317))
  t580 = (0x5 * extract<7:0>(v7317))
  t581 = (0x6 * extract<7:0>(v7317))
  t582 = (0x7 * extract<7:0>(v7317))
  t583 = (0x8 * extract<7:0>(v7317))
  t584 = (0x9 * extract<7:0>(v7317))
  t585 = (0xa * extract<7:0>(v7317))
  t586 = (0xb * extract<7:0>(v7317))
  t587 = (0xc * extract<7:0>(v7317))
  t588 = (0xd * extract<7:0>(v7317))
  t589 = (0xe * extract<7:0>(v7317))
  t590 = (0xf * extract<7:0>(v7317))
  t591 = (0x10 * extract<7:0>(v7317))
  t592 = (0x11 * extract<7:0>(v7317))
  t593 = (0x12 * extract<7:0>(v7317))
  t594 = (0x13 * extract<7:0>(v7317))
  t595 = (0x14 * extract<7:0>(v7317))
  t596 = (0x15 * extract<7:0>(v7317))
  t597 = (0x16 * extract<7:0>(v7317))
  t598 = (0x17 * extract<7:0>(v7317))
  t599 = (0x18 * extract<7:0>(v7317))
  t600 = (0x19 * extract<7:0>(v7317))
  t601 = (0x1a * extract<7:0>(v7317))
  t602 = (0x1b * extract<7:0>(v7317))
  t603 = (0x1c * extract<7:0>(v7317))
  t604 = (0x1d * extract<7:0>(v7317))
  t605 = (0x1e * extract<7:0>(v7317))
  t606 = (0x1f * extract<7:0>(v7317))
  t607 = (0x20 * extract<7:0>(v7317))
  t608 = (0x21 * extract<7:0>(v7317))
  t609 = (0x22 * extract<7:0>(v7317))
  t610 = (0x23 * extract<7:0>(v7317))
  t611 = (0x24 * extract<7:0>(v7317))
  t612 = (0x25 * extract<7:0>(v7317))
  t613 = (0x26 * extract<7:0>(v7317))
  t614 = (0x27 * extract<7:0>(v7317))
  t615 = (0x28 * extract<7:0>(v7317))
  t616 = (0x29 * extract<7:0>(v7317))
  t617 = (0x2a * extract<7:0>(v7317))
  t618 = (0x2b * extract<7:0>(v7317))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142abd99c: mov rax, qword ptr [r12]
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

    // 0x140595f22: imul r10, rdi
    r10 = v2921;

    // 0x140595f4a: mov r15, r8
    r15 = v2836;

    // 0x140595f80: mov rbx, r8
    rbx = v3032;

    // 0x140595f93: sub rsi, rdx
    rsi = v3045;

    // 0x140595fa3: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x140595fb2: add r10, rdx
    r10 = v3084;

    // 0x140595fb5: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x140595fc5: add r10, r8
    r10 = v3092;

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

    // 0x1405960ac: mov rsi, r11
    rsi = v2794;

    // 0x1405960b2: sub r8, r9
    r8 = v3361;

    // 0x1405960c5: add rcx, r9
    rcx = v3387;

    // 0x1405960d9: add r8, r11
    r8 = v3413;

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

    // 0x140596490: or rcx, r8
    rcx = t88;

    // 0x140596498: sete al
    rax = t89;

    // 0x14059649e: mov rsi, rax
    rsi = v4568;

    // 0x1405964af: mov rdx, r13
    rdx = v3177;

    // 0x1405964b2: xor rdx, rax
    rdx = t90;

    // 0x1405964b5: imul rdx, rax
    rdx = t91;

    // 0x1405964b9: mov rcx, rdx
    rcx = v4599;

    // 0x1405964bc: shr rcx, 0x3c
    rcx = t92;

    // 0x1405964c0: mov r8, rdx
    r8 = v4599;

    // 0x1405964c3: shr r8, 0x20
    r8 = t93;

    // 0x1405964c7: shr r8, cl
    r8 = t94;

    // 0x1405964ca: xor r8, rdx
    r8 = t95;

    // 0x1405964cd: imul r8, rax
    r8 = t96;

    // 0x1405964d1: xor r8, rdi
    r8 = t97;

    // 0x1405964db: mov rcx, r8
    rcx = v4639;

    // 0x1405964de: sub rcx, r12
    rcx = t98;

    // 0x1405964e1: sub rcx, r14
    rcx = v4659;

    // 0x1405964ee: add r10, rcx
    r10 = t99;

    // 0x1405964fb: mov rax, qword ptr [rbp - 0x20]
    rax = v3164;

    // 0x1405964ff: mov rdx, rax
    rdx = v4687;

    // 0x140596502: xor rdx, r8
    rdx = t100;

    // 0x140596505: imul rdx, r8
    rdx = t101;

    // 0x140596509: mov rcx, rdx
    rcx = v4698;

    // 0x14059650c: shr rcx, 0x3c
    rcx = t102;

    // 0x140596510: mov rdi, rdx
    rdi = v4698;

    // 0x140596513: shr rdi, 0x20
    rdi = t103;

    // 0x140596517: shr rdi, cl
    rdi = t104;

    // 0x14059651a: xor rdi, rdx
    rdi = t105;

    // 0x140596527: mov r11, rax
    r11 = v4687;

    // 0x14059652a: xor r11, rdx
    r11 = t106;

    // 0x14059652d: imul r11, rdx
    r11 = t107;

    // 0x140596531: mov rcx, r11
    rcx = v4745;

    // 0x140596534: shr rcx, 0x3c
    rcx = t108;

    // 0x140596538: mov r9, r11
    r9 = v4745;

    // 0x14059653b: shr r9, 0x20
    r9 = t109;

    // 0x14059653f: shr r9, cl
    r9 = t110;

    // 0x140596542: imul rdi, r8
    rdi = t111;

    // 0x140596546: xor r9, r11
    r9 = t112;

    // 0x140596549: imul r9, rdx
    r9 = t113;

    // 0x14059654d: xor r9, rdi
    r9 = t114;

    // 0x14059655a: mov r8, rax
    r8 = v4687;

    // 0x14059655d: xor r8, rdx
    r8 = t115;

    // 0x140596560: imul r8, rdx
    r8 = t116;

    // 0x140596564: mov rcx, r8
    rcx = v4807;

    // 0x140596567: shr rcx, 0x3c
    rcx = t117;

    // 0x14059656b: mov rbx, r8
    rbx = v4807;

    // 0x14059656e: shr rbx, 0x20
    rbx = t118;

    // 0x140596572: shr rbx, cl
    rbx = t119;

    // 0x14059657f: xor rcx, r9
    rcx = t120;

    // 0x140596582: xor rbx, r8
    rbx = t121;

    // 0x140596585: imul rbx, rdx
    rbx = t122;

    // 0x140596589: xor rbx, rdi
    rbx = t123;

    // 0x140596596: xor r11, rbx
    r11 = t124;

    // 0x140596599: or r11, rcx
    r11 = t125;

    // 0x1405965a6: mov r8, rax
    r8 = v4687;

    // 0x1405965a9: xor r8, rdx
    r8 = t126;

    // 0x1405965ac: imul r8, rdx
    r8 = t127;

    // 0x1405965b0: mov rcx, r8
    rcx = v4890;

    // 0x1405965b3: shr rcx, 0x3c
    rcx = t128;

    // 0x1405965b7: mov r9, r8
    r9 = v4890;

    // 0x1405965ba: shr r9, 0x20
    r9 = t129;

    // 0x1405965be: shr r9, cl
    r9 = t130;

    // 0x1405965c1: xor r9, r8
    r9 = t131;

    // 0x1405965c4: imul r9, rdx
    r9 = t132;

    // 0x1405965c8: xor r9, rdi
    r9 = t133;

    // 0x1405965d5: xor rcx, r9
    rcx = t134;

    // 0x1405965dc: mov rbx, qword ptr [rbp - 0x10]
    rbx = v3034;

    // 0x1405965e9: add r8, r12
    r8 = v4239;

    // 0x1405965f6: sub r9, r8
    r9 = t135;

    // 0x140596607: or rcx, r11
    rcx = t136;

    // 0x14059660a: sete r15b
    r15 = t137;

    // 0x140596618: xor rax, rsi
    rax = t138;

    // 0x14059661b: imul rax, rsi
    rax = t139;

    // 0x14059661f: mov rcx, rax
    rcx = v5023;

    // 0x140596622: shr rcx, 0x3c
    rcx = t140;

    // 0x140596626: mov r11, rax
    r11 = v5023;

    // 0x140596629: shr r11, 0x20
    r11 = t141;

    // 0x14059662d: shr r11, cl
    r11 = t142;

    // 0x140596633: xor r11, rax
    r11 = t143;

    // 0x140596636: imul r11, rsi
    r11 = t144;

    // 0x14059663a: xor r11, rdi
    r11 = t145;

    // 0x14059663d: sub r11, r12
    r11 = t146;

    // 0x140596640: sub r11, r14
    r11 = v5077;

    // 0x140596643: sub r11, r10
    r11 = v5085;

    // 0x140596646: sub r11, r9
    r11 = v5093;

    // 0x140596653: add rax, r11
    rax = t147;

    // 0x140596656: add r8, qword ptr [rbp - 0x80]
    r8 = t148;

    // 0x14059665a: add r8, r9
    r8 = v5119;

    // 0x140596667: add rcx, r8
    rcx = t149;

    // 0x140596672: add rcx, rax
    rcx = v5137;

    // 0x140596683: mov r14, qword ptr [rbp - 0x48]
    r14 = v3359;

    // 0x14059668a: mov r11, qword ptr [rbp - 0x60]
    r11 = v3207;

    // 0x14059668e: sub rax, r11
    rax = t150;

    // 0x14059669b: add rcx, rax
    rcx = t151;

    // 0x14059669e: imul rcx, qword ptr [rbp - 0x68]
    rcx = v5202;

    // 0x1405966a3: lea rax, [rcx + r11]
    rax = t152;

    // 0x1405966a7: mov r9, qword ptr [rbp - 0x40]
    r9 = v3136;

    // 0x1405966ab: sub r9, rax
    r9 = t153;

    // 0x1405966ae: mov rbx, qword ptr [rbp - 0x38]
    rbx = v4173;

    // 0x1405966b2: mov rsi, rbx
    rsi = v5226;

    // 0x1405966b5: imul rsi, r9
    rsi = t154;

    // 0x1405966b9: mov rdi, qword ptr [rbp - 0x78]
    rdi = v2792;

    // 0x1405966bd: sub rdi, rax
    rdi = t155;

    // 0x1405966c0: sub rdi, rsi
    rdi = t156;

    // 0x1405966c3: mov r8, qword ptr [rbp - 0x50]
    r8 = v4540;

    // 0x1405966cb: lea rdx, [rsi + rdi]
    rdx = v5230;

    // 0x1405966cf: add rax, rdx
    rax = t157;

    // 0x1405966d2: sub r9, rdx
    r9 = t158;

    // 0x1405966e2: mov r10, qword ptr [rbp - 0x28]
    r10 = v3071;

    // 0x1405966e6: sub r10, r11
    r10 = t159;

    // 0x1405966e9: add r10, rdx
    r10 = t160;

    // 0x1405966f6: add r12, r10
    r12 = t161;

    // 0x1405966f9: mov rdx, r12
    rdx = v5305;

    // 0x1405966fc: sub rdx, rcx
    rdx = t162;

    // 0x1405966ff: sub rdx, rsi
    rdx = t163;

    // 0x140596702: sub rdx, rdi
    rdx = v5323;

    // 0x140596705: mov rcx, r9
    rcx = v5268;

    // 0x140596708: mov rdi, qword ptr [rbp - 0x58]
    rdi = v4568;

    // 0x140596710: add rax, rcx
    rax = v5260;

    // 0x140596713: sub rdx, rcx
    rdx = v5331;

    // 0x140596716: sub r9, rcx
    r9 = v5268;

    // 0x14059671e: add rax, rdx
    rax = v5347;

    // 0x140596721: mov rcx, r9
    rcx = v5363;

    // 0x140596724: sub rcx, rdx
    rcx = v5383;

    // 0x14059672b: add rcx, rax
    rcx = v5375;

    // 0x140596732: mov rcx, r14
    rcx = v5181;

    // 0x140596746: mov r14, qword ptr [rbp - 0x30]
    r14 = v3149;

    // 0x14059674a: sub r14, r15
    r14 = t164;

    // 0x140596757: add r14, rcx
    r14 = t165;

    // 0x140596764: or rdi, r8
    rdi = v5252;

    // 0x14059676b: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2869;

    // 0x14059676f: or rsi, rax
    rsi = v5453;

    // 0x140596772: or rsi, rdi
    rsi = v5471;

    // 0x140596779: or rsi, rbx
    rsi = v5226;

    // 0x14059677c: imul rsi, r14
    rsi = t166;

    // 0x140596786: mov edi, r13d
    rdi = t167;

    // 0x140596789: and edi, r10d
    rdi = t168;

    // 0x140596792: mov ecx, r13d
    rcx = t169;

    // 0x140596795: and ecx, r11d
    rcx = t170;

    // 0x140596798: add ecx, ecx
    rcx = t171;

    // 0x14059679a: add r11d, r13d
    r11 = t172;

    // 0x14059679d: and r11d, r10d
    r11 = t173;

    // 0x1405967a0: neg ecx
    rcx = t174;

    // 0x1405967a2: lea eax, [rcx + r13]
    rax = t175;

    // 0x1405967a6: add eax, 0x4f705
    rax = t176;

    // 0x1405967ab: and eax, r10d
    rax = t177;

    // 0x1405967ae: mov rcx, r13
    rcx = v3177;

    // 0x1405967b1: shr rcx, 0x18
    rcx = t178;

    // 0x1405967b5: mov r9d, ecx
    r9 = t179;

    // 0x1405967b8: and r9d, r10d
    r9 = t180;

    // 0x1405967bb: mov r8, r13
    r8 = v3177;

    // 0x1405967be: shr r8, 0x17
    r8 = t181;

    // 0x1405967c2: and r8d, 0x32c042
    r8 = t182;

    // 0x1405967ce: seta bl
    rbx = t183;

    // 0x1405967d4: adc ecx, 0x196021
    rcx = t184;

    // 0x1405967da: mov edx, ecx
    rdx = t184;

    // 0x1405967dc: sub edx, r8d
    rdx = t185;

    // 0x1405967df: sub edx, ebx
    rdx = t186;

    // 0x1405967e1: mov r11d, edx
    r11 = t186;

    // 0x1405967e4: shl rdx, 0x18
    rdx = t187;

    // 0x1405967e8: or rax, rdx
    rax = t188;

    // 0x1405967eb: and r11d, r10d
    r11 = t189;

    // 0x1405967ee: mov rdi, r13
    rdi = v3177;

    // 0x1405967f1: shr rdi, 0x30
    rdi = t190;

    // 0x1405967f5: shr r13, 0x2f
    r13 = t191;

    // 0x1405967f9: and r13d, 0x32e6
    r13 = t192;

    // 0x140596800: and ecx, r10d
    rcx = t193;

    // 0x140596805: or r8d, ebx
    r8 = t194;

    // 0x140596808: sete dl
    rdx = t195;

    // 0x14059680b: and edx, ebx
    rdx = t196;

    // 0x140596812: seta bl
    rbx = t197;

    // 0x140596815: or ebx, edx
    rbx = t198;

    // 0x140596817: or ebx, r13d
    rbx = t199;

    // 0x14059681d: adc di, 0
    rdi = t200;

    // 0x140596821: sub edi, ebx
    rdi = t201;

    // 0x140596823: add edi, 0x1973
    rdi = t202;

    // 0x140596829: shl rdi, 0x30
    rdi = t203;

    // 0x140596837: and rax, rdx
    rax = t204;

    // 0x14059683a: or rax, rdi
    rax = t205;

    // 0x140596844: add r15, rsi
    r15 = t206;

    // 0x140596847: mov rcx, rax
    rcx = v5863;

    // 0x14059684a: sub rcx, r15
    rcx = t207;

    // 0x140596857: add rcx, rax
    rcx = t208;

    // 0x14059685a: sub r14, rsi
    r14 = t209;

    // 0x14059685d: mov rdi, qword ptr [rbp - 8]
    rdi = v4981;

    // 0x140596865: sub r14, rcx
    r14 = v5909;

    // 0x140596868: add rcx, r15
    rcx = v5881;

    // 0x140596875: add rax, rcx
    rax = t210;

    // 0x140596878: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5052;

    // 0x140596880: add rax, r14
    rax = v5941;

    // 0x140596898: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3181;

    // 0x14059689f: sub rdx, rax
    rdx = t211;

    // 0x1405968ac: add rcx, rdx
    rcx = t212;

    // 0x1405968af: mov rdx, rdi
    rdx = v5917;

    // 0x1405968b2: or rdx, rsi
    rdx = v5949;

    // 0x1405968b5: or rdx, qword ptr [rbp - 0x38]
    rdx = v4173;

    // 0x1405968b9: or rdx, qword ptr [rbp - 0x18]
    rdx = v6012;

    // 0x1405968bd: imul rdx, rcx
    rdx = t213;

    // 0x1405968ce: add rcx, rdx
    rcx = v6026;

    // 0x1405968df: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3194;

    // 0x1405968e3: mov rcx, rdx
    rcx = v6061;

    // 0x1405968e9: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3233;

    // 0x1405968f0: and rax, rdi
    rax = t214;

    // 0x1405968f7: mov rcx, rdx
    rcx = v6061;

    // 0x140596901: shr rdi, 0x21
    rdi = t215;

    // 0x14059690e: add rdi, rax
    rdi = v6081;

    // 0x140596913: mov r11, qword ptr [rbp - 0x78]
    r11 = v2792;

    // 0x14059691c: lea r14d, [rdi + r11]
    r14 = t216;

    // 0x140596920: mov r15d, r14d
    r15 = t216;

    // 0x140596923: sub r14d, eax
    r14 = t216;

    // 0x140596926: mov rcx, r11
    rcx = v6134;

    // 0x140596929: shr rcx, 0x17
    rcx = t217;

    // 0x14059692d: mov rax, rdi
    rax = v6124;

    // 0x14059693b: and r15d, r10d
    r15 = t218;

    // 0x14059693e: and r14d, r10d
    r14 = t219;

    // 0x140596941: mov r13, r11
    r13 = v6134;

    // 0x140596944: shr r13, 0x18
    r13 = t220;

    // 0x140596948: mov r8, rdi
    r8 = v6124;

    // 0x140596955: add r8d, r13d
    r8 = t221;

    // 0x14059695d: seta dl
    rdx = t222;

    // 0x14059696a: add r8d, edx
    r8 = t223;

    // 0x14059696d: mov esi, r8d
    rsi = t223;

    // 0x140596970: and esi, r10d
    rsi = t224;

    // 0x140596973: sub r8d, eax
    r8 = t223;

    // 0x140596976: sub r8d, r9d
    r8 = t223;

    // 0x140596979: and r10d, r8d
    r10 = t225;

    // 0x14059697c: shl r8, 0x18
    r8 = t226;

    // 0x140596980: or r14, r8
    r14 = t227;

    // 0x140596983: mov r8, r11
    r8 = v6134;

    // 0x140596986: shr r8, 0x30
    r8 = t228;

    // 0x14059698a: mov r15, rdi
    r15 = v6124;

    // 0x14059699c: seta cl
    rcx = t229;

    // 0x14059699f: add r13d, edx
    r13 = t230;

    // 0x1405969ab: sete bl
    rbx = t231;

    // 0x1405969ae: and ebx, edx
    rbx = t232;

    // 0x1405969b0: or ebx, ecx
    rbx = t233;

    // 0x1405969b7: mov r13, qword ptr [rbp - 0xb8]
    r13 = v2673;

    // 0x1405969be: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5160;

    // 0x1405969c6: mov rsi, qword ptr [rbp - 0x40]
    rsi = v5397;

    // 0x1405969ce: mov rsi, qword ptr [rbp - 0x88]
    rsi = v5955;

    // 0x1405969d9: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6040;

    // 0x1405969fd: add r15d, r8d
    r15 = t234;

    // 0x140596a00: add r15d, ebx
    r15 = t235;

    // 0x140596a03: sub r15d, edx
    r15 = t235;

    // 0x140596a10: and r14, rax
    r14 = t236;

    // 0x140596a13: shl r15, 0x30
    r15 = t237;

    // 0x140596a17: or r14, r15
    r14 = t238;

    // 0x140596a1a: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3002;

    // 0x140596a21: or rdx, qword ptr [rbp - 0x28]
    rdx = v6605;

    // 0x140596a25: mov r10, qword ptr [rbp - 0x10]
    r10 = v5052;

    // 0x140596a29: or rdx, r10
    rdx = v6607;

    // 0x140596a2c: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3194;

    // 0x140596a30: mov rax, rcx
    rax = v6623;

    // 0x140596a33: sub rax, r14
    rax = t239;

    // 0x140596a36: imul rax, rdx
    rax = v6627;

    // 0x140596a3a: add rax, r14
    rax = t240;

    // 0x140596a46: sub r11, rax
    r11 = v6134;

    // 0x140596a49: mov rdi, qword ptr [rbp - 8]
    rdi = v4981;

    // 0x140596a4d: mov rcx, rdi
    rcx = v6668;

    // 0x140596a50: mov rsi, qword ptr [rbp - 0x68]
    rsi = v4071;

    // 0x140596a54: or rcx, rsi
    rcx = v6672;

    // 0x140596a57: or rcx, r10
    rcx = v6674;

    // 0x140596a5a: mov rbx, qword ptr [rbp - 0x30]
    rbx = v5471;

    // 0x140596a5e: or rcx, rbx
    rcx = v6681;

    // 0x140596a61: mov r8, qword ptr [rbp - 0x38]
    r8 = v4173;

    // 0x140596a65: or rcx, r8
    rcx = t241;

    // 0x140596a68: imul rcx, r11
    rcx = t242;

    // 0x140596a6c: add rcx, rax
    rcx = v6706;

    // 0x140596a6f: mov r9, qword ptr [rbp - 0x60]
    r9 = v3207;

    // 0x140596a73: sub rax, r9
    rax = t243;

    // 0x140596a7a: sub r12, rax
    r12 = v5305;

    // 0x140596a81: add r12, rax
    r12 = v6728;

    // 0x140596a84: lea rax, [r12 + r9]
    rax = v6718;

    // 0x140596a8f: add r12, rax
    r12 = v6752;

    // 0x140596a99: mov rax, qword ptr [rbp - 0xd0]
    rax = v3220;

    // 0x140596aa0: mov rdi, qword ptr [rbp - 0x90]
    rdi = v5863;

    // 0x140596aa7: sub rax, rdi
    rax = t244;

    // 0x140596aaa: imul rax, rdx
    rax = v6789;

    // 0x140596aae: add rax, rdi
    rax = t245;

    // 0x140596abf: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3427;

    // 0x140596ac6: sub r9, rdx
    r9 = t246;

    // 0x140596ac9: imul r9, rsi
    r9 = v6833;

    // 0x140596ad7: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v3788;

    // 0x140596aec: add rax, rcx
    rax = v6853;

    // 0x140596aef: imul rax, rsi
    rax = v6855;

    // 0x140596af3: add rdx, r9
    rdx = t247;

    // 0x140596af6: mov r10, qword ptr [rbp - 0xd8]
    r10 = v3246;

    // 0x140596afd: sub r10, rdx
    r10 = t248;

    // 0x140596b00: mov r11, rdx
    r11 = v6867;

    // 0x140596b13: mov rdx, r8
    rdx = v6697;

    // 0x140596b16: imul rsi, r8
    rsi = t249;

    // 0x140596b1a: imul rdx, r10
    rdx = t250;

    // 0x140596b1e: add r9, rdx
    r9 = t251;

    // 0x140596b21: neg r9
    r9 = t252;

    // 0x140596b24: mov r15, qword ptr [rbp - 0x50]
    r15 = v4540;

    // 0x140596b2c: lea r8, [rdx + r9]
    r8 = v6911;

    // 0x140596b30: sub r10, r8
    r10 = t253;

    // 0x140596b33: add r8, r11
    r8 = t254;

    // 0x140596b36: add rdx, r11
    rdx = t255;

    // 0x140596b39: add rdx, r9
    rdx = v6955;

    // 0x140596b3c: mov r9, r10
    r9 = v6939;

    // 0x140596b3f: mov r11, qword ptr [rbp - 0x58]
    r11 = v4568;

    // 0x140596b47: add rdx, r9
    rdx = v6963;

    // 0x140596b4a: sub r14, rdx
    r14 = t256;

    // 0x140596b4d: add r8, r9
    r8 = v6947;

    // 0x140596b50: mov rdx, r10
    rdx = v6939;

    // 0x140596b53: sub rdx, r9
    rdx = v7003;

    // 0x140596b56: mov r10, qword ptr [rbp - 8]
    r10 = v4981;

    // 0x140596b5e: add r8, r14
    r8 = v6995;

    // 0x140596b61: sub rdx, r14
    rdx = v7005;

    // 0x140596b64: mov r14, qword ptr [rbp - 0x10]
    r14 = v5052;

    // 0x140596b6c: add rdx, r8
    rdx = v7019;

    // 0x140596b84: add rdx, qword ptr [rbp - 0x98]
    rdx = t257;

    // 0x140596ba0: sub rcx, rsi
    rcx = t258;

    // 0x140596bad: add rdi, rcx
    rdi = t259;

    // 0x140596bb4: sub rcx, rdi
    rcx = v7095;

    // 0x140596bc1: add r8, rcx
    r8 = t260;

    // 0x140596bc8: sub rcx, r8
    rcx = v7117;

    // 0x140596bd5: add r9, rcx
    r9 = t261;

    // 0x140596bdc: sub rcx, r9
    rcx = v7139;

    // 0x140596be9: add r10, rcx
    r10 = t262;

    // 0x140596bf0: add rdx, qword ptr [rbp - 0xe0]
    rdx = v3179;

    // 0x140596bfa: add rdx, rsi
    rdx = t263;

    // 0x140596bfd: add rdx, rdi
    rdx = v7199;

    // 0x140596c00: add rdx, r8
    rdx = v7207;

    // 0x140596c03: add rdx, r9
    rdx = v7215;

    // 0x140596c06: add rdx, r10
    rdx = v7223;

    // 0x140596c13: add rax, rdx
    rax = t264;

    // 0x140596c16: add rax, qword ptr [rbp - 0x20]
    rax = t265;

    // 0x140596c1a: mov r12, r13
    r12 = v6446;

    // 0x140596c24: pop rbp
    rbp = v2057;

    // 0x1403c22b2: mov rsp, r12
    rsp = v7257;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6461;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6474;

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
    r9 = v6487;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6639;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6766;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6801;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6710;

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
    rdx = v7041;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403c22c2: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t266;
    *(uint8_t*)0x7fff001fee4e = t267;
    *(uint8_t*)0x7fff001fee4d = t268;
    *(uint8_t*)0x7fff001fee4c = t269;
    *(uint8_t*)0x7fff001fee4b = t270;
    *(uint8_t*)0x7fff001fee4a = t271;
    *(uint8_t*)0x7fff001fee49 = t272;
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
    *(uint8_t*)0x7fff001fee77 = t273;
    *(uint8_t*)0x7fff001fee76 = t274;
    *(uint8_t*)0x7fff001fee75 = t275;
    *(uint8_t*)0x7fff001fee74 = t276;
    *(uint8_t*)0x7fff001fee73 = t277;
    *(uint8_t*)0x7fff001fee72 = t278;
    *(uint8_t*)0x7fff001fee71 = t279;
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
    *(uint8_t*)0x7fff001fee97 = t280;
    *(uint8_t*)0x7fff001fee96 = t281;
    *(uint8_t*)0x7fff001fee95 = t282;
    *(uint8_t*)0x7fff001fee94 = t283;
    *(uint8_t*)0x7fff001fee93 = t284;
    *(uint8_t*)0x7fff001fee92 = t285;
    *(uint8_t*)0x7fff001fee91 = t286;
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
    *(uint8_t*)0x7fff001feecf = t287;
    *(uint8_t*)0x7fff001feece = t288;
    *(uint8_t*)0x7fff001feecd = t289;
    *(uint8_t*)0x7fff001feecc = t290;
    *(uint8_t*)0x7fff001feecb = t291;
    *(uint8_t*)0x7fff001feeca = t292;
    *(uint8_t*)0x7fff001feec9 = t293;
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
    *(uint8_t*)0x7fff001fee27 = t294;
    *(uint8_t*)0x7fff001fee26 = t295;
    *(uint8_t*)0x7fff001fee25 = t296;
    *(uint8_t*)0x7fff001fee24 = t297;
    *(uint8_t*)0x7fff001fee23 = t298;
    *(uint8_t*)0x7fff001fee22 = t299;
    *(uint8_t*)0x7fff001fee21 = t300;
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
    *(uint8_t*)0x7fff001fef2f = t301;
    *(uint8_t*)0x7fff001fef2e = t302;
    *(uint8_t*)0x7fff001fef2d = t303;
    *(uint8_t*)0x7fff001fef2c = t304;
    *(uint8_t*)0x7fff001fef2b = t305;
    *(uint8_t*)0x7fff001fef2a = t306;
    *(uint8_t*)0x7fff001fef29 = t307;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t308;
    *(uint8_t*)0x7fff001fef3e = t309;
    *(uint8_t*)0x7fff001fef3d = t310;
    *(uint8_t*)0x7fff001fef3c = t311;
    *(uint8_t*)0x7fff001fef3b = t312;
    *(uint8_t*)0x7fff001fef3a = t313;
    *(uint8_t*)0x7fff001fef39 = t314;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t315;
    *(uint8_t*)0x7fff001fef46 = t316;
    *(uint8_t*)0x7fff001fef45 = t317;
    *(uint8_t*)0x7fff001fef44 = t318;
    *(uint8_t*)0x7fff001fef43 = t319;
    *(uint8_t*)0x7fff001fef42 = t320;
    *(uint8_t*)0x7fff001fef41 = t321;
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
    *(uint8_t*)0x7fff001fef67 = t322;
    *(uint8_t*)0x7fff001fef66 = t323;
    *(uint8_t*)0x7fff001fef65 = t324;
    *(uint8_t*)0x7fff001fef64 = t325;
    *(uint8_t*)0x7fff001fef63 = t326;
    *(uint8_t*)0x7fff001fef62 = t327;
    *(uint8_t*)0x7fff001fef61 = t328;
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
    *(uint8_t*)0x7fff001fef97 = t329;
    *(uint8_t*)0x7fff001fef96 = t330;
    *(uint8_t*)0x7fff001fef95 = t331;
    *(uint8_t*)0x7fff001fef94 = t332;
    *(uint8_t*)0x7fff001fef93 = t333;
    *(uint8_t*)0x7fff001fef92 = t334;
    *(uint8_t*)0x7fff001fef91 = t335;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t336;
    *(uint8_t*)0x7fff001fef9e = t337;
    *(uint8_t*)0x7fff001fef9d = t338;
    *(uint8_t*)0x7fff001fef9c = t339;
    *(uint8_t*)0x7fff001fef9b = t340;
    *(uint8_t*)0x7fff001fef9a = t341;
    *(uint8_t*)0x7fff001fef99 = t342;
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
    *(uint8_t*)0x7fff001fefb7 = t343;
    *(uint8_t*)0x7fff001fefb6 = t344;
    *(uint8_t*)0x7fff001fefb5 = t345;
    *(uint8_t*)0x7fff001fefb4 = t346;
    *(uint8_t*)0x7fff001fefb3 = t347;
    *(uint8_t*)0x7fff001fefb2 = t348;
    *(uint8_t*)0x7fff001fefb1 = t349;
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

    // 0x14042fea0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142abd9ad: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142abd9be: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140595e86: push rbp
    *(uint8_t*)0x7fff001fee37 = t322;
    *(uint8_t*)0x7fff001fee36 = t323;
    *(uint8_t*)0x7fff001fee35 = t324;
    *(uint8_t*)0x7fff001fee34 = t325;
    *(uint8_t*)0x7fff001fee33 = t326;
    *(uint8_t*)0x7fff001fee32 = t327;
    *(uint8_t*)0x7fff001fee31 = t328;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140595eab: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t350;
    *(uint8_t*)0x7fff001fedbe = t351;
    *(uint8_t*)0x7fff001fedbd = t352;
    *(uint8_t*)0x7fff001fedbc = t353;
    *(uint8_t*)0x7fff001fedbb = t354;
    *(uint8_t*)0x7fff001fedba = t355;
    *(uint8_t*)0x7fff001fedb9 = t356;
    *(uint64_t*)0x7fff001fedb8 = v2792;

    // 0x140595ebb: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xebf3acbca3ee5c1c;

    // 0x140595ed1: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xebe50fb43a504ec;

    // 0x140595ee2: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xebe50fb43a504eb;

    // 0x140595eed: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2869;

    // 0x140595f4d: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v2836;

    // 0x140595f5e: cmp r11, rsi
    *(bytes<0>*)<sym> = 0x93df685ad8c1de2b;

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
    *(bytes<0>*)<sym> = 0x93df685ad8c1de2c;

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
    *(uint8_t*)0x7fff001fedf7 = t357;
    *(uint8_t*)0x7fff001fedf6 = t358;
    *(uint8_t*)0x7fff001fedf5 = t359;
    *(uint8_t*)0x7fff001fedf4 = t360;
    *(uint8_t*)0x7fff001fedf3 = t361;
    *(uint8_t*)0x7fff001fedf2 = t362;
    *(uint8_t*)0x7fff001fedf1 = t363;
    *(uint64_t*)0x7fff001fedf0 = v3136;

    // 0x140595fd6: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t364;
    *(uint8_t*)0x7fff001fee06 = t365;
    *(uint8_t*)0x7fff001fee05 = t366;
    *(uint8_t*)0x7fff001fee04 = t367;
    *(uint8_t*)0x7fff001fee03 = t368;
    *(uint8_t*)0x7fff001fee02 = t369;
    *(uint8_t*)0x7fff001fee01 = t370;
    *(uint64_t*)0x7fff001fee00 = v3149;

    // 0x140595fe4: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t371;
    *(uint8_t*)0x7fff001fee16 = t372;
    *(uint8_t*)0x7fff001fee15 = t373;
    *(uint8_t*)0x7fff001fee14 = t374;
    *(uint8_t*)0x7fff001fee13 = t375;
    *(uint8_t*)0x7fff001fee12 = t376;
    *(uint8_t*)0x7fff001fee11 = t377;
    *(uint64_t*)0x7fff001fee10 = v3164;

    // 0x140596000: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = t378;
    *(uint8_t*)0x7fff001fed96 = t379;
    *(uint8_t*)0x7fff001fed95 = t380;
    *(uint8_t*)0x7fff001fed94 = t381;
    *(uint8_t*)0x7fff001fed93 = t382;
    *(uint8_t*)0x7fff001fed92 = t383;
    *(uint8_t*)0x7fff001fed91 = t384;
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
    *(uint8_t*)0x7fff001fedd7 = t385;
    *(uint8_t*)0x7fff001fedd6 = t386;
    *(uint8_t*)0x7fff001fedd5 = t387;
    *(uint8_t*)0x7fff001fedd4 = t388;
    *(uint8_t*)0x7fff001fedd3 = t389;
    *(uint8_t*)0x7fff001fedd2 = t390;
    *(uint8_t*)0x7fff001fedd1 = t391;
    *(uint64_t*)0x7fff001fedd0 = v3207;

    // 0x140596027: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = t392;
    *(uint8_t*)0x7fff001fed66 = t393;
    *(uint8_t*)0x7fff001fed65 = t394;
    *(uint8_t*)0x7fff001fed64 = t395;
    *(uint8_t*)0x7fff001fed63 = t396;
    *(uint8_t*)0x7fff001fed62 = t397;
    *(uint8_t*)0x7fff001fed61 = t398;
    *(uint64_t*)0x7fff001fed60 = v3220;

    // 0x140596036: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t399;
    *(uint8_t*)0x7fff001fed8e = t400;
    *(uint8_t*)0x7fff001fed8d = t401;
    *(uint8_t*)0x7fff001fed8c = t402;
    *(uint8_t*)0x7fff001fed8b = t403;
    *(uint8_t*)0x7fff001fed8a = t404;
    *(uint8_t*)0x7fff001fed89 = t405;
    *(uint64_t*)0x7fff001fed88 = v3233;

    // 0x140596045: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = t406;
    *(uint8_t*)0x7fff001fed5e = t407;
    *(uint8_t*)0x7fff001fed5d = t408;
    *(uint8_t*)0x7fff001fed5c = t409;
    *(uint8_t*)0x7fff001fed5b = t410;
    *(uint8_t*)0x7fff001fed5a = t411;
    *(uint8_t*)0x7fff001fed59 = t412;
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
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v3417;

    // 0x14059635a: and eax, edi
    *(bytes<0>*)<sym> = t413;

    // 0x14059635c: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t414;
    *(uint8_t*)0x7fff001fedfe = t415;
    *(uint8_t*)0x7fff001fedfd = t416;
    *(uint8_t*)0x7fff001fedfc = t417;
    *(uint8_t*)0x7fff001fedfb = t418;
    *(uint8_t*)0x7fff001fedfa = t419;
    *(uint8_t*)0x7fff001fedf9 = t420;
    *(uint64_t*)0x7fff001fedf8 = v4173;

    // 0x140596474: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x71;
    *(uint8_t*)0x7fff001fedee = 0xac;
    *(uint8_t*)0x7fff001feded = 0xc3;
    *(uint8_t*)0x7fff001fedec = 0x39;
    *(uint8_t*)0x7fff001fedeb = 0xfc;
    *(uint8_t*)0x7fff001fedea = 0x9a;
    *(uint8_t*)0x7fff001fede9 = 0x2f;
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

    // 0x1405964a1: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4568;

    // 0x1405964d4: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t421;
    *(uint8_t*)0x7fff001fed9e = t422;
    *(uint8_t*)0x7fff001fed9d = t423;
    *(uint8_t*)0x7fff001fed9c = t424;
    *(uint8_t*)0x7fff001fed9b = t425;
    *(uint8_t*)0x7fff001fed9a = t426;
    *(uint8_t*)0x7fff001fed99 = t427;
    *(uint64_t*)0x7fff001fed98 = v4639;

    // 0x1405965fc: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v4981;

    // 0x14059666e: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5052;

    // 0x140596675: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t428;
    *(uint8_t*)0x7fff001fee16 = t429;
    *(uint8_t*)0x7fff001fee15 = t430;
    *(uint8_t*)0x7fff001fee14 = t431;
    *(uint8_t*)0x7fff001fee13 = t432;
    *(uint8_t*)0x7fff001fee12 = t433;
    *(uint8_t*)0x7fff001fee11 = t434;
    *(uint64_t*)0x7fff001fee10 = v5160;

    // 0x14059672e: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t435;
    *(uint8_t*)0x7fff001fedf6 = t436;
    *(uint8_t*)0x7fff001fedf5 = t437;
    *(uint8_t*)0x7fff001fedf4 = t438;
    *(uint8_t*)0x7fff001fedf3 = t439;
    *(uint8_t*)0x7fff001fedf2 = t440;
    *(uint8_t*)0x7fff001fedf1 = t441;
    *(uint64_t*)0x7fff001fedf0 = v5397;

    // 0x140596760: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5453;

    // 0x140596767: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5471;

    // 0x140596775: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v5498;

    // 0x140596786: mov edi, r13d
    *(bytes<0>*)<sym> = t442;

    // 0x140596789: and edi, r10d
    *(bytes<0>*)<sym> = t443;

    // 0x140596792: mov ecx, r13d
    *(bytes<0>*)<sym> = t442;

    // 0x140596795: and ecx, r11d
    *(bytes<0>*)<sym> = t444;

    // 0x140596798: add ecx, ecx
    *(bytes<0>*)<sym> = t445;

    // 0x14059679a: add r11d, r13d
    *(bytes<0>*)<sym> = t446;

    // 0x14059679d: and r11d, r10d
    *(bytes<0>*)<sym> = t447;

    // 0x1405967a0: neg ecx
    *(bytes<0>*)<sym> = t448;

    // 0x1405967a2: lea eax, [rcx + r13]
    *(bytes<0>*)<sym> = t449;

    // 0x1405967a6: add eax, 0x4f705
    *(bytes<0>*)<sym> = t450;

    // 0x1405967ab: and eax, r10d
    *(bytes<0>*)<sym> = t451;

    // 0x1405967b5: mov r9d, ecx
    *(bytes<0>*)<sym> = t452;

    // 0x1405967b8: and r9d, r10d
    *(bytes<0>*)<sym> = t453;

    // 0x1405967c2: and r8d, 0x32c042
    *(bytes<0>*)<sym> = t454;

    // 0x1405967cb: cmp eax, r11d
    *(bytes<0>*)<sym> = t455;

    // 0x1405967d1: cmp r11d, edi
    *(bytes<0>*)<sym> = t456;

    // 0x1405967d4: adc ecx, 0x196021
    *(bytes<0>*)<sym> = t457;

    // 0x1405967dc: sub edx, r8d
    *(bytes<0>*)<sym> = t458;

    // 0x1405967df: sub edx, ebx
    *(bytes<0>*)<sym> = t459;

    // 0x1405967eb: and r11d, r10d
    *(bytes<0>*)<sym> = t460;

    // 0x1405967f9: and r13d, 0x32e6
    *(bytes<0>*)<sym> = t461;

    // 0x140596800: and ecx, r10d
    *(bytes<0>*)<sym> = t462;

    // 0x140596805: or r8d, ebx
    *(bytes<0>*)<sym> = t463;

    // 0x14059680b: and edx, ebx
    *(bytes<0>*)<sym> = t464;

    // 0x14059680f: cmp r11d, ecx
    *(bytes<0>*)<sym> = t465;

    // 0x140596815: or ebx, edx
    *(bytes<0>*)<sym> = t466;

    // 0x140596817: or ebx, r13d
    *(bytes<0>*)<sym> = t467;

    // 0x14059681a: cmp ecx, r9d
    *(bytes<0>*)<sym> = t468;

    // 0x140596821: sub edi, ebx
    *(bytes<0>*)<sym> = t469;

    // 0x140596823: add edi, 0x1973
    *(bytes<0>*)<sym> = t470;

    // 0x14059683d: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t471;
    *(uint8_t*)0x7fff001feda6 = t472;
    *(uint8_t*)0x7fff001feda5 = t473;
    *(uint8_t*)0x7fff001feda4 = t474;
    *(uint8_t*)0x7fff001feda3 = t475;
    *(uint8_t*)0x7fff001feda2 = t476;
    *(uint8_t*)0x7fff001feda1 = t477;
    *(uint64_t*)0x7fff001feda0 = v5863;

    // 0x140596883: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t478;
    *(uint8_t*)0x7fff001fedae = t479;
    *(uint8_t*)0x7fff001fedad = t480;
    *(uint8_t*)0x7fff001fedac = t481;
    *(uint8_t*)0x7fff001fedab = t482;
    *(uint8_t*)0x7fff001fedaa = t483;
    *(uint8_t*)0x7fff001feda9 = t484;
    *(uint64_t*)0x7fff001feda8 = v5955;

    // 0x1405968d1: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t485;
    *(uint8_t*)0x7fff001fee1e = t486;
    *(uint8_t*)0x7fff001fee1d = t487;
    *(uint8_t*)0x7fff001fee1c = t488;
    *(uint8_t*)0x7fff001fee1b = t489;
    *(uint8_t*)0x7fff001fee1a = t490;
    *(uint8_t*)0x7fff001fee19 = t491;
    *(uint64_t*)0x7fff001fee18 = v6040;

    // 0x14059691c: lea r14d, [rdi + r11]
    *(bytes<0>*)<sym> = t492;

    // 0x14059693b: and r15d, r10d
    *(bytes<0>*)<sym> = t493;

    // 0x14059693e: and r14d, r10d
    *(bytes<0>*)<sym> = t493;

    // 0x140596955: add r8d, r13d
    *(bytes<0>*)<sym> = t494;

    // 0x14059695a: cmp esi, r15d
    *(bytes<0>*)<sym> = t495;

    // 0x140596963: cmp r14d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14059696a: add r8d, edx
    *(bytes<0>*)<sym> = t496;

    // 0x140596970: and esi, r10d
    *(bytes<0>*)<sym> = t497;

    // 0x140596979: and r10d, r8d
    *(bytes<0>*)<sym> = t498;

    // 0x14059699a: cmp ebx, esi
    *(bytes<0>*)<sym> = t499;

    // 0x14059699f: add r13d, edx
    *(bytes<0>*)<sym> = t500;

    // 0x1405969a4: test r13d, 0xffffff
    *(bytes<0>*)<sym> = t501;

    // 0x1405969ae: and ebx, edx
    *(bytes<0>*)<sym> = t502;

    // 0x1405969b0: or ebx, ecx
    *(bytes<0>*)<sym> = t503;

    // 0x1405969b4: cmp r10d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405969c2: mov qword ptr [r13], rsi
    *(uint8_t*)0x7fff001fee47 = t504;
    *(uint8_t*)0x7fff001fee46 = t505;
    *(uint8_t*)0x7fff001fee45 = t506;
    *(uint8_t*)0x7fff001fee44 = t507;
    *(uint8_t*)0x7fff001fee43 = t508;
    *(uint8_t*)0x7fff001fee42 = t509;
    *(uint8_t*)0x7fff001fee41 = t510;
    *(uint64_t*)0x7fff001fee40 = v6448;

    // 0x1405969ca: mov qword ptr [r13 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t511;
    *(uint8_t*)0x7fff001fee4e = t512;
    *(uint8_t*)0x7fff001fee4d = t513;
    *(uint8_t*)0x7fff001fee4c = t514;
    *(uint8_t*)0x7fff001fee4b = t515;
    *(uint8_t*)0x7fff001fee4a = t516;
    *(uint8_t*)0x7fff001fee49 = t517;
    *(uint64_t*)0x7fff001fee48 = v6461;

    // 0x1405969d5: mov qword ptr [r13 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t518;
    *(uint8_t*)0x7fff001fee76 = t519;
    *(uint8_t*)0x7fff001fee75 = t520;
    *(uint8_t*)0x7fff001fee74 = t521;
    *(uint8_t*)0x7fff001fee73 = t522;
    *(uint8_t*)0x7fff001fee72 = t523;
    *(uint8_t*)0x7fff001fee71 = t524;
    *(uint64_t*)0x7fff001fee70 = v6474;

    // 0x1405969dd: mov qword ptr [r13 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t525;
    *(uint8_t*)0x7fff001fef2e = t526;
    *(uint8_t*)0x7fff001fef2d = t527;
    *(uint8_t*)0x7fff001fef2c = t528;
    *(uint8_t*)0x7fff001fef2b = t529;
    *(uint8_t*)0x7fff001fef2a = t530;
    *(uint8_t*)0x7fff001fef29 = t531;
    *(uint64_t*)0x7fff001fef28 = v6487;

    // 0x1405969ee: test eax, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405969fd: add r15d, r8d
    *(bytes<0>*)<sym> = t532;

    // 0x140596a00: add r15d, ebx
    *(bytes<0>*)<sym> = t533;

    // 0x140596a3d: mov qword ptr [r13 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t534;
    *(uint8_t*)0x7fff001fef36 = t535;
    *(uint8_t*)0x7fff001fef35 = t536;
    *(uint8_t*)0x7fff001fef34 = t537;
    *(uint8_t*)0x7fff001fef33 = t538;
    *(uint8_t*)0x7fff001fef32 = t539;
    *(uint8_t*)0x7fff001fef31 = t540;
    *(uint64_t*)0x7fff001fef30 = v6639;

    // 0x140596a92: mov qword ptr [r13 + 0xf8], r12
    *(uint8_t*)0x7fff001fef3f = t541;
    *(uint8_t*)0x7fff001fef3e = t542;
    *(uint8_t*)0x7fff001fef3d = t543;
    *(uint8_t*)0x7fff001fef3c = t544;
    *(uint8_t*)0x7fff001fef3b = t545;
    *(uint8_t*)0x7fff001fef3a = t546;
    *(uint8_t*)0x7fff001fef39 = t547;
    *(uint64_t*)0x7fff001fef38 = v6766;

    // 0x140596ab1: mov qword ptr [r13 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t548;
    *(uint8_t*)0x7fff001fef46 = t549;
    *(uint8_t*)0x7fff001fef45 = t550;
    *(uint8_t*)0x7fff001fef44 = t551;
    *(uint8_t*)0x7fff001fef43 = t552;
    *(uint8_t*)0x7fff001fef42 = t553;
    *(uint8_t*)0x7fff001fef41 = t554;
    *(uint64_t*)0x7fff001fef40 = v6801;

    // 0x140596ab8: mov qword ptr [r13 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t555;
    *(uint8_t*)0x7fff001fef66 = t556;
    *(uint8_t*)0x7fff001fef65 = t557;
    *(uint8_t*)0x7fff001fef64 = t558;
    *(uint8_t*)0x7fff001fef63 = t559;
    *(uint8_t*)0x7fff001fef62 = t560;
    *(uint8_t*)0x7fff001fef61 = t561;
    *(uint64_t*)0x7fff001fef60 = v6710;

    // 0x140596b6f: mov qword ptr [r13 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t562;
    *(uint8_t*)0x7fff001fefb6 = t563;
    *(uint8_t*)0x7fff001fefb5 = t564;
    *(uint8_t*)0x7fff001fefb4 = t565;
    *(uint8_t*)0x7fff001fefb3 = t566;
    *(uint8_t*)0x7fff001fefb2 = t567;
    *(uint8_t*)0x7fff001fefb1 = t568;
    *(uint64_t*)0x7fff001fefb0 = v7041;

    // 0x140596b8b: mov qword ptr [r13 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t569;
    *(uint8_t*)0x7fff001fefde = t570;
    *(uint8_t*)0x7fff001fefdd = t571;
    *(uint8_t*)0x7fff001fefdc = t572;
    *(uint8_t*)0x7fff001fefdb = t573;
    *(uint8_t*)0x7fff001fefda = t574;
    *(uint8_t*)0x7fff001fefd9 = t575;
    *(uint64_t*)0x7fff001fefd8 = v7070;

    // 0x1403c22b5: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x22;
    *(uint64_t*)0x7fff001fee38 = 0x1403c22ba;

    // 0x1403c22c2: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x22;
    *(uint64_t*)0x7fff001feff8 = 0x1403c22c6;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t576;
    *(uint8_t*)0x0 = t576;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t577;
    *(uint8_t*)0x0 = t577;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t578;
    *(uint8_t*)0x0 = t578;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t579;
    *(uint8_t*)0x0 = t579;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t580;
    *(uint8_t*)0x0 = t580;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t581;
    *(uint8_t*)0x0 = t581;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t582;
    *(uint8_t*)0x0 = t582;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t583;
    *(uint8_t*)0x0 = t583;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t584;
    *(uint8_t*)0x0 = t584;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t585;
    *(uint8_t*)0x0 = t585;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t586;
    *(uint8_t*)0x0 = t586;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t587;
    *(uint8_t*)0x0 = t587;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t588;
    *(uint8_t*)0x0 = t588;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t589;
    *(uint8_t*)0x0 = t589;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t590;
    *(uint8_t*)0x0 = t590;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t591;
    *(uint8_t*)0x0 = t591;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t592;
    *(uint8_t*)0x0 = t592;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t593;
    *(uint8_t*)0x0 = t593;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t594;
    *(uint8_t*)0x0 = t594;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t595;
    *(uint8_t*)0x0 = t595;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t596;
    *(uint8_t*)0x0 = t596;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t597;
    *(uint8_t*)0x0 = t597;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t598;
    *(uint8_t*)0x0 = t598;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t599;
    *(uint8_t*)0x0 = t599;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t600;
    *(uint8_t*)0x0 = t600;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t601;
    *(uint8_t*)0x0 = t601;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t602;
    *(uint8_t*)0x0 = t602;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t603;
    *(uint8_t*)0x0 = t603;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t604;
    *(uint8_t*)0x0 = t604;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t605;
    *(uint8_t*)0x0 = t605;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t606;
    *(uint8_t*)0x0 = t606;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t607;
    *(uint8_t*)0x0 = t607;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t608;
    *(uint8_t*)0x0 = t608;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t609;
    *(uint8_t*)0x0 = t609;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t610;
    *(uint8_t*)0x0 = t610;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t611;
    *(uint8_t*)0x0 = t611;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t612;
    *(uint8_t*)0x0 = t612;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t613;
    *(uint8_t*)0x0 = t613;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t614;
    *(uint8_t*)0x0 = t614;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t615;
    *(uint8_t*)0x0 = t615;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t616;
    *(uint8_t*)0x0 = t616;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t617;
    *(uint8_t*)0x0 = t617;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t618;
    *(uint8_t*)0x0 = t618;
```
