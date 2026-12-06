# Devirtualized pseudocode — chain driver_1403cbd0b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403cbd0b` |
| seed | `0x8b4e92ea21596306` |
| insns_emulated | `3417` |
| expected_insns | `874` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xd36bd25bbf05396a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 864 |
| raw mem_writes | 5967 |
| stmts after lifting | 2007 |
| constant-only writes before fold | 910 |
| constant-only writes after fold  | 910 |
| byte-stores coalesced | 97 |
| stmts killed by DCE | 426 |
| CSE duplicate RHS avoided | 60 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.80 |

## Final register state (meta.final_regs)

```
   rax = 0xe076a2a09d959d27
   rcx = 0xe78726cf4b92eb44
   rdx = 0xd36bd25bbf05263e
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0xd36bd25bbf05396c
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
  t148 = (v5046 ^ v5024)
  t149 = (v5060 * v5015)
  t150 = (v5067 ^ v4775)
  t151 = (v5071 - v4239)
  t152 = (v5078 - v4553)
  t153 = (v5086 - v4947)
  t154 = (v5110 + v5102)
  t155 = (v4964 + v3100)
  t156 = (v5136 + v5128)
  t157 = (v5184 - v5191)
  t158 = (v5201 + v5193)
  t159 = (v5211 + v5191)
  t160 = (v5217 - v5215)
  t161 = (v5229 * v5219)
  t162 = (v5235 - v5215)
  t163 = (v5237 - v5231)
  t164 = (v5231 + v5255)
  t165 = (v5215 + v5259)
  t166 = (v5219 - v5259)
  t167 = (v5286 - v5191)
  t168 = (v5288 + v5279)
  t169 = (v5304 + v5296)
  t170 = (v5314 - v5211)
  t171 = (v5316 - v5231)
  t172 = (v5324 - v5255)
  t173 = (v5340 * v5342)
  t174 = (v5261 + v5344)
  t175 = (v5332 - v5344)
  t176 = (v5269 - v5344)
  t177 = (v5432 - v5425)
  t178 = (v5434 + v5442)
  t179 = (v5342 | v5253)
  t180 = (v5499 | v5227)
  t181 = (v5517 * v5444)
  t182 = zext<?>(v5530)
  t183 = zext<?>(v5533)
  t184 = zext<?>(v5543)
  t185 = zext<?>(v5546)
  t186 = zext<?>(v5554)
  t187 = zext<?>(v5563)
  t188 = zext<?>(v5572)
  t189 = zext<?>(v5580)
  t190 = zext<?>(v5589)
  t191 = zext<?>(v5592)
  t192 = zext<?>(v5601)
  t193 = (v5609 >> 0x18)
  t194 = zext<?>(v5618)
  t195 = zext<?>(v5621)
  t196 = (v5629 >> 0x17)
  t197 = zext<?>(v5638)
  t198 = concat(0x0, (((~(v5655) & ~(v5659)) == 1) ? 0x1 : 0x0))
  t199 = zext<?>(v5671)
  t200 = zext<?>(v5682)
  t201 = zext<?>(v5691)
  t202 = (v5692 << 0x18)
  t203 = (v5602 | v5702)
  t204 = zext<?>(v5716)
  t205 = (v5724 >> 0x30)
  t206 = (v3177 >> 0x2f)
  t207 = zext<?>(v5740)
  t208 = zext<?>(v5748)
  t209 = zext<?>(v5763)
  t210 = concat(0x0, ((v5769 == 1) ? 0x1 : 0x0))
  t211 = zext<?>(v5773)
  t212 = concat(0x0, (((~(v5790) & ~(v5794)) == 1) ? 0x1 : 0x0))
  t213 = zext<?>(v5798)
  t214 = zext<?>(v5806)
  t215 = concat(extract<63:16>(v5726), (extract<15:0>(v5726) + zext<?>(v5816)))
  t216 = zext<?>(v5830)
  t217 = zext<?>(v5839)
  t218 = (v5840 << 0x30)
  t219 = (v5709 & v5855)
  t220 = (v5857 | v5848)
  t221 = (v5425 + v5524)
  t222 = (v5890 - v5882)
  t223 = (v5892 + v5900)
  t224 = (v5444 - v5524)
  t225 = (v5940 + v5932)
  t226 = (v5984 - v5977)
  t227 = (v5994 + v5986)
  t228 = (v6013 | v5499)
  t229 = (v6020 * v5996)
  t230 = (v6033 + v6027)
  t231 = (v6060 & v6073)
  t232 = (v6073 >> 0x21)
  t233 = zext<?>(v6152)
  t234 = (v6165 >> 0x17)
  t235 = zext<?>(v6199)
  t236 = zext<?>(v6207)
  t237 = (v6215 >> 0x18)
  t238 = zext<?>(v6242)
  t239 = concat(0x0, (((~(v6260) & ~(v6264)) == 1) ? 0x1 : 0x0))
  t240 = zext<?>(v6285)
  t241 = zext<?>(v6296)
  t242 = zext<?>(v6320)
  t243 = (v6312 << 0x18)
  t244 = (v6208 | v6328)
  t245 = (v6342 >> 0x30)
  t246 = concat(0x0, (((~(v6383) & ~(v6387)) == 1) ? 0x1 : 0x0))
  t247 = zext<?>(v6391)
  t248 = concat(0x0, ((v6412 == 1) ? 0x1 : 0x0))
  t249 = zext<?>(v6416)
  t250 = zext<?>(v6424)
  t251 = zext<?>(v6557)
  t252 = zext<?>(v6566)
  t253 = (v6335 & v6583)
  t254 = (v6575 << 0x30)
  t255 = (v6585 | v6592)
  t256 = -(v6599)
  t257 = (v6636 + v6599)
  t258 = (v6682 | v6689)
  t259 = (v6691 | v6698)
  t260 = (v6700 * v6661)
  t261 = -(v6719)
  t262 = (v6721 * v6689)
  t263 = (v5306 - v6729)
  t264 = (v6745 + v6719)
  t265 = -(v6745)
  t266 = (v6786 - v6788)
  t267 = (v6798 + v6788)
  t268 = (v6719 - v6832)
  t269 = (v6832 + v6842)
  t270 = (v6876 - v6868)
  t271 = (v6898 * v6698)
  t272 = (v6906 * v6878)
  t273 = (v6842 + v6912)
  t274 = -(v6916)
  t275 = (v6912 + v6934)
  t276 = (v6878 - v6938)
  t277 = (v6938 + v6886)
  t278 = (v6912 + v6886)
  t279 = (v6956 + v6934)
  t280 = (v6972 * v6974)
  t281 = (v6964 + v6976)
  t282 = (v6599 - v6980)
  t283 = (v6948 + v6976)
  t284 = (v7004 - v6976)
  t285 = (v7063 + v4640)
  t286 = (v6888 - v6908)
  t287 = (v7104 + v7096)
  t288 = (v7096 - v7114)
  t289 = (v7126 + v7118)
  t290 = (v7128 * v6974)
  t291 = (v7118 - v7136)
  t292 = (v7148 + v7140)
  t293 = (v7170 + v7162)
  t294 = (v7192 + v6908)
  t295 = (v7200 + v7114)
  t296 = (v7208 + v7136)
  t297 = (v7240 + v7232)
  t298 = (v7242 + v5161)
  t299 = (v7400 * v7398)
  t300 = (v7406 >> 0x20)
  t301 = (v7415 >> 0x3c)
  t302 = (v7408 >> (zext<64>(extract<7:0>(v7417)) & 0x3f))
  t303 = (v7424 ^ v7402)
  t304 = (v7431 * v7398)
  t305 = (v7438 ^ v7342)
  t306 = concat(extract<63:8>(v7336), 0x0)
  t307 = (v7453 * v7442)
  t308 = (v7459 ^ v7342)
  t309 = (v7461 ^ v7455)
  t310 = (v7475 * v7442)
  t311 = (v7481 - v7477)
  t312 = extract<63:56>(v2048)
  t313 = extract<55:48>(v2048)
  t314 = extract<47:40>(v2048)
  t315 = extract<39:32>(v2048)
  t316 = extract<31:24>(v2048)
  t317 = extract<23:16>(v2048)
  t318 = extract<15:8>(v2048)
  t319 = extract<63:56>(v2050)
  t320 = extract<55:48>(v2050)
  t321 = extract<47:40>(v2050)
  t322 = extract<39:32>(v2050)
  t323 = extract<31:24>(v2050)
  t324 = extract<23:16>(v2050)
  t325 = extract<15:8>(v2050)
  t326 = extract<63:56>(v2054)
  t327 = extract<55:48>(v2054)
  t328 = extract<47:40>(v2054)
  t329 = extract<39:32>(v2054)
  t330 = extract<31:24>(v2054)
  t331 = extract<23:16>(v2054)
  t332 = extract<15:8>(v2054)
  t333 = extract<63:56>(v2058)
  t334 = extract<55:48>(v2058)
  t335 = extract<47:40>(v2058)
  t336 = extract<39:32>(v2058)
  t337 = extract<31:24>(v2058)
  t338 = extract<23:16>(v2058)
  t339 = extract<15:8>(v2058)
  t340 = extract<63:56>(v2056)
  t341 = extract<55:48>(v2056)
  t342 = extract<47:40>(v2056)
  t343 = extract<39:32>(v2056)
  t344 = extract<31:24>(v2056)
  t345 = extract<23:16>(v2056)
  t346 = extract<15:8>(v2056)
  t347 = extract<63:56>(v2051)
  t348 = extract<55:48>(v2051)
  t349 = extract<47:40>(v2051)
  t350 = extract<39:32>(v2051)
  t351 = extract<31:24>(v2051)
  t352 = extract<23:16>(v2051)
  t353 = extract<15:8>(v2051)
  t354 = extract<63:56>(v2053)
  t355 = extract<55:48>(v2053)
  t356 = extract<47:40>(v2053)
  t357 = extract<39:32>(v2053)
  t358 = extract<31:24>(v2053)
  t359 = extract<23:16>(v2053)
  t360 = extract<15:8>(v2053)
  t361 = extract<63:56>(v2055)
  t362 = extract<55:48>(v2055)
  t363 = extract<47:40>(v2055)
  t364 = extract<39:32>(v2055)
  t365 = extract<31:24>(v2055)
  t366 = extract<23:16>(v2055)
  t367 = extract<15:8>(v2055)
  t368 = extract<63:56>(v2057)
  t369 = extract<55:48>(v2057)
  t370 = extract<47:40>(v2057)
  t371 = extract<39:32>(v2057)
  t372 = extract<31:24>(v2057)
  t373 = extract<23:16>(v2057)
  t374 = extract<15:8>(v2057)
  t375 = extract<63:56>(v2403)
  t376 = extract<55:48>(v2403)
  t377 = extract<47:40>(v2403)
  t378 = extract<39:32>(v2403)
  t379 = extract<31:24>(v2403)
  t380 = extract<23:16>(v2403)
  t381 = extract<15:8>(v2403)
  t382 = extract<63:56>(v2059)
  t383 = extract<55:48>(v2059)
  t384 = extract<47:40>(v2059)
  t385 = extract<39:32>(v2059)
  t386 = extract<31:24>(v2059)
  t387 = extract<23:16>(v2059)
  t388 = extract<15:8>(v2059)
  t389 = extract<63:56>(v2049)
  t390 = extract<55:48>(v2049)
  t391 = extract<47:40>(v2049)
  t392 = extract<39:32>(v2049)
  t393 = extract<31:24>(v2049)
  t394 = extract<23:16>(v2049)
  t395 = extract<15:8>(v2049)
  t396 = extract<63:56>(v2792)
  t397 = extract<55:48>(v2792)
  t398 = extract<47:40>(v2792)
  t399 = extract<39:32>(v2792)
  t400 = extract<31:24>(v2792)
  t401 = extract<23:16>(v2792)
  t402 = extract<15:8>(v2792)
  t403 = extract<63:56>(v3136)
  t404 = extract<55:48>(v3136)
  t405 = extract<47:40>(v3136)
  t406 = extract<39:32>(v3136)
  t407 = extract<31:24>(v3136)
  t408 = extract<23:16>(v3136)
  t409 = extract<15:8>(v3136)
  t410 = extract<63:56>(v3149)
  t411 = extract<55:48>(v3149)
  t412 = extract<47:40>(v3149)
  t413 = extract<39:32>(v3149)
  t414 = extract<31:24>(v3149)
  t415 = extract<23:16>(v3149)
  t416 = extract<15:8>(v3149)
  t417 = extract<63:56>(v3164)
  t418 = extract<55:48>(v3164)
  t419 = extract<47:40>(v3164)
  t420 = extract<39:32>(v3164)
  t421 = extract<31:24>(v3164)
  t422 = extract<23:16>(v3164)
  t423 = extract<15:8>(v3164)
  t424 = extract<63:56>(v3181)
  t425 = extract<55:48>(v3181)
  t426 = extract<47:40>(v3181)
  t427 = extract<39:32>(v3181)
  t428 = extract<31:24>(v3181)
  t429 = extract<23:16>(v3181)
  t430 = extract<15:8>(v3181)
  t431 = extract<63:56>(v3207)
  t432 = extract<55:48>(v3207)
  t433 = extract<47:40>(v3207)
  t434 = extract<39:32>(v3207)
  t435 = extract<31:24>(v3207)
  t436 = extract<23:16>(v3207)
  t437 = extract<15:8>(v3207)
  t438 = extract<63:56>(v3220)
  t439 = extract<55:48>(v3220)
  t440 = extract<47:40>(v3220)
  t441 = extract<39:32>(v3220)
  t442 = extract<31:24>(v3220)
  t443 = extract<23:16>(v3220)
  t444 = extract<15:8>(v3220)
  t445 = extract<63:56>(v3233)
  t446 = extract<55:48>(v3233)
  t447 = extract<47:40>(v3233)
  t448 = extract<39:32>(v3233)
  t449 = extract<31:24>(v3233)
  t450 = extract<23:16>(v3233)
  t451 = extract<15:8>(v3233)
  t452 = extract<63:56>(v3246)
  t453 = extract<55:48>(v3246)
  t454 = extract<47:40>(v3246)
  t455 = extract<39:32>(v3246)
  t456 = extract<31:24>(v3246)
  t457 = extract<23:16>(v3246)
  t458 = extract<15:8>(v3246)
  t459 = (extract<31:0>(v4117) & 0x1)
  t460 = extract<63:56>(v4173)
  t461 = extract<55:48>(v4173)
  t462 = extract<47:40>(v4173)
  t463 = extract<39:32>(v4173)
  t464 = extract<31:24>(v4172)
  t465 = extract<23:16>(v4172)
  t466 = extract<15:8>(v4172)
  t467 = (extract<31:0>(v4566) & 0x1)
  t468 = extract<63:56>(v4569)
  t469 = extract<55:48>(v4569)
  t470 = extract<47:40>(v4569)
  t471 = extract<39:32>(v4569)
  t472 = extract<31:24>(v4568)
  t473 = extract<23:16>(v4568)
  t474 = extract<15:8>(v4568)
  t475 = extract<63:56>(v4640)
  t476 = extract<55:48>(v4640)
  t477 = extract<47:40>(v4640)
  t478 = extract<39:32>(v4640)
  t479 = extract<31:24>(v4640)
  t480 = extract<23:16>(v4640)
  t481 = extract<15:8>(v4640)
  t482 = extract<63:56>(v5161)
  t483 = extract<55:48>(v5161)
  t484 = extract<47:40>(v5161)
  t485 = extract<39:32>(v5161)
  t486 = extract<31:24>(v5161)
  t487 = extract<23:16>(v5161)
  t488 = extract<15:8>(v5161)
  t489 = extract<63:56>(v5398)
  t490 = extract<55:48>(v5398)
  t491 = extract<47:40>(v5398)
  t492 = extract<39:32>(v5398)
  t493 = extract<31:24>(v5398)
  t494 = extract<23:16>(v5398)
  t495 = extract<15:8>(v5398)
  t496 = extract<63:56>(v5472)
  t497 = extract<55:48>(v5472)
  t498 = extract<47:40>(v5472)
  t499 = extract<39:32>(v5472)
  t500 = extract<31:24>(v5472)
  t501 = extract<23:16>(v5472)
  t502 = extract<15:8>(v5472)
  t503 = extract<63:56>(v5499)
  t504 = extract<55:48>(v5499)
  t505 = extract<47:40>(v5499)
  t506 = extract<39:32>(v5499)
  t507 = extract<31:24>(v5499)
  t508 = extract<23:16>(v5499)
  t509 = extract<15:8>(v5499)
  t510 = extract<31:0>(v3177)
  t511 = (v5530 & 0xffffff)
  t512 = (v5543 & 0x4f705)
  t513 = (v5546 + v5546)
  t514 = (0x4f705 + extract<31:0>(v3177))
  t515 = (v5563 & 0xffffff)
  t516 = -(v5554)
  t517 = extract<31:0>((v5581 + v3177))
  t518 = (v5589 + 0x4f705)
  t519 = (v5592 & 0xffffff)
  t520 = extract<31:0>(v5611)
  t521 = (v5618 & 0xffffff)
  t522 = (extract<31:0>(v5631) & 0x32c042)
  t523 = (v5601 - v5572)
  t524 = (v5572 - v5533)
  t525 = ((extract<31:0>(v5611) + 0x196021) + zext<?>(v5665))
  t526 = (v5671 - v5638)
  t527 = (v5682 - extract<31:0>(v5661))
  t528 = (v5691 & 0xffffff)
  t529 = (extract<31:0>(v5733) & 0x32e6)
  t530 = (v5671 & 0xffffff)
  t531 = (v5638 | extract<31:0>(v5661))
  t532 = (extract<31:0>(v5771) & extract<31:0>(v5661))
  t533 = (v5716 - v5748)
  t534 = (extract<31:0>(v5796) | v5773)
  t535 = (v5798 | v5740)
  t536 = (v5748 - v5621)
  t537 = (extract<31:0>(v5822) - v5806)
  t538 = (v5830 + 0x1973)
  t539 = extract<63:56>(v5864)
  t540 = extract<55:48>(v5864)
  t541 = extract<47:40>(v5864)
  t542 = extract<39:32>(v5864)
  t543 = extract<31:24>(v5864)
  t544 = extract<23:16>(v5864)
  t545 = extract<15:8>(v5864)
  t546 = extract<63:56>(v5956)
  t547 = extract<55:48>(v5956)
  t548 = extract<47:40>(v5956)
  t549 = extract<39:32>(v5956)
  t550 = extract<31:24>(v5956)
  t551 = extract<23:16>(v5956)
  t552 = extract<15:8>(v5956)
  t553 = extract<63:56>(v6041)
  t554 = extract<55:48>(v6041)
  t555 = extract<47:40>(v6041)
  t556 = extract<39:32>(v6041)
  t557 = extract<31:24>(v6041)
  t558 = extract<23:16>(v6041)
  t559 = extract<15:8>(v6041)
  t560 = extract<31:0>(v6135)
  t561 = (v6152 & 0xffffff)
  t562 = extract<31:0>(v6217)
  t563 = -(v6199)
  t564 = (v6242 + extract<31:0>(v6266))
  t565 = (v6285 & 0xffffff)
  t566 = (0xffffff & v6285)
  t567 = -(v6296)
  t568 = (extract<31:0>(v6217) + extract<31:0>(v6266))
  t569 = (v6391 & 0xffffff)
  t570 = (extract<31:0>(v6414) & extract<31:0>(v6266))
  t571 = (v6416 | extract<31:0>(v6389))
  t572 = extract<63:56>(v6449)
  t573 = extract<55:48>(v6449)
  t574 = extract<47:40>(v6449)
  t575 = extract<39:32>(v6449)
  t576 = extract<31:24>(v6449)
  t577 = extract<23:16>(v6449)
  t578 = extract<15:8>(v6449)
  t579 = extract<63:56>(v6462)
  t580 = extract<55:48>(v6462)
  t581 = extract<47:40>(v6462)
  t582 = extract<39:32>(v6462)
  t583 = extract<31:24>(v6462)
  t584 = extract<23:16>(v6462)
  t585 = extract<15:8>(v6462)
  t586 = extract<63:56>(v6475)
  t587 = extract<55:48>(v6475)
  t588 = extract<47:40>(v6475)
  t589 = extract<39:32>(v6475)
  t590 = extract<31:24>(v6475)
  t591 = extract<23:16>(v6475)
  t592 = extract<15:8>(v6475)
  t593 = extract<63:56>(v6488)
  t594 = extract<55:48>(v6488)
  t595 = extract<47:40>(v6488)
  t596 = extract<39:32>(v6488)
  t597 = extract<31:24>(v6488)
  t598 = extract<23:16>(v6488)
  t599 = extract<15:8>(v6488)
  t600 = extract<31:0>(v6344)
  t601 = (v6557 + v6424)
  t602 = extract<63:56>(v6640)
  t603 = extract<55:48>(v6640)
  t604 = extract<47:40>(v6640)
  t605 = extract<39:32>(v6640)
  t606 = extract<31:24>(v6640)
  t607 = extract<23:16>(v6640)
  t608 = extract<15:8>(v6640)
  t609 = extract<63:56>(v6767)
  t610 = extract<55:48>(v6767)
  t611 = extract<47:40>(v6767)
  t612 = extract<39:32>(v6767)
  t613 = extract<31:24>(v6767)
  t614 = extract<23:16>(v6767)
  t615 = extract<15:8>(v6767)
  t616 = extract<63:56>(v6802)
  t617 = extract<55:48>(v6802)
  t618 = extract<47:40>(v6802)
  t619 = extract<39:32>(v6802)
  t620 = extract<31:24>(v6802)
  t621 = extract<23:16>(v6802)
  t622 = extract<15:8>(v6802)
  t623 = extract<63:56>(v6711)
  t624 = extract<55:48>(v6711)
  t625 = extract<47:40>(v6711)
  t626 = extract<39:32>(v6711)
  t627 = extract<31:24>(v6711)
  t628 = extract<23:16>(v6711)
  t629 = extract<15:8>(v6711)
  t630 = extract<63:56>(v7042)
  t631 = extract<55:48>(v7042)
  t632 = extract<47:40>(v7042)
  t633 = extract<39:32>(v7042)
  t634 = extract<31:24>(v7042)
  t635 = extract<23:16>(v7042)
  t636 = extract<15:8>(v7042)
  t637 = extract<63:56>(v7071)
  t638 = extract<55:48>(v7071)
  t639 = extract<47:40>(v7071)
  t640 = extract<39:32>(v7071)
  t641 = extract<31:24>(v7071)
  t642 = extract<23:16>(v7071)
  t643 = extract<15:8>(v7071)
  t644 = extract<63:56>(v7306)
  t645 = extract<55:48>(v7306)
  t646 = extract<47:40>(v7306)
  t647 = extract<39:32>(v7306)
  t648 = extract<31:24>(v7306)
  t649 = extract<23:16>(v7306)
  t650 = extract<15:8>(v7306)
  t651 = extract<63:56>(v7336)
  t652 = extract<55:48>(v7336)
  t653 = extract<47:40>(v7336)
  t654 = extract<39:32>(v7336)
  t655 = extract<31:24>(v7336)
  t656 = extract<23:16>(v7336)
  t657 = extract<15:8>(v7336)
  t658 = extract<7:0>(v7477)
  t659 = (0x2 * extract<7:0>(v7477))
  t660 = (0x3 * extract<7:0>(v7477))
  t661 = (0x4 * extract<7:0>(v7477))
  t662 = (0x5 * extract<7:0>(v7477))
  t663 = (0x6 * extract<7:0>(v7477))
  t664 = (0x7 * extract<7:0>(v7477))
  t665 = (0x8 * extract<7:0>(v7477))
  t666 = (0x9 * extract<7:0>(v7477))
  t667 = (0xa * extract<7:0>(v7477))
  t668 = (0xb * extract<7:0>(v7477))
  t669 = (0xc * extract<7:0>(v7477))
  t670 = (0xd * extract<7:0>(v7477))
  t671 = (0xe * extract<7:0>(v7477))
  t672 = (0xf * extract<7:0>(v7477))
  t673 = (0x10 * extract<7:0>(v7477))
  t674 = (0x11 * extract<7:0>(v7477))
  t675 = (0x12 * extract<7:0>(v7477))
  t676 = (0x13 * extract<7:0>(v7477))
  t677 = (0x14 * extract<7:0>(v7477))
  t678 = (0x15 * extract<7:0>(v7477))
  t679 = (0x16 * extract<7:0>(v7477))
  t680 = (0x17 * extract<7:0>(v7477))
  t681 = (0x18 * extract<7:0>(v7477))
  t682 = (0x19 * extract<7:0>(v7477))
  t683 = (0x1a * extract<7:0>(v7477))
  t684 = (0x1b * extract<7:0>(v7477))
  t685 = (0x1c * extract<7:0>(v7477))
  t686 = (0x1d * extract<7:0>(v7477))
  t687 = (0x1e * extract<7:0>(v7477))
  t688 = (0x1f * extract<7:0>(v7477))
  t689 = (0x20 * extract<7:0>(v7477))
  t690 = (0x21 * extract<7:0>(v7477))
  t691 = (0x22 * extract<7:0>(v7477))
  t692 = (0x23 * extract<7:0>(v7477))
  t693 = (0x24 * extract<7:0>(v7477))
  t694 = (0x25 * extract<7:0>(v7477))
  t695 = (0x26 * extract<7:0>(v7477))
  t696 = (0x27 * extract<7:0>(v7477))
  t697 = (0x28 * extract<7:0>(v7477))
  t698 = (0x29 * extract<7:0>(v7477))
  t699 = (0x2a * extract<7:0>(v7477))
  t700 = (0x2b * extract<7:0>(v7477))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1419ddd4e: mov rax, qword ptr [r12]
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

    // 0x14059609b: imul r9, r15
    r9 = v3338;

    // 0x1405960ac: mov rsi, r11
    rsi = v2794;

    // 0x1405960d9: add r8, r11
    r8 = v3405;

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

    // 0x140596633: xor r11, rax
    r11 = t148;

    // 0x140596636: imul r11, rsi
    r11 = t149;

    // 0x14059663a: xor r11, rdi
    r11 = t150;

    // 0x14059663d: sub r11, r12
    r11 = t151;

    // 0x140596640: sub r11, r14
    r11 = t152;

    // 0x140596643: sub r11, r10
    r11 = t153;

    // 0x140596646: sub r11, r9
    r11 = v5094;

    // 0x140596653: add rax, r11
    rax = t154;

    // 0x140596656: add r8, qword ptr [rbp - 0x80]
    r8 = t155;

    // 0x14059665a: add r8, r9
    r8 = v5120;

    // 0x140596667: add rcx, r8
    rcx = t156;

    // 0x140596672: add rcx, rax
    rcx = v5138;

    // 0x140596683: mov r14, qword ptr [rbp - 0x48]
    r14 = v3359;

    // 0x14059668a: mov r11, qword ptr [rbp - 0x60]
    r11 = v3207;

    // 0x14059668e: sub rax, r11
    rax = t157;

    // 0x14059669b: add rcx, rax
    rcx = t158;

    // 0x14059669e: imul rcx, qword ptr [rbp - 0x68]
    rcx = v5203;

    // 0x1405966a3: lea rax, [rcx + r11]
    rax = t159;

    // 0x1405966a7: mov r9, qword ptr [rbp - 0x40]
    r9 = v3136;

    // 0x1405966ab: sub r9, rax
    r9 = t160;

    // 0x1405966ae: mov rbx, qword ptr [rbp - 0x38]
    rbx = v4173;

    // 0x1405966b2: mov rsi, rbx
    rsi = v5227;

    // 0x1405966b5: imul rsi, r9
    rsi = t161;

    // 0x1405966b9: mov rdi, qword ptr [rbp - 0x78]
    rdi = v2792;

    // 0x1405966bd: sub rdi, rax
    rdi = t162;

    // 0x1405966c0: sub rdi, rsi
    rdi = t163;

    // 0x1405966c3: mov r8, qword ptr [rbp - 0x50]
    r8 = v4540;

    // 0x1405966c7: imul rdi, r8
    rdi = v5245;

    // 0x1405966cb: lea rdx, [rsi + rdi]
    rdx = t164;

    // 0x1405966cf: add rax, rdx
    rax = t165;

    // 0x1405966d2: sub r9, rdx
    r9 = t166;

    // 0x1405966e2: mov r10, qword ptr [rbp - 0x28]
    r10 = v3071;

    // 0x1405966e6: sub r10, r11
    r10 = t167;

    // 0x1405966e9: add r10, rdx
    r10 = t168;

    // 0x1405966f6: add r12, r10
    r12 = t169;

    // 0x1405966f9: mov rdx, r12
    rdx = v5306;

    // 0x1405966fc: sub rdx, rcx
    rdx = t170;

    // 0x1405966ff: sub rdx, rsi
    rdx = t171;

    // 0x140596702: sub rdx, rdi
    rdx = t172;

    // 0x140596705: mov rcx, r9
    rcx = v5269;

    // 0x140596708: mov rdi, qword ptr [rbp - 0x58]
    rdi = v4569;

    // 0x14059670c: imul rcx, rdi
    rcx = t173;

    // 0x140596710: add rax, rcx
    rax = t174;

    // 0x140596713: sub rdx, rcx
    rdx = t175;

    // 0x140596716: sub r9, rcx
    r9 = t176;

    // 0x14059671e: add rax, rdx
    rax = v5348;

    // 0x140596721: mov rcx, r9
    rcx = v5364;

    // 0x140596724: sub rcx, rdx
    rcx = v5384;

    // 0x14059672b: add rcx, rax
    rcx = v5376;

    // 0x140596732: mov rcx, r14
    rcx = v5182;

    // 0x140596746: mov r14, qword ptr [rbp - 0x30]
    r14 = v3149;

    // 0x14059674a: sub r14, r15
    r14 = t177;

    // 0x140596757: add r14, rcx
    r14 = t178;

    // 0x140596764: or rdi, r8
    rdi = t179;

    // 0x14059676b: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2869;

    // 0x14059676f: or rsi, rax
    rsi = v5454;

    // 0x140596772: or rsi, rdi
    rsi = v5472;

    // 0x140596779: or rsi, rbx
    rsi = t180;

    // 0x14059677c: imul rsi, r14
    rsi = t181;

    // 0x140596786: mov edi, r13d
    rdi = t182;

    // 0x140596789: and edi, r10d
    rdi = t183;

    // 0x140596792: mov ecx, r13d
    rcx = t184;

    // 0x140596795: and ecx, r11d
    rcx = t185;

    // 0x140596798: add ecx, ecx
    rcx = t186;

    // 0x14059679a: add r11d, r13d
    r11 = t187;

    // 0x14059679d: and r11d, r10d
    r11 = t188;

    // 0x1405967a0: neg ecx
    rcx = t189;

    // 0x1405967a2: lea eax, [rcx + r13]
    rax = t190;

    // 0x1405967a6: add eax, 0x4f705
    rax = t191;

    // 0x1405967ab: and eax, r10d
    rax = t192;

    // 0x1405967ae: mov rcx, r13
    rcx = v3177;

    // 0x1405967b1: shr rcx, 0x18
    rcx = t193;

    // 0x1405967b5: mov r9d, ecx
    r9 = t194;

    // 0x1405967b8: and r9d, r10d
    r9 = t195;

    // 0x1405967bb: mov r8, r13
    r8 = v3177;

    // 0x1405967be: shr r8, 0x17
    r8 = t196;

    // 0x1405967c2: and r8d, 0x32c042
    r8 = t197;

    // 0x1405967ce: seta bl
    rbx = t198;

    // 0x1405967d4: adc ecx, 0x196021
    rcx = t199;

    // 0x1405967da: mov edx, ecx
    rdx = t199;

    // 0x1405967dc: sub edx, r8d
    rdx = t200;

    // 0x1405967df: sub edx, ebx
    rdx = t201;

    // 0x1405967e1: mov r11d, edx
    r11 = t201;

    // 0x1405967e4: shl rdx, 0x18
    rdx = t202;

    // 0x1405967e8: or rax, rdx
    rax = t203;

    // 0x1405967eb: and r11d, r10d
    r11 = t204;

    // 0x1405967ee: mov rdi, r13
    rdi = v3177;

    // 0x1405967f1: shr rdi, 0x30
    rdi = t205;

    // 0x1405967f5: shr r13, 0x2f
    r13 = t206;

    // 0x1405967f9: and r13d, 0x32e6
    r13 = t207;

    // 0x140596800: and ecx, r10d
    rcx = t208;

    // 0x140596805: or r8d, ebx
    r8 = t209;

    // 0x140596808: sete dl
    rdx = t210;

    // 0x14059680b: and edx, ebx
    rdx = t211;

    // 0x140596812: seta bl
    rbx = t212;

    // 0x140596815: or ebx, edx
    rbx = t213;

    // 0x140596817: or ebx, r13d
    rbx = t214;

    // 0x14059681d: adc di, 0
    rdi = t215;

    // 0x140596821: sub edi, ebx
    rdi = t216;

    // 0x140596823: add edi, 0x1973
    rdi = t217;

    // 0x140596829: shl rdi, 0x30
    rdi = t218;

    // 0x140596837: and rax, rdx
    rax = t219;

    // 0x14059683a: or rax, rdi
    rax = t220;

    // 0x140596844: add r15, rsi
    r15 = t221;

    // 0x140596847: mov rcx, rax
    rcx = v5864;

    // 0x14059684a: sub rcx, r15
    rcx = t222;

    // 0x140596857: add rcx, rax
    rcx = t223;

    // 0x14059685a: sub r14, rsi
    r14 = t224;

    // 0x14059685d: mov rdi, qword ptr [rbp - 8]
    rdi = v4982;

    // 0x140596865: sub r14, rcx
    r14 = v5910;

    // 0x140596868: add rcx, r15
    rcx = v5882;

    // 0x140596875: add rax, rcx
    rax = t225;

    // 0x140596878: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5053;

    // 0x140596880: add rax, r14
    rax = v5942;

    // 0x140596898: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3181;

    // 0x14059689f: sub rdx, rax
    rdx = t226;

    // 0x1405968ac: add rcx, rdx
    rcx = t227;

    // 0x1405968af: mov rdx, rdi
    rdx = v5918;

    // 0x1405968b2: or rdx, rsi
    rdx = v5950;

    // 0x1405968b5: or rdx, qword ptr [rbp - 0x38]
    rdx = v4173;

    // 0x1405968b9: or rdx, qword ptr [rbp - 0x18]
    rdx = t228;

    // 0x1405968bd: imul rdx, rcx
    rdx = t229;

    // 0x1405968ce: add rcx, rdx
    rcx = t230;

    // 0x1405968df: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3194;

    // 0x1405968e3: mov rcx, rdx
    rcx = v6062;

    // 0x1405968e9: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3233;

    // 0x1405968f0: and rax, rdi
    rax = t231;

    // 0x1405968f7: mov rcx, rdx
    rcx = v6062;

    // 0x140596901: shr rdi, 0x21
    rdi = t232;

    // 0x14059690e: add rdi, rax
    rdi = v6082;

    // 0x140596913: mov r11, qword ptr [rbp - 0x78]
    r11 = v2792;

    // 0x14059691c: lea r14d, [rdi + r11]
    r14 = t233;

    // 0x140596920: mov r15d, r14d
    r15 = t233;

    // 0x140596923: sub r14d, eax
    r14 = t233;

    // 0x140596926: mov rcx, r11
    rcx = v6135;

    // 0x140596929: shr rcx, 0x17
    rcx = t234;

    // 0x14059692d: mov rax, rdi
    rax = v6125;

    // 0x14059693b: and r15d, r10d
    r15 = t235;

    // 0x14059693e: and r14d, r10d
    r14 = t236;

    // 0x140596941: mov r13, r11
    r13 = v6135;

    // 0x140596944: shr r13, 0x18
    r13 = t237;

    // 0x140596948: mov r8, rdi
    r8 = v6125;

    // 0x140596955: add r8d, r13d
    r8 = t238;

    // 0x14059695d: seta dl
    rdx = t239;

    // 0x14059696a: add r8d, edx
    r8 = t240;

    // 0x14059696d: mov esi, r8d
    rsi = t240;

    // 0x140596970: and esi, r10d
    rsi = t241;

    // 0x140596973: sub r8d, eax
    r8 = t240;

    // 0x140596976: sub r8d, r9d
    r8 = t240;

    // 0x140596979: and r10d, r8d
    r10 = t242;

    // 0x14059697c: shl r8, 0x18
    r8 = t243;

    // 0x140596980: or r14, r8
    r14 = t244;

    // 0x140596983: mov r8, r11
    r8 = v6135;

    // 0x140596986: shr r8, 0x30
    r8 = t245;

    // 0x14059698a: mov r15, rdi
    r15 = v6125;

    // 0x14059699c: seta cl
    rcx = t246;

    // 0x14059699f: add r13d, edx
    r13 = t247;

    // 0x1405969ab: sete bl
    rbx = t248;

    // 0x1405969ae: and ebx, edx
    rbx = t249;

    // 0x1405969b0: or ebx, ecx
    rbx = t250;

    // 0x1405969b7: mov r13, qword ptr [rbp - 0xb8]
    r13 = v2673;

    // 0x1405969be: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5161;

    // 0x1405969c6: mov rsi, qword ptr [rbp - 0x40]
    rsi = v5398;

    // 0x1405969ce: mov rsi, qword ptr [rbp - 0x88]
    rsi = v5956;

    // 0x1405969d9: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6041;

    // 0x1405969fd: add r15d, r8d
    r15 = t251;

    // 0x140596a00: add r15d, ebx
    r15 = t252;

    // 0x140596a03: sub r15d, edx
    r15 = t252;

    // 0x140596a10: and r14, rax
    r14 = t253;

    // 0x140596a13: shl r15, 0x30
    r15 = t254;

    // 0x140596a17: or r14, r15
    r14 = t255;

    // 0x140596a1a: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3002;

    // 0x140596a21: or rdx, qword ptr [rbp - 0x28]
    rdx = v6606;

    // 0x140596a25: mov r10, qword ptr [rbp - 0x10]
    r10 = v5053;

    // 0x140596a29: or rdx, r10
    rdx = v6608;

    // 0x140596a2c: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3194;

    // 0x140596a30: mov rax, rcx
    rax = v6624;

    // 0x140596a33: sub rax, r14
    rax = t256;

    // 0x140596a36: imul rax, rdx
    rax = v6628;

    // 0x140596a3a: add rax, r14
    rax = t257;

    // 0x140596a46: sub r11, rax
    r11 = v6135;

    // 0x140596a49: mov rdi, qword ptr [rbp - 8]
    rdi = v4982;

    // 0x140596a4d: mov rcx, rdi
    rcx = v6669;

    // 0x140596a50: mov rsi, qword ptr [rbp - 0x68]
    rsi = v4071;

    // 0x140596a54: or rcx, rsi
    rcx = v6673;

    // 0x140596a57: or rcx, r10
    rcx = v6675;

    // 0x140596a5a: mov rbx, qword ptr [rbp - 0x30]
    rbx = v5472;

    // 0x140596a5e: or rcx, rbx
    rcx = t258;

    // 0x140596a61: mov r8, qword ptr [rbp - 0x38]
    r8 = v4173;

    // 0x140596a65: or rcx, r8
    rcx = t259;

    // 0x140596a68: imul rcx, r11
    rcx = t260;

    // 0x140596a6c: add rcx, rax
    rcx = v6707;

    // 0x140596a6f: mov r9, qword ptr [rbp - 0x60]
    r9 = v3207;

    // 0x140596a73: sub rax, r9
    rax = t261;

    // 0x140596a76: imul rax, rbx
    rax = t262;

    // 0x140596a7a: sub r12, rax
    r12 = t263;

    // 0x140596a81: add r12, rax
    r12 = v6729;

    // 0x140596a84: lea rax, [r12 + r9]
    rax = t264;

    // 0x140596a88: neg r12
    r12 = t265;

    // 0x140596a8f: add r12, rax
    r12 = v6753;

    // 0x140596a99: mov rax, qword ptr [rbp - 0xd0]
    rax = v3220;

    // 0x140596aa0: mov rdi, qword ptr [rbp - 0x90]
    rdi = v5864;

    // 0x140596aa7: sub rax, rdi
    rax = t266;

    // 0x140596aaa: imul rax, rdx
    rax = v6790;

    // 0x140596aae: add rax, rdi
    rax = t267;

    // 0x140596abf: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3427;

    // 0x140596ac6: sub r9, rdx
    r9 = t268;

    // 0x140596ac9: imul r9, rsi
    r9 = v6834;

    // 0x140596ad7: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v3788;

    // 0x140596aec: add rax, rcx
    rax = v6854;

    // 0x140596aef: imul rax, rsi
    rax = v6856;

    // 0x140596af3: add rdx, r9
    rdx = t269;

    // 0x140596af6: mov r10, qword ptr [rbp - 0xd8]
    r10 = v3246;

    // 0x140596afd: sub r10, rdx
    r10 = t270;

    // 0x140596b00: mov r11, rdx
    r11 = v6868;

    // 0x140596b13: mov rdx, r8
    rdx = v6698;

    // 0x140596b16: imul rsi, r8
    rsi = t271;

    // 0x140596b1a: imul rdx, r10
    rdx = t272;

    // 0x140596b1e: add r9, rdx
    r9 = t273;

    // 0x140596b21: neg r9
    r9 = t274;

    // 0x140596b24: mov r15, qword ptr [rbp - 0x50]
    r15 = v4540;

    // 0x140596b28: imul r9, r15
    r9 = v6924;

    // 0x140596b2c: lea r8, [rdx + r9]
    r8 = t275;

    // 0x140596b30: sub r10, r8
    r10 = t276;

    // 0x140596b33: add r8, r11
    r8 = t277;

    // 0x140596b36: add rdx, r11
    rdx = t278;

    // 0x140596b39: add rdx, r9
    rdx = t279;

    // 0x140596b3c: mov r9, r10
    r9 = v6940;

    // 0x140596b3f: mov r11, qword ptr [rbp - 0x58]
    r11 = v4569;

    // 0x140596b43: imul r9, r11
    r9 = t280;

    // 0x140596b47: add rdx, r9
    rdx = t281;

    // 0x140596b4a: sub r14, rdx
    r14 = t282;

    // 0x140596b4d: add r8, r9
    r8 = t283;

    // 0x140596b50: mov rdx, r10
    rdx = v6940;

    // 0x140596b53: sub rdx, r9
    rdx = t284;

    // 0x140596b56: mov r10, qword ptr [rbp - 8]
    r10 = v4982;

    // 0x140596b5e: add r8, r14
    r8 = v6996;

    // 0x140596b61: sub rdx, r14
    rdx = v7006;

    // 0x140596b64: mov r14, qword ptr [rbp - 0x10]
    r14 = v5053;

    // 0x140596b6c: add rdx, r8
    rdx = v7020;

    // 0x140596b84: add rdx, qword ptr [rbp - 0x98]
    rdx = t285;

    // 0x140596ba0: sub rcx, rsi
    rcx = t286;

    // 0x140596bad: add rdi, rcx
    rdi = t287;

    // 0x140596bb0: imul rdi, r15
    rdi = v7106;

    // 0x140596bb4: sub rcx, rdi
    rcx = t288;

    // 0x140596bc1: add r8, rcx
    r8 = t289;

    // 0x140596bc4: imul r8, r11
    r8 = t290;

    // 0x140596bc8: sub rcx, r8
    rcx = t291;

    // 0x140596bd5: add r9, rcx
    r9 = t292;

    // 0x140596bdc: sub rcx, r9
    rcx = v7140;

    // 0x140596be9: add r10, rcx
    r10 = t293;

    // 0x140596bf0: add rdx, qword ptr [rbp - 0xe0]
    rdx = v3179;

    // 0x140596bfa: add rdx, rsi
    rdx = t294;

    // 0x140596bfd: add rdx, rdi
    rdx = t295;

    // 0x140596c00: add rdx, r8
    rdx = t296;

    // 0x140596c03: add rdx, r9
    rdx = v7216;

    // 0x140596c06: add rdx, r10
    rdx = v7224;

    // 0x140596c13: add rax, rdx
    rax = t297;

    // 0x140596c16: add rax, qword ptr [rbp - 0x20]
    rax = t298;

    // 0x140596c1a: mov r12, r13
    r12 = v6447;

    // 0x140596c24: pop rbp
    rbp = v2057;

    // 0x140427c12: mov rsp, r12
    rsp = v7258;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6462;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6475;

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
    r9 = v6488;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6640;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6767;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6802;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6711;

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
    rdx = v7042;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14000fc4a: mov rax, rcx
    rax = v7286;

    // 0x14000fc4d: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14000fc57: mov r9, rdx
    r9 = v7342;

    // 0x14000fc5a: imul r9, r8
    r9 = t299;

    // 0x14000fc5e: mov r10, r9
    r10 = v7402;

    // 0x14000fc61: shr r10, 0x20
    r10 = t300;

    // 0x14000fc65: mov rcx, r9
    rcx = v7402;

    // 0x14000fc68: shr rcx, 0x3c
    rcx = t301;

    // 0x14000fc6c: shr r10, cl
    r10 = t302;

    // 0x14000fc6f: xor r10, r9
    r10 = t303;

    // 0x14000fc72: imul r10, r8
    r10 = t304;

    // 0x14000fc76: xor r10, rdx
    r10 = t305;

    // 0x14000fc79: mov bl, byte ptr [rax + 8]
    rbx = t306;

    // 0x14000fc7c: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x14000fc8f: imul rax, r10
    rax = t307;

    // 0x14000fc9d: xor rcx, rdx
    rcx = t308;

    // 0x14000fca0: xor rcx, rax
    rcx = t309;

    // 0x14000fcad: imul rax, r10
    rax = t310;

    // 0x14000fcb8: sub rdx, rax
    rdx = t311;

    // 0x14000fcbb: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t312;
    *(uint8_t*)0x7fff001fee4e = t313;
    *(uint8_t*)0x7fff001fee4d = t314;
    *(uint8_t*)0x7fff001fee4c = t315;
    *(uint8_t*)0x7fff001fee4b = t316;
    *(uint8_t*)0x7fff001fee4a = t317;
    *(uint8_t*)0x7fff001fee49 = t318;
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
    *(uint8_t*)0x7fff001fee77 = t319;
    *(uint8_t*)0x7fff001fee76 = t320;
    *(uint8_t*)0x7fff001fee75 = t321;
    *(uint8_t*)0x7fff001fee74 = t322;
    *(uint8_t*)0x7fff001fee73 = t323;
    *(uint8_t*)0x7fff001fee72 = t324;
    *(uint8_t*)0x7fff001fee71 = t325;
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
    *(uint8_t*)0x7fff001fee97 = t326;
    *(uint8_t*)0x7fff001fee96 = t327;
    *(uint8_t*)0x7fff001fee95 = t328;
    *(uint8_t*)0x7fff001fee94 = t329;
    *(uint8_t*)0x7fff001fee93 = t330;
    *(uint8_t*)0x7fff001fee92 = t331;
    *(uint8_t*)0x7fff001fee91 = t332;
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
    *(uint8_t*)0x7fff001feecf = t333;
    *(uint8_t*)0x7fff001feece = t334;
    *(uint8_t*)0x7fff001feecd = t335;
    *(uint8_t*)0x7fff001feecc = t336;
    *(uint8_t*)0x7fff001feecb = t337;
    *(uint8_t*)0x7fff001feeca = t338;
    *(uint8_t*)0x7fff001feec9 = t339;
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
    *(uint8_t*)0x7fff001fee27 = t340;
    *(uint8_t*)0x7fff001fee26 = t341;
    *(uint8_t*)0x7fff001fee25 = t342;
    *(uint8_t*)0x7fff001fee24 = t343;
    *(uint8_t*)0x7fff001fee23 = t344;
    *(uint8_t*)0x7fff001fee22 = t345;
    *(uint8_t*)0x7fff001fee21 = t346;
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
    *(uint8_t*)0x7fff001fef2f = t347;
    *(uint8_t*)0x7fff001fef2e = t348;
    *(uint8_t*)0x7fff001fef2d = t349;
    *(uint8_t*)0x7fff001fef2c = t350;
    *(uint8_t*)0x7fff001fef2b = t351;
    *(uint8_t*)0x7fff001fef2a = t352;
    *(uint8_t*)0x7fff001fef29 = t353;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t354;
    *(uint8_t*)0x7fff001fef3e = t355;
    *(uint8_t*)0x7fff001fef3d = t356;
    *(uint8_t*)0x7fff001fef3c = t357;
    *(uint8_t*)0x7fff001fef3b = t358;
    *(uint8_t*)0x7fff001fef3a = t359;
    *(uint8_t*)0x7fff001fef39 = t360;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t361;
    *(uint8_t*)0x7fff001fef46 = t362;
    *(uint8_t*)0x7fff001fef45 = t363;
    *(uint8_t*)0x7fff001fef44 = t364;
    *(uint8_t*)0x7fff001fef43 = t365;
    *(uint8_t*)0x7fff001fef42 = t366;
    *(uint8_t*)0x7fff001fef41 = t367;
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
    *(uint8_t*)0x7fff001fef67 = t368;
    *(uint8_t*)0x7fff001fef66 = t369;
    *(uint8_t*)0x7fff001fef65 = t370;
    *(uint8_t*)0x7fff001fef64 = t371;
    *(uint8_t*)0x7fff001fef63 = t372;
    *(uint8_t*)0x7fff001fef62 = t373;
    *(uint8_t*)0x7fff001fef61 = t374;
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
    *(uint8_t*)0x7fff001fef97 = t375;
    *(uint8_t*)0x7fff001fef96 = t376;
    *(uint8_t*)0x7fff001fef95 = t377;
    *(uint8_t*)0x7fff001fef94 = t378;
    *(uint8_t*)0x7fff001fef93 = t379;
    *(uint8_t*)0x7fff001fef92 = t380;
    *(uint8_t*)0x7fff001fef91 = t381;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t382;
    *(uint8_t*)0x7fff001fef9e = t383;
    *(uint8_t*)0x7fff001fef9d = t384;
    *(uint8_t*)0x7fff001fef9c = t385;
    *(uint8_t*)0x7fff001fef9b = t386;
    *(uint8_t*)0x7fff001fef9a = t387;
    *(uint8_t*)0x7fff001fef99 = t388;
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
    *(uint8_t*)0x7fff001fefb7 = t389;
    *(uint8_t*)0x7fff001fefb6 = t390;
    *(uint8_t*)0x7fff001fefb5 = t391;
    *(uint8_t*)0x7fff001fefb4 = t392;
    *(uint8_t*)0x7fff001fefb3 = t393;
    *(uint8_t*)0x7fff001fefb2 = t394;
    *(uint8_t*)0x7fff001fefb1 = t395;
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

    // 0x1403cbd22: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1419ddd5f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1419ddd70: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140595e86: push rbp
    *(uint8_t*)0x7fff001fee37 = t368;
    *(uint8_t*)0x7fff001fee36 = t369;
    *(uint8_t*)0x7fff001fee35 = t370;
    *(uint8_t*)0x7fff001fee34 = t371;
    *(uint8_t*)0x7fff001fee33 = t372;
    *(uint8_t*)0x7fff001fee32 = t373;
    *(uint8_t*)0x7fff001fee31 = t374;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140595eab: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t396;
    *(uint8_t*)0x7fff001fedbe = t397;
    *(uint8_t*)0x7fff001fedbd = t398;
    *(uint8_t*)0x7fff001fedbc = t399;
    *(uint8_t*)0x7fff001fedbb = t400;
    *(uint8_t*)0x7fff001fedba = t401;
    *(uint8_t*)0x7fff001fedb9 = t402;
    *(uint64_t*)0x7fff001fedb8 = v2792;

    // 0x140595ebb: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x4eb1ffbf7f2af6f8;

    // 0x140595ed1: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x717ca3fe1ee19fc8;

    // 0x140595ee2: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x717ca3fe1ee19fc7;

    // 0x140595eed: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2869;

    // 0x140595f4d: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v2836;

    // 0x140595f5e: cmp r11, rsi
    *(bytes<0>*)<sym> = 0xf69dbb5db3fe7907;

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
    *(bytes<0>*)<sym> = 0xf69dbb5db3fe7908;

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
    *(uint8_t*)0x7fff001fedf7 = t403;
    *(uint8_t*)0x7fff001fedf6 = t404;
    *(uint8_t*)0x7fff001fedf5 = t405;
    *(uint8_t*)0x7fff001fedf4 = t406;
    *(uint8_t*)0x7fff001fedf3 = t407;
    *(uint8_t*)0x7fff001fedf2 = t408;
    *(uint8_t*)0x7fff001fedf1 = t409;
    *(uint64_t*)0x7fff001fedf0 = v3136;

    // 0x140595fd6: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t410;
    *(uint8_t*)0x7fff001fee06 = t411;
    *(uint8_t*)0x7fff001fee05 = t412;
    *(uint8_t*)0x7fff001fee04 = t413;
    *(uint8_t*)0x7fff001fee03 = t414;
    *(uint8_t*)0x7fff001fee02 = t415;
    *(uint8_t*)0x7fff001fee01 = t416;
    *(uint64_t*)0x7fff001fee00 = v3149;

    // 0x140595fe4: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t417;
    *(uint8_t*)0x7fff001fee16 = t418;
    *(uint8_t*)0x7fff001fee15 = t419;
    *(uint8_t*)0x7fff001fee14 = t420;
    *(uint8_t*)0x7fff001fee13 = t421;
    *(uint8_t*)0x7fff001fee12 = t422;
    *(uint8_t*)0x7fff001fee11 = t423;
    *(uint64_t*)0x7fff001fee10 = v3164;

    // 0x140596000: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = t424;
    *(uint8_t*)0x7fff001fed96 = t425;
    *(uint8_t*)0x7fff001fed95 = t426;
    *(uint8_t*)0x7fff001fed94 = t427;
    *(uint8_t*)0x7fff001fed93 = t428;
    *(uint8_t*)0x7fff001fed92 = t429;
    *(uint8_t*)0x7fff001fed91 = t430;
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
    *(uint8_t*)0x7fff001fedd7 = t431;
    *(uint8_t*)0x7fff001fedd6 = t432;
    *(uint8_t*)0x7fff001fedd5 = t433;
    *(uint8_t*)0x7fff001fedd4 = t434;
    *(uint8_t*)0x7fff001fedd3 = t435;
    *(uint8_t*)0x7fff001fedd2 = t436;
    *(uint8_t*)0x7fff001fedd1 = t437;
    *(uint64_t*)0x7fff001fedd0 = v3207;

    // 0x140596027: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = t438;
    *(uint8_t*)0x7fff001fed66 = t439;
    *(uint8_t*)0x7fff001fed65 = t440;
    *(uint8_t*)0x7fff001fed64 = t441;
    *(uint8_t*)0x7fff001fed63 = t442;
    *(uint8_t*)0x7fff001fed62 = t443;
    *(uint8_t*)0x7fff001fed61 = t444;
    *(uint64_t*)0x7fff001fed60 = v3220;

    // 0x140596036: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t445;
    *(uint8_t*)0x7fff001fed8e = t446;
    *(uint8_t*)0x7fff001fed8d = t447;
    *(uint8_t*)0x7fff001fed8c = t448;
    *(uint8_t*)0x7fff001fed8b = t449;
    *(uint8_t*)0x7fff001fed8a = t450;
    *(uint8_t*)0x7fff001fed89 = t451;
    *(uint64_t*)0x7fff001fed88 = v3233;

    // 0x140596045: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = t452;
    *(uint8_t*)0x7fff001fed5e = t453;
    *(uint8_t*)0x7fff001fed5d = t454;
    *(uint8_t*)0x7fff001fed5c = t455;
    *(uint8_t*)0x7fff001fed5b = t456;
    *(uint8_t*)0x7fff001fed5a = t457;
    *(uint8_t*)0x7fff001fed59 = t458;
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
    *(uint8_t*)0x7fff001ff009 = 0xfc;
    *(uint64_t*)0x7fff001ff008 = v3417;

    // 0x14059635a: and eax, edi
    *(bytes<0>*)<sym> = t459;

    // 0x14059635c: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t460;
    *(uint8_t*)0x7fff001fedfe = t461;
    *(uint8_t*)0x7fff001fedfd = t462;
    *(uint8_t*)0x7fff001fedfc = t463;
    *(uint8_t*)0x7fff001fedfb = t464;
    *(uint8_t*)0x7fff001fedfa = t465;
    *(uint8_t*)0x7fff001fedf9 = t466;
    *(uint64_t*)0x7fff001fedf8 = v4173;

    // 0x140596474: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0xd4;
    *(uint8_t*)0x7fff001fedee = 0x6b;
    *(uint8_t*)0x7fff001feded = 0x16;
    *(uint8_t*)0x7fff001fedec = 0x3c;
    *(uint8_t*)0x7fff001fedeb = 0xd7;
    *(uint8_t*)0x7fff001fedea = 0xd6;
    *(uint8_t*)0x7fff001fede9 = 0xca;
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
    *(bytes<0>*)<sym> = t467;

    // 0x1405964a1: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t468;
    *(uint8_t*)0x7fff001fedde = t469;
    *(uint8_t*)0x7fff001feddd = t470;
    *(uint8_t*)0x7fff001feddc = t471;
    *(uint8_t*)0x7fff001feddb = t472;
    *(uint8_t*)0x7fff001fedda = t473;
    *(uint8_t*)0x7fff001fedd9 = t474;
    *(uint64_t*)0x7fff001fedd8 = v4569;

    // 0x1405964d4: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t475;
    *(uint8_t*)0x7fff001fed9e = t476;
    *(uint8_t*)0x7fff001fed9d = t477;
    *(uint8_t*)0x7fff001fed9c = t478;
    *(uint8_t*)0x7fff001fed9b = t479;
    *(uint8_t*)0x7fff001fed9a = t480;
    *(uint8_t*)0x7fff001fed99 = t481;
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

    // 0x14059666e: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5053;

    // 0x140596675: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t482;
    *(uint8_t*)0x7fff001fee16 = t483;
    *(uint8_t*)0x7fff001fee15 = t484;
    *(uint8_t*)0x7fff001fee14 = t485;
    *(uint8_t*)0x7fff001fee13 = t486;
    *(uint8_t*)0x7fff001fee12 = t487;
    *(uint8_t*)0x7fff001fee11 = t488;
    *(uint64_t*)0x7fff001fee10 = v5161;

    // 0x14059672e: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t489;
    *(uint8_t*)0x7fff001fedf6 = t490;
    *(uint8_t*)0x7fff001fedf5 = t491;
    *(uint8_t*)0x7fff001fedf4 = t492;
    *(uint8_t*)0x7fff001fedf3 = t493;
    *(uint8_t*)0x7fff001fedf2 = t494;
    *(uint8_t*)0x7fff001fedf1 = t495;
    *(uint64_t*)0x7fff001fedf0 = v5398;

    // 0x140596760: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5454;

    // 0x140596767: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t496;
    *(uint8_t*)0x7fff001fee06 = t497;
    *(uint8_t*)0x7fff001fee05 = t498;
    *(uint8_t*)0x7fff001fee04 = t499;
    *(uint8_t*)0x7fff001fee03 = t500;
    *(uint8_t*)0x7fff001fee02 = t501;
    *(uint8_t*)0x7fff001fee01 = t502;
    *(uint64_t*)0x7fff001fee00 = v5472;

    // 0x140596775: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t503;
    *(uint8_t*)0x7fff001fee1e = t504;
    *(uint8_t*)0x7fff001fee1d = t505;
    *(uint8_t*)0x7fff001fee1c = t506;
    *(uint8_t*)0x7fff001fee1b = t507;
    *(uint8_t*)0x7fff001fee1a = t508;
    *(uint8_t*)0x7fff001fee19 = t509;
    *(uint64_t*)0x7fff001fee18 = v5499;

    // 0x140596786: mov edi, r13d
    *(bytes<0>*)<sym> = t510;

    // 0x140596789: and edi, r10d
    *(bytes<0>*)<sym> = t511;

    // 0x140596792: mov ecx, r13d
    *(bytes<0>*)<sym> = t510;

    // 0x140596795: and ecx, r11d
    *(bytes<0>*)<sym> = t512;

    // 0x140596798: add ecx, ecx
    *(bytes<0>*)<sym> = t513;

    // 0x14059679a: add r11d, r13d
    *(bytes<0>*)<sym> = t514;

    // 0x14059679d: and r11d, r10d
    *(bytes<0>*)<sym> = t515;

    // 0x1405967a0: neg ecx
    *(bytes<0>*)<sym> = t516;

    // 0x1405967a2: lea eax, [rcx + r13]
    *(bytes<0>*)<sym> = t517;

    // 0x1405967a6: add eax, 0x4f705
    *(bytes<0>*)<sym> = t518;

    // 0x1405967ab: and eax, r10d
    *(bytes<0>*)<sym> = t519;

    // 0x1405967b5: mov r9d, ecx
    *(bytes<0>*)<sym> = t520;

    // 0x1405967b8: and r9d, r10d
    *(bytes<0>*)<sym> = t521;

    // 0x1405967c2: and r8d, 0x32c042
    *(bytes<0>*)<sym> = t522;

    // 0x1405967cb: cmp eax, r11d
    *(bytes<0>*)<sym> = t523;

    // 0x1405967d1: cmp r11d, edi
    *(bytes<0>*)<sym> = t524;

    // 0x1405967d4: adc ecx, 0x196021
    *(bytes<0>*)<sym> = t525;

    // 0x1405967dc: sub edx, r8d
    *(bytes<0>*)<sym> = t526;

    // 0x1405967df: sub edx, ebx
    *(bytes<0>*)<sym> = t527;

    // 0x1405967eb: and r11d, r10d
    *(bytes<0>*)<sym> = t528;

    // 0x1405967f9: and r13d, 0x32e6
    *(bytes<0>*)<sym> = t529;

    // 0x140596800: and ecx, r10d
    *(bytes<0>*)<sym> = t530;

    // 0x140596805: or r8d, ebx
    *(bytes<0>*)<sym> = t531;

    // 0x14059680b: and edx, ebx
    *(bytes<0>*)<sym> = t532;

    // 0x14059680f: cmp r11d, ecx
    *(bytes<0>*)<sym> = t533;

    // 0x140596815: or ebx, edx
    *(bytes<0>*)<sym> = t534;

    // 0x140596817: or ebx, r13d
    *(bytes<0>*)<sym> = t535;

    // 0x14059681a: cmp ecx, r9d
    *(bytes<0>*)<sym> = t536;

    // 0x140596821: sub edi, ebx
    *(bytes<0>*)<sym> = t537;

    // 0x140596823: add edi, 0x1973
    *(bytes<0>*)<sym> = t538;

    // 0x14059683d: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t539;
    *(uint8_t*)0x7fff001feda6 = t540;
    *(uint8_t*)0x7fff001feda5 = t541;
    *(uint8_t*)0x7fff001feda4 = t542;
    *(uint8_t*)0x7fff001feda3 = t543;
    *(uint8_t*)0x7fff001feda2 = t544;
    *(uint8_t*)0x7fff001feda1 = t545;
    *(uint64_t*)0x7fff001feda0 = v5864;

    // 0x140596883: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t546;
    *(uint8_t*)0x7fff001fedae = t547;
    *(uint8_t*)0x7fff001fedad = t548;
    *(uint8_t*)0x7fff001fedac = t549;
    *(uint8_t*)0x7fff001fedab = t550;
    *(uint8_t*)0x7fff001fedaa = t551;
    *(uint8_t*)0x7fff001feda9 = t552;
    *(uint64_t*)0x7fff001feda8 = v5956;

    // 0x1405968d1: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t553;
    *(uint8_t*)0x7fff001fee1e = t554;
    *(uint8_t*)0x7fff001fee1d = t555;
    *(uint8_t*)0x7fff001fee1c = t556;
    *(uint8_t*)0x7fff001fee1b = t557;
    *(uint8_t*)0x7fff001fee1a = t558;
    *(uint8_t*)0x7fff001fee19 = t559;
    *(uint64_t*)0x7fff001fee18 = v6041;

    // 0x14059691c: lea r14d, [rdi + r11]
    *(bytes<0>*)<sym> = t560;

    // 0x14059693b: and r15d, r10d
    *(bytes<0>*)<sym> = t561;

    // 0x14059693e: and r14d, r10d
    *(bytes<0>*)<sym> = t561;

    // 0x140596955: add r8d, r13d
    *(bytes<0>*)<sym> = t562;

    // 0x14059695a: cmp esi, r15d
    *(bytes<0>*)<sym> = t563;

    // 0x140596963: cmp r14d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14059696a: add r8d, edx
    *(bytes<0>*)<sym> = t564;

    // 0x140596970: and esi, r10d
    *(bytes<0>*)<sym> = t565;

    // 0x140596979: and r10d, r8d
    *(bytes<0>*)<sym> = t566;

    // 0x14059699a: cmp ebx, esi
    *(bytes<0>*)<sym> = t567;

    // 0x14059699f: add r13d, edx
    *(bytes<0>*)<sym> = t568;

    // 0x1405969a4: test r13d, 0xffffff
    *(bytes<0>*)<sym> = t569;

    // 0x1405969ae: and ebx, edx
    *(bytes<0>*)<sym> = t570;

    // 0x1405969b0: or ebx, ecx
    *(bytes<0>*)<sym> = t571;

    // 0x1405969b4: cmp r10d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405969c2: mov qword ptr [r13], rsi
    *(uint8_t*)0x7fff001fee47 = t572;
    *(uint8_t*)0x7fff001fee46 = t573;
    *(uint8_t*)0x7fff001fee45 = t574;
    *(uint8_t*)0x7fff001fee44 = t575;
    *(uint8_t*)0x7fff001fee43 = t576;
    *(uint8_t*)0x7fff001fee42 = t577;
    *(uint8_t*)0x7fff001fee41 = t578;
    *(uint64_t*)0x7fff001fee40 = v6449;

    // 0x1405969ca: mov qword ptr [r13 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t579;
    *(uint8_t*)0x7fff001fee4e = t580;
    *(uint8_t*)0x7fff001fee4d = t581;
    *(uint8_t*)0x7fff001fee4c = t582;
    *(uint8_t*)0x7fff001fee4b = t583;
    *(uint8_t*)0x7fff001fee4a = t584;
    *(uint8_t*)0x7fff001fee49 = t585;
    *(uint64_t*)0x7fff001fee48 = v6462;

    // 0x1405969d5: mov qword ptr [r13 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t586;
    *(uint8_t*)0x7fff001fee76 = t587;
    *(uint8_t*)0x7fff001fee75 = t588;
    *(uint8_t*)0x7fff001fee74 = t589;
    *(uint8_t*)0x7fff001fee73 = t590;
    *(uint8_t*)0x7fff001fee72 = t591;
    *(uint8_t*)0x7fff001fee71 = t592;
    *(uint64_t*)0x7fff001fee70 = v6475;

    // 0x1405969dd: mov qword ptr [r13 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t593;
    *(uint8_t*)0x7fff001fef2e = t594;
    *(uint8_t*)0x7fff001fef2d = t595;
    *(uint8_t*)0x7fff001fef2c = t596;
    *(uint8_t*)0x7fff001fef2b = t597;
    *(uint8_t*)0x7fff001fef2a = t598;
    *(uint8_t*)0x7fff001fef29 = t599;
    *(uint64_t*)0x7fff001fef28 = v6488;

    // 0x1405969ee: test eax, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405969fd: add r15d, r8d
    *(bytes<0>*)<sym> = t600;

    // 0x140596a00: add r15d, ebx
    *(bytes<0>*)<sym> = t601;

    // 0x140596a3d: mov qword ptr [r13 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t602;
    *(uint8_t*)0x7fff001fef36 = t603;
    *(uint8_t*)0x7fff001fef35 = t604;
    *(uint8_t*)0x7fff001fef34 = t605;
    *(uint8_t*)0x7fff001fef33 = t606;
    *(uint8_t*)0x7fff001fef32 = t607;
    *(uint8_t*)0x7fff001fef31 = t608;
    *(uint64_t*)0x7fff001fef30 = v6640;

    // 0x140596a92: mov qword ptr [r13 + 0xf8], r12
    *(uint8_t*)0x7fff001fef3f = t609;
    *(uint8_t*)0x7fff001fef3e = t610;
    *(uint8_t*)0x7fff001fef3d = t611;
    *(uint8_t*)0x7fff001fef3c = t612;
    *(uint8_t*)0x7fff001fef3b = t613;
    *(uint8_t*)0x7fff001fef3a = t614;
    *(uint8_t*)0x7fff001fef39 = t615;
    *(uint64_t*)0x7fff001fef38 = v6767;

    // 0x140596ab1: mov qword ptr [r13 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t616;
    *(uint8_t*)0x7fff001fef46 = t617;
    *(uint8_t*)0x7fff001fef45 = t618;
    *(uint8_t*)0x7fff001fef44 = t619;
    *(uint8_t*)0x7fff001fef43 = t620;
    *(uint8_t*)0x7fff001fef42 = t621;
    *(uint8_t*)0x7fff001fef41 = t622;
    *(uint64_t*)0x7fff001fef40 = v6802;

    // 0x140596ab8: mov qword ptr [r13 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t623;
    *(uint8_t*)0x7fff001fef66 = t624;
    *(uint8_t*)0x7fff001fef65 = t625;
    *(uint8_t*)0x7fff001fef64 = t626;
    *(uint8_t*)0x7fff001fef63 = t627;
    *(uint8_t*)0x7fff001fef62 = t628;
    *(uint8_t*)0x7fff001fef61 = t629;
    *(uint64_t*)0x7fff001fef60 = v6711;

    // 0x140596b6f: mov qword ptr [r13 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t630;
    *(uint8_t*)0x7fff001fefb6 = t631;
    *(uint8_t*)0x7fff001fefb5 = t632;
    *(uint8_t*)0x7fff001fefb4 = t633;
    *(uint8_t*)0x7fff001fefb3 = t634;
    *(uint8_t*)0x7fff001fefb2 = t635;
    *(uint8_t*)0x7fff001fefb1 = t636;
    *(uint64_t*)0x7fff001fefb0 = v7042;

    // 0x140596b8b: mov qword ptr [r13 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t637;
    *(uint8_t*)0x7fff001fefde = t638;
    *(uint8_t*)0x7fff001fefdd = t639;
    *(uint8_t*)0x7fff001fefdc = t640;
    *(uint8_t*)0x7fff001fefdb = t641;
    *(uint8_t*)0x7fff001fefda = t642;
    *(uint8_t*)0x7fff001fefd9 = t643;
    *(uint64_t*)0x7fff001fefd8 = v7071;

    // 0x140427c15: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0x7c;
    *(uint64_t*)0x7fff001fee38 = 0x140427c1a;

    // 0x140427c22: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0x7c;
    *(uint64_t*)0x7fff001feff8 = 0x140427c26;

    // 0x14000fc44: push rsi
    *(uint8_t*)0x7fff001feff7 = t644;
    *(uint8_t*)0x7fff001feff6 = t645;
    *(uint8_t*)0x7fff001feff5 = t646;
    *(uint8_t*)0x7fff001feff4 = t647;
    *(uint8_t*)0x7fff001feff3 = t648;
    *(uint8_t*)0x7fff001feff2 = t649;
    *(uint8_t*)0x7fff001feff1 = t650;
    *(uint64_t*)0x7fff001feff0 = v7306;

    // 0x14000fc45: push rbx
    *(uint8_t*)0x7fff001fefef = t651;
    *(uint8_t*)0x7fff001fefee = t652;
    *(uint8_t*)0x7fff001fefed = t653;
    *(uint8_t*)0x7fff001fefec = t654;
    *(uint8_t*)0x7fff001fefeb = t655;
    *(uint8_t*)0x7fff001fefea = t656;
    *(uint8_t*)0x7fff001fefe9 = t657;
    *(uint64_t*)0x7fff001fefe8 = v7336;

    // 0x14000fcbb: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0xfc;
    *(uint64_t*)0x7fff001fefb8 = 0x14000fcbd;

    // 0xd36bd25bbf05263e: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t658;
    *(uint8_t*)0xe076a2a09d959d27 = t658;

    // 0xd36bd25bbf052640: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t659;
    *(uint8_t*)0xe076a2a09d959d27 = t659;

    // 0xd36bd25bbf052642: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t660;
    *(uint8_t*)0xe076a2a09d959d27 = t660;

    // 0xd36bd25bbf052644: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t661;
    *(uint8_t*)0xe076a2a09d959d27 = t661;

    // 0xd36bd25bbf052646: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t662;
    *(uint8_t*)0xe076a2a09d959d27 = t662;

    // 0xd36bd25bbf052648: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t663;
    *(uint8_t*)0xe076a2a09d959d27 = t663;

    // 0xd36bd25bbf05264a: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t664;
    *(uint8_t*)0xe076a2a09d959d27 = t664;

    // 0xd36bd25bbf05264c: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t665;
    *(uint8_t*)0xe076a2a09d959d27 = t665;

    // 0xd36bd25bbf05264e: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t666;
    *(uint8_t*)0xe076a2a09d959d27 = t666;

    // 0xd36bd25bbf052650: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t667;
    *(uint8_t*)0xe076a2a09d959d27 = t667;

    // 0xd36bd25bbf052652: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t668;
    *(uint8_t*)0xe076a2a09d959d27 = t668;

    // 0xd36bd25bbf052654: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t669;
    *(uint8_t*)0xe076a2a09d959d27 = t669;

    // 0xd36bd25bbf052656: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t670;
    *(uint8_t*)0xe076a2a09d959d27 = t670;

    // 0xd36bd25bbf052658: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t671;
    *(uint8_t*)0xe076a2a09d959d27 = t671;

    // 0xd36bd25bbf05265a: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t672;
    *(uint8_t*)0xe076a2a09d959d27 = t672;

    // 0xd36bd25bbf05265c: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t673;
    *(uint8_t*)0xe076a2a09d959d27 = t673;

    // 0xd36bd25bbf05265e: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t674;
    *(uint8_t*)0xe076a2a09d959d27 = t674;

    // 0xd36bd25bbf052660: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t675;
    *(uint8_t*)0xe076a2a09d959d27 = t675;

    // 0xd36bd25bbf052662: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t676;
    *(uint8_t*)0xe076a2a09d959d27 = t676;

    // 0xd36bd25bbf052664: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t677;
    *(uint8_t*)0xe076a2a09d959d27 = t677;

    // 0xd36bd25bbf052666: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t678;
    *(uint8_t*)0xe076a2a09d959d27 = t678;

    // 0xd36bd25bbf052668: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t679;
    *(uint8_t*)0xe076a2a09d959d27 = t679;

    // 0xd36bd25bbf05266a: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t680;
    *(uint8_t*)0xe076a2a09d959d27 = t680;

    // 0xd36bd25bbf05266c: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t681;
    *(uint8_t*)0xe076a2a09d959d27 = t681;

    // 0xd36bd25bbf05266e: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t682;
    *(uint8_t*)0xe076a2a09d959d27 = t682;

    // 0xd36bd25bbf052670: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t683;
    *(uint8_t*)0xe076a2a09d959d27 = t683;

    // 0xd36bd25bbf052672: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t684;
    *(uint8_t*)0xe076a2a09d959d27 = t684;

    // 0xd36bd25bbf052674: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t685;
    *(uint8_t*)0xe076a2a09d959d27 = t685;

    // 0xd36bd25bbf052676: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t686;
    *(uint8_t*)0xe076a2a09d959d27 = t686;

    // 0xd36bd25bbf052678: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t687;
    *(uint8_t*)0xe076a2a09d959d27 = t687;

    // 0xd36bd25bbf05267a: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t688;
    *(uint8_t*)0xe076a2a09d959d27 = t688;

    // 0xd36bd25bbf05267c: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t689;
    *(uint8_t*)0xe076a2a09d959d27 = t689;

    // 0xd36bd25bbf05267e: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t690;
    *(uint8_t*)0xe076a2a09d959d27 = t690;

    // 0xd36bd25bbf052680: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t691;
    *(uint8_t*)0xe076a2a09d959d27 = t691;

    // 0xd36bd25bbf052682: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t692;
    *(uint8_t*)0xe076a2a09d959d27 = t692;

    // 0xd36bd25bbf052684: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t693;
    *(uint8_t*)0xe076a2a09d959d27 = t693;

    // 0xd36bd25bbf052686: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t694;
    *(uint8_t*)0xe076a2a09d959d27 = t694;

    // 0xd36bd25bbf052688: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t695;
    *(uint8_t*)0xe076a2a09d959d27 = t695;

    // 0xd36bd25bbf05268a: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t696;
    *(uint8_t*)0xe076a2a09d959d27 = t696;

    // 0xd36bd25bbf05268c: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t697;
    *(uint8_t*)0xe076a2a09d959d27 = t697;

    // 0xd36bd25bbf05268e: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t698;
    *(uint8_t*)0xe076a2a09d959d27 = t698;

    // 0xd36bd25bbf052690: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t699;
    *(uint8_t*)0xe076a2a09d959d27 = t699;

    // 0xd36bd25bbf052692: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t700;
    *(uint8_t*)0xe076a2a09d959d27 = t700;
```
