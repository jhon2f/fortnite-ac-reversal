# Devirtualized pseudocode — chain driver_140488380

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140488380` |
| seed | `0x50c9053f363f866a` |
| insns_emulated | `1717` |
| expected_insns | `1586` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140097e22` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1562 |
| raw mem_writes | 1521 |
| stmts after lifting | 3083 |
| constant-only writes before fold | 1719 |
| constant-only writes after fold  | 1719 |
| byte-stores coalesced | 152 |
| stmts killed by DCE | 1121 |
| CSE duplicate RHS avoided | 9 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.07 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef90
   rip = 0x140097e22
```

## CSE common sub-expressions

```
    t1 = (v3832 ^ v3830)
    t2 = (v3834 * v3830)
    t3 = (v3845 >> 0x3c)
    t4 = (v3871 >> 0x20)
    t5 = zext<?>(v3882)
    t6 = (v3875 >> (zext<64>(extract<7:0>(v3847)) & 0x3f))
    t7 = (v3902 ^ v3900)
    t8 = (v3904 * v3900)
    t9 = (v3915 >> 0x3c)
   t10 = (v3924 >> 0x20)
   t11 = zext<?>(v3935)
   t12 = (v3928 >> (zext<64>(extract<7:0>(v3917)) & 0x3f))
   t13 = (v3885 ^ v3841)
   t14 = (v3945 * v3830)
   t15 = (v3938 ^ v3911)
   t16 = (v3956 * v3900)
   t17 = (v3963 ^ v3952)
   t18 = (v3976 ^ v3974)
   t19 = (v3978 * v3974)
   t20 = (v3989 >> 0x3c)
   t21 = (v3998 >> 0x20)
   t22 = zext<?>(v4009)
   t23 = (v4002 >> (zext<64>(extract<7:0>(v3991)) & 0x3f))
   t24 = (v4019 ^ v3967)
   t25 = (v4012 ^ v3985)
   t26 = (v4028 * v3974)
   t27 = (v4035 ^ v3952)
   t28 = (v4046 ^ v4039)
   t29 = (v4048 | v4021)
   t30 = concat(0x0, ((v4098 == 1) ? 0x1 : 0x0))
   t31 = (v4104 ^ v4102)
   t32 = (v4106 * v4102)
   t33 = (v4117 >> 0x3c)
   t34 = (v4126 >> 0x20)
   t35 = zext<?>(v4137)
   t36 = (v4130 >> (zext<64>(extract<7:0>(v4119)) & 0x3f))
   t37 = (v4140 ^ v4113)
   t38 = (v4147 * v4102)
   t39 = concat(0x0, (((v4098 == 1) ? 0x1 : 0x0) & 0x1))
   t40 = (v4154 ^ v3952)
   t41 = concat(0x0, ((v4180 == 1) ? 0x1 : 0x0))
   t42 = zext<?>(v4187)
   t43 = zext<?>(v4190)
   t44 = (v4213 ^ v4211)
   t45 = (v4215 * v4211)
   t46 = (v4226 >> 0x3c)
   t47 = (v4235 >> 0x20)
   t48 = zext<?>(v4246)
   t49 = (v4239 >> (zext<64>(extract<7:0>(v4228)) & 0x3f))
   t50 = (v4249 ^ v4222)
   t51 = (v4256 * v4211)
   t52 = (v4263 ^ v3952)
   t53 = (v4267 - v3892)
   t54 = (v4274 - v4089)
   t55 = (v4290 + v4282)
   t56 = (v4292 * v4198)
   t57 = (v4341 ^ v4339)
   t58 = (v4343 * v4339)
   t59 = (v4354 >> 0x3c)
   t60 = (v4391 >> 0x20)
   t61 = zext<?>(v4402)
   t62 = (v4395 >> (zext<64>(extract<7:0>(v4356)) & 0x3f))
   t63 = (v4405 ^ v4350)
   t64 = (v4412 * v4339)
   t65 = (v4425 ^ v4423)
   t66 = (v4427 * v4423)
   t67 = (v4438 >> 0x3c)
   t68 = (v4447 >> 0x20)
   t69 = zext<?>(v4458)
   t70 = (v4451 >> (zext<64>(extract<7:0>(v4440)) & 0x3f))
   t71 = (v4461 ^ v4434)
   t72 = (v4468 * v4423)
   t73 = (v4475 ^ v4419)
   t74 = (v4486 ^ v4479)
   t75 = (v4497 ^ v4495)
   t76 = (v4499 * v4495)
   t77 = (v4510 >> 0x3c)
   t78 = (v4519 >> 0x20)
   t79 = zext<?>(v4530)
   t80 = (v4523 >> (zext<64>(extract<7:0>(v4512)) & 0x3f))
   t81 = (v4533 ^ v4506)
   t82 = (v4540 * v4495)
   t83 = (v4547 ^ v4419)
   t84 = (v4558 ^ v4551)
   t85 = -(v4300)
   t86 = (v4560 | v4488)
   t87 = concat(0x8da5accdb4eca3, ((v4614 == 1) ? 0x1 : 0x0))
   t88 = (v4620 ^ v4618)
   t89 = (v4622 * v4618)
   t90 = (v4633 >> 0x3c)
   t91 = (v4642 >> 0x20)
   t92 = zext<?>(v4653)
   t93 = (v4646 >> (zext<64>(extract<7:0>(v4635)) & 0x3f))
   t94 = (v4656 ^ v4629)
   t95 = (v4663 * v4618)
   t96 = (v4670 ^ v4419)
   t97 = concat(0x0, ((v4703 == 1) ? 0x1 : 0x0))
   t98 = (v3729 ^ v4709)
   t99 = (v4711 * v4709)
  t100 = (v4722 >> 0x3c)
  t101 = (v4731 >> 0x20)
  t102 = zext<?>(v4742)
  t103 = (v4735 >> (zext<64>(extract<7:0>(v4724)) & 0x3f))
  t104 = (v4745 ^ v4718)
  t105 = (v4759 * v4709)
  t106 = (v4766 ^ v4419)
  t107 = (v4770 - v3892)
  t108 = (v4777 - v4089)
  t109 = (v4787 - v4300)
  t110 = (v4811 + v4803)
  t111 = (v4844 + v4300)
  t112 = (v4868 + v4860)
  t113 = zext<?>(v4925)
  t114 = zext<?>(v4935)
  t115 = zext<?>(v4943)
  t116 = (v4958 * v4951)
  t117 = (v4964 + v4960)
  t118 = (v4966 * v2315)
  t119 = (v5138 | v5129)
  t120 = (v5175 * v4951)
  t121 = (v5181 + v5177)
  t122 = (v5183 * v4989)
  t123 = (v5236 | v5229)
  t124 = (v4991 - v4993)
  t125 = (v5243 * v5250)
  t126 = (v5258 + v4993)
  t127 = (v4989 - v5365)
  t128 = (v5375 + v5383)
  t129 = (v5399 + v5365)
  t130 = (v5347 - v5403)
  t131 = (v5431 - v5423)
  t132 = (v5441 + v5423)
  t133 = (v5821 * v4191)
  t134 = (v5811 - v5823)
  t135 = (v5803 + v5827)
  t136 = (v5847 + v5819)
  t137 = (v5891 + v5823)
  t138 = (v5915 + v4882)
  t139 = (v5931 + v5923)
  t140 = (v5995 & v5993)
  t141 = (0x30 + v5976)
  t142 = (v6004 & v5993)
  t143 = (v6013 >> 0x25)
  t144 = zext<?>(v6030)
  t145 = zext<?>(v6033)
  t146 = (v6034 << 0x25)
  t147 = (v6042 | v6006)
  t148 = concat(extract<63:8>(v6006), 0x0)
  t149 = (v6113 - v6049)
  t150 = (v6155 * v5978)
  t151 = (v6172 >> 0x25)
  t152 = (v6157 + 0x14)
  t153 = (v6181 & v5993)
  t154 = zext<?>(v6204)
  t155 = (v6205 << 0x25)
  t156 = (v6213 | v6189)
  t157 = (v6227 - v6220)
  t158 = (v5976 + 0x38)
  t159 = (v6252 & v5993)
  t160 = zext<?>(v6275)
  t161 = (v6276 << 0x25)
  t162 = (v6284 | v6260)
  t163 = (v6439 - v6291)
  t164 = (v6477 * v6464)
  t165 = (v6494 >> 0x25)
  t166 = (0x8 + v6479)
  t167 = (v6503 & v5993)
  t168 = zext<?>(v6520)
  t169 = (v6521 << 0x25)
  t170 = (v6529 | v6505)
  t171 = (v6111 - v6536)
  t172 = (v8105 ^ v8101)
  t173 = (v8107 * v8101)
  t174 = (v8118 >> 0x3c)
  t175 = (v8144 >> 0x20)
  t176 = zext<?>(v8155)
  t177 = (v8148 >> (zext<64>(extract<7:0>(v8120)) & 0x3f))
  t178 = (v8177 ^ v8175)
  t179 = (v8179 * v8175)
  t180 = (v8190 >> 0x3c)
  t181 = (v8199 >> 0x20)
  t182 = zext<?>(v8210)
  t183 = (v8203 >> (zext<64>(extract<7:0>(v8192)) & 0x3f))
  t184 = (v8158 ^ v8114)
  t185 = (v8220 * v8101)
  t186 = (v8213 ^ v8186)
  t187 = (v8231 * v8175)
  t188 = (v8227 ^ v8238)
  t189 = (v8251 ^ v8249)
  t190 = (v8253 * v8249)
  t191 = (v8264 >> 0x3c)
  t192 = (v8273 >> 0x20)
  t193 = zext<?>(v8284)
  t194 = (v8277 >> (zext<64>(extract<7:0>(v8266)) & 0x3f))
  t195 = (v8294 ^ v8242)
  t196 = (v8287 ^ v8260)
  t197 = (v8303 * v8249)
  t198 = (v8310 ^ v8238)
  t199 = (v8321 ^ v8314)
  t200 = concat(extract<63:8>(v8314), 0x1)
  t201 = (v8330 | v8296)
  t202 = concat(extract<63:8>(v8186), ((v8405 == 1) ? 0x1 : 0x0))
  t203 = (v8422 ^ v8420)
  t204 = (v8424 * v8420)
  t205 = (v8435 >> 0x3c)
  t206 = (v8444 >> 0x20)
  t207 = zext<?>(v8455)
  t208 = (v8448 >> (zext<64>(extract<7:0>(v8437)) & 0x3f))
  t209 = (v8458 ^ v8431)
  t210 = (v8465 * v8420)
  t211 = concat(extract<63:8>(v8186), (((v8405 == 1) ? 0x1 : 0x0) & 0x1))
  t212 = (v8472 ^ v8238)
  t213 = (v8490 ^ v8483)
  t214 = concat(0x0, ((v8504 == 1) ? 0x1 : 0x0))
  t215 = (v8523 ^ v8521)
  t216 = (v8525 * v8521)
  t217 = (v8536 >> 0x3c)
  t218 = (v8545 >> 0x20)
  t219 = zext<?>(v8556)
  t220 = (v8549 >> (zext<64>(extract<7:0>(v8538)) & 0x3f))
  t221 = zext<?>(v8567)
  t222 = zext<?>(v8570)
  t223 = (v8559 ^ v8532)
  t224 = (v8591 * v8521)
  t225 = (v8598 ^ v8238)
  t226 = (v8620 - v8368)
  t227 = (v8622 - v8387)
  t228 = (v8651 + v8643)
  t229 = (v8653 * v8578)
  t230 = concat(extract<63:8>(v8578), 0x0)
  t231 = zext<?>(v8885)
  t232 = concat(extract<63:8>(v8886), 0x0)
  t233 = (v8895 + v8879)
  t234 = (v8897 + v8630)
  t235 = (v8913 - v8905)
  t236 = (v9131 - v8879)
  t237 = (v9155 + v9147)
  t238 = (v8905 + v6944)
  t239 = (v9181 + v9173)
  t240 = (v9253 * v9312)
  t241 = (v9342 - v9218)
  t242 = (v9352 + v9344)
  t243 = (v9354 * v9312)
  t244 = (v9364 + v9372)
  t245 = (v9391 | v8400)
  t246 = concat(0x7b567b3d614329, ((v9398 == 0) ? 0x1 : 0x0))
  t247 = concat(0x7b567b3d614329, (((v9398 == 0) ? 0x1 : 0x0) & 0x5a))
  t248 = zext<?>(v9417)
  t249 = (v9427 * v6464)
  t250 = (v9429 * v9420)
  t251 = (v9433 + v6479)
  t252 = (v9506 * v9312)
  t253 = (v9545 * v9701)
  t254 = (v9767 * v5978)
  t255 = (v9769 * v9420)
  t256 = (v9773 + v6157)
  t257 = (v9787 * v9312)
  t258 = zext<?>(v9809)
  t259 = zext<?>(v9812)
  t260 = zext<?>(v9820)
  t261 = zext<?>(v9823)
  t262 = (v9831 >> 0x1a)
  t263 = zext<?>(v9842)
  t264 = zext<?>(v9845)
  t265 = zext<?>(v9861)
  t266 = zext<?>(v9887)
  t267 = (v9862 << 0x1a)
  t268 = (v9824 | v9895)
  t269 = (v9833 >> 0x34)
  t270 = concat(extract<63:16>(v9909), (extract<15:0>(v9909) + zext<?>(v9918)))
  t271 = (v10028 & v9902)
  t272 = zext<?>(v10038)
  t273 = (v10039 << 0x34)
  t274 = (v10030 | v10041)
  t275 = (v10057 - v10048)
  t276 = (v10083 - v10073)
  t277 = (v10085 + v8602)
  t278 = (v10101 - v10073)
  t279 = (v10073 + v10113)
  t280 = (v10093 - v10113)
  t281 = (v10133 + v10125)
  t282 = (v10135 * v10143)
  t283 = (v10145 + v10117)
  t284 = (v10055 - v10149)
  t285 = (v10081 + v10190)
  t286 = (v10198 - v10192)
  t287 = (v10220 - v10212)
  t288 = (v10230 + v10212)
  t289 = (v10196 - v10234)
  t290 = (v10250 + v10234)
  t291 = (v10283 + v10194)
  t292 = (v10194 + v10293)
  t293 = (v10305 - v10295)
  t294 = (v10297 - v10315)
  t295 = (v10327 + v10319)
  t296 = (v10315 + v10295)
  t297 = (v10345 + v10337)
  t298 = (v10463 * v10143)
  t299 = (v10453 - v10471)
  t300 = (v10483 + v10475)
  t301 = (v10503 + v10497)
  t302 = (v10539 + v10471)
  t303 = (v10571 + v10563)
  t304 = (v10573 + v9926)
  t305 = (v10757 * v10755)
  t306 = (v10763 >> 0x20)
  t307 = (v10772 >> 0x3c)
  t308 = (v10765 >> (zext<64>(extract<7:0>(v10774)) & 0x3f))
  t309 = (v10781 ^ v10759)
  t310 = (v10790 * v10755)
  t311 = (v10797 ^ v10751)
  t312 = (v10753 << 0x30)
  t313 = (v10808 | v10647)
  t314 = (v10822 * v10801)
  t315 = -(v10824)
  t316 = (v10840 * v10801)
  t317 = (v10846 ^ v10751)
  t318 = (v10848 ^ v10842)
  t319 = (v10862 * v10801)
  t320 = (v10868 - v10864)
  t321 = (v10934 * v10932)
  t322 = (v10940 >> 0x20)
  t323 = (v10949 >> 0x3c)
  t324 = (v10942 >> (zext<64>(extract<7:0>(v10951)) & 0x3f))
  t325 = (v10958 ^ v10936)
  t326 = (v10965 * v10932)
  t327 = (v10972 ^ v10930)
  t328 = (v10983 * v10976)
  t329 = (v10989 ^ v10985)
  t330 = (v10998 * v10976)
  t331 = (v11004 ^ v11000)
  t332 = (v11013 * v10976)
  t333 = (v11019 ^ v11015)
  t334 = (v11038 * v10928)
  t335 = extract<127:64>((zext<?>(v11038) * zext<?>(v10928)))
  t336 = extract<63:0>(bvudiv(concat(v11041, v11040), 0x0))
  t337 = extract<63:0>(bvurem(concat(v11041, v11040), 0x0))
  t338 = extract<63:56>(v2048)
  t339 = extract<55:48>(v2048)
  t340 = extract<47:40>(v2048)
  t341 = extract<39:32>(v2048)
  t342 = extract<31:24>(v2048)
  t343 = extract<23:16>(v2048)
  t344 = extract<15:8>(v2048)
  t345 = extract<63:56>(v2050)
  t346 = extract<55:48>(v2050)
  t347 = extract<47:40>(v2050)
  t348 = extract<39:32>(v2050)
  t349 = extract<31:24>(v2050)
  t350 = extract<23:16>(v2050)
  t351 = extract<15:8>(v2050)
  t352 = extract<63:56>(v2054)
  t353 = extract<55:48>(v2054)
  t354 = extract<47:40>(v2054)
  t355 = extract<39:32>(v2054)
  t356 = extract<31:24>(v2054)
  t357 = extract<23:16>(v2054)
  t358 = extract<15:8>(v2054)
  t359 = extract<63:56>(v2058)
  t360 = extract<55:48>(v2058)
  t361 = extract<47:40>(v2058)
  t362 = extract<39:32>(v2058)
  t363 = extract<31:24>(v2058)
  t364 = extract<23:16>(v2058)
  t365 = extract<15:8>(v2058)
  t366 = extract<63:56>(v2056)
  t367 = extract<55:48>(v2056)
  t368 = extract<47:40>(v2056)
  t369 = extract<39:32>(v2056)
  t370 = extract<31:24>(v2056)
  t371 = extract<23:16>(v2056)
  t372 = extract<15:8>(v2056)
  t373 = extract<63:56>(v2051)
  t374 = extract<55:48>(v2051)
  t375 = extract<47:40>(v2051)
  t376 = extract<39:32>(v2051)
  t377 = extract<31:24>(v2051)
  t378 = extract<23:16>(v2051)
  t379 = extract<15:8>(v2051)
  t380 = extract<63:56>(v2053)
  t381 = extract<55:48>(v2053)
  t382 = extract<47:40>(v2053)
  t383 = extract<39:32>(v2053)
  t384 = extract<31:24>(v2053)
  t385 = extract<23:16>(v2053)
  t386 = extract<15:8>(v2053)
  t387 = extract<63:56>(v2055)
  t388 = extract<55:48>(v2055)
  t389 = extract<47:40>(v2055)
  t390 = extract<39:32>(v2055)
  t391 = extract<31:24>(v2055)
  t392 = extract<23:16>(v2055)
  t393 = extract<15:8>(v2055)
  t394 = extract<63:56>(v2057)
  t395 = extract<55:48>(v2057)
  t396 = extract<47:40>(v2057)
  t397 = extract<39:32>(v2057)
  t398 = extract<31:24>(v2057)
  t399 = extract<23:16>(v2057)
  t400 = extract<15:8>(v2057)
  t401 = extract<63:56>(v2403)
  t402 = extract<55:48>(v2403)
  t403 = extract<47:40>(v2403)
  t404 = extract<39:32>(v2403)
  t405 = extract<31:24>(v2403)
  t406 = extract<23:16>(v2403)
  t407 = extract<15:8>(v2403)
  t408 = extract<63:56>(v2059)
  t409 = extract<55:48>(v2059)
  t410 = extract<47:40>(v2059)
  t411 = extract<39:32>(v2059)
  t412 = extract<31:24>(v2059)
  t413 = extract<23:16>(v2059)
  t414 = extract<15:8>(v2059)
  t415 = extract<63:56>(v2049)
  t416 = extract<55:48>(v2049)
  t417 = extract<47:40>(v2049)
  t418 = extract<39:32>(v2049)
  t419 = extract<31:24>(v2049)
  t420 = extract<23:16>(v2049)
  t421 = extract<15:8>(v2049)
  t422 = extract<31:0>(v3847)
  t423 = extract<31:0>(v3917)
  t424 = extract<31:0>(v3991)
  t425 = extract<31:0>(v4119)
  t426 = (v4165 - v4172)
  t427 = (((v4098 == 1) ? 0x1 : 0x0) & 0x1)
  t428 = zext<?>(v4186)
  t429 = (extract<31:0>(v4184) & v4187)
  t430 = extract<63:56>(v4191)
  t431 = extract<55:48>(v4191)
  t432 = extract<47:40>(v4191)
  t433 = extract<39:32>(v4191)
  t434 = extract<31:24>(v4190)
  t435 = extract<23:16>(v4190)
  t436 = extract<15:8>(v4190)
  t437 = extract<31:0>(v4228)
  t438 = extract<31:0>(v4356)
  t439 = extract<31:0>(v4440)
  t440 = extract<31:0>(v4512)
  t441 = extract<31:0>(v4635)
  t442 = (v4681 - v4688)
  t443 = extract<31:0>(v4724)
  t444 = extract<63:56>(v4882)
  t445 = extract<55:48>(v4882)
  t446 = extract<47:40>(v4882)
  t447 = extract<39:32>(v4882)
  t448 = extract<31:24>(v4882)
  t449 = extract<23:16>(v4882)
  t450 = extract<15:8>(v4882)
  t451 = (0x10 | v4190)
  t452 = (0x11 & v4925)
  t453 = (v4935 & 0x1)
  t454 = extract<63:56>(v4890)
  t455 = extract<55:48>(v4890)
  t456 = extract<47:40>(v4890)
  t457 = extract<39:32>(v4890)
  t458 = extract<31:24>(v4890)
  t459 = extract<23:16>(v4890)
  t460 = extract<15:8>(v4890)
  t461 = extract<63:56>(v5006)
  t462 = extract<55:48>(v5006)
  t463 = extract<47:40>(v5006)
  t464 = extract<39:32>(v5006)
  t465 = extract<31:24>(v5006)
  t466 = extract<23:16>(v5006)
  t467 = extract<15:8>(v5006)
  t468 = extract<63:56>(v5191)
  t469 = extract<55:48>(v5191)
  t470 = extract<47:40>(v5191)
  t471 = extract<39:32>(v5191)
  t472 = extract<31:24>(v5191)
  t473 = extract<23:16>(v5191)
  t474 = extract<15:8>(v5191)
  t475 = extract<63:56>(v5282)
  t476 = extract<55:48>(v5282)
  t477 = extract<47:40>(v5282)
  t478 = extract<39:32>(v5282)
  t479 = extract<31:24>(v5282)
  t480 = extract<23:16>(v5282)
  t481 = extract<15:8>(v5282)
  t482 = extract<63:56>(v5445)
  t483 = extract<55:48>(v5445)
  t484 = extract<47:40>(v5445)
  t485 = extract<39:32>(v5445)
  t486 = extract<31:24>(v5445)
  t487 = extract<23:16>(v5445)
  t488 = extract<15:8>(v5445)
  t489 = extract<63:56>(v5949)
  t490 = extract<55:48>(v5949)
  t491 = extract<47:40>(v5949)
  t492 = extract<39:32>(v5949)
  t493 = extract<31:24>(v5949)
  t494 = extract<23:16>(v5949)
  t495 = extract<15:8>(v5949)
  t496 = extract<63:56>(v5978)
  t497 = extract<55:48>(v5978)
  t498 = extract<47:40>(v5978)
  t499 = extract<39:32>(v5978)
  t500 = extract<31:24>(v5978)
  t501 = extract<23:16>(v5978)
  t502 = extract<15:8>(v5978)
  t503 = (v6006 - v5997)
  t504 = extract<31:0>(v6015)
  t505 = (v6030 + zext<?>(v6024))
  t506 = extract<63:56>(v6157)
  t507 = extract<55:48>(v6157)
  t508 = extract<47:40>(v6157)
  t509 = extract<39:32>(v6157)
  t510 = extract<31:24>(v6157)
  t511 = extract<23:16>(v6157)
  t512 = extract<15:8>(v6157)
  t513 = (v6189 - 0x14)
  t514 = (extract<31:0>(v6174) + zext<?>(v6198))
  t515 = (v6260 - 0x38)
  t516 = (extract<31:0>(v6015) + zext<?>(v6269))
  t517 = extract<63:56>(v6464)
  t518 = extract<55:48>(v6464)
  t519 = extract<47:40>(v6464)
  t520 = extract<39:32>(v6464)
  t521 = extract<31:24>(v6464)
  t522 = extract<23:16>(v6464)
  t523 = extract<15:8>(v6464)
  t524 = extract<63:56>(v6479)
  t525 = extract<55:48>(v6479)
  t526 = extract<47:40>(v6479)
  t527 = extract<39:32>(v6479)
  t528 = extract<31:24>(v6479)
  t529 = extract<23:16>(v6479)
  t530 = extract<15:8>(v6479)
  t531 = (v6505 - 0x8)
  t532 = (extract<31:0>(v6496) + zext<?>(v6514))
  t533 = extract<63:56>(v6536)
  t534 = extract<55:48>(v6536)
  t535 = extract<47:40>(v6536)
  t536 = extract<39:32>(v6536)
  t537 = extract<31:24>(v6536)
  t538 = extract<23:16>(v6536)
  t539 = extract<15:8>(v6536)
  t540 = extract<63:56>(v6944)
  t541 = extract<55:48>(v6944)
  t542 = extract<47:40>(v6944)
  t543 = extract<39:32>(v6944)
  t544 = extract<31:24>(v6944)
  t545 = extract<23:16>(v6944)
  t546 = extract<15:8>(v6944)
  t547 = extract<63:56>(v6957)
  t548 = extract<55:48>(v6957)
  t549 = extract<47:40>(v6957)
  t550 = extract<39:32>(v6957)
  t551 = extract<31:24>(v6957)
  t552 = extract<23:16>(v6957)
  t553 = extract<15:8>(v6957)
  t554 = extract<63:56>(v6970)
  t555 = extract<55:48>(v6970)
  t556 = extract<47:40>(v6970)
  t557 = extract<39:32>(v6970)
  t558 = extract<31:24>(v6970)
  t559 = extract<23:16>(v6970)
  t560 = extract<15:8>(v6970)
  t561 = extract<63:56>(v6983)
  t562 = extract<55:48>(v6983)
  t563 = extract<47:40>(v6983)
  t564 = extract<39:32>(v6983)
  t565 = extract<31:24>(v6983)
  t566 = extract<23:16>(v6983)
  t567 = extract<15:8>(v6983)
  t568 = extract<63:56>(v7009)
  t569 = extract<55:48>(v7009)
  t570 = extract<47:40>(v7009)
  t571 = extract<39:32>(v7009)
  t572 = extract<31:24>(v7009)
  t573 = extract<23:16>(v7009)
  t574 = extract<15:8>(v7009)
  t575 = extract<63:56>(v7022)
  t576 = extract<55:48>(v7022)
  t577 = extract<47:40>(v7022)
  t578 = extract<39:32>(v7022)
  t579 = extract<31:24>(v7022)
  t580 = extract<23:16>(v7022)
  t581 = extract<15:8>(v7022)
  t582 = extract<31:0>(v8120)
  t583 = extract<31:0>(v8192)
  t584 = extract<31:0>(v8266)
  t585 = extract<63:56>(v8400)
  t586 = extract<55:48>(v8400)
  t587 = extract<47:40>(v8400)
  t588 = extract<39:32>(v8400)
  t589 = extract<31:24>(v8400)
  t590 = extract<23:16>(v8400)
  t591 = extract<15:8>(v8400)
  t592 = extract<31:0>(v8437)
  t593 = extract<63:56>(v8499)
  t594 = extract<55:48>(v8499)
  t595 = extract<47:40>(v8499)
  t596 = extract<39:32>(v8499)
  t597 = extract<31:24>(v8499)
  t598 = extract<23:16>(v8499)
  t599 = extract<15:8>(v8499)
  t600 = extract<31:0>(v8538)
  t601 = (((v8405 == 1) ? 0x1 : 0x0) & 0x1)
  t602 = zext<?>(v8566)
  t603 = (extract<31:0>(v8519) & v8567)
  t604 = extract<63:56>(v8571)
  t605 = extract<55:48>(v8571)
  t606 = extract<47:40>(v8571)
  t607 = extract<39:32>(v8571)
  t608 = extract<31:24>(v8570)
  t609 = extract<23:16>(v8570)
  t610 = extract<15:8>(v8570)
  t611 = extract<63:56>(v8602)
  t612 = extract<55:48>(v8602)
  t613 = extract<47:40>(v8602)
  t614 = extract<39:32>(v8602)
  t615 = extract<31:24>(v8602)
  t616 = extract<23:16>(v8602)
  t617 = extract<15:8>(v8602)
  t618 = extract<31:0>(v8883)
  t619 = extract<63:56>(v9195)
  t620 = extract<55:48>(v9195)
  t621 = extract<47:40>(v9195)
  t622 = extract<39:32>(v9195)
  t623 = extract<31:24>(v9195)
  t624 = extract<23:16>(v9195)
  t625 = extract<15:8>(v9195)
  t626 = extract<63:56>(v9323)
  t627 = extract<55:48>(v9323)
  t628 = extract<47:40>(v9323)
  t629 = extract<39:32>(v9323)
  t630 = extract<31:24>(v9323)
  t631 = extract<23:16>(v9323)
  t632 = extract<15:8>(v9323)
  t633 = (((v9398 == 0) ? 0x1 : 0x0) & 0x5a)
  t634 = zext<?>(v9416)
  t635 = extract<63:56>(v9518)
  t636 = extract<55:48>(v9518)
  t637 = extract<47:40>(v9518)
  t638 = extract<39:32>(v9518)
  t639 = extract<31:24>(v9518)
  t640 = extract<23:16>(v9518)
  t641 = extract<15:8>(v9518)
  t642 = extract<31:0>(v9701)
  t643 = (v9809 & 0x3ffffff)
  t644 = extract<31:0>((0x10 + v9701))
  t645 = (v9820 & 0x3ffffff)
  t646 = extract<31:0>(v9835)
  t647 = (v9842 & 0x3ffffff)
  t648 = (v9823 - v9812)
  t649 = (extract<31:0>(v9835) + zext<?>(v9855))
  t650 = (0x3ffffff & v9861)
  t651 = (v9887 - v9845)
  t652 = extract<63:56>(v9926)
  t653 = extract<55:48>(v9926)
  t654 = extract<47:40>(v9926)
  t655 = extract<39:32>(v9926)
  t656 = extract<31:24>(v9926)
  t657 = extract<23:16>(v9926)
  t658 = extract<15:8>(v9926)
  t659 = extract<63:56>(v9939)
  t660 = extract<55:48>(v9939)
  t661 = extract<47:40>(v9939)
  t662 = extract<39:32>(v9939)
  t663 = extract<31:24>(v9939)
  t664 = extract<23:16>(v9939)
  t665 = extract<15:8>(v9939)
  t666 = extract<63:56>(v9376)
  t667 = extract<55:48>(v9376)
  t668 = extract<47:40>(v9376)
  t669 = extract<39:32>(v9376)
  t670 = extract<31:24>(v9376)
  t671 = extract<23:16>(v9376)
  t672 = extract<15:8>(v9376)
  t673 = extract<63:56>(v9437)
  t674 = extract<55:48>(v9437)
  t675 = extract<47:40>(v9437)
  t676 = extract<39:32>(v9437)
  t677 = extract<31:24>(v9437)
  t678 = extract<23:16>(v9437)
  t679 = extract<15:8>(v9437)
  t680 = extract<63:56>(v9974)
  t681 = extract<55:48>(v9974)
  t682 = extract<47:40>(v9974)
  t683 = extract<39:32>(v9974)
  t684 = extract<31:24>(v9974)
  t685 = extract<23:16>(v9974)
  t686 = extract<15:8>(v9974)
  t687 = extract<63:56>(v9777)
  t688 = extract<55:48>(v9777)
  t689 = extract<47:40>(v9777)
  t690 = extract<39:32>(v9777)
  t691 = extract<31:24>(v9777)
  t692 = extract<23:16>(v9777)
  t693 = extract<15:8>(v9777)
  t694 = extract<63:56>(v9799)
  t695 = extract<55:48>(v9799)
  t696 = extract<47:40>(v9799)
  t697 = extract<39:32>(v9799)
  t698 = extract<31:24>(v9799)
  t699 = extract<23:16>(v9799)
  t700 = extract<15:8>(v9799)
  t701 = (extract<15:0>(v9909) + zext<?>(v9918))
  t702 = zext<?>(v10037)
  t703 = extract<63:56>(v10171)
  t704 = extract<55:48>(v10171)
  t705 = extract<47:40>(v10171)
  t706 = extract<39:32>(v10171)
  t707 = extract<31:24>(v10171)
  t708 = extract<23:16>(v10171)
  t709 = extract<15:8>(v10171)
  t710 = extract<63:56>(v10264)
  t711 = extract<55:48>(v10264)
  t712 = extract<47:40>(v10264)
  t713 = extract<39:32>(v10264)
  t714 = extract<31:24>(v10264)
  t715 = extract<23:16>(v10264)
  t716 = extract<15:8>(v10264)
  t717 = extract<63:56>(v10359)
  t718 = extract<55:48>(v10359)
  t719 = extract<47:40>(v10359)
  t720 = extract<39:32>(v10359)
  t721 = extract<31:24>(v10359)
  t722 = extract<23:16>(v10359)
  t723 = extract<15:8>(v10359)
  t724 = extract<63:56>(v10392)
  t725 = extract<55:48>(v10392)
  t726 = extract<47:40>(v10392)
  t727 = extract<39:32>(v10392)
  t728 = extract<31:24>(v10392)
  t729 = extract<23:16>(v10392)
  t730 = extract<15:8>(v10392)
  t731 = extract<63:56>(v10629)
  t732 = extract<55:48>(v10629)
  t733 = extract<47:40>(v10629)
  t734 = extract<39:32>(v10629)
  t735 = extract<31:24>(v10629)
  t736 = extract<23:16>(v10629)
  t737 = extract<15:8>(v10629)
  t738 = extract<63:56>(v10637)
  t739 = extract<55:48>(v10637)
  t740 = extract<47:40>(v10637)
  t741 = extract<39:32>(v10637)
  t742 = extract<31:24>(v10637)
  t743 = extract<23:16>(v10637)
  t744 = extract<15:8>(v10637)
  t745 = extract<63:56>(v10669)
  t746 = extract<55:48>(v10669)
  t747 = extract<47:40>(v10669)
  t748 = extract<39:32>(v10669)
  t749 = extract<31:24>(v10669)
  t750 = extract<23:16>(v10669)
  t751 = extract<15:8>(v10669)
  t752 = extract<63:56>(v10667)
  t753 = extract<55:48>(v10667)
  t754 = extract<47:40>(v10667)
  t755 = extract<39:32>(v10667)
  t756 = extract<31:24>(v10667)
  t757 = extract<23:16>(v10667)
  t758 = extract<15:8>(v10667)
  t759 = extract<63:56>(v10751)
  t760 = extract<55:48>(v10751)
  t761 = extract<47:40>(v10751)
  t762 = extract<39:32>(v10751)
  t763 = extract<31:24>(v10751)
  t764 = extract<23:16>(v10751)
  t765 = extract<15:8>(v10751)
  t766 = extract<63:56>(v10788)
  t767 = extract<55:48>(v10788)
  t768 = extract<47:40>(v10788)
  t769 = extract<39:32>(v10788)
  t770 = extract<31:24>(v10788)
  t771 = extract<23:16>(v10788)
  t772 = extract<15:8>(v10788)
  t773 = extract<63:56>(v10801)
  t774 = extract<55:48>(v10801)
  t775 = extract<47:40>(v10801)
  t776 = extract<39:32>(v10801)
  t777 = extract<31:24>(v10801)
  t778 = extract<23:16>(v10801)
  t779 = extract<15:8>(v10801)
  t780 = (v11006 & v10991)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140f8c47d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140a4621e: mov r14, qword ptr [r12 + 0x1a8]
    r14 = v2755;

    // 0x140a46226: mov r15, qword ptr [r12 + 0x1b0]
    r15 = v2770;

    // 0x140a46238: mov rdi, r14
    rdi = v2829;

    // 0x140a46242: mov rdx, rdi
    rdx = v2844;

    // 0x140a46250: mov r8, rdi
    r8 = v2844;

    // 0x140a46260: mov r10, r8
    r10 = v2894;

    // 0x140a4626d: mov r9, r14
    r9 = v2829;

    // 0x140a46277: mov rdx, r9
    rdx = v2914;

    // 0x140a4627e: mov rdi, r9
    rdi = v2914;

    // 0x140a46299: mov r11, r10
    r11 = v2962;

    // 0x140a462b5: mov r10, r14
    r10 = v2829;

    // 0x140a462bf: mov rdx, r10
    rdx = v2995;

    // 0x140a462c6: mov r8, r10
    r8 = v2995;

    // 0x140a462f4: mov r11, r14
    r11 = v2829;

    // 0x140a462fe: mov rdx, r11
    rdx = v3067;

    // 0x140a46305: mov rbx, r11
    rbx = v3067;

    // 0x140a4633e: mov r9, r14
    r9 = v2829;

    // 0x140a46348: mov rdx, r9
    rdx = v3161;

    // 0x140a4634f: mov r10, r9
    r10 = v3161;

    // 0x140a463b3: mov r13, r15
    r13 = v2831;

    // 0x140a463c6: mov r10, r14
    r10 = v2829;

    // 0x140a463d0: mov rdx, r10
    rdx = v3323;

    // 0x140a463de: mov r8, r10
    r8 = v3323;

    // 0x140a463f0: mov r15, rcx
    r15 = v3375;

    // 0x140a46409: mov r11, r14
    r11 = v2829;

    // 0x140a46413: mov rdx, r11
    rdx = v3417;

    // 0x140a4641a: mov r10, r11
    r10 = v3417;

    // 0x140a46448: mov r8, r14
    r8 = v2829;

    // 0x140a46452: mov rdx, r8
    rdx = v3488;

    // 0x140a46459: mov rbx, r8
    rbx = v3488;

    // 0x140a46473: sub r8, rsi
    r8 = v3528;

    // 0x140a46476: imul r8, r15
    r8 = v3530;

    // 0x140a4649e: mov r11, r14
    r11 = v2829;

    // 0x140a464a8: mov rdx, r11
    rdx = v3582;

    // 0x140a464af: mov r15, r11
    r15 = v3582;

    // 0x140a464e4: mov rbx, rdx
    rbx = v3656;

    // 0x140a464fd: mov rdx, r14
    rdx = v3685;

    // 0x140a46509: mov r11, r14
    r11 = v3685;

    // 0x140a46516: mov r9, qword ptr [r12 + 0x88]
    r9 = v2058;

    // 0x140a4652d: add r8, rsi
    r8 = v3538;

    // 0x140a46530: mov rax, r11
    rax = v3742;

    // 0x140a46578: mov r11, r9
    r11 = v3729;

    // 0x140a4657b: xor r11, r10
    r11 = t1;

    // 0x140a4657e: imul r11, r10
    r11 = t2;

    // 0x140a46582: mov rdx, r11
    rdx = v3841;

    // 0x140a46585: shr rdx, 0x3c
    rdx = t3;

    // 0x140a46590: mov rdi, r11
    rdi = v3841;

    // 0x140a46595: shr rdi, cl
    rdi = t4;

    // 0x140a46598: mov ecx, edx
    rcx = t5;

    // 0x140a4659a: shr rdi, cl
    rdi = t6;

    // 0x140a4659d: add r15, r8
    r15 = v3760;

    // 0x140a465aa: mov rdx, r9
    rdx = v3729;

    // 0x140a465ad: xor rdx, rbp
    rdx = t7;

    // 0x140a465b0: imul rdx, rbp
    rdx = t8;

    // 0x140a465b4: mov rsi, rdx
    rsi = v3911;

    // 0x140a465b7: shr rsi, 0x3c
    rsi = t9;

    // 0x140a465bb: mov r8, rdx
    r8 = v3911;

    // 0x140a465c0: shr r8, cl
    r8 = t10;

    // 0x140a465c3: mov ecx, esi
    rcx = t11;

    // 0x140a465c5: shr r8, cl
    r8 = t12;

    // 0x140a465c8: xor rdi, r11
    rdi = t13;

    // 0x140a465cb: imul rdi, r10
    rdi = t14;

    // 0x140a465cf: xor r8, rdx
    r8 = t15;

    // 0x140a465d2: imul r8, rbp
    r8 = t16;

    // 0x140a465d6: xor r8, rdi
    r8 = t17;

    // 0x140a465e3: mov r10, r9
    r10 = v3729;

    // 0x140a465e6: xor r10, rsi
    r10 = t18;

    // 0x140a465e9: imul r10, rsi
    r10 = t19;

    // 0x140a465ed: mov rdx, r10
    rdx = v3985;

    // 0x140a465f0: shr rdx, 0x3c
    rdx = t20;

    // 0x140a465f4: mov r11, r10
    r11 = v3985;

    // 0x140a465f9: shr r11, cl
    r11 = t21;

    // 0x140a465fc: mov ecx, edx
    rcx = t22;

    // 0x140a465fe: shr r11, cl
    r11 = t23;

    // 0x140a4660b: xor rcx, r8
    rcx = t24;

    // 0x140a4660e: xor r11, r10
    r11 = t25;

    // 0x140a46611: imul r11, rsi
    r11 = t26;

    // 0x140a46615: xor r11, rdi
    r11 = t27;

    // 0x140a46622: xor rdx, r11
    rdx = t28;

    // 0x140a46641: mov r12, r11
    r12 = v4066;

    // 0x140a46644: imul r12, rsi
    r12 = v4087;

    // 0x140a46648: or rdx, rcx
    rdx = t29;

    // 0x140a4664b: sete sil
    rsi = t30;

    // 0x140a46659: mov rdx, r9
    rdx = v3729;

    // 0x140a4665c: xor rdx, r8
    rdx = t31;

    // 0x140a4665f: imul rdx, r8
    rdx = t32;

    // 0x140a46663: mov r10, rdx
    r10 = v4113;

    // 0x140a46666: shr r10, 0x3c
    r10 = t33;

    // 0x140a4666a: mov rbp, rdx
    rbp = v4113;

    // 0x140a4666f: shr rbp, cl
    rbp = t34;

    // 0x140a46672: mov ecx, r10d
    rcx = t35;

    // 0x140a46675: shr rbp, cl
    rbp = t36;

    // 0x140a46678: xor rbp, rdx
    rbp = t37;

    // 0x140a4667b: imul rbp, r8
    rbp = t38;

    // 0x140a4667f: and sil, r14b
    rsi = t39;

    // 0x140a46682: xor rbp, rdi
    rbp = t40;

    // 0x140a46697: sete dl
    rdx = t41;

    // 0x140a4669a: movzx ecx, sil
    rcx = t42;

    // 0x140a4669e: and edx, ecx
    rdx = t43;

    // 0x140a466a0: mov rbx, rdx
    rbx = v4191;

    // 0x140a466b2: mov r8, r9
    r8 = v3729;

    // 0x140a466b5: xor r8, rsi
    r8 = t44;

    // 0x140a466b8: imul r8, rsi
    r8 = t45;

    // 0x140a466bc: mov rdx, r8
    rdx = v4222;

    // 0x140a466bf: shr rdx, 0x3c
    rdx = t46;

    // 0x140a466c3: mov r14, r8
    r14 = v4222;

    // 0x140a466c8: shr r14, cl
    r14 = t47;

    // 0x140a466cb: mov ecx, edx
    rcx = t48;

    // 0x140a466cd: shr r14, cl
    r14 = t49;

    // 0x140a466d0: xor r14, r8
    r14 = t50;

    // 0x140a466d3: imul r14, rsi
    r14 = t51;

    // 0x140a466d7: xor r14, rdi
    r14 = t52;

    // 0x140a466da: sub r14, r15
    r14 = t53;

    // 0x140a466dd: sub r14, r12
    r14 = t54;

    // 0x140a466ea: add r10, r14
    r10 = t55;

    // 0x140a466ed: imul r10, rbx
    r10 = t56;

    // 0x140a466fb: mov rbx, r13
    rbx = v3299;

    // 0x140a46723: mov r14, r9
    r14 = v3729;

    // 0x140a46726: xor r14, r8
    r14 = t57;

    // 0x140a46729: imul r14, r8
    r14 = t58;

    // 0x140a4672d: mov rdx, r14
    rdx = v4350;

    // 0x140a46730: shr rdx, 0x3c
    rdx = t59;

    // 0x140a4673f: mov rsi, r14
    rsi = v4350;

    // 0x140a46744: shr rsi, cl
    rsi = t60;

    // 0x140a46747: mov ecx, edx
    rcx = t61;

    // 0x140a46749: shr rsi, cl
    rsi = t62;

    // 0x140a4674c: xor rsi, r14
    rsi = t63;

    // 0x140a4674f: imul rsi, r8
    rsi = t64;

    // 0x140a4675d: mov rbp, r9
    rbp = v3729;

    // 0x140a46760: xor rbp, r8
    rbp = t65;

    // 0x140a46763: imul rbp, r8
    rbp = t66;

    // 0x140a46767: mov rdx, rbp
    rdx = v4434;

    // 0x140a4676a: shr rdx, 0x3c
    rdx = t67;

    // 0x140a4676e: mov r14, rbp
    r14 = v4434;

    // 0x140a46773: shr r14, cl
    r14 = t68;

    // 0x140a46776: mov ecx, edx
    rcx = t69;

    // 0x140a46778: shr r14, cl
    r14 = t70;

    // 0x140a4677b: xor r14, rbp
    r14 = t71;

    // 0x140a4677e: imul r14, r8
    r14 = t72;

    // 0x140a46782: xor r14, rsi
    r14 = t73;

    // 0x140a4678f: xor rbp, r14
    rbp = t74;

    // 0x140a4679c: mov rdx, r9
    rdx = v3729;

    // 0x140a4679f: xor rdx, r8
    rdx = t75;

    // 0x140a467a2: imul rdx, r8
    rdx = t76;

    // 0x140a467a6: mov r13, rdx
    r13 = v4506;

    // 0x140a467a9: shr r13, 0x3c
    r13 = t77;

    // 0x140a467ad: mov r14, rdx
    r14 = v4506;

    // 0x140a467b2: shr r14, cl
    r14 = t78;

    // 0x140a467b5: mov ecx, r13d
    rcx = t79;

    // 0x140a467b8: shr r14, cl
    r14 = t80;

    // 0x140a467bb: xor r14, rdx
    r14 = t81;

    // 0x140a467be: imul r14, r8
    r14 = t82;

    // 0x140a467c2: xor r14, rsi
    r14 = t83;

    // 0x140a467cf: xor rcx, r14
    rcx = t84;

    // 0x140a467e1: sub r11, r10
    r11 = t85;

    // 0x140a467e8: or rcx, rbp
    rcx = t86;

    // 0x140a467eb: sete r8b
    r8 = t87;

    // 0x140a467f9: mov rbp, r9
    rbp = v3729;

    // 0x140a467fc: xor rbp, r14
    rbp = t88;

    // 0x140a467ff: imul rbp, r14
    rbp = t89;

    // 0x140a46803: mov rdx, rbp
    rdx = v4629;

    // 0x140a46806: shr rdx, 0x3c
    rdx = t90;

    // 0x140a4680a: mov r13, rbp
    r13 = v4629;

    // 0x140a4680f: shr r13, cl
    r13 = t91;

    // 0x140a46812: mov ecx, edx
    rcx = t92;

    // 0x140a46814: shr r13, cl
    r13 = t93;

    // 0x140a46817: xor r13, rbp
    r13 = t94;

    // 0x140a4681a: imul r13, r14
    r13 = t95;

    // 0x140a46821: xor r13, rsi
    r13 = t96;

    // 0x140a46833: sete bpl
    rbp = t97;

    // 0x140a46845: xor r9, r8
    r9 = t98;

    // 0x140a46848: imul r9, r8
    r9 = t99;

    // 0x140a4684c: mov rdx, r9
    rdx = v4718;

    // 0x140a4684f: shr rdx, 0x3c
    rdx = t100;

    // 0x140a46853: mov r14, r9
    r14 = v4718;

    // 0x140a46858: shr r14, cl
    r14 = t101;

    // 0x140a4685b: mov ecx, edx
    rcx = t102;

    // 0x140a4685d: shr r14, cl
    r14 = t103;

    // 0x140a46862: xor r14, r9
    r14 = t104;

    // 0x140a46865: imul r14, r8
    r14 = t105;

    // 0x140a46869: xor r14, rsi
    r14 = t106;

    // 0x140a4686c: sub r14, r15
    r14 = t107;

    // 0x140a4686f: mov rcx, r12
    rcx = v4089;

    // 0x140a46872: sub r14, r12
    r14 = t108;

    // 0x140a46875: sub r14, r10
    r14 = t109;

    // 0x140a46878: sub r14, r11
    r14 = v4795;

    // 0x140a46885: add rdx, r14
    rdx = t110;

    // 0x140a46888: mov r12, qword ptr [rsp + 0x38]
    r12 = v2673;

    // 0x140a4688d: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140a4689c: add r15, r10
    r15 = t111;

    // 0x140a4689f: add r15, r11
    r15 = v4852;

    // 0x140a468ac: add rax, r15
    rax = t112;

    // 0x140a468b3: add rax, rdx
    rax = v4870;

    // 0x140a468b6: mov rcx, rax
    rcx = v4882;

    // 0x140a468d2: mov rdi, qword ptr [rsp + 0x18]
    rdi = v4191;

    // 0x140a468d7: or eax, edi
    rax = t113;

    // 0x140a468dd: and r11d, eax
    r11 = t114;

    // 0x140a468e0: and r11d, 1
    r11 = t115;

    // 0x140a468e4: or r11d, ebp
    r11 = t115;

    // 0x140a468f1: imul rdx, r11
    rdx = t116;

    // 0x140a468ff: add rsi, rdx
    rsi = t117;

    // 0x140a46902: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x140a4690f: mov r14, qword ptr [r12 + 0xf0]
    r14 = v2406;

    // 0x140a46917: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x140a4691f: mov r10, qword ptr [r12 + 0x170]
    r10 = v2049;

    // 0x140a46927: mov r8, qword ptr [r12 + 0x198]
    r8 = v2729;

    // 0x140a46933: imul rsi, qword ptr [r12 + 0xa8]
    rsi = t118;

    // 0x140a4695a: mov rbx, qword ptr [rsp + 0x30]
    rbx = v3226;

    // 0x140a46966: sub r14, rbx
    r14 = v5041;

    // 0x140a46969: sub rsi, rbx
    rsi = v5027;

    // 0x140a4696c: add rbx, r8
    rbx = v4993;

    // 0x140a4696f: mov r15, r14
    r15 = v5049;

    // 0x140a46972: mov rcx, qword ptr [rsp + 0x60]
    rcx = v3375;

    // 0x140a46977: imul r15, rcx
    r15 = v5073;

    // 0x140a46984: mov r13, qword ptr [rsp + 0x58]
    r13 = v3656;

    // 0x140a4698d: add rbx, rsi
    rbx = v5107;

    // 0x140a46990: sub r14, rsi
    r14 = v5097;

    // 0x140a46993: mov rsi, qword ptr [rsp + 0x28]
    rsi = v4074;

    // 0x140a46998: or rsi, qword ptr [rsp + 0x20]
    rsi = v5127;

    // 0x140a4699d: mov r15, rdi
    r15 = v4923;

    // 0x140a469a0: or r15, rbp
    r15 = v5136;

    // 0x140a469a3: or r15, rsi
    r15 = t119;

    // 0x140a469aa: add r14, rbx
    r14 = v5111;

    // 0x140a469bf: imul rbx, r11
    rbx = t120;

    // 0x140a469cd: add r11, rbx
    r11 = t121;

    // 0x140a469d0: imul r11, rdx
    r11 = t122;

    // 0x140a469e0: mov r11, qword ptr [rsp + 0x70]
    r11 = v3265;

    // 0x140a469e5: or r11, r9
    r11 = v5206;

    // 0x140a469e8: or r11, rsi
    r11 = v5129;

    // 0x140a469eb: or r11, rbp
    r11 = v5222;

    // 0x140a469ee: or rdi, r13
    rdi = v4923;

    // 0x140a469f1: or rdi, r11
    rdi = t123;

    // 0x140a469f4: sub r10, r8
    r10 = t124;

    // 0x140a469f7: imul rdi, r10
    rdi = t125;

    // 0x140a46a05: mov r11, r8
    r11 = v4993;

    // 0x140a46a15: add rdi, r8
    rdi = t126;

    // 0x140a46a4b: mov r11, r10
    r11 = v5347;

    // 0x140a46a51: mov r14, qword ptr [rsp + 0x30]
    r14 = v3226;

    // 0x140a46a5a: add r11, r8
    r11 = v5331;

    // 0x140a46a6a: sub rdx, r11
    rdx = t127;

    // 0x140a46a6d: add r8, rdx
    r8 = t128;

    // 0x140a46a70: imul r8, rcx
    r8 = v5391;

    // 0x140a46a74: add r8, r11
    r8 = t129;

    // 0x140a46a77: sub r10, r8
    r10 = t130;

    // 0x140a46a7e: add r10, r8
    r10 = v5403;

    // 0x140a46a8b: sub rdi, r10
    rdi = t131;

    // 0x140a46a8e: imul rdi, rsi
    rdi = v5433;

    // 0x140a46a92: add rdi, r10
    rdi = t132;

    // 0x140a46a9d: mov rax, qword ptr [rsp + 0x40]
    rax = v4823;

    // 0x140a46aa2: mov rdi, rax
    rdi = v5464;

    // 0x140a46aa8: mov r9, rdi
    r9 = v5468;

    // 0x140a46aab: mov rdx, qword ptr [rsp + 8]
    rdx = v4974;

    // 0x140a46acc: sub r11, r8
    r11 = v5496;

    // 0x140a46acf: imul r11, rcx
    r11 = v5498;

    // 0x140a46ad3: mov r15, rcx
    r15 = v5075;

    // 0x140a46ad6: sub r9, r8
    r9 = v5480;

    // 0x140a46ae3: sub r9, r10
    r9 = v5520;

    // 0x140a46af3: mov rcx, rax
    rcx = v5464;

    // 0x140a46af6: add r8, rax
    r8 = v5464;

    // 0x140a46aff: add r8, r10
    r8 = v5576;

    // 0x140a46b0f: imul rbx, rsi
    rbx = v5550;

    // 0x140a46b1e: mov r10, qword ptr [rsp + 0x78]
    r10 = v2962;

    // 0x140a46b23: mov rax, qword ptr [rsp + 0x68]
    rax = v3742;

    // 0x140a46b3f: sub rdi, r8
    rdi = v5651;

    // 0x140a46b4f: imul r9, rsi
    r9 = v5669;

    // 0x140a46b56: add r10, r8
    r10 = v5681;

    // 0x140a46b9a: mov rcx, r14
    rcx = v5359;

    // 0x140a46baf: add r8, rsi
    r8 = v5761;

    // 0x140a46bb2: imul r8, r15
    r8 = v5763;

    // 0x140a46bc0: sub rsi, rdi
    rsi = v5775;

    // 0x140a46bd1: imul r10, qword ptr [rsp + 0x28]
    r10 = v5805;

    // 0x140a46be8: imul rbx, qword ptr [rsp + 0x18]
    rbx = t133;

    // 0x140a46bee: sub rsi, rbx
    rsi = t134;

    // 0x140a46bf1: add r9, rsi
    r9 = t135;

    // 0x140a46bfa: sub rsi, r9
    rsi = v5827;

    // 0x140a46bfd: add rsi, r11
    rsi = t136;

    // 0x140a46c04: add rcx, rdx
    rcx = v5478;

    // 0x140a46c0a: add rcx, rdi
    rcx = v5875;

    // 0x140a46c10: add rcx, rbx
    rcx = t137;

    // 0x140a46c13: add rcx, r9
    rcx = v5899;

    // 0x140a46c16: add rcx, rsi
    rcx = v5907;

    // 0x140a46c19: add rcx, qword ptr [rsp + 0x50]
    rcx = t138;

    // 0x140a46c28: add rax, rcx
    rax = t139;

    // 0x140a46c32: pop rbp
    rbp = v2057;

    // 0x1418a2372: mov rbp, rsp
    rbp = v5954;

    // 0x1418a237c: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x1418a2384: mov rdi, qword ptr [r12 + 0x120]
    rdi = v5191;

    // 0x1418a2393: mov r15, qword ptr [r12 + 0x1b0]
    r15 = v5728;

    // 0x1418a23a5: mov rax, rcx
    rax = v5976;

    // 0x1418a23a8: and rax, r10
    rax = t140;

    // 0x1418a23ab: lea rdx, [rcx + 0x30]
    rdx = t141;

    // 0x1418a23af: and rdx, r10
    rdx = t142;

    // 0x1418a23b2: mov r13, rcx
    r13 = v5976;

    // 0x1418a23b5: shr r13, 0x25
    r13 = t143;

    // 0x1418a23bc: mov esi, r13d
    rsi = t144;

    // 0x1418a23bf: adc esi, 0
    rsi = t145;

    // 0x1418a23c2: shl rsi, 0x25
    rsi = t146;

    // 0x1418a23c6: or rsi, rdx
    rsi = t147;

    // 0x1418a23d6: seta dl
    rdx = t148;

    // 0x1418a240c: mov rdx, r9
    rdx = v6111;

    // 0x1418a240f: sub rdx, rsi
    rdx = t149;

    // 0x1418a2433: imul rdx, rdi
    rdx = t150;

    // 0x1418a243e: mov r11, rdx
    r11 = v6157;

    // 0x1418a2441: shr r11, 0x25
    r11 = t151;

    // 0x1418a2445: add rdx, 0x14
    rdx = t152;

    // 0x1418a2449: and rdx, r10
    rdx = t153;

    // 0x1418a2450: adc r11d, 0
    r11 = t154;

    // 0x1418a2454: shl r11, 0x25
    r11 = t155;

    // 0x1418a2458: or r11, rdx
    r11 = t156;

    // 0x1418a245b: mov rdx, r9
    rdx = v6111;

    // 0x1418a245e: sub rdx, r11
    rdx = t157;

    // 0x1418a2469: add rcx, 0x38
    rcx = t158;

    // 0x1418a246d: and rcx, r10
    rcx = t159;

    // 0x1418a2474: adc r13d, 0
    r13 = t160;

    // 0x1418a2478: shl r13, 0x25
    r13 = t161;

    // 0x1418a247c: or r13, rcx
    r13 = t162;

    // 0x1418a248c: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x1418a2494: mov rcx, r9
    rcx = v6111;

    // 0x1418a249a: mov rdx, rcx
    rdx = v6311;

    // 0x1418a24b4: add r14, r8
    r14 = v6343;

    // 0x1418a24e9: add r8, rdx
    r8 = v6401;

    // 0x1418a24f3: mov rcx, r9
    rcx = v6111;

    // 0x1418a24f6: sub rcx, r13
    rcx = t163;

    // 0x1418a2501: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v5006;

    // 0x1418a251a: imul r8, rcx
    r8 = t164;

    // 0x1418a2525: mov rdx, r8
    rdx = v6479;

    // 0x1418a2528: shr rdx, 0x25
    rdx = t165;

    // 0x1418a252c: lea rcx, [r8 + 8]
    rcx = t166;

    // 0x1418a2530: and rcx, r10
    rcx = t167;

    // 0x1418a2537: adc edx, 0
    rdx = t168;

    // 0x1418a253a: shl rdx, 0x25
    rdx = t169;

    // 0x1418a253e: or rdx, rcx
    rdx = t170;

    // 0x1418a2548: sub r9, rdx
    r9 = t171;

    // 0x1418a2574: mov rdi, rax
    rdi = v6599;

    // 0x1418a2577: mov r14, qword ptr [r12 + 0x1a8]
    r14 = v5707;

    // 0x1418a258d: mov r12, r14
    r12 = v6609;

    // 0x1418a2597: mov rdx, r12
    rdx = v6633;

    // 0x1418a25a5: mov r15, r12
    r15 = v6633;

    // 0x1418a25c6: mov rdx, r14
    rdx = v6609;

    // 0x1418a25d0: mov r8, rdx
    r8 = v6713;

    // 0x1418a25d7: mov rdi, rdx
    rdi = v6713;

    // 0x1418a25fd: mov r8, r14
    r8 = v6609;

    // 0x1418a2607: mov rdx, r8
    rdx = v6779;

    // 0x1418a260e: mov r9, r8
    r9 = v6779;

    // 0x1418a2663: mov rdx, r14
    rdx = v6609;

    // 0x1418a266d: mov r8, rdx
    r8 = v6909;

    // 0x1418a2674: mov r9, rdx
    r9 = v6909;

    // 0x1418a2682: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4821;

    // 0x1418a2686: mov r8, qword ptr [rcx]
    r8 = v4890;

    // 0x1418a268d: mov r8, qword ptr [rcx + 8]
    r8 = v2048;

    // 0x1418a2695: mov r8, qword ptr [rcx + 0x30]
    r8 = v2050;

    // 0x1418a269d: mov r8, qword ptr [rcx + 0xe8]
    r8 = v2051;

    // 0x1418a26a8: mov r8, qword ptr [rcx + 0xf0]
    r8 = v5156;

    // 0x1418a26b3: mov r8, qword ptr [rcx + 0x170]
    r8 = v5282;

    // 0x1418a26c1: mov r8, qword ptr [rcx + 0x198]
    r8 = v5445;

    // 0x1418a26cf: mov r10, qword ptr [rcx + 0x1a0]
    r10 = v5606;

    // 0x1418a26d6: mov rcx, qword ptr [rbp - 0x40]
    rcx = v6123;

    // 0x1418a2714: mov rdx, r14
    rdx = v7109;

    // 0x1418a271b: mov r8, r14
    r8 = v7109;

    // 0x1418a275d: mov rsi, r10
    rsi = v7035;

    // 0x1418a2760: mov r15, r10
    r15 = v7035;

    // 0x1418a276a: mov rdx, r15
    rdx = v7218;

    // 0x1418a2771: mov r10, r15
    r10 = v7218;

    // 0x1418a277e: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6237;

    // 0x1418a2797: mov r8, rsi
    r8 = v7207;

    // 0x1418a279a: mov r12, rsi
    r12 = v7207;

    // 0x1418a27a4: mov rdx, r8
    rdx = v7279;

    // 0x1418a27ab: mov rsi, r8
    rsi = v7279;

    // 0x1418a27d3: mov r8, r12
    r8 = v7270;

    // 0x1418a27dd: mov rdx, r8
    rdx = v7352;

    // 0x1418a27e4: mov r9, r8
    r9 = v7352;

    // 0x1418a27fe: mov r14, rcx
    r14 = v7387;

    // 0x1418a2835: mov r8, r12
    r8 = v7270;

    // 0x1418a283f: mov rdx, r8
    rdx = v7465;

    // 0x1418a2846: mov r9, r8
    r9 = v7465;

    // 0x1418a2885: mov r14, qword ptr [rbp - 0x38]
    r14 = v6843;

    // 0x1418a2899: mov r15, qword ptr [rbp - 0x48]
    r15 = v5991;

    // 0x1418a28a3: mov rax, qword ptr [rbp - 0x20]
    rax = v6449;

    // 0x1418a28b5: mov r10, qword ptr [rbp - 0x68]
    r10 = v6996;

    // 0x1418a28b9: mov r8, r10
    r8 = v7619;

    // 0x1418a28bc: xor r8, rsi
    r8 = v7617;

    // 0x1418a28c3: mov rdx, r8
    rdx = v7630;

    // 0x1418a28d1: mov rdi, r8
    rdi = v7630;

    // 0x1418a28ef: mov r9, r10
    r9 = v7619;

    // 0x1418a28f2: xor r9, r8
    r9 = v7691;

    // 0x1418a28f9: mov rdx, r9
    rdx = v7702;

    // 0x1418a2900: mov rsi, r9
    rsi = v7702;

    // 0x1418a292e: mov r8, r10
    r8 = v7619;

    // 0x1418a2931: mov r11, r10
    r11 = v7619;

    // 0x1418a2934: xor r8, rdi
    r8 = v7762;

    // 0x1418a293b: mov rdx, r8
    rdx = v7775;

    // 0x1418a2942: mov r10, r8
    r10 = v7775;

    // 0x1418a297c: mov r13, r14
    r13 = v7579;

    // 0x1418a297f: sub rdi, r14
    rdi = v7857;

    // 0x1418a2982: imul rdi, rdx
    rdi = v7861;

    // 0x1418a2997: mov r10, r11
    r10 = v7766;

    // 0x1418a299a: mov r14, r11
    r14 = v7766;

    // 0x1418a299d: xor r10, r9
    r10 = v7882;

    // 0x1418a29a4: mov rdx, r10
    rdx = v7895;

    // 0x1418a29ab: mov r11, r10
    r11 = v7895;

    // 0x1418a29d7: mov r10, rdx
    r10 = v7970;

    // 0x1418a29e7: mov r9, r14
    r9 = v7886;

    // 0x1418a29ea: xor r9, r8
    r9 = v7976;

    // 0x1418a29f1: mov rdx, r9
    rdx = v7987;

    // 0x1418a29f8: mov r11, r9
    r11 = v7987;

    // 0x1418a2a1d: add rdi, r13
    rdi = v7869;

    // 0x1418a2a20: mov rax, r11
    rax = v8049;

    // 0x1418a2a37: mov r10, rcx
    r10 = v8095;

    // 0x1418a2a44: mov r14, qword ptr [rbp - 0x60]
    r14 = v6970;

    // 0x1418a2a48: mov r9, r14
    r9 = v8103;

    // 0x1418a2a4b: xor r9, r8
    r9 = t172;

    // 0x1418a2a4e: imul r9, r8
    r9 = t173;

    // 0x1418a2a52: mov rdx, r9
    rdx = v8114;

    // 0x1418a2a55: shr rdx, 0x3c
    rdx = t174;

    // 0x1418a2a60: mov rsi, r9
    rsi = v8114;

    // 0x1418a2a65: shr rsi, cl
    rsi = t175;

    // 0x1418a2a68: mov ecx, edx
    rcx = t176;

    // 0x1418a2a6a: shr rsi, cl
    rsi = t177;

    // 0x1418a2a6d: add r10, rdi
    r10 = v8067;

    // 0x1418a2a70: mov r11, r10
    r11 = v8165;

    // 0x1418a2a7d: mov rbx, r14
    rbx = v8103;

    // 0x1418a2a80: xor rbx, r10
    rbx = t178;

    // 0x1418a2a83: imul rbx, r10
    rbx = t179;

    // 0x1418a2a87: mov rdx, rbx
    rdx = v8186;

    // 0x1418a2a8a: shr rdx, 0x3c
    rdx = t180;

    // 0x1418a2a8e: mov rdi, rbx
    rdi = v8186;

    // 0x1418a2a93: shr rdi, cl
    rdi = t181;

    // 0x1418a2a96: mov ecx, edx
    rcx = t182;

    // 0x1418a2a98: shr rdi, cl
    rdi = t183;

    // 0x1418a2a9b: xor rsi, r9
    rsi = t184;

    // 0x1418a2a9e: imul rsi, r8
    rsi = t185;

    // 0x1418a2aa2: xor rdi, rbx
    rdi = t186;

    // 0x1418a2aa5: imul rdi, r10
    rdi = t187;

    // 0x1418a2aa9: xor rsi, rdi
    rsi = t188;

    // 0x1418a2ab6: mov r9, r14
    r9 = v8103;

    // 0x1418a2ab9: xor r9, r8
    r9 = t189;

    // 0x1418a2abc: imul r9, r8
    r9 = t190;

    // 0x1418a2ac0: mov rdx, r9
    rdx = v8260;

    // 0x1418a2ac3: shr rdx, 0x3c
    rdx = t191;

    // 0x1418a2ac7: mov r10, r9
    r10 = v8260;

    // 0x1418a2acc: shr r10, cl
    r10 = t192;

    // 0x1418a2acf: mov ecx, edx
    rcx = t193;

    // 0x1418a2ad1: shr r10, cl
    r10 = t194;

    // 0x1418a2ade: xor rcx, rsi
    rcx = t195;

    // 0x1418a2ae1: xor r10, r9
    r10 = t196;

    // 0x1418a2ae4: imul r10, r8
    r10 = t197;

    // 0x1418a2ae8: xor r10, rdi
    r10 = t198;

    // 0x1418a2af5: xor rdx, r10
    rdx = t199;

    // 0x1418a2af8: mov r8, rdx
    r8 = v8323;

    // 0x1418a2afb: mov rsi, r15
    rsi = v7592;

    // 0x1418a2b08: mov r10b, byte ptr [rbp - 0x18]
    r10 = t200;

    // 0x1418a2b1c: mov r15, r11
    r15 = v8173;

    // 0x1418a2b26: imul rsi, rdx
    rsi = v8360;

    // 0x1418a2b2a: mov r13, rsi
    r13 = v8383;

    // 0x1418a2b31: or r8, rcx
    r8 = t201;

    // 0x1418a2b3b: sete bl
    rbx = t202;

    // 0x1418a2b48: mov r8, r14
    r8 = v8103;

    // 0x1418a2b4b: xor r8, rsi
    r8 = t203;

    // 0x1418a2b4e: imul r8, rsi
    r8 = t204;

    // 0x1418a2b52: mov rdx, r8
    rdx = v8431;

    // 0x1418a2b55: shr rdx, 0x3c
    rdx = t205;

    // 0x1418a2b59: mov r9, r8
    r9 = v8431;

    // 0x1418a2b5e: shr r9, cl
    r9 = t206;

    // 0x1418a2b61: mov ecx, edx
    rcx = t207;

    // 0x1418a2b63: shr r9, cl
    r9 = t208;

    // 0x1418a2b66: xor r9, r8
    r9 = t209;

    // 0x1418a2b69: imul r9, rsi
    r9 = t210;

    // 0x1418a2b6d: and bl, r10b
    rbx = t211;

    // 0x1418a2b70: xor r9, rdi
    r9 = t212;

    // 0x1418a2b7f: xor rdx, r9
    rdx = t213;

    // 0x1418a2b89: sete cl
    rcx = t214;

    // 0x1418a2b8c: mov r9, rcx
    r9 = v8517;

    // 0x1418a2b99: mov r8, r14
    r8 = v8103;

    // 0x1418a2b9c: xor r8, rsi
    r8 = t215;

    // 0x1418a2b9f: imul r8, rsi
    r8 = t216;

    // 0x1418a2ba3: mov rdx, r8
    rdx = v8532;

    // 0x1418a2ba6: shr rdx, 0x3c
    rdx = t217;

    // 0x1418a2baa: mov r11, r8
    r11 = v8532;

    // 0x1418a2baf: shr r11, cl
    r11 = t218;

    // 0x1418a2bb2: mov ecx, edx
    rcx = t219;

    // 0x1418a2bb4: shr r11, cl
    r11 = t220;

    // 0x1418a2bb7: movzx eax, bl
    rax = t221;

    // 0x1418a2bba: and r9d, eax
    r9 = t222;

    // 0x1418a2bbd: mov r10, r9
    r10 = v8571;

    // 0x1418a2bc4: xor r11, r8
    r11 = t223;

    // 0x1418a2bc7: imul r11, rsi
    r11 = t224;

    // 0x1418a2bcb: xor r11, rdi
    r11 = t225;

    // 0x1418a2bd5: mov rax, r11
    rax = v8602;

    // 0x1418a2bd8: sub rax, r15
    rax = t226;

    // 0x1418a2bdb: mov r14, r15
    r14 = v8368;

    // 0x1418a2be2: sub rax, r13
    rax = t227;

    // 0x1418a2bef: add r13, rax
    r13 = t228;

    // 0x1418a2bfc: mov r11, r12
    r11 = v7270;

    // 0x1418a2bff: mov r8, r12
    r8 = v7270;

    // 0x1418a2c09: mov rdx, r8
    rdx = v8674;

    // 0x1418a2c10: mov r15, qword ptr [rbp - 0x48]
    r15 = v5991;

    // 0x1418a2c1b: mov rsi, r8
    rsi = v8674;

    // 0x1418a2c39: mov r8, r12
    r8 = v7270;

    // 0x1418a2c43: mov rdx, r8
    rdx = v8748;

    // 0x1418a2c4a: mov r9, r8
    r9 = v8748;

    // 0x1418a2c78: mov rdi, r12
    rdi = v7270;

    // 0x1418a2c82: mov rdx, rdi
    rdx = v8819;

    // 0x1418a2c89: mov rbx, rdi
    rbx = v8819;

    // 0x1418a2cad: imul r13, r10
    r13 = t229;

    // 0x1418a2cb1: mov r10b, byte ptr [rbp - 0x30]
    r10 = t230;

    // 0x1418a2cb5: mov edx, r10d
    rdx = t231;

    // 0x1418a2cb8: and dl, r15b
    rdx = t232;

    // 0x1418a2cbb: mov rsi, qword ptr [rbp - 0x28]
    rsi = v8383;

    // 0x1418a2cbf: add rsi, r13
    rsi = t233;

    // 0x1418a2cc2: add rsi, r14
    rsi = t234;

    // 0x1418a2ccf: sub rdi, rsi
    rdi = t235;

    // 0x1418a2cfb: mov rdx, r12
    rdx = v8969;

    // 0x1418a2d02: mov r15, r12
    r15 = v8969;

    // 0x1418a2d36: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v6351;

    // 0x1418a2d56: mov r8, r11
    r8 = v9061;

    // 0x1418a2d5d: mov r12, r11
    r12 = v9061;

    // 0x1418a2d7b: mov rax, r12
    rax = v9114;

    // 0x1418a2d86: sub rax, r13
    rax = t236;

    // 0x1418a2d89: sub rax, rdi
    rax = v9139;

    // 0x1418a2d96: add rcx, rax
    rcx = t237;

    // 0x1418a2d99: add rsi, qword ptr [rbp - 0x78]
    rsi = t238;

    // 0x1418a2d9d: add rsi, rdi
    rsi = v9165;

    // 0x1418a2daa: add rax, rsi
    rax = t239;

    // 0x1418a2db1: add rax, rcx
    rax = v9183;

    // 0x1418a2dc2: mov rax, qword ptr [rbp - 0x48]
    rax = v5991;

    // 0x1418a2dd1: mov rsi, r15
    rsi = v9048;

    // 0x1418a2dd7: mov rax, qword ptr [rbp - 0x50]
    rax = v6957;

    // 0x1418a2ddb: sub rax, rsi
    rax = v9251;

    // 0x1418a2de8: mov r8, qword ptr [rbp - 0x10]
    r8 = v8923;

    // 0x1418a2e00: or r9, r14
    r9 = v9096;

    // 0x1418a2e03: or r9, qword ptr [rbp - 0x18]
    r9 = v8571;

    // 0x1418a2e07: imul rax, r9
    rax = t240;

    // 0x1418a2e0b: add rax, rsi
    rax = v9319;

    // 0x1418a2e12: mov rax, qword ptr [rbp - 0x60]
    rax = v6970;

    // 0x1418a2e16: sub rax, rdx
    rax = t241;

    // 0x1418a2e23: add rsi, rax
    rsi = t242;

    // 0x1418a2e33: imul rsi, r9
    rsi = t243;

    // 0x1418a2e37: add r13, rsi
    r13 = t244;

    // 0x1418a2e3a: or r14, r8
    r14 = v9272;

    // 0x1418a2e3d: mov rax, qword ptr [rbp - 0x90]
    rax = v8499;

    // 0x1418a2e44: or rax, qword ptr [rbp - 0x98]
    rax = t245;

    // 0x1418a2e4b: setne bl
    rbx = t246;

    // 0x1418a2e4e: or bl, dil
    rbx = t246;

    // 0x1418a2e51: and bl, r10b
    rbx = t247;

    // 0x1418a2e54: movzx r8d, bl
    r8 = t248;

    // 0x1418a2e58: or r8, r14
    r8 = v9418;

    // 0x1418a2e65: imul rdx, qword ptr [rbp - 0x108]
    rdx = t249;

    // 0x1418a2e6d: imul rdx, r8
    rdx = t250;

    // 0x1418a2e71: add rdx, qword ptr [rbp - 0x110]
    rdx = t251;

    // 0x1418a2e78: mov rsi, r15
    rsi = v9048;

    // 0x1418a2e9d: or r15, rsi
    r15 = v9490;

    // 0x1418a2ea0: mov rax, qword ptr [rbp - 0x58]
    rax = v6983;

    // 0x1418a2ea4: sub rax, r15
    rax = v9504;

    // 0x1418a2ea7: imul rax, r9
    rax = t252;

    // 0x1418a2eab: add rax, r15
    rax = v9514;

    // 0x1418a2ebc: mov r11, qword ptr [rbp - 0x88]
    r11 = v7270;

    // 0x1418a2ed5: mov r15, qword ptr [rbp - 0x68]
    r15 = v6996;

    // 0x1418a2ed9: add r15, r14
    r15 = v9541;

    // 0x1418a2ede: mov rax, qword ptr [rbp - 0xa8]
    rax = v7518;

    // 0x1418a2ef6: mov r10, qword ptr [rbp - 0x118]
    r10 = v6420;

    // 0x1418a2f04: mov rax, qword ptr [rbp - 0xc0]
    rax = v7441;

    // 0x1418a2f0d: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v7080;

    // 0x1418a2f1b: or rcx, qword ptr [rbp - 0xf0]
    rcx = v9596;

    // 0x1418a2f22: or rcx, rax
    rcx = v9603;

    // 0x1418a2f25: mov rax, qword ptr [rbp - 0x20]
    rax = v7844;

    // 0x1418a2f29: or rax, qword ptr [rbp - 0x40]
    rax = v9617;

    // 0x1418a2f31: or rcx, rax
    rcx = v9610;

    // 0x1418a2f34: mov rax, r15
    rax = v9553;

    // 0x1418a2f37: imul rcx, r15
    rcx = v9553;

    // 0x1418a2f3e: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v7253;

    // 0x1418a2f45: add rbx, r14
    rbx = v9650;

    // 0x1418a2f50: sub rax, rbx
    rax = v9672;

    // 0x1418a2f53: mov r10, qword ptr [rbp - 0x18]
    r10 = v8571;

    // 0x1418a2f57: or r10, qword ptr [rbp - 0x10]
    r10 = v9688;

    // 0x1418a2f5f: mov r10, qword ptr [rbp - 0xf8]
    r10 = v7022;

    // 0x1418a2f66: imul rsi, r10
    rsi = t253;

    // 0x1418a2f6a: add rsi, r14
    rsi = v9703;

    // 0x1418a2f70: sub rsi, rbx
    rsi = v9707;

    // 0x1418a2f73: add rcx, rbx
    rcx = v9668;

    // 0x1418a2f76: sub rsi, rax
    rsi = v9723;

    // 0x1418a2f79: add rcx, rax
    rcx = v9697;

    // 0x1418a2f81: add rcx, rsi
    rcx = v9755;

    // 0x1418a2f8e: imul rsi, qword ptr [rbp - 0x150]
    rsi = t254;

    // 0x1418a2f96: imul rsi, r8
    rsi = t255;

    // 0x1418a2f9a: add rsi, qword ptr [rbp - 0x148]
    rsi = t256;

    // 0x1418a2fa1: mov rax, qword ptr [rbp - 0x100]
    rax = v7009;

    // 0x1418a2fa8: sub rax, rdi
    rax = v9785;

    // 0x1418a2fab: imul rax, r9
    rax = t257;

    // 0x1418a2faf: add rax, rdi
    rax = v9795;

    // 0x1418a2fb7: mov r8d, r10d
    r8 = t258;

    // 0x1418a2fba: and r8d, ebx
    r8 = t259;

    // 0x1418a2fbd: lea edi, [r10 + 0x10]
    rdi = t260;

    // 0x1418a2fc1: and edi, ebx
    rdi = t261;

    // 0x1418a2fc3: mov r9, r10
    r9 = v9701;

    // 0x1418a2fc6: mov r15, r10
    r15 = v9701;

    // 0x1418a2fc9: shr r9, 0x1a
    r9 = t262;

    // 0x1418a2fcd: mov r10d, r9d
    r10 = t263;

    // 0x1418a2fd0: and r10d, ebx
    r10 = t264;

    // 0x1418a2fd6: adc r9d, 0
    r9 = t265;

    // 0x1418a2fda: mov r8, qword ptr [rbp - 0x130]
    r8 = v6536;

    // 0x1418a2fe1: mov r11, qword ptr [rbp - 0x128]
    r11 = v6562;

    // 0x1418a2fe8: mov r14, qword ptr [rbp - 0x120]
    r14 = v6683;

    // 0x1418a2ff3: and ebx, r9d
    rbx = t266;

    // 0x1418a2ff6: shl r9, 0x1a
    r9 = t267;

    // 0x1418a2ffa: or rdi, r9
    rdi = t268;

    // 0x1418a2ffd: shr r15, 0x34
    r15 = t269;

    // 0x1418a3004: mov r11, qword ptr [rbp - 0x70]
    r11 = v4821;

    // 0x1418a3008: mov r14, qword ptr [rbp - 0x28]
    r14 = v9195;

    // 0x1418a300f: mov r8, qword ptr [rbp - 0x50]
    r8 = v9323;

    // 0x1418a3022: mov rdx, qword ptr [rbp - 0x58]
    rdx = v9518;

    // 0x1418a3042: adc r15w, 0
    r15 = t270;

    // 0x1418a3051: and rsi, rdi
    rsi = t271;

    // 0x1418a3054: movzx ecx, r15w
    rcx = t272;

    // 0x1418a3058: shl rcx, 0x34
    rcx = t273;

    // 0x1418a305c: or rsi, rcx
    rsi = t274;

    // 0x1418a3069: mov rdx, rcx
    rdx = v10055;

    // 0x1418a306c: sub rdx, rsi
    rdx = t275;

    // 0x1418a306f: mov r10, qword ptr [rbp - 0xd0]
    r10 = v7559;

    // 0x1418a307a: add rdx, rsi
    rdx = v10048;

    // 0x1418a307d: mov r8, qword ptr [rbp - 0x78]
    r8 = v6944;

    // 0x1418a3081: mov rsi, r8
    rsi = v10081;

    // 0x1418a3084: sub rsi, rdx
    rsi = t276;

    // 0x1418a3087: add rsi, qword ptr [rbp - 0xa0]
    rsi = t277;

    // 0x1418a3098: sub rdi, rdx
    rdi = t278;

    // 0x1418a309b: mov r9, qword ptr [rbp - 0x20]
    r9 = v9619;

    // 0x1418a309f: imul rdi, r9
    rdi = v10103;

    // 0x1418a30a3: add rdx, rdi
    rdx = t279;

    // 0x1418a30a6: sub rsi, rdi
    rsi = t280;

    // 0x1418a30b3: add rdi, rsi
    rdi = t281;

    // 0x1418a30b6: mov rax, qword ptr [rbp - 0x18]
    rax = v8571;

    // 0x1418a30ba: imul rdi, rax
    rdi = t282;

    // 0x1418a30be: add rdi, rdx
    rdi = t283;

    // 0x1418a30c1: sub rcx, rdi
    rcx = t284;

    // 0x1418a30c4: mov r15, qword ptr [rbp - 0x30]
    r15 = v9096;

    // 0x1418a30cc: add rcx, rdi
    rcx = v10149;

    // 0x1418a30d6: mov rbx, qword ptr [rbp - 0x140]
    rbx = v6307;

    // 0x1418a30dd: lea rcx, [r8 + rbx]
    rcx = t285;

    // 0x1418a30e1: mov rdi, r8
    rdi = v10081;

    // 0x1418a30ee: mov rsi, rdx
    rsi = v10196;

    // 0x1418a30f1: sub rsi, rcx
    rsi = t286;

    // 0x1418a30f8: add rsi, rcx
    rsi = v10192;

    // 0x1418a3105: sub rcx, rsi
    rcx = t287;

    // 0x1418a3108: imul rcx, r9
    rcx = v10222;

    // 0x1418a310c: add rcx, rsi
    rcx = t288;

    // 0x1418a310f: sub rdx, rcx
    rdx = t289;

    // 0x1418a311c: add rsi, rcx
    rsi = t290;

    // 0x1418a3123: add rsi, rdx
    rsi = v10252;

    // 0x1418a3137: add rcx, rdi
    rcx = t291;

    // 0x1418a313a: mov rsi, qword ptr [rbp - 0x138]
    rsi = v6823;

    // 0x1418a3141: lea rdx, [rdi + rsi]
    rdx = t292;

    // 0x1418a3152: sub rsi, rdx
    rsi = t293;

    // 0x1418a3155: imul rsi, r9
    rsi = v10307;

    // 0x1418a3159: sub r12, rsi
    r12 = t294;

    // 0x1418a3166: add rdi, r12
    rdi = t295;

    // 0x1418a3169: add rsi, rdx
    rsi = t296;

    // 0x1418a3176: add rdx, rsi
    rdx = t297;

    // 0x1418a317d: add rdx, rdi
    rdx = v10347;

    // 0x1418a319d: add rcx, rdx
    rcx = v10285;

    // 0x1418a31bf: add rdx, rcx
    rdx = v10417;

    // 0x1418a31c2: imul rdx, r9
    rdx = v10419;

    // 0x1418a31d6: imul rsi, qword ptr [rbp - 0x38]
    rsi = v10441;

    // 0x1418a31eb: imul rdi, rax
    rdi = t298;

    // 0x1418a31ef: sub rcx, rdi
    rcx = t299;

    // 0x1418a31fc: add r8, rcx
    r8 = t300;

    // 0x1418a3212: sub rcx, r8
    rcx = v10475;

    // 0x1418a3215: add rcx, r9
    rcx = t301;

    // 0x1418a321c: add r10, rbx
    r10 = v10190;

    // 0x1418a3225: add r10, rdi
    r10 = t302;

    // 0x1418a3228: add r10, r8
    r10 = v10547;

    // 0x1418a322b: add r10, rcx
    r10 = v10555;

    // 0x1418a3238: add rcx, r10
    rcx = t303;

    // 0x1418a323b: add rcx, r14
    rcx = t304;

    // 0x1418a323e: mov r12, r11
    r12 = v9924;

    // 0x1418a3248: pop rbp
    rbp = v5949;

    // 0x1403a06c4: mov rsp, r12
    rsp = v10589;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9939;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9376;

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
    r9 = v9974;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9759;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9777;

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
    rdx = v9799;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v10623;

    // 0x14014ff7b: mov rax, rcx
    rax = v10617;

    // 0x14014ff88: mov r10, rsi
    r10 = v10751;

    // 0x14014ff8b: imul r10, r8
    r10 = t305;

    // 0x14014ff8f: mov rbx, r10
    rbx = v10759;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t306;

    // 0x14014ff96: mov rcx, r10
    rcx = v10759;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t307;

    // 0x14014ff9d: shr rbx, cl
    rbx = t308;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v10673;

    // 0x14014ffa3: xor rbx, r10
    rbx = t309;

    // 0x14014ffa6: imul rbx, r8
    rbx = t310;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t311;

    // 0x14014ffad: shl rax, 0x30
    rax = t312;

    // 0x14014ffb1: or rax, r9
    rax = t313;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t314;

    // 0x14014ffc9: neg rcx
    rcx = t315;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t316;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t317;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t318;

    // 0x14014fff8: imul rdx, rbx
    rdx = t319;

    // 0x140150003: sub r9, rdx
    r9 = t320;

    // 0x140150006: mov rdx, rax
    rdx = v10815;

    // 0x140097d90: push rbx
    rsp = 0x7fff001fef90;

    // 0x140097d91: mov r9, rdx
    r9 = v10878;

    // 0x140097d94: mov rax, rcx
    rax = v10855;

    // 0x140097da1: mov r10, rcx
    r10 = v10855;

    // 0x140097da4: imul r10, rdx
    r10 = t321;

    // 0x140097da8: mov rsi, r10
    rsi = v10936;

    // 0x140097dab: shr rsi, 0x20
    rsi = t322;

    // 0x140097daf: mov rcx, r10
    rcx = v10936;

    // 0x140097db2: shr rcx, 0x3c
    rcx = t323;

    // 0x140097db6: shr rsi, cl
    rsi = t324;

    // 0x140097db9: xor rsi, r10
    rsi = t325;

    // 0x140097dbc: imul rsi, rdx
    rsi = t326;

    // 0x140097dc0: xor rsi, rax
    rsi = t327;

    // 0x140097dcd: imul rax, rsi
    rax = t328;

    // 0x140097ddb: xor rcx, rax
    rcx = t329;

    // 0x140097de8: imul rax, rsi
    rax = t330;

    // 0x140097df6: xor r11, rax
    r11 = t331;

    // 0x140097e03: imul rax, rsi
    rax = t332;

    // 0x140097e11: xor rsi, rax
    rsi = t333;

    // 0x140097e14: mov r10, rcx
    r10 = v10991;

    // 0x140097e1c: mov rax, r10
    rax = v11028;

    // 0x140097e1f: mul r9
    rax = t334;
    rdx = t335;

    // 0x140097e22: div r8
    rax = t336;
    rdx = t337;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t338;
    *(uint8_t*)0x7fff001fee4e = t339;
    *(uint8_t*)0x7fff001fee4d = t340;
    *(uint8_t*)0x7fff001fee4c = t341;
    *(uint8_t*)0x7fff001fee4b = t342;
    *(uint8_t*)0x7fff001fee4a = t343;
    *(uint8_t*)0x7fff001fee49 = t344;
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
    *(uint8_t*)0x7fff001fee77 = t345;
    *(uint8_t*)0x7fff001fee76 = t346;
    *(uint8_t*)0x7fff001fee75 = t347;
    *(uint8_t*)0x7fff001fee74 = t348;
    *(uint8_t*)0x7fff001fee73 = t349;
    *(uint8_t*)0x7fff001fee72 = t350;
    *(uint8_t*)0x7fff001fee71 = t351;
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
    *(uint8_t*)0x7fff001fee97 = t352;
    *(uint8_t*)0x7fff001fee96 = t353;
    *(uint8_t*)0x7fff001fee95 = t354;
    *(uint8_t*)0x7fff001fee94 = t355;
    *(uint8_t*)0x7fff001fee93 = t356;
    *(uint8_t*)0x7fff001fee92 = t357;
    *(uint8_t*)0x7fff001fee91 = t358;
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
    *(uint8_t*)0x7fff001feecf = t359;
    *(uint8_t*)0x7fff001feece = t360;
    *(uint8_t*)0x7fff001feecd = t361;
    *(uint8_t*)0x7fff001feecc = t362;
    *(uint8_t*)0x7fff001feecb = t363;
    *(uint8_t*)0x7fff001feeca = t364;
    *(uint8_t*)0x7fff001feec9 = t365;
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
    *(uint8_t*)0x7fff001fee27 = t366;
    *(uint8_t*)0x7fff001fee26 = t367;
    *(uint8_t*)0x7fff001fee25 = t368;
    *(uint8_t*)0x7fff001fee24 = t369;
    *(uint8_t*)0x7fff001fee23 = t370;
    *(uint8_t*)0x7fff001fee22 = t371;
    *(uint8_t*)0x7fff001fee21 = t372;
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
    *(uint8_t*)0x7fff001fef2f = t373;
    *(uint8_t*)0x7fff001fef2e = t374;
    *(uint8_t*)0x7fff001fef2d = t375;
    *(uint8_t*)0x7fff001fef2c = t376;
    *(uint8_t*)0x7fff001fef2b = t377;
    *(uint8_t*)0x7fff001fef2a = t378;
    *(uint8_t*)0x7fff001fef29 = t379;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t380;
    *(uint8_t*)0x7fff001fef3e = t381;
    *(uint8_t*)0x7fff001fef3d = t382;
    *(uint8_t*)0x7fff001fef3c = t383;
    *(uint8_t*)0x7fff001fef3b = t384;
    *(uint8_t*)0x7fff001fef3a = t385;
    *(uint8_t*)0x7fff001fef39 = t386;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t387;
    *(uint8_t*)0x7fff001fef46 = t388;
    *(uint8_t*)0x7fff001fef45 = t389;
    *(uint8_t*)0x7fff001fef44 = t390;
    *(uint8_t*)0x7fff001fef43 = t391;
    *(uint8_t*)0x7fff001fef42 = t392;
    *(uint8_t*)0x7fff001fef41 = t393;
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
    *(uint8_t*)0x7fff001fef67 = t394;
    *(uint8_t*)0x7fff001fef66 = t395;
    *(uint8_t*)0x7fff001fef65 = t396;
    *(uint8_t*)0x7fff001fef64 = t397;
    *(uint8_t*)0x7fff001fef63 = t398;
    *(uint8_t*)0x7fff001fef62 = t399;
    *(uint8_t*)0x7fff001fef61 = t400;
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
    *(uint8_t*)0x7fff001fef97 = t401;
    *(uint8_t*)0x7fff001fef96 = t402;
    *(uint8_t*)0x7fff001fef95 = t403;
    *(uint8_t*)0x7fff001fef94 = t404;
    *(uint8_t*)0x7fff001fef93 = t405;
    *(uint8_t*)0x7fff001fef92 = t406;
    *(uint8_t*)0x7fff001fef91 = t407;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t408;
    *(uint8_t*)0x7fff001fef9e = t409;
    *(uint8_t*)0x7fff001fef9d = t410;
    *(uint8_t*)0x7fff001fef9c = t411;
    *(uint8_t*)0x7fff001fef9b = t412;
    *(uint8_t*)0x7fff001fef9a = t413;
    *(uint8_t*)0x7fff001fef99 = t414;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t415;
    *(uint8_t*)0x7fff001fefb6 = t416;
    *(uint8_t*)0x7fff001fefb5 = t417;
    *(uint8_t*)0x7fff001fefb4 = t418;
    *(uint8_t*)0x7fff001fefb3 = t419;
    *(uint8_t*)0x7fff001fefb2 = t420;
    *(uint8_t*)0x7fff001fefb1 = t421;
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

    // 0x140488397: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140f8c48e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140f8c49c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x140f8c4ae: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x140f8c4c0: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x140f8c4d5: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x140a46216: push rbp
    *(uint8_t*)0x7fff001fee37 = t394;
    *(uint8_t*)0x7fff001fee36 = t395;
    *(uint8_t*)0x7fff001fee35 = t396;
    *(uint8_t*)0x7fff001fee34 = t397;
    *(uint8_t*)0x7fff001fee33 = t398;
    *(uint8_t*)0x7fff001fee32 = t399;
    *(uint8_t*)0x7fff001fee31 = t400;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140a4629c: mov qword ptr [rsp + 0x78], r10
    *(uint8_t*)0x7fff001fee2d = 0x1c;
    *(uint8_t*)0x7fff001fee2c = 0x37;
    *(uint8_t*)0x7fff001fee2b = 0x7;
    *(uint8_t*)0x7fff001fee2a = 0x11;
    *(uint8_t*)0x7fff001fee29 = 0x96;
    *(uint64_t*)0x7fff001fee28 = v2962;

    // 0x140a46370: cmp r10, rax
    *(bytes<0>*)<sym> = 0x1b838b0a06d8412a;

    // 0x140a4637d: mov qword ptr [rsp + 0x30], rax
    *(uint64_t*)0x7fff001fede0 = v3226;

    // 0x140a46392: cmp r15, rax
    *(bytes<0>*)<sym> = 0x54efd85f1a3ca2c1;

    // 0x140a46398: mov qword ptr [rsp + 0x70], rcx
    *(uint64_t*)0x7fff001fee20 = v3265;

    // 0x140a463a9: cmp r15, rax
    *(bytes<0>*)<sym> = 0x54efd85f1a3ca2c2;

    // 0x140a463f3: mov qword ptr [rsp + 0x60], rcx
    *(uint64_t*)0x7fff001fee10 = v3375;

    // 0x140a464d3: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x884f4dfd5f036e36;

    // 0x140a464e7: mov qword ptr [rsp + 0x58], rdx
    *(uint64_t*)0x7fff001fee08 = v3656;

    // 0x140a46504: mov qword ptr [rsp + 0x38], r12
    *(uint64_t*)0x7fff001fede8 = v2673;

    // 0x140a46528: mov qword ptr [rsp + 0x68], r11
    *(uint64_t*)0x7fff001fee18 = v3742;

    // 0x140a46553: cmp r13, rax
    *(bytes<0>*)<sym> = 0x25cc9265c103dccf;

    // 0x140a46559: mov dword ptr [rsp + 0x14], ecx
    *(uint32_t*)0x7fff001fedc4 = 0x0;

    // 0x140a46567: cmp r13, rax
    *(bytes<0>*)<sym> = 0x25cc9265c103dcd0;

    // 0x140a46598: mov ecx, edx
    *(bytes<0>*)<sym> = t422;

    // 0x140a465c3: mov ecx, esi
    *(bytes<0>*)<sym> = t423;

    // 0x140a465fc: mov ecx, edx
    *(bytes<0>*)<sym> = t424;

    // 0x140a4663c: mov qword ptr [rsp + 0x28], rsi
    *(uint64_t*)0x7fff001fedd8 = v4074;

    // 0x140a46672: mov ecx, r10d
    *(bytes<0>*)<sym> = t425;

    // 0x140a4668f: cmp rbp, rcx
    *(bytes<0>*)<sym> = t426;

    // 0x140a4669a: movzx ecx, sil
    *(bytes<0>*)<sym> = t427;
    *(bytes<0>*)<sym> = t428;

    // 0x140a4669e: and edx, ecx
    *(bytes<0>*)<sym> = t429;

    // 0x140a466a3: mov qword ptr [rsp + 0x18], rdx
    *(uint8_t*)0x7fff001fedcf = t430;
    *(uint8_t*)0x7fff001fedce = t431;
    *(uint8_t*)0x7fff001fedcd = t432;
    *(uint8_t*)0x7fff001fedcc = t433;
    *(uint8_t*)0x7fff001fedcb = t434;
    *(uint8_t*)0x7fff001fedca = t435;
    *(uint8_t*)0x7fff001fedc9 = t436;
    *(uint64_t*)0x7fff001fedc8 = v4191;

    // 0x140a466cb: mov ecx, edx
    *(bytes<0>*)<sym> = t437;

    // 0x140a466fe: cmp r13, rax
    *(bytes<0>*)<sym> = 0xe09a6185d414c4e7;

    // 0x140a46712: cmp r13, rax
    *(bytes<0>*)<sym> = 0xe09a6185d414c4e8;

    // 0x140a46736: mov qword ptr [rsp + 0x48], r13
    *(uint64_t*)0x7fff001fedf8 = v3299;

    // 0x140a46747: mov ecx, edx
    *(bytes<0>*)<sym> = t438;

    // 0x140a46776: mov ecx, edx
    *(bytes<0>*)<sym> = t439;

    // 0x140a467b5: mov ecx, r13d
    *(bytes<0>*)<sym> = t440;

    // 0x140a467d9: mov qword ptr [rsp + 0x20], rdx
    *(uint64_t*)0x7fff001fedd0 = v4576;

    // 0x140a46812: mov ecx, edx
    *(bytes<0>*)<sym> = t441;

    // 0x140a46830: cmp r13, rcx
    *(bytes<0>*)<sym> = t442;

    // 0x140a4685b: mov ecx, edx
    *(bytes<0>*)<sym> = t443;

    // 0x140a46891: mov qword ptr [rsp + 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4823;

    // 0x140a468b9: mov qword ptr [rsp + 0x50], rax
    *(uint8_t*)0x7fff001fee07 = t444;
    *(uint8_t*)0x7fff001fee06 = t445;
    *(uint8_t*)0x7fff001fee05 = t446;
    *(uint8_t*)0x7fff001fee04 = t447;
    *(uint8_t*)0x7fff001fee03 = t448;
    *(uint8_t*)0x7fff001fee02 = t449;
    *(uint8_t*)0x7fff001fee01 = t450;
    *(uint64_t*)0x7fff001fee00 = v4882;

    // 0x140a468d7: or eax, edi
    *(bytes<0>*)<sym> = t451;

    // 0x140a468dd: and r11d, eax
    *(bytes<0>*)<sym> = t452;

    // 0x140a468e0: and r11d, 1
    *(bytes<0>*)<sym> = t453;

    // 0x140a4690a: mov qword ptr [rsp + 8], rax
    *(uint64_t*)0x7fff001fedb8 = v4974;

    // 0x140a4692f: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t454;
    *(uint8_t*)0x7fff001fee46 = t455;
    *(uint8_t*)0x7fff001fee45 = t456;
    *(uint8_t*)0x7fff001fee44 = t457;
    *(uint8_t*)0x7fff001fee43 = t458;
    *(uint8_t*)0x7fff001fee42 = t459;
    *(uint8_t*)0x7fff001fee41 = t460;
    *(uint64_t*)0x7fff001fee40 = v4890;

    // 0x140a4693c: mov qword ptr [r12 + 0xa8], rsi
    *(uint8_t*)0x7fff001feeef = t461;
    *(uint8_t*)0x7fff001feeee = t462;
    *(uint8_t*)0x7fff001feeed = t463;
    *(uint8_t*)0x7fff001feeec = t464;
    *(uint8_t*)0x7fff001feeeb = t465;
    *(uint8_t*)0x7fff001feeea = t466;
    *(uint8_t*)0x7fff001feee9 = t467;
    *(uint64_t*)0x7fff001feee8 = v5006;

    // 0x140a469ad: mov qword ptr [r12 + 0xf0], r14
    *(uint64_t*)0x7fff001fef30 = v5156;

    // 0x140a469d4: mov qword ptr [r12 + 0x120], r11
    *(uint8_t*)0x7fff001fef67 = t468;
    *(uint8_t*)0x7fff001fef66 = t469;
    *(uint8_t*)0x7fff001fef65 = t470;
    *(uint8_t*)0x7fff001fef64 = t471;
    *(uint8_t*)0x7fff001fef63 = t472;
    *(uint8_t*)0x7fff001fef62 = t473;
    *(uint8_t*)0x7fff001fef61 = t474;
    *(uint64_t*)0x7fff001fef60 = v5191;

    // 0x140a46a1c: cmp rbx, r11
    *(bytes<0>*)<sym> = 0x598;

    // 0x140a46a23: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t475;
    *(uint8_t*)0x7fff001fefb6 = t476;
    *(uint8_t*)0x7fff001fefb5 = t477;
    *(uint8_t*)0x7fff001fefb4 = t478;
    *(uint8_t*)0x7fff001fefb3 = t479;
    *(uint8_t*)0x7fff001fefb2 = t480;
    *(uint8_t*)0x7fff001fefb1 = t481;
    *(uint64_t*)0x7fff001fefb0 = v5282;

    // 0x140a46a95: mov qword ptr [r12 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = t482;
    *(uint8_t*)0x7fff001fefde = t483;
    *(uint8_t*)0x7fff001fefdd = t484;
    *(uint8_t*)0x7fff001fefdc = t485;
    *(uint8_t*)0x7fff001fefdb = t486;
    *(uint8_t*)0x7fff001fefda = t487;
    *(uint8_t*)0x7fff001fefd9 = t488;
    *(uint64_t*)0x7fff001fefd8 = v5445;

    // 0x140a46b16: mov qword ptr [r12 + 0x1a0], r9
    *(uint64_t*)0x7fff001fefe0 = v5606;

    // 0x140a46b69: mov qword ptr [r12 + 0x1a8], rsi
    *(uint64_t*)0x7fff001fefe8 = v5707;

    // 0x140a46b7e: mov qword ptr [r12 + 0x1b0], rsi
    *(uint64_t*)0x7fff001feff0 = v5728;

    // 0x1418a2371: push rbp
    *(uint8_t*)0x7fff001fee37 = t489;
    *(uint8_t*)0x7fff001fee36 = t490;
    *(uint8_t*)0x7fff001fee35 = t491;
    *(uint8_t*)0x7fff001fee34 = t492;
    *(uint8_t*)0x7fff001fee33 = t493;
    *(uint8_t*)0x7fff001fee32 = t494;
    *(uint8_t*)0x7fff001fee31 = t495;
    *(uint64_t*)0x7fff001fee30 = v5949;

    // 0x1418a238c: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = t496;
    *(uint8_t*)0x7fff001fece6 = t497;
    *(uint8_t*)0x7fff001fece5 = t498;
    *(uint8_t*)0x7fff001fece4 = t499;
    *(uint8_t*)0x7fff001fece3 = t500;
    *(uint8_t*)0x7fff001fece2 = t501;
    *(uint8_t*)0x7fff001fece1 = t502;
    *(uint64_t*)0x7fff001fece0 = v5978;

    // 0x1418a23b9: cmp rdx, rax
    *(bytes<0>*)<sym> = t503;

    // 0x1418a23bc: mov esi, r13d
    *(bytes<0>*)<sym> = t504;

    // 0x1418a23bf: adc esi, 0
    *(bytes<0>*)<sym> = t505;

    // 0x1418a23d3: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf07bb25aa6405742;

    // 0x1418a23e6: cmp r15, rax
    *(bytes<0>*)<sym> = 0x477e0d280cffce10;

    // 0x1418a23f7: cmp r15, rax
    *(bytes<0>*)<sym> = 0x477e0d280cffce0f;

    // 0x1418a23fd: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1418a2416: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v6123;

    // 0x1418a2437: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t506;
    *(uint8_t*)0x7fff001fecee = t507;
    *(uint8_t*)0x7fff001feced = t508;
    *(uint8_t*)0x7fff001fecec = t509;
    *(uint8_t*)0x7fff001feceb = t510;
    *(uint8_t*)0x7fff001fecea = t511;
    *(uint8_t*)0x7fff001fece9 = t512;
    *(uint64_t*)0x7fff001fece8 = v6157;

    // 0x1418a244c: cmp rdx, 0x14
    *(bytes<0>*)<sym> = t513;

    // 0x1418a2450: adc r11d, 0
    *(bytes<0>*)<sym> = t514;

    // 0x1418a2465: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v6237;

    // 0x1418a2470: cmp rcx, 0x38
    *(bytes<0>*)<sym> = t515;

    // 0x1418a2474: adc r13d, 0
    *(bytes<0>*)<sym> = t516;

    // 0x1418a24b7: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = 0x64;
    *(uint8_t*)0x7fff001fed5e = 0x17;
    *(uint8_t*)0x7fff001fed5d = 0xe4;
    *(uint8_t*)0x7fff001fed5c = 0xc;
    *(uint8_t*)0x7fff001fed5b = 0xd1;
    *(uint8_t*)0x7fff001fed5a = 0x90;
    *(uint8_t*)0x7fff001fed59 = 0xf5;
    *(uint64_t*)0x7fff001fed58 = v6351;

    // 0x1418a24e2: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x1;
    *(uint8_t*)0x7fff001fecf3 = 0x40;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x3d;
    *(uint64_t*)0x7fff001fecf0 = v6307;

    // 0x1418a24ec: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = 0x7a;
    *(uint8_t*)0x7fff001fed1e = 0xac;
    *(uint8_t*)0x7fff001fed1d = 0x86;
    *(uint8_t*)0x7fff001fed1c = 0x22;
    *(uint8_t*)0x7fff001fed1b = 0x18;
    *(uint8_t*)0x7fff001fed1a = 0xe;
    *(uint8_t*)0x7fff001fed19 = 0xdd;
    *(uint64_t*)0x7fff001fed18 = v6420;

    // 0x1418a24fd: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v6449;

    // 0x1418a2509: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t517;
    *(uint8_t*)0x7fff001fed2e = t518;
    *(uint8_t*)0x7fff001fed2d = t519;
    *(uint8_t*)0x7fff001fed2c = t520;
    *(uint8_t*)0x7fff001fed2b = t521;
    *(uint8_t*)0x7fff001fed2a = t522;
    *(uint8_t*)0x7fff001fed29 = t523;
    *(uint64_t*)0x7fff001fed28 = v6464;

    // 0x1418a251e: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = t524;
    *(uint8_t*)0x7fff001fed26 = t525;
    *(uint8_t*)0x7fff001fed25 = t526;
    *(uint8_t*)0x7fff001fed24 = t527;
    *(uint8_t*)0x7fff001fed23 = t528;
    *(uint8_t*)0x7fff001fed22 = t529;
    *(uint8_t*)0x7fff001fed21 = t530;
    *(uint64_t*)0x7fff001fed20 = v6479;

    // 0x1418a2533: cmp rcx, 8
    *(bytes<0>*)<sym> = t531;

    // 0x1418a2537: adc edx, 0
    *(bytes<0>*)<sym> = t532;

    // 0x1418a2541: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t533;
    *(uint8_t*)0x7fff001fed06 = t534;
    *(uint8_t*)0x7fff001fed05 = t535;
    *(uint8_t*)0x7fff001fed04 = t536;
    *(uint8_t*)0x7fff001fed03 = t537;
    *(uint8_t*)0x7fff001fed02 = t538;
    *(uint8_t*)0x7fff001fed01 = t539;
    *(uint64_t*)0x7fff001fed00 = v6536;

    // 0x1418a254f: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v6562;

    // 0x1418a2560: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = 0xd1;
    *(uint8_t*)0x7fff001fedee = 0xa9;
    *(uint8_t*)0x7fff001feded = 0x2c;
    *(uint8_t*)0x7fff001fedec = 0xcd;
    *(uint8_t*)0x7fff001fedeb = 0x52;
    *(uint8_t*)0x7fff001fedea = 0x12;
    *(uint8_t*)0x7fff001fede9 = 0x4;
    *(uint64_t*)0x7fff001fede8 = v5991;

    // 0x1418a2589: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v4821;

    // 0x1418a25b5: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x40;
    *(uint8_t*)0x7fff001fed12 = 0x14;
    *(uint8_t*)0x7fff001fed11 = 0xff;
    *(uint64_t*)0x7fff001fed10 = v6683;

    // 0x1418a2625: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = 0xe0;
    *(uint8_t*)0x7fff001fecfe = 0xed;
    *(uint8_t*)0x7fff001fecfd = 0x24;
    *(uint8_t*)0x7fff001fecfc = 0x73;
    *(uint8_t*)0x7fff001fecfb = 0x9e;
    *(uint8_t*)0x7fff001fecfa = 0xd;
    *(uint8_t*)0x7fff001fecf9 = 0xa6;
    *(uint64_t*)0x7fff001fecf8 = v6823;

    // 0x1418a2639: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v6843;

    // 0x1418a2652: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v6885;

    // 0x1418a2689: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t540;
    *(uint8_t*)0x7fff001fedbe = t541;
    *(uint8_t*)0x7fff001fedbd = t542;
    *(uint8_t*)0x7fff001fedbc = t543;
    *(uint8_t*)0x7fff001fedbb = t544;
    *(uint8_t*)0x7fff001fedba = t545;
    *(uint8_t*)0x7fff001fedb9 = t546;
    *(uint64_t*)0x7fff001fedb8 = v6944;

    // 0x1418a2691: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t547;
    *(uint8_t*)0x7fff001fede6 = t548;
    *(uint8_t*)0x7fff001fede5 = t549;
    *(uint8_t*)0x7fff001fede4 = t550;
    *(uint8_t*)0x7fff001fede3 = t551;
    *(uint8_t*)0x7fff001fede2 = t552;
    *(uint8_t*)0x7fff001fede1 = t553;
    *(uint64_t*)0x7fff001fede0 = v6957;

    // 0x1418a2699: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t554;
    *(uint8_t*)0x7fff001fedd6 = t555;
    *(uint8_t*)0x7fff001fedd5 = t556;
    *(uint8_t*)0x7fff001fedd4 = t557;
    *(uint8_t*)0x7fff001fedd3 = t558;
    *(uint8_t*)0x7fff001fedd2 = t559;
    *(uint8_t*)0x7fff001fedd1 = t560;
    *(uint64_t*)0x7fff001fedd0 = v6970;

    // 0x1418a26a4: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t561;
    *(uint8_t*)0x7fff001fedde = t562;
    *(uint8_t*)0x7fff001feddd = t563;
    *(uint8_t*)0x7fff001feddc = t564;
    *(uint8_t*)0x7fff001feddb = t565;
    *(uint8_t*)0x7fff001fedda = t566;
    *(uint8_t*)0x7fff001fedd9 = t567;
    *(uint64_t*)0x7fff001fedd8 = v6983;

    // 0x1418a26af: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6996;

    // 0x1418a26ba: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t568;
    *(uint8_t*)0x7fff001fed36 = t569;
    *(uint8_t*)0x7fff001fed35 = t570;
    *(uint8_t*)0x7fff001fed34 = t571;
    *(uint8_t*)0x7fff001fed33 = t572;
    *(uint8_t*)0x7fff001fed32 = t573;
    *(uint8_t*)0x7fff001fed31 = t574;
    *(uint64_t*)0x7fff001fed30 = v7009;

    // 0x1418a26c8: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = t575;
    *(uint8_t*)0x7fff001fed3e = t576;
    *(uint8_t*)0x7fff001fed3d = t577;
    *(uint8_t*)0x7fff001fed3c = t578;
    *(uint8_t*)0x7fff001fed3b = t579;
    *(uint8_t*)0x7fff001fed3a = t580;
    *(uint8_t*)0x7fff001fed39 = t581;
    *(uint64_t*)0x7fff001fed38 = v7022;

    // 0x1418a26da: mov dword ptr [rcx + rsi], ebx
    *(uint8_t*)0x33 = 0x0;
    *(uint8_t*)0x32 = 0x0;
    *(uint8_t*)0x31 = 0x0;
    *(uint8_t*)0x30 = 0x0;
    *(uint32_t*)0x30 = 0x0;

    // 0x1418a26f9: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v7080;

    // 0x1418a2744: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v7176;

    // 0x1418a2786: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v7253;

    // 0x1418a2801: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x7;
    *(uint8_t*)0x7fff001fed86 = 0xa4;
    *(uint8_t*)0x7fff001fed85 = 0x2e;
    *(uint8_t*)0x7fff001fed84 = 0x7b;
    *(uint8_t*)0x7fff001fed83 = 0xc;
    *(uint8_t*)0x7fff001fed82 = 0xec;
    *(uint8_t*)0x7fff001fed81 = 0x8c;
    *(uint64_t*)0x7fff001fed80 = v7387;

    // 0x1418a2824: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v7441;

    // 0x1418a286a: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x7;
    *(uint8_t*)0x7fff001fed8e = 0x22;
    *(uint8_t*)0x7fff001fed8d = 0x18;
    *(uint8_t*)0x7fff001fed8c = 0x3a;
    *(uint8_t*)0x7fff001fed8b = 0x3a;
    *(uint8_t*)0x7fff001fed8a = 0x28;
    *(uint8_t*)0x7fff001fed89 = 0xc3;
    *(uint64_t*)0x7fff001fed88 = v7518;

    // 0x1418a287e: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v7559;

    // 0x1418a289d: cmp r15, rax
    *(bytes<0>*)<sym> = 0xba761b35a5ed2802;

    // 0x1418a28a7: mov qword ptr [rax + r13], r11
    *(uint8_t*)0x3f = 0x0;
    *(uint8_t*)0x3e = 0x0;
    *(uint8_t*)0x3d = 0x0;
    *(uint8_t*)0x3c = 0x0;
    *(uint8_t*)0x3b = 0x0;
    *(uint8_t*)0x3a = 0x0;
    *(uint8_t*)0x39 = 0x0;
    *(uint64_t*)0x38 = v7253;

    // 0x1418a296e: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v7844;

    // 0x1418a29d1: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x7d921ff4393b5616;

    // 0x1418a2a08: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v8020;

    // 0x1418a2a16: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = 0x17;
    *(uint8_t*)0x7fff001fed6e = 0x78;
    *(uint8_t*)0x7fff001fed6d = 0x95;
    *(uint8_t*)0x7fff001fed6c = 0x7e;
    *(uint8_t*)0x7fff001fed6b = 0xd;
    *(uint8_t*)0x7fff001fed6a = 0x9b;
    *(uint8_t*)0x7fff001fed69 = 0x31;
    *(uint64_t*)0x7fff001fed68 = v8049;

    // 0x1418a2a68: mov ecx, edx
    *(bytes<0>*)<sym> = t582;

    // 0x1418a2a96: mov ecx, edx
    *(bytes<0>*)<sym> = t583;

    // 0x1418a2acf: mov ecx, edx
    *(bytes<0>*)<sym> = t584;

    // 0x1418a2b03: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x5a;

    // 0x1418a2b22: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8370;

    // 0x1418a2b2d: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v8383;

    // 0x1418a2b34: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t585;
    *(uint8_t*)0x7fff001fed9e = t586;
    *(uint8_t*)0x7fff001fed9d = t587;
    *(uint8_t*)0x7fff001fed9c = t588;
    *(uint8_t*)0x7fff001fed9b = t589;
    *(uint8_t*)0x7fff001fed9a = t590;
    *(uint8_t*)0x7fff001fed99 = t591;
    *(uint64_t*)0x7fff001fed98 = v8400;

    // 0x1418a2b61: mov ecx, edx
    *(bytes<0>*)<sym> = t592;

    // 0x1418a2b82: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t593;
    *(uint8_t*)0x7fff001feda6 = t594;
    *(uint8_t*)0x7fff001feda5 = t595;
    *(uint8_t*)0x7fff001feda4 = t596;
    *(uint8_t*)0x7fff001feda3 = t597;
    *(uint8_t*)0x7fff001feda2 = t598;
    *(uint8_t*)0x7fff001feda1 = t599;
    *(uint64_t*)0x7fff001feda0 = v8499;

    // 0x1418a2bb2: mov ecx, edx
    *(bytes<0>*)<sym> = t600;

    // 0x1418a2bb7: movzx eax, bl
    *(bytes<0>*)<sym> = t601;
    *(bytes<0>*)<sym> = t602;

    // 0x1418a2bba: and r9d, eax
    *(bytes<0>*)<sym> = t603;

    // 0x1418a2bc0: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t604;
    *(uint8_t*)0x7fff001fee1e = t605;
    *(uint8_t*)0x7fff001fee1d = t606;
    *(uint8_t*)0x7fff001fee1c = t607;
    *(uint8_t*)0x7fff001fee1b = t608;
    *(uint8_t*)0x7fff001fee1a = t609;
    *(uint8_t*)0x7fff001fee19 = t610;
    *(uint64_t*)0x7fff001fee18 = v8571;

    // 0x1418a2bce: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = t611;
    *(uint8_t*)0x7fff001fed96 = t612;
    *(uint8_t*)0x7fff001fed95 = t613;
    *(uint8_t*)0x7fff001fed94 = t614;
    *(uint8_t*)0x7fff001fed93 = t615;
    *(uint8_t*)0x7fff001fed92 = t616;
    *(uint8_t*)0x7fff001fed91 = t617;
    *(uint64_t*)0x7fff001fed90 = v8602;

    // 0x1418a2bde: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0x9c;
    *(uint8_t*)0x7fff001fedb6 = 0x37;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0xcd;
    *(uint8_t*)0x7fff001fedb3 = 0x1d;
    *(uint8_t*)0x7fff001fedb2 = 0xc5;
    *(uint8_t*)0x7fff001fedb1 = 0xea;
    *(uint64_t*)0x7fff001fedb0 = v8368;

    // 0x1418a2cb5: mov edx, r10d
    *(bytes<0>*)<sym> = t618;

    // 0x1418a2cd5: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8923;

    // 0x1418a2ced: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0xad;
    *(uint8_t*)0x7fff001fedae = 0x21;
    *(uint8_t*)0x7fff001fedad = 0xaa;
    *(uint8_t*)0x7fff001fedac = 0x29;
    *(uint8_t*)0x7fff001fedab = 0xd4;
    *(uint8_t*)0x7fff001fedaa = 0xc6;
    *(uint8_t*)0x7fff001feda9 = 0x8;
    *(uint64_t*)0x7fff001feda8 = v7270;

    // 0x1418a2d29: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xaa6420be6e9d222a;

    // 0x1418a2db4: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t619;
    *(uint8_t*)0x7fff001fee0e = t620;
    *(uint8_t*)0x7fff001fee0d = t621;
    *(uint8_t*)0x7fff001fee0c = t622;
    *(uint8_t*)0x7fff001fee0b = t623;
    *(uint8_t*)0x7fff001fee0a = t624;
    *(uint8_t*)0x7fff001fee09 = t625;
    *(uint64_t*)0x7fff001fee08 = v9195;

    // 0x1418a2dfc: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v9096;

    // 0x1418a2e0e: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t626;
    *(uint8_t*)0x7fff001fede6 = t627;
    *(uint8_t*)0x7fff001fede5 = t628;
    *(uint8_t*)0x7fff001fede4 = t629;
    *(uint8_t*)0x7fff001fede3 = t630;
    *(uint8_t*)0x7fff001fede2 = t631;
    *(uint8_t*)0x7fff001fede1 = t632;
    *(uint64_t*)0x7fff001fede0 = v9323;

    // 0x1418a2e54: movzx r8d, bl
    *(bytes<0>*)<sym> = t633;
    *(bytes<0>*)<sym> = t634;

    // 0x1418a2eae: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t635;
    *(uint8_t*)0x7fff001fedde = t636;
    *(uint8_t*)0x7fff001feddd = t637;
    *(uint8_t*)0x7fff001feddc = t638;
    *(uint8_t*)0x7fff001feddb = t639;
    *(uint8_t*)0x7fff001fedda = t640;
    *(uint8_t*)0x7fff001fedd9 = t641;
    *(uint64_t*)0x7fff001fedd8 = v9518;

    // 0x1418a2f2d: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v9619;

    // 0x1418a2fb7: mov r8d, r10d
    *(bytes<0>*)<sym> = t642;

    // 0x1418a2fba: and r8d, ebx
    *(bytes<0>*)<sym> = t643;

    // 0x1418a2fbd: lea edi, [r10 + 0x10]
    *(bytes<0>*)<sym> = t644;

    // 0x1418a2fc1: and edi, ebx
    *(bytes<0>*)<sym> = t645;

    // 0x1418a2fcd: mov r10d, r9d
    *(bytes<0>*)<sym> = t646;

    // 0x1418a2fd0: and r10d, ebx
    *(bytes<0>*)<sym> = t647;

    // 0x1418a2fd3: cmp edi, r8d
    *(bytes<0>*)<sym> = t648;

    // 0x1418a2fd6: adc r9d, 0
    *(bytes<0>*)<sym> = t649;

    // 0x1418a2fef: mov qword ptr [r11 + r8], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v9874;

    // 0x1418a2ff3: and ebx, r9d
    *(bytes<0>*)<sym> = t650;

    // 0x1418a3001: cmp ebx, r10d
    *(bytes<0>*)<sym> = t651;

    // 0x1418a300c: mov qword ptr [r11], r14
    *(uint8_t*)0x7fff001fee47 = t652;
    *(uint8_t*)0x7fff001fee46 = t653;
    *(uint8_t*)0x7fff001fee45 = t654;
    *(uint8_t*)0x7fff001fee44 = t655;
    *(uint8_t*)0x7fff001fee43 = t656;
    *(uint8_t*)0x7fff001fee42 = t657;
    *(uint8_t*)0x7fff001fee41 = t658;
    *(uint64_t*)0x7fff001fee40 = v9926;

    // 0x1418a3013: mov qword ptr [r11 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t659;
    *(uint8_t*)0x7fff001fee4e = t660;
    *(uint8_t*)0x7fff001fee4d = t661;
    *(uint8_t*)0x7fff001fee4c = t662;
    *(uint8_t*)0x7fff001fee4b = t663;
    *(uint8_t*)0x7fff001fee4a = t664;
    *(uint8_t*)0x7fff001fee49 = t665;
    *(uint64_t*)0x7fff001fee48 = v9939;

    // 0x1418a3017: mov qword ptr [r11 + 0x30], r13
    *(uint8_t*)0x7fff001fee77 = t666;
    *(uint8_t*)0x7fff001fee76 = t667;
    *(uint8_t*)0x7fff001fee75 = t668;
    *(uint8_t*)0x7fff001fee74 = t669;
    *(uint8_t*)0x7fff001fee73 = t670;
    *(uint8_t*)0x7fff001fee72 = t671;
    *(uint8_t*)0x7fff001fee71 = t672;
    *(uint64_t*)0x7fff001fee70 = v9376;

    // 0x1418a301b: mov qword ptr [r11 + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = t673;
    *(uint8_t*)0x7fff001feeee = t674;
    *(uint8_t*)0x7fff001feeed = t675;
    *(uint8_t*)0x7fff001feeec = t676;
    *(uint8_t*)0x7fff001feeeb = t677;
    *(uint8_t*)0x7fff001feeea = t678;
    *(uint8_t*)0x7fff001feee9 = t679;
    *(uint64_t*)0x7fff001feee8 = v9437;

    // 0x1418a3026: mov qword ptr [r11 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t680;
    *(uint8_t*)0x7fff001fef2e = t681;
    *(uint8_t*)0x7fff001fef2d = t682;
    *(uint8_t*)0x7fff001fef2c = t683;
    *(uint8_t*)0x7fff001fef2b = t684;
    *(uint8_t*)0x7fff001fef2a = t685;
    *(uint8_t*)0x7fff001fef29 = t686;
    *(uint64_t*)0x7fff001fef28 = v9974;

    // 0x1418a302d: mov qword ptr [r11 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v9759;

    // 0x1418a3034: mov qword ptr [r11 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t687;
    *(uint8_t*)0x7fff001fef66 = t688;
    *(uint8_t*)0x7fff001fef65 = t689;
    *(uint8_t*)0x7fff001fef64 = t690;
    *(uint8_t*)0x7fff001fef63 = t691;
    *(uint8_t*)0x7fff001fef62 = t692;
    *(uint8_t*)0x7fff001fef61 = t693;
    *(uint64_t*)0x7fff001fef60 = v9777;

    // 0x1418a303b: mov qword ptr [r11 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t694;
    *(uint8_t*)0x7fff001fefb6 = t695;
    *(uint8_t*)0x7fff001fefb5 = t696;
    *(uint8_t*)0x7fff001fefb4 = t697;
    *(uint8_t*)0x7fff001fefb3 = t698;
    *(uint8_t*)0x7fff001fefb2 = t699;
    *(uint8_t*)0x7fff001fefb1 = t700;
    *(uint64_t*)0x7fff001fefb0 = v9799;

    // 0x1418a3054: movzx ecx, r15w
    *(bytes<0>*)<sym> = t701;
    *(bytes<0>*)<sym> = t702;

    // 0x1418a30cf: mov qword ptr [r11 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t703;
    *(uint8_t*)0x7fff001fefde = t704;
    *(uint8_t*)0x7fff001fefdd = t705;
    *(uint8_t*)0x7fff001fefdc = t706;
    *(uint8_t*)0x7fff001fefdb = t707;
    *(uint8_t*)0x7fff001fefda = t708;
    *(uint8_t*)0x7fff001fefd9 = t709;
    *(uint64_t*)0x7fff001fefd8 = v10171;

    // 0x1418a3126: mov qword ptr [r11 + 0x1a0], rsi
    *(uint8_t*)0x7fff001fefe7 = t710;
    *(uint8_t*)0x7fff001fefe6 = t711;
    *(uint8_t*)0x7fff001fefe5 = t712;
    *(uint8_t*)0x7fff001fefe4 = t713;
    *(uint8_t*)0x7fff001fefe3 = t714;
    *(uint8_t*)0x7fff001fefe2 = t715;
    *(uint8_t*)0x7fff001fefe1 = t716;
    *(uint64_t*)0x7fff001fefe0 = v10264;

    // 0x1418a3180: mov qword ptr [r11 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = t717;
    *(uint8_t*)0x7fff001fefee = t718;
    *(uint8_t*)0x7fff001fefed = t719;
    *(uint8_t*)0x7fff001fefec = t720;
    *(uint8_t*)0x7fff001fefeb = t721;
    *(uint8_t*)0x7fff001fefea = t722;
    *(uint8_t*)0x7fff001fefe9 = t723;
    *(uint64_t*)0x7fff001fefe8 = v10359;

    // 0x1418a31a0: mov qword ptr [r11 + 0x1b0], rcx
    *(uint8_t*)0x7fff001feff7 = t724;
    *(uint8_t*)0x7fff001feff6 = t725;
    *(uint8_t*)0x7fff001feff5 = t726;
    *(uint8_t*)0x7fff001feff4 = t727;
    *(uint8_t*)0x7fff001feff3 = t728;
    *(uint8_t*)0x7fff001feff2 = t729;
    *(uint8_t*)0x7fff001feff1 = t730;
    *(uint64_t*)0x7fff001feff0 = v10392;

    // 0x1403a06c7: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x6;
    *(uint64_t*)0x7fff001fee38 = 0x1403a06cc;

    // 0x1403a06d4: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x6;
    *(uint64_t*)0x7fff001feff8 = 0x1403a06d8;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t731;
    *(uint8_t*)0x7fff001feff6 = t732;
    *(uint8_t*)0x7fff001feff5 = t733;
    *(uint8_t*)0x7fff001feff4 = t734;
    *(uint8_t*)0x7fff001feff3 = t735;
    *(uint8_t*)0x7fff001feff2 = t736;
    *(uint8_t*)0x7fff001feff1 = t737;
    *(uint64_t*)0x7fff001feff0 = v10629;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t738;
    *(uint8_t*)0x7fff001fefee = t739;
    *(uint8_t*)0x7fff001fefed = t740;
    *(uint8_t*)0x7fff001fefec = t741;
    *(uint8_t*)0x7fff001fefeb = t742;
    *(uint8_t*)0x7fff001fefea = t743;
    *(uint8_t*)0x7fff001fefe9 = t744;
    *(uint64_t*)0x7fff001fefe8 = v10637;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t745;
    *(uint8_t*)0x7fff001fefe6 = t746;
    *(uint8_t*)0x7fff001fefe5 = t747;
    *(uint8_t*)0x7fff001fefe4 = t748;
    *(uint8_t*)0x7fff001fefe3 = t749;
    *(uint8_t*)0x7fff001fefe2 = t750;
    *(uint8_t*)0x7fff001fefe1 = t751;
    *(uint64_t*)0x7fff001fefe0 = v10669;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t752;
    *(uint8_t*)0x7fff001fefde = t753;
    *(uint8_t*)0x7fff001fefdd = t754;
    *(uint8_t*)0x7fff001fefdc = t755;
    *(uint8_t*)0x7fff001fefdb = t756;
    *(uint8_t*)0x7fff001fefda = t757;
    *(uint8_t*)0x7fff001fefd9 = t758;
    *(uint64_t*)0x7fff001fefd8 = v10667;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x140097d8e: push rsi
    *(uint8_t*)0x7fff001fefa7 = t759;
    *(uint8_t*)0x7fff001fefa6 = t760;
    *(uint8_t*)0x7fff001fefa5 = t761;
    *(uint8_t*)0x7fff001fefa4 = t762;
    *(uint8_t*)0x7fff001fefa3 = t763;
    *(uint8_t*)0x7fff001fefa2 = t764;
    *(uint8_t*)0x7fff001fefa1 = t765;
    *(uint64_t*)0x7fff001fefa0 = v10751;

    // 0x140097d8f: push rdi
    *(uint8_t*)0x7fff001fef9f = t766;
    *(uint8_t*)0x7fff001fef9e = t767;
    *(uint8_t*)0x7fff001fef9d = t768;
    *(uint8_t*)0x7fff001fef9c = t769;
    *(uint8_t*)0x7fff001fef9b = t770;
    *(uint8_t*)0x7fff001fef9a = t771;
    *(uint8_t*)0x7fff001fef99 = t772;
    *(uint64_t*)0x7fff001fef98 = v10788;

    // 0x140097d90: push rbx
    *(uint8_t*)0x7fff001fef97 = t773;
    *(uint8_t*)0x7fff001fef96 = t774;
    *(uint8_t*)0x7fff001fef95 = t775;
    *(uint8_t*)0x7fff001fef94 = t776;
    *(uint8_t*)0x7fff001fef93 = t777;
    *(uint8_t*)0x7fff001fef92 = t778;
    *(uint8_t*)0x7fff001fef91 = t779;
    *(uint64_t*)0x7fff001fef90 = v10801;

    // 0x140097e17: test r11, rcx
    *(bytes<0>*)<sym> = t780;
```
