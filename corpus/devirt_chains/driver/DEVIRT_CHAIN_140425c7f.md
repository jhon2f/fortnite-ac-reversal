# Devirtualized pseudocode — chain driver_140425c7f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140425c7f` |
| seed | `0x967c65e06bb0cb0a` |
| insns_emulated | `3796` |
| expected_insns | `1139` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x9831cae27ba33a62` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1086 |
| raw mem_writes | 6258 |
| stmts after lifting | 2238 |
| constant-only writes before fold | 1087 |
| constant-only writes after fold  | 1087 |
| byte-stores coalesced | 99 |
| stmts killed by DCE | 572 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.51 |

## Final register state (meta.final_regs)

```
   rax = 0x9831cae27ba3261c
   rcx = 0x600000000400
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x9831cae27ba33a64
```

## CSE common sub-expressions

```
    t1 = (v2950 & v2824)
    t2 = (v2824 >> 0x25)
    t3 = (v3761 - v3759)
    t4 = (v3763 - v3752)
    t5 = (v3790 + v3782)
    t6 = (v3844 * v3831)
    t7 = -(v3861)
    t8 = (v3863 & v3871)
    t9 = -(v3846)
   t10 = (v3897 >> 0x28)
   t11 = zext<?>(v3925)
   t12 = zext<?>(v3934)
   t13 = (v3882 & v3871)
   t14 = zext<?>(v3958)
   t15 = (v3959 << 0x28)
   t16 = (v3967 | v3943)
   t17 = (v3983 ^ v3981)
   t18 = (v3985 * v3981)
   t19 = (v3996 >> 0x3c)
   t20 = (v4005 >> 0x20)
   t21 = (v4007 >> (zext<64>(extract<7:0>(v3998)) & 0x3f))
   t22 = (v4014 ^ v3992)
   t23 = (v4030 ^ v4028)
   t24 = (v4032 * v4028)
   t25 = (v4043 >> 0x3c)
   t26 = (v4052 >> 0x20)
   t27 = (v4054 >> (zext<64>(extract<7:0>(v4045)) & 0x3f))
   t28 = (v4021 * v3981)
   t29 = (v4061 ^ v4039)
   t30 = (v4072 * v4028)
   t31 = (v4079 ^ v4068)
   t32 = concat(0x0, ((v4107 == 1) ? 0x1 : 0x0))
   t33 = (v4113 ^ v4111)
   t34 = (v4126 * v4111)
   t35 = (v4137 >> 0x3c)
   t36 = (v4146 >> 0x20)
   t37 = (v4148 >> (zext<64>(extract<7:0>(v4139)) & 0x3f))
   t38 = (v4155 ^ v4133)
   t39 = (v4268 * v4111)
   t40 = (v4275 ^ v4090)
   t41 = concat(0x0, ((v4312 == 1) ? 0x1 : 0x0))
   t42 = (v4318 ^ v4316)
   t43 = (v4320 * v4316)
   t44 = (v4331 >> 0x3c)
   t45 = (v4340 >> 0x20)
   t46 = (v4342 >> (zext<64>(extract<7:0>(v4333)) & 0x3f))
   t47 = zext<?>(v4356)
   t48 = (v4349 ^ v4327)
   t49 = (v4373 * v4316)
   t50 = (v4380 ^ v4090)
   t51 = concat(0x0, ((v4406 == 1) ? 0x1 : 0x0))
   t52 = zext<?>(v4410)
   t53 = (v3759 - v4420)
   t54 = (v4422 + v3752)
   t55 = (v4438 + v4430)
   t56 = zext<?>(v4448)
   t57 = (v3792 * v4449)
   t58 = (v4440 + v4456)
   t59 = zext<?>(v4482)
   t60 = zext<?>(v4485)
   t61 = zext<?>(v4493)
   t62 = (v4502 & 0xfffffffffff00000)
   t63 = (v4494 + (v4504 * 0x2))
   t64 = (v4513 & v4511)
   t65 = (v4522 & v4524)
   t66 = zext<?>(v4550)
   t67 = zext<?>(v4559)
   t68 = (v4480 >> 0x27)
   t69 = zext<?>(v4574)
   t70 = zext<?>(v4577)
   t71 = zext<?>(v4585)
   t72 = zext<?>(v4588)
   t73 = zext<?>(v4596)
   t74 = (0x2 + v4511)
   t75 = zext<?>(v4614)
   t76 = zext<?>(v4623)
   t77 = (v4624 << 0x28)
   t78 = (v4626 | v4526)
   t79 = (v4642 - v4633)
   t80 = (v4633 - v4476)
   t81 = (v4644 * v4449)
   t82 = (v4660 + v4652)
   t83 = (v4612 & v4524)
   t84 = zext<?>(v4691)
   t85 = (v4692 << 0x28)
   t86 = (v4700 | v4676)
   t87 = (v4640 - v4707)
   t88 = (v4714 * v4449)
   t89 = (v4707 - v4476)
   t90 = (v4722 + v4766)
   t91 = (v4797 ^ v4793)
   t92 = (v4799 * v4793)
   t93 = (v4810 >> 0x3c)
   t94 = (v4819 >> 0x20)
   t95 = (v4821 >> (zext<64>(extract<7:0>(v4812)) & 0x3f))
   t96 = (v4828 ^ v4806)
   t97 = (v4855 * v4793)
   t98 = (v4868 ^ v4866)
   t99 = (v4870 * v4866)
  t100 = (v4881 >> 0x3c)
  t101 = (v4890 >> 0x20)
  t102 = (v4892 >> (zext<64>(extract<7:0>(v4883)) & 0x3f))
  t103 = (v4899 ^ v4877)
  t104 = (v4906 * v4866)
  t105 = (v4862 ^ v4913)
  t106 = (v4924 ^ v4917)
  t107 = (v4935 ^ v4933)
  t108 = (v4937 * v4933)
  t109 = (v4948 >> 0x3c)
  t110 = (v4957 >> 0x20)
  t111 = (v4959 >> (zext<64>(extract<7:0>(v4950)) & 0x3f))
  t112 = (v4966 ^ v4944)
  t113 = (v4973 * v4933)
  t114 = (v4980 ^ v4913)
  t115 = (v4991 ^ v4984)
  t116 = (v4993 | v4926)
  t117 = concat(0x0, ((v5032 == 1) ? 0x1 : 0x0))
  t118 = (v5038 ^ v5036)
  t119 = (v5040 * v5036)
  t120 = (v5051 >> 0x3c)
  t121 = (v5060 >> 0x20)
  t122 = (v5062 >> (zext<64>(extract<7:0>(v5053)) & 0x3f))
  t123 = (v5069 ^ v5047)
  t124 = (v5076 * v5036)
  t125 = (v5083 ^ v4913)
  t126 = concat(0x0, ((v5109 == 1) ? 0x1 : 0x0))
  t127 = (v5117 ^ v5115)
  t128 = (v5119 * v5115)
  t129 = (v5130 >> 0x3c)
  t130 = (v5139 >> 0x20)
  t131 = (v5141 >> (zext<64>(extract<7:0>(v5132)) & 0x3f))
  t132 = zext<?>(v5155)
  t133 = (v5148 ^ v5126)
  t134 = (v5174 * v5115)
  t135 = (v5181 ^ v4913)
  t136 = (v5203 - v5016)
  t137 = (v5213 + v5205)
  t138 = (v5215 * v5156)
  t139 = (v5223 + v5016)
  t140 = (v5239 ^ v5235)
  t141 = (v5241 * v5235)
  t142 = (v5252 >> 0x3c)
  t143 = (v5261 >> 0x20)
  t144 = (v5263 >> (zext<64>(extract<7:0>(v5254)) & 0x3f))
  t145 = (v5270 ^ v5248)
  t146 = (v5286 ^ v5284)
  t147 = (v5288 * v5284)
  t148 = (v5299 >> 0x3c)
  t149 = (v5308 >> 0x20)
  t150 = (v5310 >> (zext<64>(extract<7:0>(v5301)) & 0x3f))
  t151 = (v5277 * v5235)
  t152 = (v5317 ^ v5295)
  t153 = (v5328 * v5284)
  t154 = (v5335 ^ v5324)
  t155 = (v5348 ^ v5346)
  t156 = (v5350 * v5346)
  t157 = (v5361 >> 0x3c)
  t158 = (v5370 >> 0x20)
  t159 = (v5372 >> (zext<64>(extract<7:0>(v5363)) & 0x3f))
  t160 = (v5386 ^ v5339)
  t161 = (v5379 ^ v5357)
  t162 = (v5395 * v5346)
  t163 = (v5402 ^ v5324)
  t164 = (v5413 ^ v5406)
  t165 = (v5415 | v5388)
  t166 = (v5431 ^ v5429)
  t167 = (v5433 * v5429)
  t168 = (v5444 >> 0x3c)
  t169 = (v5453 >> 0x20)
  t170 = (v5455 >> (zext<64>(extract<7:0>(v5446)) & 0x3f))
  t171 = (v5462 ^ v5440)
  t172 = (v5469 * v5429)
  t173 = (v5476 ^ v5324)
  t174 = (v5487 ^ v5480)
  t175 = (v5520 - v5227)
  t176 = (v5489 | v5422)
  t177 = concat(0x0, ((v5541 == 1) ? 0x1 : 0x0))
  t178 = zext<?>(v5553)
  t179 = (v5237 ^ v5574)
  t180 = (v5576 * v5574)
  t181 = (v5587 >> 0x3c)
  t182 = (v5596 >> 0x20)
  t183 = (v5598 >> (zext<64>(extract<7:0>(v5589)) & 0x3f))
  t184 = (v5605 ^ v5583)
  t185 = (v5612 * v5574)
  t186 = (v5619 ^ v5324)
  t187 = (v5641 - v5227)
  t188 = (v5643 - v5534)
  t189 = (v5670 + v5662)
  t190 = (v5672 * v5561)
  t191 = (v5534 + v5680)
  t192 = (v5706 + v5227)
  t193 = (v5727 - v5719)
  t194 = concat(extract<63:8>(v5680), 0x0)
  t195 = (v6421 - v6413)
  t196 = (v6431 + v6423)
  t197 = (v6441 * v4186)
  t198 = (v6449 ^ v6447)
  t199 = (v6451 * v6447)
  t200 = (v6462 >> 0x3c)
  t201 = (v6471 >> 0x20)
  t202 = (v6473 >> (zext<64>(extract<7:0>(v6464)) & 0x3f))
  t203 = (v6489 ^ v6487)
  t204 = (v6491 * v6487)
  t205 = (v6502 >> 0x3c)
  t206 = (v6511 >> 0x20)
  t207 = (v6513 >> (zext<64>(extract<7:0>(v6504)) & 0x3f))
  t208 = (v6480 ^ v6458)
  t209 = (v6527 * v6447)
  t210 = (v6520 ^ v6498)
  t211 = (v6538 * v6487)
  t212 = (v6534 ^ v6545)
  t213 = (v6556 ^ v6549)
  t214 = (v6567 ^ v6565)
  t215 = (v6569 * v6565)
  t216 = (v6580 >> 0x3c)
  t217 = (v6589 >> 0x20)
  t218 = (v6591 >> (zext<64>(extract<7:0>(v6582)) & 0x3f))
  t219 = (v6598 ^ v6576)
  t220 = (v6605 * v6565)
  t221 = (v6612 ^ v6545)
  t222 = (v6623 ^ v6616)
  t223 = (v6634 ^ v6632)
  t224 = (v6636 * v6632)
  t225 = (v6647 >> 0x3c)
  t226 = (v6656 >> 0x20)
  t227 = (v6658 >> (zext<64>(extract<7:0>(v6649)) & 0x3f))
  t228 = (v6625 | v6558)
  t229 = (v6665 ^ v6643)
  t230 = (v6679 * v6632)
  t231 = (v6686 ^ v6545)
  t232 = (v6697 ^ v6690)
  t233 = (v6699 | v6672)
  t234 = concat(0x0, ((v6715 == 0) ? 0x1 : 0x0))
  t235 = (v6746 ^ v6744)
  t236 = (v6748 * v6744)
  t237 = (v6759 >> 0x3c)
  t238 = (v6768 >> 0x20)
  t239 = (v6770 >> (zext<64>(extract<7:0>(v6761)) & 0x3f))
  t240 = (v6777 ^ v6755)
  t241 = (v6784 * v6744)
  t242 = (v6791 ^ v4090)
  t243 = (v6813 - v5227)
  t244 = (v6815 - v5534)
  t245 = (v6823 - v5680)
  t246 = (v6855 + v6847)
  t247 = (v5227 + v4173)
  t248 = (v6865 + v5706)
  t249 = (v6889 + v6903)
  t250 = (v7071 + v7052)
  t251 = (v7075 & v7062)
  t252 = (v7105 - v7107)
  t253 = (v7109 * v7126)
  t254 = (v7133 + v7107)
  t255 = (v7073 - v7137)
  t256 = zext<?>(v7176)
  t257 = (v7177 << 0x28)
  t258 = (v7185 | v7090)
  t259 = (v7199 * v7192)
  t260 = (v7201 - v7205)
  t261 = (v7322 * v7126)
  t262 = -(v7365)
  t263 = (v7346 - v7365)
  t264 = (v7365 + v7303)
  t265 = (v7453 + v7445)
  t266 = (v7539 * v7126)
  t267 = (v7529 + v7541)
  t268 = -(v7545)
  t269 = (v7531 - v7565)
  t270 = (v7653 * v7655)
  t271 = (v7804 - v7808)
  t272 = (v7818 + v7810)
  t273 = (v7808 + v7830)
  t274 = (v7795 - v7834)
  t275 = (v7852 + v7842)
  t276 = (v7876 - v7872)
  t277 = (v7886 + v7878)
  t278 = (v7888 * v7896)
  t279 = (v7898 + v7872)
  t280 = (v7910 - v7902)
  t281 = (v7920 + v7912)
  t282 = (v7854 * v7896)
  t283 = (v7942 * v7896)
  t284 = (v7922 * v7954)
  t285 = (v7932 - v7950)
  t286 = (v7979 + v7971)
  t287 = (v7971 - v7991)
  t288 = (v8014 + v8006)
  t289 = (v8016 * v7954)
  t290 = (v7954 | v7989)
  t291 = (v8037 - v7850)
  t292 = (v7850 + v7936)
  t293 = (v7830 + v7936)
  t294 = (v8044 - v7936)
  t295 = -(v8054)
  t296 = (v8028 * v8070)
  t297 = (v8062 - v8078)
  t298 = (v8090 + v8082)
  t299 = (v8052 + v8078)
  t300 = (v8070 - v8078)
  t301 = (v7956 + v7902)
  t302 = (v8138 - v8136)
  t303 = (v8154 - v8136)
  t304 = (v8172 + v8164)
  t305 = (v8006 - v8024)
  t306 = (v8201 + v8193)
  t307 = (v8243 + v8235)
  t308 = (v8245 + 0x37904)
  t309 = (v8297 - v8299)
  t310 = (v8224 * v8301)
  t311 = (v8309 + v8299)
  t312 = (v8332 - v7902)
  t313 = (v8334 - v7956)
  t314 = (v8368 + v8366)
  t315 = (v8136 + v4173)
  t316 = (v8402 + v8394)
  t317 = (v8445 + v8437)
  t318 = (v7950 + v3806)
  t319 = (v8459 + v7991)
  t320 = (v8467 + v8024)
  t321 = (v8499 + v6913)
  t322 = (v8515 + v8507)
  t323 = extract<63:56>(v2048)
  t324 = extract<55:48>(v2048)
  t325 = extract<47:40>(v2048)
  t326 = extract<39:32>(v2048)
  t327 = extract<31:24>(v2048)
  t328 = extract<23:16>(v2048)
  t329 = extract<15:8>(v2048)
  t330 = extract<63:56>(v2050)
  t331 = extract<55:48>(v2050)
  t332 = extract<47:40>(v2050)
  t333 = extract<39:32>(v2050)
  t334 = extract<31:24>(v2050)
  t335 = extract<23:16>(v2050)
  t336 = extract<15:8>(v2050)
  t337 = extract<63:56>(v2054)
  t338 = extract<55:48>(v2054)
  t339 = extract<47:40>(v2054)
  t340 = extract<39:32>(v2054)
  t341 = extract<31:24>(v2054)
  t342 = extract<23:16>(v2054)
  t343 = extract<15:8>(v2054)
  t344 = extract<63:56>(v2058)
  t345 = extract<55:48>(v2058)
  t346 = extract<47:40>(v2058)
  t347 = extract<39:32>(v2058)
  t348 = extract<31:24>(v2058)
  t349 = extract<23:16>(v2058)
  t350 = extract<15:8>(v2058)
  t351 = extract<63:56>(v2056)
  t352 = extract<55:48>(v2056)
  t353 = extract<47:40>(v2056)
  t354 = extract<39:32>(v2056)
  t355 = extract<31:24>(v2056)
  t356 = extract<23:16>(v2056)
  t357 = extract<15:8>(v2056)
  t358 = extract<63:56>(v2051)
  t359 = extract<55:48>(v2051)
  t360 = extract<47:40>(v2051)
  t361 = extract<39:32>(v2051)
  t362 = extract<31:24>(v2051)
  t363 = extract<23:16>(v2051)
  t364 = extract<15:8>(v2051)
  t365 = extract<63:56>(v2053)
  t366 = extract<55:48>(v2053)
  t367 = extract<47:40>(v2053)
  t368 = extract<39:32>(v2053)
  t369 = extract<31:24>(v2053)
  t370 = extract<23:16>(v2053)
  t371 = extract<15:8>(v2053)
  t372 = extract<63:56>(v2055)
  t373 = extract<55:48>(v2055)
  t374 = extract<47:40>(v2055)
  t375 = extract<39:32>(v2055)
  t376 = extract<31:24>(v2055)
  t377 = extract<23:16>(v2055)
  t378 = extract<15:8>(v2055)
  t379 = extract<63:56>(v2057)
  t380 = extract<55:48>(v2057)
  t381 = extract<47:40>(v2057)
  t382 = extract<39:32>(v2057)
  t383 = extract<31:24>(v2057)
  t384 = extract<23:16>(v2057)
  t385 = extract<15:8>(v2057)
  t386 = extract<63:56>(v2403)
  t387 = extract<55:48>(v2403)
  t388 = extract<47:40>(v2403)
  t389 = extract<39:32>(v2403)
  t390 = extract<31:24>(v2403)
  t391 = extract<23:16>(v2403)
  t392 = extract<15:8>(v2403)
  t393 = extract<63:56>(v2059)
  t394 = extract<55:48>(v2059)
  t395 = extract<47:40>(v2059)
  t396 = extract<39:32>(v2059)
  t397 = extract<31:24>(v2059)
  t398 = extract<23:16>(v2059)
  t399 = extract<15:8>(v2059)
  t400 = extract<63:56>(v2049)
  t401 = extract<55:48>(v2049)
  t402 = extract<47:40>(v2049)
  t403 = extract<39:32>(v2049)
  t404 = extract<31:24>(v2049)
  t405 = extract<23:16>(v2049)
  t406 = extract<15:8>(v2049)
  t407 = extract<63:56>(v3759)
  t408 = extract<55:48>(v3759)
  t409 = extract<47:40>(v3759)
  t410 = extract<39:32>(v3759)
  t411 = extract<31:24>(v3759)
  t412 = extract<23:16>(v3759)
  t413 = extract<15:8>(v3759)
  t414 = extract<63:56>(v3831)
  t415 = extract<55:48>(v3831)
  t416 = extract<47:40>(v3831)
  t417 = extract<39:32>(v3831)
  t418 = extract<31:24>(v3831)
  t419 = extract<23:16>(v3831)
  t420 = extract<15:8>(v3831)
  t421 = extract<63:56>(v3846)
  t422 = extract<55:48>(v3846)
  t423 = extract<47:40>(v3846)
  t424 = extract<39:32>(v3846)
  t425 = extract<31:24>(v3846)
  t426 = extract<23:16>(v3846)
  t427 = extract<15:8>(v3846)
  t428 = extract<63:56>(v3899)
  t429 = extract<55:48>(v3899)
  t430 = extract<47:40>(v3899)
  t431 = extract<39:32>(v3899)
  t432 = extract<31:24>(v3899)
  t433 = extract<23:16>(v3899)
  t434 = extract<15:8>(v3899)
  t435 = (v3873 - 0x1)
  t436 = (0xffffffff + zext<?>(v3919))
  t437 = (v3925 - extract<31:0>(v3899))
  t438 = (v3943 - v3873)
  t439 = (v3934 + zext<?>(v3952))
  t440 = (v4083 - v4092)
  t441 = extract<63:56>(v3974)
  t442 = extract<55:48>(v3974)
  t443 = extract<47:40>(v3974)
  t444 = extract<39:32>(v3974)
  t445 = extract<31:24>(v3974)
  t446 = extract<23:16>(v3974)
  t447 = extract<15:8>(v3974)
  t448 = extract<63:56>(v4186)
  t449 = extract<55:48>(v4186)
  t450 = extract<47:40>(v4186)
  t451 = extract<39:32>(v4186)
  t452 = extract<31:24>(v4186)
  t453 = extract<23:16>(v4186)
  t454 = extract<15:8>(v4186)
  t455 = extract<63:56>(v4212)
  t456 = extract<55:48>(v4212)
  t457 = extract<47:40>(v4212)
  t458 = extract<39:32>(v4212)
  t459 = extract<31:24>(v4212)
  t460 = extract<23:16>(v4212)
  t461 = extract<15:8>(v4212)
  t462 = extract<63:56>(v4225)
  t463 = extract<55:48>(v4225)
  t464 = extract<47:40>(v4225)
  t465 = extract<39:32>(v4225)
  t466 = extract<31:24>(v4225)
  t467 = extract<23:16>(v4225)
  t468 = extract<15:8>(v4225)
  t469 = extract<63:56>(v4238)
  t470 = extract<55:48>(v4238)
  t471 = extract<47:40>(v4238)
  t472 = extract<39:32>(v4238)
  t473 = extract<31:24>(v4238)
  t474 = extract<23:16>(v4238)
  t475 = extract<15:8>(v4238)
  t476 = extract<63:56>(v4090)
  t477 = extract<55:48>(v4090)
  t478 = extract<47:40>(v4090)
  t479 = extract<39:32>(v4090)
  t480 = extract<31:24>(v4090)
  t481 = extract<23:16>(v4090)
  t482 = extract<15:8>(v4090)
  t483 = (v4290 - v4297)
  t484 = (extract<31:0>(v4314) & extract<31:0>(v4109))
  t485 = extract<31:24>(v4356)
  t486 = extract<23:16>(v4356)
  t487 = extract<15:8>(v4356)
  t488 = (v4384 - v4391)
  t489 = extract<31:0>(v4408)
  t490 = ((v4406 == 1) ? 0x1 : 0x0)
  t491 = (v4356 & v4410)
  t492 = extract<31:0>(v4480)
  t493 = (v4482 & 0xfffff)
  t494 = (v4485 + v4485)
  t495 = (v4526 - v4515)
  t496 = zext<?>(v4544)
  t497 = (0xfffff & extract<31:0>(v3899))
  t498 = extract<31:0>(v4567)
  t499 = (v4574 & 0x1)
  t500 = extract<31:0>((v4578 + (v4560 * 0x2)))
  t501 = (extract<31:0>(v4567) & 0x1e00000)
  t502 = (v4588 | v4585)
  t503 = (v4515 - v4494)
  t504 = (v4596 + zext<?>(v4606))
  t505 = extract<31:0>((v4551 + v4615))
  t506 = (v4676 - v4526)
  t507 = ((v4614 + v4550) + zext<?>(v4685))
  t508 = (v5087 - v5094)
  t509 = (extract<31:0>(v5113) & extract<31:0>(v5034))
  t510 = extract<63:56>(v5156)
  t511 = extract<55:48>(v5156)
  t512 = extract<47:40>(v5156)
  t513 = extract<39:32>(v5156)
  t514 = extract<31:24>(v5155)
  t515 = extract<23:16>(v5155)
  t516 = extract<15:8>(v5155)
  t517 = extract<63:56>(v5185)
  t518 = extract<55:48>(v5185)
  t519 = extract<47:40>(v5185)
  t520 = extract<39:32>(v5185)
  t521 = extract<31:24>(v5185)
  t522 = extract<23:16>(v5185)
  t523 = extract<15:8>(v5185)
  t524 = (extract<31:0>(v5551) & 0x1)
  t525 = extract<63:56>(v5554)
  t526 = extract<55:48>(v5554)
  t527 = extract<47:40>(v5554)
  t528 = extract<39:32>(v5554)
  t529 = extract<31:24>(v5553)
  t530 = extract<23:16>(v5553)
  t531 = extract<15:8>(v5553)
  t532 = extract<63:56>(v5623)
  t533 = extract<55:48>(v5623)
  t534 = extract<47:40>(v5623)
  t535 = extract<39:32>(v5623)
  t536 = extract<31:24>(v5623)
  t537 = extract<23:16>(v5623)
  t538 = extract<15:8>(v5623)
  t539 = extract<63:56>(v5534)
  t540 = extract<55:48>(v5534)
  t541 = extract<47:40>(v5534)
  t542 = extract<39:32>(v5534)
  t543 = extract<31:24>(v5534)
  t544 = extract<23:16>(v5534)
  t545 = extract<15:8>(v5534)
  t546 = extract<63:56>(v5680)
  t547 = extract<55:48>(v5680)
  t548 = extract<47:40>(v5680)
  t549 = extract<39:32>(v5680)
  t550 = extract<31:24>(v5680)
  t551 = extract<23:16>(v5680)
  t552 = extract<15:8>(v5680)
  t553 = extract<63:56>(v5706)
  t554 = extract<55:48>(v5706)
  t555 = extract<47:40>(v5706)
  t556 = extract<39:32>(v5706)
  t557 = extract<31:24>(v5706)
  t558 = extract<23:16>(v5706)
  t559 = extract<15:8>(v5706)
  t560 = extract<63:56>(v6795)
  t561 = extract<55:48>(v6795)
  t562 = extract<47:40>(v6795)
  t563 = extract<39:32>(v6795)
  t564 = extract<31:24>(v6795)
  t565 = extract<23:16>(v6795)
  t566 = extract<15:8>(v6795)
  t567 = extract<63:56>(v6913)
  t568 = extract<55:48>(v6913)
  t569 = extract<47:40>(v6913)
  t570 = extract<39:32>(v6913)
  t571 = extract<31:24>(v6913)
  t572 = extract<23:16>(v6913)
  t573 = extract<15:8>(v6913)
  t574 = (v7090 - v7064)
  t575 = (extract<31:0>(v3899) + zext<?>(v7170))
  t576 = extract<63:56>(v6921)
  t577 = extract<55:48>(v6921)
  t578 = extract<47:40>(v6921)
  t579 = extract<39:32>(v6921)
  t580 = extract<31:24>(v6921)
  t581 = extract<23:16>(v6921)
  t582 = extract<15:8>(v6921)
  t583 = extract<63:56>(v7255)
  t584 = extract<55:48>(v7255)
  t585 = extract<47:40>(v7255)
  t586 = extract<39:32>(v7255)
  t587 = extract<31:24>(v7255)
  t588 = extract<23:16>(v7255)
  t589 = extract<15:8>(v7255)
  t590 = extract<63:56>(v7126)
  t591 = extract<55:48>(v7126)
  t592 = extract<47:40>(v7126)
  t593 = extract<39:32>(v7126)
  t594 = extract<63:56>(v7467)
  t595 = extract<55:48>(v7467)
  t596 = extract<47:40>(v7467)
  t597 = extract<39:32>(v7467)
  t598 = extract<31:24>(v7467)
  t599 = extract<23:16>(v7467)
  t600 = extract<15:8>(v7467)
  t601 = extract<63:56>(v7634)
  t602 = extract<55:48>(v7634)
  t603 = extract<47:40>(v7634)
  t604 = extract<39:32>(v7634)
  t605 = extract<31:24>(v7634)
  t606 = extract<23:16>(v7634)
  t607 = extract<15:8>(v7634)
  t608 = extract<63:56>(v7665)
  t609 = extract<55:48>(v7665)
  t610 = extract<47:40>(v7665)
  t611 = extract<39:32>(v7665)
  t612 = extract<31:24>(v7665)
  t613 = extract<23:16>(v7665)
  t614 = extract<15:8>(v7665)
  t615 = extract<63:56>(v7956)
  t616 = extract<55:48>(v7956)
  t617 = extract<47:40>(v7956)
  t618 = extract<39:32>(v7956)
  t619 = extract<31:24>(v7956)
  t620 = extract<23:16>(v7956)
  t621 = extract<15:8>(v7956)
  t622 = extract<63:56>(v7991)
  t623 = extract<55:48>(v7991)
  t624 = extract<47:40>(v7991)
  t625 = extract<39:32>(v7991)
  t626 = extract<31:24>(v7991)
  t627 = extract<23:16>(v7991)
  t628 = extract<15:8>(v7991)
  t629 = extract<63:56>(v8276)
  t630 = extract<55:48>(v8276)
  t631 = extract<47:40>(v8276)
  t632 = extract<39:32>(v8276)
  t633 = extract<31:24>(v8276)
  t634 = extract<23:16>(v8276)
  t635 = extract<15:8>(v8276)
  t636 = extract<63:56>(v8313)
  t637 = extract<55:48>(v8313)
  t638 = extract<47:40>(v8313)
  t639 = extract<39:32>(v8313)
  t640 = extract<31:24>(v8313)
  t641 = extract<23:16>(v8313)
  t642 = extract<15:8>(v8313)
  t643 = extract<63:56>(v8418)
  t644 = extract<55:48>(v8418)
  t645 = extract<47:40>(v8418)
  t646 = extract<39:32>(v8418)
  t647 = extract<31:24>(v8418)
  t648 = extract<23:16>(v8418)
  t649 = extract<15:8>(v8418)
  t650 = extract<7:0>(v8585)
  t651 = (0x2 * extract<7:0>(v8585))
  t652 = (0x3 * extract<7:0>(v8585))
  t653 = (0x4 * extract<7:0>(v8585))
  t654 = (0x5 * extract<7:0>(v8585))
  t655 = (0x6 * extract<7:0>(v8585))
  t656 = (0x7 * extract<7:0>(v8585))
  t657 = (0x8 * extract<7:0>(v8585))
  t658 = (0x9 * extract<7:0>(v8585))
  t659 = (0xa * extract<7:0>(v8585))
  t660 = (0xb * extract<7:0>(v8585))
  t661 = (0xc * extract<7:0>(v8585))
  t662 = (0xd * extract<7:0>(v8585))
  t663 = (0xe * extract<7:0>(v8585))
  t664 = (0xf * extract<7:0>(v8585))
  t665 = (0x10 * extract<7:0>(v8585))
  t666 = (0x11 * extract<7:0>(v8585))
  t667 = (0x12 * extract<7:0>(v8585))
  t668 = (0x13 * extract<7:0>(v8585))
  t669 = (0x14 * extract<7:0>(v8585))
  t670 = (0x15 * extract<7:0>(v8585))
  t671 = (0x16 * extract<7:0>(v8585))
  t672 = (0x17 * extract<7:0>(v8585))
  t673 = (0x18 * extract<7:0>(v8585))
  t674 = (0x19 * extract<7:0>(v8585))
  t675 = (0x1a * extract<7:0>(v8585))
  t676 = (0x1b * extract<7:0>(v8585))
  t677 = (0x1c * extract<7:0>(v8585))
  t678 = (0x1d * extract<7:0>(v8585))
  t679 = (0x1e * extract<7:0>(v8585))
  t680 = (0x1f * extract<7:0>(v8585))
  t681 = (0x20 * extract<7:0>(v8585))
  t682 = (0x21 * extract<7:0>(v8585))
  t683 = (0x22 * extract<7:0>(v8585))
  t684 = (0x23 * extract<7:0>(v8585))
  t685 = (0x24 * extract<7:0>(v8585))
  t686 = (0x25 * extract<7:0>(v8585))
  t687 = (0x26 * extract<7:0>(v8585))
  t688 = (0x27 * extract<7:0>(v8585))
  t689 = (0x28 * extract<7:0>(v8585))
  t690 = (0x29 * extract<7:0>(v8585))
  t691 = (0x2a * extract<7:0>(v8585))
  t692 = (0x2b * extract<7:0>(v8585))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141670bbf: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1414225a7: mov rbp, rsp
    rbp = v2770;

    // 0x1414225b1: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x1414225b9: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x1414225da: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x141422646: add rcx, rax
    rcx = v2816;

    // 0x141422657: mov rsi, r8
    rsi = v2792;

    // 0x14142265a: mov rcx, r8
    rcx = v2792;

    // 0x141422660: and rax, rdi
    rax = t1;

    // 0x141422666: mov rcx, r8
    rcx = v2792;

    // 0x141422671: shr rdi, 0x25
    rdi = t2;

    // 0x141422679: add rcx, rdi
    rcx = v2995;

    // 0x14142267c: mov rdi, rcx
    rdi = v2999;

    // 0x141422687: add rcx, rax
    rcx = v2970;

    // 0x1414226b4: mov r10, rcx
    r10 = v3023;

    // 0x1414226bb: mov rdx, rcx
    rdx = v3023;

    // 0x1414226f1: mov r8, r12
    r8 = v2673;

    // 0x141422704: mov r15, rcx
    r15 = v3023;

    // 0x141422771: mov r10, rcx
    r10 = v3402;

    // 0x141422774: mov rbx, rsi
    rbx = v2952;

    // 0x14142278b: mov rdx, rcx
    rdx = v3424;

    // 0x14142278e: mov rsi, rcx
    rsi = v3424;

    // 0x141422791: xor rdx, rax
    rdx = v3426;

    // 0x141422798: mov rcx, rdx
    rcx = v3439;

    // 0x14142279f: mov rdi, rdx
    rdi = v3439;

    // 0x1414227c1: mov rdx, rsi
    rdx = v3430;

    // 0x1414227c4: xor rdx, rax
    rdx = v3497;

    // 0x1414227cb: mov rcx, rdx
    rcx = v3508;

    // 0x1414227d2: mov r9, rdx
    r9 = v3508;

    // 0x1414227fd: mov r9, rsi
    r9 = v3430;

    // 0x141422804: xor r9, rax
    r9 = v3564;

    // 0x14142280b: mov rcx, r9
    rcx = v3586;

    // 0x141422812: mov r10, r9
    r10 = v3586;

    // 0x141422835: or rcx, rdx
    rcx = v3557;

    // 0x141422845: mov r9, rsi
    r9 = v3430;

    // 0x141422848: xor r9, rdx
    r9 = v3658;

    // 0x14142284f: mov rcx, r9
    rcx = v3669;

    // 0x141422856: mov r10, r9
    r10 = v3669;

    // 0x141422881: mov rdx, rcx
    rdx = v3730;

    // 0x141422896: mov r13, qword ptr [r8 + 0xf8]
    r13 = v2053;

    // 0x1414228a4: sub rcx, r13
    rcx = t3;

    // 0x1414228ab: sub rcx, r10
    rcx = t4;

    // 0x1414228b8: add r11, rcx
    r11 = t5;

    // 0x1414228c5: imul rax, rdx
    rax = v3800;

    // 0x1414228e5: mov rax, qword ptr [r8 + 8]
    rax = v2048;

    // 0x1414228fa: imul r9, rax
    r9 = t6;

    // 0x141422902: mov rcx, r9
    rcx = v3846;

    // 0x141422905: neg rcx
    rcx = t7;

    // 0x141422912: and rcx, rbx
    rcx = t8;

    // 0x141422915: mov rdx, rsi
    rdx = v3827;

    // 0x141422918: sub rdx, r9
    rdx = t9;

    // 0x14142291f: mov rax, r9
    rax = v3846;

    // 0x141422922: shr rax, 0x28
    rax = t10;

    // 0x14142292e: adc esi, -1
    rsi = t11;

    // 0x141422931: sub esi, eax
    rsi = t12;

    // 0x141422933: and rdx, rbx
    rdx = t13;

    // 0x141422939: adc esi, 0
    rsi = t14;

    // 0x14142293c: shl rsi, 0x28
    rsi = t15;

    // 0x141422940: or rsi, rdx
    rsi = t16;

    // 0x14142294d: mov r9, rsi
    r9 = v3974;

    // 0x141422950: xor r9, rdx
    r9 = t17;

    // 0x141422953: imul r9, rdx
    r9 = t18;

    // 0x141422957: mov rcx, r9
    rcx = v3992;

    // 0x14142295a: shr rcx, 0x3c
    rcx = t19;

    // 0x14142295e: mov rax, r9
    rax = v3992;

    // 0x141422961: shr rax, 0x20
    rax = t20;

    // 0x141422965: shr rax, cl
    rax = t21;

    // 0x141422968: xor rax, r9
    rax = t22;

    // 0x141422975: mov r14, rsi
    r14 = v3974;

    // 0x141422978: xor r14, r9
    r14 = t23;

    // 0x14142297b: imul r14, r9
    r14 = t24;

    // 0x14142297f: mov rcx, r14
    rcx = v4039;

    // 0x141422982: shr rcx, 0x3c
    rcx = t25;

    // 0x141422986: mov r15, r14
    r15 = v4039;

    // 0x141422989: shr r15, 0x20
    r15 = t26;

    // 0x14142298d: shr r15, cl
    r15 = t27;

    // 0x141422990: imul rax, rdx
    rax = t28;

    // 0x141422994: xor r15, r14
    r15 = t29;

    // 0x141422997: imul r15, r9
    r15 = t30;

    // 0x14142299b: xor r15, rax
    r15 = t31;

    // 0x14142299e: mov rbx, rax
    rbx = v4068;

    // 0x1414229b1: sete r9b
    r9 = t32;

    // 0x1414229bf: mov r15, rsi
    r15 = v3974;

    // 0x1414229c6: xor r15, r14
    r15 = t33;

    // 0x1414229c9: imul r15, r14
    r15 = t34;

    // 0x1414229cd: mov rcx, r15
    rcx = v4133;

    // 0x1414229d0: shr rcx, 0x3c
    rcx = t35;

    // 0x1414229d4: mov r12, r15
    r12 = v4133;

    // 0x1414229d7: shr r12, 0x20
    r12 = t36;

    // 0x1414229db: shr r12, cl
    r12 = t37;

    // 0x1414229e2: mov rax, qword ptr [r8]
    rax = v2710;

    // 0x1414229ec: mov rax, qword ptr [r8 + 0x30]
    rax = v2050;

    // 0x1414229ff: mov rax, qword ptr [r8 + 0x88]
    rax = v2058;

    // 0x141422a0a: mov rax, qword ptr [r8 + 0x120]
    rax = v2057;

    // 0x141422a18: mov rax, qword ptr [r8 + 0x170]
    rax = v2049;

    // 0x141422a30: mov rax, qword ptr [rbp - 0x80]
    rax = v3468;

    // 0x141422a34: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2931;

    // 0x141422a3c: xor r12, r15
    r12 = t38;

    // 0x141422a3f: imul r12, r14
    r12 = t39;

    // 0x141422a47: xor r12, rbx
    r12 = t40;

    // 0x141422a59: sete al
    rax = t41;

    // 0x141422a66: mov r14, rsi
    r14 = v3974;

    // 0x141422a69: xor r14, r8
    r14 = t42;

    // 0x141422a6c: imul r14, r8
    r14 = t43;

    // 0x141422a70: mov rcx, r14
    rcx = v4327;

    // 0x141422a73: shr rcx, 0x3c
    rcx = t44;

    // 0x141422a77: mov r15, r14
    r15 = v4327;

    // 0x141422a7a: shr r15, 0x20
    r15 = t45;

    // 0x141422a7e: shr r15, cl
    r15 = t46;

    // 0x141422a81: and eax, r9d
    rax = t47;

    // 0x141422a84: mov edx, eax
    rdx = t47;

    // 0x141422a89: xor r15, r14
    r15 = t48;

    // 0x141422a8c: imul r15, r8
    r15 = t49;

    // 0x141422a90: xor r15, rbx
    r15 = t50;

    // 0x141422aa2: sete al
    rax = t51;

    // 0x141422aa5: mov esi, eax
    rsi = t52;

    // 0x141422ab1: sub r13, rax
    r13 = t53;

    // 0x141422ab4: add r13, r10
    r13 = t54;

    // 0x141422ac1: add r8, r13
    r8 = t55;

    // 0x141422ac4: and edx, esi
    rdx = t56;

    // 0x141422ac6: imul r11, rdx
    r11 = t57;

    // 0x141422aca: add r8, r11
    r8 = t58;

    // 0x141422acd: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v2863;

    // 0x141422adc: mov rsi, rax
    rsi = v4420;

    // 0x141422ae5: mov rax, qword ptr [rbp - 0x20]
    rax = v3846;

    // 0x141422ae9: mov r15d, eax
    r15 = t59;

    // 0x141422aec: and r15d, r12d
    r15 = t60;

    // 0x141422aef: add r15d, r15d
    r15 = t61;

    // 0x141422af2: mov r8, rax
    r8 = v4480;

    // 0x141422af5: and r8, 0xfffffffffff00000
    r8 = t62;

    // 0x141422afc: lea r10, [r15 + r8*2]
    r10 = t63;

    // 0x141422b0a: and r13, r10
    r13 = t64;

    // 0x141422b0d: lea r11, [r10 + r9]
    r11 = v4511;

    // 0x141422b1b: and r11, rcx
    r11 = t65;

    // 0x141422b1e: mov r14, r9
    r14 = v4474;

    // 0x141422b28: adc r14d, 0
    r14 = t66;

    // 0x141422b2c: and r12d, dword ptr [rbp - 0x70]
    r12 = t67;

    // 0x141422b30: shr rax, 0x27
    rax = t68;

    // 0x141422b34: mov r8d, eax
    r8 = t69;

    // 0x141422b37: and r8d, 1
    r8 = t70;

    // 0x141422b3b: lea r8d, [r8 + r12*2]
    r8 = t71;

    // 0x141422b3f: and eax, 0x1e00000
    rax = t72;

    // 0x141422b44: or eax, r8d
    rax = t73;

    // 0x141422b4a: lea r8, [r9 + r10 + 2]
    r8 = t74;

    // 0x141422b4f: adc eax, 0
    rax = t75;

    // 0x141422b52: lea r9d, [r14 + rax]
    r9 = t76;

    // 0x141422b56: shl r9, 0x28
    r9 = t77;

    // 0x141422b5a: or r9, r11
    r9 = t78;

    // 0x141422b64: mov r10, r12
    r10 = v4640;

    // 0x141422b67: sub r10, r9
    r10 = t79;

    // 0x141422b6a: sub r9, rsi
    r9 = t80;

    // 0x141422b6d: imul r10, rdx
    r10 = t81;

    // 0x141422b71: add r10, r9
    r10 = t82;

    // 0x141422b78: and r8, rcx
    r8 = t83;

    // 0x141422b7e: adc eax, r14d
    rax = t84;

    // 0x141422b81: shl rax, 0x28
    rax = t85;

    // 0x141422b85: or rax, r8
    rax = t86;

    // 0x141422b88: sub r12, rax
    r12 = t87;

    // 0x141422b8b: imul r12, rdx
    r12 = t88;

    // 0x141422b99: mov r9, qword ptr [rbp - 0x30]
    r9 = v3430;

    // 0x141422b9d: xor r9, r8
    r9 = v4726;

    // 0x141422ba4: mov rcx, r9
    rcx = v4737;

    // 0x141422bab: mov r11, r9
    r11 = v4737;

    // 0x141422bb5: sub rax, rsi
    rax = t89;

    // 0x141422bb8: add r12, rax
    r12 = t90;

    // 0x141422bcc: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4212;

    // 0x141422bd0: mov r9, rdx
    r9 = v4795;

    // 0x141422bd3: xor r9, rax
    r9 = t91;

    // 0x141422bd6: imul r9, rax
    r9 = t92;

    // 0x141422bda: mov rcx, r9
    rcx = v4806;

    // 0x141422bdd: shr rcx, 0x3c
    rcx = t93;

    // 0x141422be1: mov r8, r9
    r8 = v4806;

    // 0x141422be4: shr r8, 0x20
    r8 = t94;

    // 0x141422be8: shr r8, cl
    r8 = t95;

    // 0x141422bee: mov rsi, r11
    rsi = v4835;

    // 0x141422bf8: xor r8, r9
    r8 = t96;

    // 0x141422bfb: imul r8, rax
    r8 = t97;

    // 0x141422c09: mov r9, rdx
    r9 = v4795;

    // 0x141422c0c: xor r9, rax
    r9 = t98;

    // 0x141422c0f: imul r9, rax
    r9 = t99;

    // 0x141422c13: mov rcx, r9
    rcx = v4877;

    // 0x141422c16: shr rcx, 0x3c
    rcx = t100;

    // 0x141422c1a: mov rdi, r9
    rdi = v4877;

    // 0x141422c1d: shr rdi, 0x20
    rdi = t101;

    // 0x141422c21: shr rdi, cl
    rdi = t102;

    // 0x141422c24: xor rdi, r9
    rdi = t103;

    // 0x141422c27: imul rdi, rax
    rdi = t104;

    // 0x141422c2b: xor r8, rdi
    r8 = t105;

    // 0x141422c38: xor r11, r8
    r11 = t106;

    // 0x141422c45: mov r8, rdx
    r8 = v4795;

    // 0x141422c48: xor r8, rax
    r8 = t107;

    // 0x141422c4b: imul r8, rax
    r8 = t108;

    // 0x141422c4f: mov rcx, r8
    rcx = v4944;

    // 0x141422c52: shr rcx, 0x3c
    rcx = t109;

    // 0x141422c56: mov r9, r8
    r9 = v4944;

    // 0x141422c59: shr r9, 0x20
    r9 = t110;

    // 0x141422c5d: shr r9, cl
    r9 = t111;

    // 0x141422c60: xor r9, r8
    r9 = t112;

    // 0x141422c63: imul r9, rax
    r9 = t113;

    // 0x141422c67: xor r9, rdi
    r9 = t114;

    // 0x141422c74: xor rax, r9
    rax = t115;

    // 0x141422c7b: mov r13, rbx
    r13 = v4468;

    // 0x141422c8b: imul r8, qword ptr [rbp - 0x28]
    r8 = v5008;

    // 0x141422c93: or rax, r11
    rax = t116;

    // 0x141422c96: sete r9b
    r9 = t117;

    // 0x141422ca4: mov r11, rdx
    r11 = v4795;

    // 0x141422ca7: xor r11, rax
    r11 = t118;

    // 0x141422caa: imul r11, rax
    r11 = t119;

    // 0x141422cae: mov rcx, r11
    rcx = v5047;

    // 0x141422cb1: shr rcx, 0x3c
    rcx = t120;

    // 0x141422cb5: mov r14, r11
    r14 = v5047;

    // 0x141422cb8: shr r14, 0x20
    r14 = t121;

    // 0x141422cbc: shr r14, cl
    r14 = t122;

    // 0x141422cbf: xor r14, r11
    r14 = t123;

    // 0x141422cc2: imul r14, rax
    r14 = t124;

    // 0x141422cc6: xor r14, rdi
    r14 = t125;

    // 0x141422cd8: sete cl
    rcx = t126;

    // 0x141422cdb: mov rbx, rcx
    rbx = v5111;

    // 0x141422ce8: mov r11, rdx
    r11 = v4795;

    // 0x141422ceb: xor r11, rax
    r11 = t127;

    // 0x141422cee: imul r11, rax
    r11 = t128;

    // 0x141422cf2: mov rcx, r11
    rcx = v5126;

    // 0x141422cf5: shr rcx, 0x3c
    rcx = t129;

    // 0x141422cf9: mov rsi, r11
    rsi = v5126;

    // 0x141422cfc: shr rsi, 0x20
    rsi = t130;

    // 0x141422d00: shr rsi, cl
    rsi = t131;

    // 0x141422d03: and ebx, r9d
    rbx = t132;

    // 0x141422d0d: xor rsi, r11
    rsi = t133;

    // 0x141422d10: imul rsi, rax
    rsi = t134;

    // 0x141422d14: xor rsi, rdi
    rsi = t135;

    // 0x141422d1e: mov rax, rsi
    rax = v5185;

    // 0x141422d21: sub rax, r8
    rax = t136;

    // 0x141422d2e: add r15, rax
    r15 = t137;

    // 0x141422d31: imul r15, rbx
    r15 = t138;

    // 0x141422d35: add r15, r8
    r15 = t139;

    // 0x141422d42: mov rsi, rdx
    rsi = v4795;

    // 0x141422d45: mov rax, rdx
    rax = v4795;

    // 0x141422d48: xor rax, r8
    rax = t140;

    // 0x141422d4b: imul rax, r8
    rax = t141;

    // 0x141422d4f: mov rcx, rax
    rcx = v5248;

    // 0x141422d52: shr rcx, 0x3c
    rcx = t142;

    // 0x141422d56: mov rdi, rax
    rdi = v5248;

    // 0x141422d59: shr rdi, 0x20
    rdi = t143;

    // 0x141422d5d: shr rdi, cl
    rdi = t144;

    // 0x141422d60: xor rdi, rax
    rdi = t145;

    // 0x141422d6d: mov r11, rdx
    r11 = v4795;

    // 0x141422d70: xor r11, rax
    r11 = t146;

    // 0x141422d73: imul r11, rax
    r11 = t147;

    // 0x141422d77: mov rcx, r11
    rcx = v5295;

    // 0x141422d7a: shr rcx, 0x3c
    rcx = t148;

    // 0x141422d7e: mov r9, r11
    r9 = v5295;

    // 0x141422d81: shr r9, 0x20
    r9 = t149;

    // 0x141422d85: shr r9, cl
    r9 = t150;

    // 0x141422d88: imul rdi, r8
    rdi = t151;

    // 0x141422d8c: xor r9, r11
    r9 = t152;

    // 0x141422d8f: imul r9, rax
    r9 = t153;

    // 0x141422d93: xor r9, rdi
    r9 = t154;

    // 0x141422da0: mov r8, rdx
    r8 = v4795;

    // 0x141422da3: xor r8, rax
    r8 = t155;

    // 0x141422da6: imul r8, rax
    r8 = t156;

    // 0x141422daa: mov rcx, r8
    rcx = v5357;

    // 0x141422dad: shr rcx, 0x3c
    rcx = t157;

    // 0x141422db1: mov r11, r8
    r11 = v5357;

    // 0x141422db4: shr r11, 0x20
    r11 = t158;

    // 0x141422db8: shr r11, cl
    r11 = t159;

    // 0x141422dc5: xor rcx, r9
    rcx = t160;

    // 0x141422dc8: xor r11, r8
    r11 = t161;

    // 0x141422dcb: imul r11, rax
    r11 = t162;

    // 0x141422dcf: xor r11, rdi
    r11 = t163;

    // 0x141422ddc: xor r8, r11
    r8 = t164;

    // 0x141422ddf: or r8, rcx
    r8 = t165;

    // 0x141422dec: mov r9, rdx
    r9 = v4795;

    // 0x141422def: xor r9, rax
    r9 = t166;

    // 0x141422df2: imul r9, rax
    r9 = t167;

    // 0x141422df6: mov rcx, r9
    rcx = v5440;

    // 0x141422df9: shr rcx, 0x3c
    rcx = t168;

    // 0x141422dfd: mov r11, r9
    r11 = v5440;

    // 0x141422e00: shr r11, 0x20
    r11 = t169;

    // 0x141422e04: shr r11, cl
    r11 = t170;

    // 0x141422e07: xor r11, r9
    r11 = t171;

    // 0x141422e0a: imul r11, rax
    r11 = t172;

    // 0x141422e0e: xor r11, rdi
    r11 = t173;

    // 0x141422e1b: xor rax, r11
    rax = t174;

    // 0x141422e1e: mov r9, qword ptr [rbp - 0x38]
    r9 = v2794;

    // 0x141422e3b: sub r11, r15
    r11 = t175;

    // 0x141422e3e: imul r11, rcx
    r11 = v5522;

    // 0x141422e42: mov rbx, r11
    rbx = v5530;

    // 0x141422e45: or rax, r8
    rax = t176;

    // 0x141422e5e: sete al
    rax = t177;

    // 0x141422e61: and eax, edx
    rax = t178;

    // 0x141422e63: mov rdx, rax
    rdx = v5554;

    // 0x141422e74: xor rsi, rax
    rsi = t179;

    // 0x141422e77: imul rsi, rax
    rsi = t180;

    // 0x141422e7b: mov rcx, rsi
    rcx = v5583;

    // 0x141422e7e: shr rcx, 0x3c
    rcx = t181;

    // 0x141422e82: mov r11, rsi
    r11 = v5583;

    // 0x141422e85: shr r11, 0x20
    r11 = t182;

    // 0x141422e89: shr r11, cl
    r11 = t183;

    // 0x141422e8c: xor r11, rsi
    r11 = t184;

    // 0x141422e8f: imul r11, rax
    r11 = t185;

    // 0x141422e93: xor r11, rdi
    r11 = t186;

    // 0x141422e9d: mov rax, r11
    rax = v5623;

    // 0x141422ea0: sub rax, r15
    rax = t187;

    // 0x141422eaa: sub rax, rbx
    rax = t188;

    // 0x141422eb7: add rsi, rax
    rsi = t189;

    // 0x141422eba: imul rsi, rdx
    rsi = t190;

    // 0x141422ecb: mov r12, r13
    r12 = v5004;

    // 0x141422ece: lea rax, [rbx + rsi]
    rax = t191;

    // 0x141422ed9: add rax, r15
    rax = t192;

    // 0x141422ee6: sub r13, rax
    r13 = t193;

    // 0x141422ef7: mov rdx, r10
    rdx = v5545;

    // 0x141422f12: mov rbx, rdx
    rbx = v5754;

    // 0x141422f28: setne sil
    rsi = t194;

    // 0x141422fb0: mov r8, rbx
    r8 = v6044;

    // 0x141422fb3: xor r8, rsi
    r8 = v6046;

    // 0x141422fba: mov rcx, r8
    rcx = v6057;

    // 0x141422fc1: mov rdi, r8
    rdi = v6057;

    // 0x141422fc8: shr rdi, cl
    rdi = v6072;

    // 0x141422fdc: mov r9, rbx
    r9 = v6044;

    // 0x141422fdf: xor r9, r8
    r9 = v6097;

    // 0x141422fe6: mov rcx, r9
    rcx = v6108;

    // 0x141422fed: mov rsi, r9
    rsi = v6108;

    // 0x14142300b: mov r9, rbx
    r9 = v6044;

    // 0x14142300e: xor r9, r8
    r9 = v6155;

    // 0x141423015: mov rcx, r9
    rcx = v6166;

    // 0x14142301c: mov r10, r9
    r10 = v6166;

    // 0x14142304a: or rdi, rcx
    rdi = v6197;

    // 0x14142305b: mov r9, rbx
    r9 = v6044;

    // 0x14142305e: xor r9, r8
    r9 = v6240;

    // 0x141423065: mov rcx, r9
    rcx = v6251;

    // 0x14142306c: mov r10, r9
    r10 = v6251;

    // 0x141423073: shr r10, cl
    r10 = v6266;

    // 0x1414230a1: mov r9, rbx
    r9 = v6044;

    // 0x1414230a4: xor r9, r8
    r9 = v6324;

    // 0x1414230ab: mov rcx, r9
    rcx = v6335;

    // 0x1414230b2: mov r10, r9
    r10 = v6335;

    // 0x1414230d8: add rax, r13
    rax = v5719;

    // 0x1414230db: mov rcx, r10
    rcx = v6395;

    // 0x1414230de: sub rcx, rax
    rcx = t195;

    // 0x1414230eb: add rdx, rcx
    rdx = t196;

    // 0x1414230f8: imul r10, qword ptr [rbp - 0x68]
    r10 = t197;

    // 0x141423107: mov r11, r10
    r11 = v6443;

    // 0x14142310a: xor r11, r8
    r11 = t198;

    // 0x14142310d: imul r11, r8
    r11 = t199;

    // 0x141423111: mov rcx, r11
    rcx = v6458;

    // 0x141423114: shr rcx, 0x3c
    rcx = t200;

    // 0x141423118: mov r9, r11
    r9 = v6458;

    // 0x14142311b: shr r9, 0x20
    r9 = t201;

    // 0x14142311f: shr r9, cl
    r9 = t202;

    // 0x14142312c: mov rdi, r10
    rdi = v6443;

    // 0x14142312f: xor rdi, rax
    rdi = t203;

    // 0x141423132: imul rdi, rax
    rdi = t204;

    // 0x141423136: mov rcx, rdi
    rcx = v6498;

    // 0x141423139: shr rcx, 0x3c
    rcx = t205;

    // 0x14142313d: mov rsi, rdi
    rsi = v6498;

    // 0x141423140: shr rsi, 0x20
    rsi = t206;

    // 0x141423144: shr rsi, cl
    rsi = t207;

    // 0x141423147: xor r9, r11
    r9 = t208;

    // 0x14142314a: imul r9, r8
    r9 = t209;

    // 0x14142314e: xor rsi, rdi
    rsi = t210;

    // 0x141423151: imul rsi, rax
    rsi = t211;

    // 0x141423155: xor r9, rsi
    r9 = t212;

    // 0x141423162: xor r8, r9
    r8 = t213;

    // 0x14142316f: mov rdi, r10
    rdi = v6443;

    // 0x141423172: xor rdi, rax
    rdi = t214;

    // 0x141423175: imul rdi, rax
    rdi = t215;

    // 0x141423179: mov rcx, rdi
    rcx = v6576;

    // 0x14142317c: shr rcx, 0x3c
    rcx = t216;

    // 0x141423180: mov r11, rdi
    r11 = v6576;

    // 0x141423183: shr r11, 0x20
    r11 = t217;

    // 0x141423187: shr r11, cl
    r11 = t218;

    // 0x14142318a: xor r11, rdi
    r11 = t219;

    // 0x14142318d: imul r11, rax
    r11 = t220;

    // 0x141423191: xor r11, rsi
    r11 = t221;

    // 0x14142319e: xor r9, r11
    r9 = t222;

    // 0x1414231ab: mov rdi, r10
    rdi = v6443;

    // 0x1414231ae: xor rdi, rax
    rdi = t223;

    // 0x1414231b1: imul rdi, rax
    rdi = t224;

    // 0x1414231b5: mov rcx, rdi
    rcx = v6643;

    // 0x1414231b8: shr rcx, 0x3c
    rcx = t225;

    // 0x1414231bc: mov r11, rdi
    r11 = v6643;

    // 0x1414231bf: shr r11, 0x20
    r11 = t226;

    // 0x1414231c3: shr r11, cl
    r11 = t227;

    // 0x1414231c6: or r9, r8
    r9 = t228;

    // 0x1414231c9: xor r11, rdi
    r11 = t229;

    // 0x1414231cc: imul r11, rax
    r11 = t230;

    // 0x1414231d0: xor r11, rsi
    r11 = t231;

    // 0x1414231dd: xor rax, r11
    rax = t232;

    // 0x1414231e4: or rax, r9
    rax = t233;

    // 0x1414231ec: setne al
    rax = t234;

    // 0x1414231f8: mov r8, rax
    r8 = v6735;

    // 0x141423205: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3974;

    // 0x141423209: xor rsi, rax
    rsi = t235;

    // 0x14142320c: imul rsi, rax
    rsi = t236;

    // 0x141423210: mov rcx, rsi
    rcx = v6755;

    // 0x141423213: shr rcx, 0x3c
    rcx = t237;

    // 0x141423217: mov rdi, rsi
    rdi = v6755;

    // 0x14142321a: shr rdi, 0x20
    rdi = t238;

    // 0x14142321e: shr rdi, cl
    rdi = t239;

    // 0x141423221: xor rdi, rsi
    rdi = t240;

    // 0x141423224: imul rdi, rax
    rdi = t241;

    // 0x141423228: xor rdi, qword ptr [rbp - 0x48]
    rdi = t242;

    // 0x141423230: mov rax, rdi
    rax = v6795;

    // 0x141423233: sub rax, r15
    rax = t243;

    // 0x141423236: sub rax, qword ptr [rbp - 0xa0]
    rax = t244;

    // 0x14142323d: sub rax, qword ptr [rbp - 0xb0]
    rax = t245;

    // 0x141423244: sub rax, r13
    rax = v6831;

    // 0x141423247: sub rax, rdx
    rax = v6839;

    // 0x141423254: add rcx, rax
    rcx = t246;

    // 0x141423257: add r15, qword ptr [rbp - 0x88]
    r15 = t247;

    // 0x14142325e: add r15, qword ptr [rbp - 0xa8]
    r15 = t248;

    // 0x141423265: add r15, r13
    r15 = v6873;

    // 0x141423268: add r15, rdx
    r15 = v6881;

    // 0x14142326f: mov r13, r8
    r13 = v6742;

    // 0x14142327c: add r15, rax
    r15 = t249;

    // 0x14142327f: add r15, rcx
    r15 = v6905;

    // 0x141423282: mov r14, r15
    r14 = v6913;

    // 0x141423293: mov rdx, rbx
    rdx = v6044;

    // 0x141423296: xor rdx, rax
    rdx = v6934;

    // 0x14142329d: mov rcx, rdx
    rcx = v6945;

    // 0x1414232a4: mov rsi, rdx
    rsi = v6945;

    // 0x1414232bf: xor rbx, rax
    rbx = v6985;

    // 0x1414232c6: mov rcx, rbx
    rcx = v6994;

    // 0x1414232cd: mov rdx, rbx
    rdx = v6994;

    // 0x1414232fb: mov rdx, rcx
    rdx = v7052;

    // 0x14142330b: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3846;

    // 0x14142330f: mov rax, rsi
    rax = v7071;

    // 0x141423312: add rsi, rcx
    rsi = t250;

    // 0x141423315: and rsi, rdi
    rsi = t251;

    // 0x141423318: mov r9, rsi
    r9 = v7083;

    // 0x14142331b: mov r15, qword ptr [rbp - 0x38]
    r15 = v2794;

    // 0x141423327: mov rdi, qword ptr [rbp - 0x100]
    rdi = v3831;

    // 0x14142332e: mov r8, qword ptr [rbp - 0xf0]
    r8 = v4199;

    // 0x141423335: sub rdi, r8
    rdi = t252;

    // 0x141423340: or r11, qword ptr [rbp - 0x18]
    r11 = v5554;

    // 0x141423344: imul rdi, r11
    rdi = t253;

    // 0x141423348: add rdi, r8
    rdi = t254;

    // 0x14142334b: sub rax, rdi
    rax = t255;

    // 0x14142334e: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v5737;

    // 0x141423355: mov rsi, rbx
    rsi = v7153;

    // 0x141423363: adc ecx, dword ptr [rbp - 0x70]
    rcx = t256;

    // 0x141423366: shl rcx, 0x28
    rcx = t257;

    // 0x14142336a: or rcx, r9
    rcx = t258;

    // 0x141423377: imul rdx, rcx
    rdx = t259;

    // 0x14142337b: add rdi, rsi
    rdi = v7137;

    // 0x14142337e: sub rax, rsi
    rax = v7145;

    // 0x141423381: sub rdx, rdi
    rdx = t260;

    // 0x141423384: mov r9, qword ptr [rbp - 0x98]
    r9 = v6366;

    // 0x14142338f: sub rax, rdx
    rax = v7213;

    // 0x141423392: add rdx, rdi
    rdx = v7205;

    // 0x141423399: add rdx, rax
    rdx = v7243;

    // 0x14142339c: mov r12, qword ptr [rbp - 0x60]
    r12 = v3190;

    // 0x1414233b3: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v5754;

    // 0x1414233e6: mov rdi, qword ptr [rbp - 0x68]
    rdi = v4186;

    // 0x1414233ea: add rdi, rcx
    rdi = v7320;

    // 0x1414233ed: add rax, rcx
    rax = v7312;

    // 0x1414233f0: add rdx, rcx
    rdx = v7312;

    // 0x1414233f3: add rcx, r10
    rcx = v6443;

    // 0x1414233fa: imul rdi, r11
    rdi = t261;

    // 0x1414233fe: sub rax, rdi
    rax = t262;

    // 0x141423401: sub rdx, rdi
    rdx = t262;

    // 0x141423404: sub rcx, rdi
    rcx = t263;

    // 0x141423407: add rdi, rsi
    rdi = t264;

    // 0x14142340a: mov r10, rbx
    r10 = v7153;

    // 0x141423411: sub rdx, rax
    rdx = v7377;

    // 0x141423414: sub rcx, rax
    rcx = v7385;

    // 0x141423417: add rdi, rax
    rdi = v7393;

    // 0x14142341e: mov r15, r9
    r15 = v7229;

    // 0x141423421: sub rcx, rdx
    rcx = v7415;

    // 0x141423424: add rdi, rdx
    rdi = v7423;

    // 0x141423431: add rax, rdi
    rax = t265;

    // 0x141423438: add rax, rcx
    rax = v7455;

    // 0x141423452: add rax, r8
    rax = v7107;

    // 0x141423464: mov rdx, qword ptr [rbp - 0x108]
    rdx = v2952;

    // 0x14142347d: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3468;

    // 0x141423484: mov rsi, rdx
    rsi = v7531;

    // 0x141423487: imul rsi, r11
    rsi = t266;

    // 0x14142348b: add rdi, rsi
    rdi = t267;

    // 0x14142348e: sub rax, rdi
    rax = t268;

    // 0x141423495: add rsi, rax
    rsi = v7541;

    // 0x141423498: sub rdx, rsi
    rdx = t269;

    // 0x14142349b: sub rcx, rdi
    rcx = t268;

    // 0x14142349e: lea rsi, [rdi + rax]
    rsi = v7545;

    // 0x1414234a2: sub rcx, rax
    rcx = v7581;

    // 0x1414234a9: add rsi, rdx
    rsi = v7589;

    // 0x1414234ac: sub rcx, rdx
    rcx = v7591;

    // 0x1414234b7: add rcx, rsi
    rcx = v7603;

    // 0x1414234cc: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3759;

    // 0x1414234d0: imul rax, rcx
    rax = t270;

    // 0x1414234d8: add rax, rcx
    rax = v7655;

    // 0x1414234ed: mov r8, qword ptr [rbp - 0x30]
    r8 = v3430;

    // 0x1414234f1: mov rsi, r8
    rsi = v7686;

    // 0x1414234f4: xor rsi, rax
    rsi = v7684;

    // 0x1414234fb: mov rcx, rsi
    rcx = v7697;

    // 0x141423502: mov rdx, rsi
    rdx = v7697;

    // 0x141423519: xor r8, rsi
    r8 = v7733;

    // 0x141423520: mov rcx, r8
    rcx = v7742;

    // 0x141423527: mov rdi, r8
    rdi = v7742;

    // 0x14142355a: mov rdx, qword ptr [rbp - 0x110]
    rdx = v4225;

    // 0x141423561: sub rcx, rdx
    rcx = t271;

    // 0x14142356e: add r9, rcx
    r9 = t272;

    // 0x141423571: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3730;

    // 0x141423575: imul r9, rcx
    r9 = v7820;

    // 0x141423579: add rdx, r9
    rdx = t273;

    // 0x14142357c: sub rax, rdx
    rax = t274;

    // 0x14142357f: mov r12, rdx
    r12 = v7834;

    // 0x14142358c: add rsi, rax
    rsi = t275;

    // 0x1414235a0: imul rax, rcx
    rax = v7864;

    // 0x1414235a4: mov r8, qword ptr [rbp - 0xe8]
    r8 = v5185;

    // 0x1414235ab: sub r8, rax
    r8 = t276;

    // 0x1414235b8: add r13, r8
    r13 = t277;

    // 0x1414235bb: mov r8, qword ptr [rbp - 0xe0]
    r8 = v5156;

    // 0x1414235c2: imul r13, r8
    r13 = t278;

    // 0x1414235c6: add r13, rax
    r13 = t279;

    // 0x1414235c9: mov rax, qword ptr [rbp - 0xb8]
    rax = v5623;

    // 0x1414235d0: sub rax, r13
    rax = t280;

    // 0x1414235dd: add rdx, rax
    rdx = t281;

    // 0x1414235ea: imul r14, rcx
    r14 = v7930;

    // 0x1414235ee: imul rsi, r8
    rsi = t282;

    // 0x1414235ff: imul rbx, r8
    rbx = t283;

    // 0x141423603: mov rax, qword ptr [rbp - 0x18]
    rax = v5554;

    // 0x141423607: imul rdx, rax
    rdx = t284;

    // 0x14142360f: sub r14, rbx
    r14 = t285;

    // 0x14142361c: add rdi, r14
    rdi = t286;

    // 0x14142361f: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v5502;

    // 0x141423626: imul rdi, rcx
    rdi = v7981;

    // 0x14142362e: sub r14, rdi
    r14 = t287;

    // 0x14142363b: add r11, r14
    r11 = t288;

    // 0x14142363e: imul r11, rax
    r11 = t289;

    // 0x141423642: or rax, rcx
    rax = t290;

    // 0x141423653: sub rcx, r12
    rcx = t291;

    // 0x141423656: lea r8, [r12 + rsi]
    r8 = t292;

    // 0x14142365a: add r9, rsi
    r9 = t293;

    // 0x14142365d: sub rcx, rsi
    rcx = t294;

    // 0x141423660: neg r9
    r9 = t295;

    // 0x141423663: imul rax, r9
    rax = t296;

    // 0x141423667: sub rcx, rax
    rcx = t297;

    // 0x141423674: add rsi, rcx
    rsi = t298;

    // 0x141423677: add r8, rax
    r8 = t299;

    // 0x14142367a: sub r9, rax
    r9 = t300;

    // 0x141423681: add r8, rsi
    r8 = v8100;

    // 0x141423684: sub r9, rsi
    r9 = v8108;

    // 0x141423687: lea r12, [rdx + r13]
    r12 = t301;

    // 0x141423695: sub rax, r12
    rax = t302;

    // 0x141423698: mov rdi, r10
    rdi = v7401;

    // 0x14142369f: mov r10, qword ptr [rbp - 0x40]
    r10 = v6395;

    // 0x1414236a3: sub r10, r12
    r10 = t303;

    // 0x1414236a6: sub r10, rax
    r10 = v8156;

    // 0x1414236b3: add rcx, r10
    rcx = t304;

    // 0x1414236b6: mov rsi, qword ptr [rbp - 0x20]
    rsi = v7126;

    // 0x1414236ba: or rsi, rdi
    rsi = v8182;

    // 0x1414236bd: mov r10, rdi
    r10 = v8148;

    // 0x1414236c0: sub r14, r11
    r14 = t305;

    // 0x1414236cd: add rdi, r14
    rdi = t306;

    // 0x1414236d4: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6901;

    // 0x1414236d8: or rsi, rdx
    rsi = v8184;

    // 0x1414236db: or rsi, r15
    rsi = v8217;

    // 0x1414236e2: sub r14, rdi
    r14 = v8193;

    // 0x1414236ef: add r10, r14
    r10 = t307;

    // 0x1414236f2: add r10, 0x37904
    r10 = t308;

    // 0x1414236fd: or r15, rdx
    r15 = v8215;

    // 0x141423704: add r9, r8
    r9 = v8120;

    // 0x141423707: mov r15, qword ptr [rbp - 0x60]
    r15 = v3190;

    // 0x141423712: mov rdx, qword ptr [rbp - 0x118]
    rdx = v4238;

    // 0x141423719: mov r8, qword ptr [rbp - 0x78]
    r8 = v3759;

    // 0x14142371d: sub rdx, r8
    rdx = t309;

    // 0x141423720: imul rsi, rdx
    rsi = t310;

    // 0x141423724: add rsi, r8
    rsi = t311;

    // 0x14142372e: mov rdx, qword ptr [rbp - 0x50]
    rdx = v6795;

    // 0x141423732: sub rdx, r13
    rdx = t312;

    // 0x141423735: sub rdx, qword ptr [rbp - 0x28]
    rdx = t313;

    // 0x141423739: sub rdx, rax
    rdx = v8342;

    // 0x14142373c: sub rdx, rcx
    rdx = v8350;

    // 0x14142373f: mov rsi, rdx
    rsi = v8358;

    // 0x14142374c: add rdx, rsi
    rdx = t314;

    // 0x14142374f: add r12, qword ptr [rbp - 0x88]
    r12 = t315;

    // 0x141423756: add r12, rax
    r12 = v8378;

    // 0x141423759: add r12, rcx
    r12 = v8386;

    // 0x141423766: add rax, r12
    rax = t316;

    // 0x141423769: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6901;

    // 0x141423771: add rax, rdx
    rax = v8404;

    // 0x14142377b: sub r14, r10
    r14 = v8235;

    // 0x141423788: add rax, r14
    rax = t317;

    // 0x14142378f: add rbx, qword ptr [rbp - 0x120]
    rbx = t318;

    // 0x141423796: add rbx, qword ptr [rbp - 0x30]
    rbx = t319;

    // 0x14142379a: add rbx, r11
    rbx = t320;

    // 0x14142379d: add rbx, rdi
    rbx = v8475;

    // 0x1414237a0: add rbx, r10
    rbx = v8483;

    // 0x1414237a3: add rbx, rax
    rbx = v8491;

    // 0x1414237a6: add rbx, qword ptr [rbp - 0x48]
    rbx = t321;

    // 0x1414237b4: add rax, rbx
    rax = t322;

    // 0x1414237b7: mov r12, r15
    r12 = v8284;

    // 0x1414237c1: pop rbp
    rbp = v2057;

    // 0x1404763d6: mov rsp, r12
    rsp = v8525;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7255;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7467;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7496;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7634;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7665;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8276;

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
    rdx = v8313;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1404763e6: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t323;
    *(uint8_t*)0x7fff001fee4e = t324;
    *(uint8_t*)0x7fff001fee4d = t325;
    *(uint8_t*)0x7fff001fee4c = t326;
    *(uint8_t*)0x7fff001fee4b = t327;
    *(uint8_t*)0x7fff001fee4a = t328;
    *(uint8_t*)0x7fff001fee49 = t329;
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
    *(uint8_t*)0x7fff001fee77 = t330;
    *(uint8_t*)0x7fff001fee76 = t331;
    *(uint8_t*)0x7fff001fee75 = t332;
    *(uint8_t*)0x7fff001fee74 = t333;
    *(uint8_t*)0x7fff001fee73 = t334;
    *(uint8_t*)0x7fff001fee72 = t335;
    *(uint8_t*)0x7fff001fee71 = t336;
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
    *(uint8_t*)0x7fff001fee97 = t337;
    *(uint8_t*)0x7fff001fee96 = t338;
    *(uint8_t*)0x7fff001fee95 = t339;
    *(uint8_t*)0x7fff001fee94 = t340;
    *(uint8_t*)0x7fff001fee93 = t341;
    *(uint8_t*)0x7fff001fee92 = t342;
    *(uint8_t*)0x7fff001fee91 = t343;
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
    *(uint8_t*)0x7fff001feecf = t344;
    *(uint8_t*)0x7fff001feece = t345;
    *(uint8_t*)0x7fff001feecd = t346;
    *(uint8_t*)0x7fff001feecc = t347;
    *(uint8_t*)0x7fff001feecb = t348;
    *(uint8_t*)0x7fff001feeca = t349;
    *(uint8_t*)0x7fff001feec9 = t350;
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
    *(uint8_t*)0x7fff001fee27 = t351;
    *(uint8_t*)0x7fff001fee26 = t352;
    *(uint8_t*)0x7fff001fee25 = t353;
    *(uint8_t*)0x7fff001fee24 = t354;
    *(uint8_t*)0x7fff001fee23 = t355;
    *(uint8_t*)0x7fff001fee22 = t356;
    *(uint8_t*)0x7fff001fee21 = t357;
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
    *(uint8_t*)0x7fff001fef2f = t358;
    *(uint8_t*)0x7fff001fef2e = t359;
    *(uint8_t*)0x7fff001fef2d = t360;
    *(uint8_t*)0x7fff001fef2c = t361;
    *(uint8_t*)0x7fff001fef2b = t362;
    *(uint8_t*)0x7fff001fef2a = t363;
    *(uint8_t*)0x7fff001fef29 = t364;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t365;
    *(uint8_t*)0x7fff001fef3e = t366;
    *(uint8_t*)0x7fff001fef3d = t367;
    *(uint8_t*)0x7fff001fef3c = t368;
    *(uint8_t*)0x7fff001fef3b = t369;
    *(uint8_t*)0x7fff001fef3a = t370;
    *(uint8_t*)0x7fff001fef39 = t371;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t372;
    *(uint8_t*)0x7fff001fef46 = t373;
    *(uint8_t*)0x7fff001fef45 = t374;
    *(uint8_t*)0x7fff001fef44 = t375;
    *(uint8_t*)0x7fff001fef43 = t376;
    *(uint8_t*)0x7fff001fef42 = t377;
    *(uint8_t*)0x7fff001fef41 = t378;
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
    *(uint8_t*)0x7fff001fef67 = t379;
    *(uint8_t*)0x7fff001fef66 = t380;
    *(uint8_t*)0x7fff001fef65 = t381;
    *(uint8_t*)0x7fff001fef64 = t382;
    *(uint8_t*)0x7fff001fef63 = t383;
    *(uint8_t*)0x7fff001fef62 = t384;
    *(uint8_t*)0x7fff001fef61 = t385;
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
    *(uint8_t*)0x7fff001fef97 = t386;
    *(uint8_t*)0x7fff001fef96 = t387;
    *(uint8_t*)0x7fff001fef95 = t388;
    *(uint8_t*)0x7fff001fef94 = t389;
    *(uint8_t*)0x7fff001fef93 = t390;
    *(uint8_t*)0x7fff001fef92 = t391;
    *(uint8_t*)0x7fff001fef91 = t392;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t393;
    *(uint8_t*)0x7fff001fef9e = t394;
    *(uint8_t*)0x7fff001fef9d = t395;
    *(uint8_t*)0x7fff001fef9c = t396;
    *(uint8_t*)0x7fff001fef9b = t397;
    *(uint8_t*)0x7fff001fef9a = t398;
    *(uint8_t*)0x7fff001fef99 = t399;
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
    *(uint8_t*)0x7fff001fefb7 = t400;
    *(uint8_t*)0x7fff001fefb6 = t401;
    *(uint8_t*)0x7fff001fefb5 = t402;
    *(uint8_t*)0x7fff001fefb4 = t403;
    *(uint8_t*)0x7fff001fefb3 = t404;
    *(uint8_t*)0x7fff001fefb2 = t405;
    *(uint8_t*)0x7fff001fefb1 = t406;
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

    // 0x140425c96: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141670bd0: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141670be1: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1414225a6: push rbp
    *(uint8_t*)0x7fff001fee37 = t379;
    *(uint8_t*)0x7fff001fee36 = t380;
    *(uint8_t*)0x7fff001fee35 = t381;
    *(uint8_t*)0x7fff001fee34 = t382;
    *(uint8_t*)0x7fff001fee33 = t383;
    *(uint8_t*)0x7fff001fee32 = t384;
    *(uint8_t*)0x7fff001fee31 = t385;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1414225c1: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x95;
    *(uint8_t*)0x7fff001fedfe = 0x70;
    *(uint8_t*)0x7fff001fedfd = 0x95;
    *(uint8_t*)0x7fff001fedfc = 0x5c;
    *(uint8_t*)0x7fff001fedfb = 0xd4;
    *(uint8_t*)0x7fff001fedfa = 0x81;
    *(uint8_t*)0x7fff001fedf9 = 0xd;
    *(uint64_t*)0x7fff001fedf8 = v2794;

    // 0x141422606: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xcb9f2d92e4799fe2;

    // 0x14142260d: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v2863;

    // 0x141422620: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x5d5edb8343aaea88;

    // 0x141422626: mov dword ptr [rbp - 0x18], ebx
    *(uint32_t*)0x7fff001fee18 = 0x1;

    // 0x141422633: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x5d5edb8343aaea87;

    // 0x141422639: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x141422649: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2931;

    // 0x1414226cb: cmp r14d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414226d4: cmp r15d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14142271a: cmp r14d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141422724: test r10d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14142273b: test edx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141422749: cmp r12d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141422777: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v2952;

    // 0x1414227ac: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0x98;
    *(uint8_t*)0x7fff001fedb6 = 0x31;
    *(uint8_t*)0x7fff001fedb5 = 0xca;
    *(uint8_t*)0x7fff001fedb4 = 0xe2;
    *(uint8_t*)0x7fff001fedb3 = 0x7b;
    *(uint8_t*)0x7fff001fedb2 = 0xa3;
    *(uint8_t*)0x7fff001fedb1 = 0x26;
    *(uint64_t*)0x7fff001fedb0 = v3468;

    // 0x141422800: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3430;

    // 0x141422874: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141422884: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3730;

    // 0x1414228a7: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = t407;
    *(uint8_t*)0x7fff001fedbe = t408;
    *(uint8_t*)0x7fff001fedbd = t409;
    *(uint8_t*)0x7fff001fedbc = t410;
    *(uint8_t*)0x7fff001fedbb = t411;
    *(uint8_t*)0x7fff001fedba = t412;
    *(uint8_t*)0x7fff001fedb9 = t413;
    *(uint64_t*)0x7fff001fedb8 = v3759;

    // 0x1414228d0: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0xb;
    *(uint8_t*)0x7fff001fed16 = 0xc9;
    *(uint8_t*)0x7fff001fed15 = 0x55;
    *(uint8_t*)0x7fff001fed14 = 0x30;
    *(uint8_t*)0x7fff001fed13 = 0x27;
    *(uint8_t*)0x7fff001fed12 = 0xac;
    *(uint8_t*)0x7fff001fed11 = 0x4b;
    *(uint64_t*)0x7fff001fed10 = v3806;

    // 0x1414228e9: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t414;
    *(uint8_t*)0x7fff001fed36 = t415;
    *(uint8_t*)0x7fff001fed35 = t416;
    *(uint8_t*)0x7fff001fed34 = t417;
    *(uint8_t*)0x7fff001fed33 = t418;
    *(uint8_t*)0x7fff001fed32 = t419;
    *(uint8_t*)0x7fff001fed31 = t420;
    *(uint64_t*)0x7fff001fed30 = v3831;

    // 0x1414228fe: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t421;
    *(uint8_t*)0x7fff001fee16 = t422;
    *(uint8_t*)0x7fff001fee15 = t423;
    *(uint8_t*)0x7fff001fee14 = t424;
    *(uint8_t*)0x7fff001fee13 = t425;
    *(uint8_t*)0x7fff001fee12 = t426;
    *(uint8_t*)0x7fff001fee11 = t427;
    *(uint64_t*)0x7fff001fee10 = v3846;

    // 0x141422926: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t428;
    *(uint8_t*)0x7fff001fedc6 = t429;
    *(uint8_t*)0x7fff001fedc5 = t430;
    *(uint8_t*)0x7fff001fedc4 = t431;
    *(uint8_t*)0x7fff001fedc3 = t432;
    *(uint8_t*)0x7fff001fedc2 = t433;
    *(uint8_t*)0x7fff001fedc1 = t434;
    *(uint64_t*)0x7fff001fedc0 = v3899;

    // 0x14142292a: cmp rcx, 1
    *(bytes<0>*)<sym> = t435;

    // 0x14142292e: adc esi, -1
    *(bytes<0>*)<sym> = t436;

    // 0x141422931: sub esi, eax
    *(bytes<0>*)<sym> = t437;

    // 0x141422936: cmp rdx, rcx
    *(bytes<0>*)<sym> = t438;

    // 0x141422939: adc esi, 0
    *(bytes<0>*)<sym> = t439;

    // 0x1414229ae: cmp r15, rcx
    *(bytes<0>*)<sym> = t440;

    // 0x1414229c2: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t441;
    *(uint8_t*)0x7fff001fede6 = t442;
    *(uint8_t*)0x7fff001fede5 = t443;
    *(uint8_t*)0x7fff001fede4 = t444;
    *(uint8_t*)0x7fff001fede3 = t445;
    *(uint8_t*)0x7fff001fede2 = t446;
    *(uint8_t*)0x7fff001fede1 = t447;
    *(uint64_t*)0x7fff001fede0 = v3974;

    // 0x1414229de: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xee;
    *(uint64_t*)0x7fff001fedd0 = v3190;

    // 0x1414229e5: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0xa8;
    *(uint8_t*)0x7fff001fedae = 0xb2;
    *(uint8_t*)0x7fff001fedad = 0x32;
    *(uint8_t*)0x7fff001fedac = 0x48;
    *(uint8_t*)0x7fff001fedab = 0xa0;
    *(uint8_t*)0x7fff001fedaa = 0x5f;
    *(uint8_t*)0x7fff001feda9 = 0xac;
    *(uint64_t*)0x7fff001feda8 = v4173;

    // 0x1414229f0: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t448;
    *(uint8_t*)0x7fff001fedce = t449;
    *(uint8_t*)0x7fff001fedcd = t450;
    *(uint8_t*)0x7fff001fedcc = t451;
    *(uint8_t*)0x7fff001fedcb = t452;
    *(uint8_t*)0x7fff001fedca = t453;
    *(uint8_t*)0x7fff001fedc9 = t454;
    *(uint64_t*)0x7fff001fedc8 = v4186;

    // 0x1414229f8: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x60;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x4;
    *(uint64_t*)0x7fff001fed40 = v4199;

    // 0x141422a06: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t455;
    *(uint8_t*)0x7fff001fedf6 = t456;
    *(uint8_t*)0x7fff001fedf5 = t457;
    *(uint8_t*)0x7fff001fedf4 = t458;
    *(uint8_t*)0x7fff001fedf3 = t459;
    *(uint8_t*)0x7fff001fedf2 = t460;
    *(uint8_t*)0x7fff001fedf1 = t461;
    *(uint64_t*)0x7fff001fedf0 = v4212;

    // 0x141422a11: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t462;
    *(uint8_t*)0x7fff001fed26 = t463;
    *(uint8_t*)0x7fff001fed25 = t464;
    *(uint8_t*)0x7fff001fed24 = t465;
    *(uint8_t*)0x7fff001fed23 = t466;
    *(uint8_t*)0x7fff001fed22 = t467;
    *(uint8_t*)0x7fff001fed21 = t468;
    *(uint64_t*)0x7fff001fed20 = v4225;

    // 0x141422a1f: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t469;
    *(uint8_t*)0x7fff001fed1e = t470;
    *(uint8_t*)0x7fff001fed1d = t471;
    *(uint8_t*)0x7fff001fed1c = t472;
    *(uint8_t*)0x7fff001fed1b = t473;
    *(uint8_t*)0x7fff001fed1a = t474;
    *(uint8_t*)0x7fff001fed19 = t475;
    *(uint64_t*)0x7fff001fed18 = v4238;

    // 0x141422a38: mov qword ptr [rcx + rdx], rax
    *(uint8_t*)0x7fff001ff00f = 0x98;
    *(uint8_t*)0x7fff001ff00e = 0x31;
    *(uint8_t*)0x7fff001ff00d = 0xca;
    *(uint8_t*)0x7fff001ff00c = 0xe2;
    *(uint8_t*)0x7fff001ff00b = 0x7b;
    *(uint8_t*)0x7fff001ff00a = 0xa3;
    *(uint8_t*)0x7fff001ff009 = 0x26;
    *(uint64_t*)0x7fff001ff008 = v4253;

    // 0x141422a43: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = t476;
    *(uint8_t*)0x7fff001fedee = t477;
    *(uint8_t*)0x7fff001feded = t478;
    *(uint8_t*)0x7fff001fedec = t479;
    *(uint8_t*)0x7fff001fedeb = t480;
    *(uint8_t*)0x7fff001fedea = t481;
    *(uint8_t*)0x7fff001fede9 = t482;
    *(uint64_t*)0x7fff001fede8 = v4090;

    // 0x141422a56: cmp r12, rcx
    *(bytes<0>*)<sym> = t483;

    // 0x141422a81: and eax, r9d
    *(bytes<0>*)<sym> = t484;

    // 0x141422a86: mov dword ptr [rbp - 0x10], eax
    *(uint8_t*)0x7fff001fee23 = t485;
    *(uint8_t*)0x7fff001fee22 = t486;
    *(uint8_t*)0x7fff001fee21 = t487;
    *(uint32_t*)0x7fff001fee20 = v4356;

    // 0x141422a9f: cmp r15, rcx
    *(bytes<0>*)<sym> = t488;

    // 0x141422aa5: mov esi, eax
    *(bytes<0>*)<sym> = t489;

    // 0x141422aa7: mov dword ptr [rbp - 0x54], eax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = t490;
    *(uint32_t*)0x7fff001feddc = t489;

    // 0x141422ac4: and edx, esi
    *(bytes<0>*)<sym> = t491;

    // 0x141422ae9: mov r15d, eax
    *(bytes<0>*)<sym> = t492;

    // 0x141422aec: and r15d, r12d
    *(bytes<0>*)<sym> = t493;

    // 0x141422aef: add r15d, r15d
    *(bytes<0>*)<sym> = t494;

    // 0x141422b25: cmp r11, r13
    *(bytes<0>*)<sym> = t495;

    // 0x141422b28: adc r14d, 0
    *(bytes<0>*)<sym> = t496;

    // 0x141422b2c: and r12d, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t497;

    // 0x141422b34: mov r8d, eax
    *(bytes<0>*)<sym> = t498;

    // 0x141422b37: and r8d, 1
    *(bytes<0>*)<sym> = t499;

    // 0x141422b3b: lea r8d, [r8 + r12*2]
    *(bytes<0>*)<sym> = t500;

    // 0x141422b3f: and eax, 0x1e00000
    *(bytes<0>*)<sym> = t501;

    // 0x141422b44: or eax, r8d
    *(bytes<0>*)<sym> = t502;

    // 0x141422b47: cmp r13, r15
    *(bytes<0>*)<sym> = t503;

    // 0x141422b4f: adc eax, 0
    *(bytes<0>*)<sym> = t504;

    // 0x141422b52: lea r9d, [r14 + rax]
    *(bytes<0>*)<sym> = t505;

    // 0x141422b7b: cmp r8, r11
    *(bytes<0>*)<sym> = t506;

    // 0x141422b7e: adc eax, r14d
    *(bytes<0>*)<sym> = t507;

    // 0x141422bf1: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = 0x60;
    *(uint8_t*)0x7fff001fed3e = 0x34;
    *(uint8_t*)0x7fff001fed3d = 0xf3;
    *(uint8_t*)0x7fff001fed3c = 0xfa;
    *(uint8_t*)0x7fff001fed3b = 0x98;
    *(uint8_t*)0x7fff001fed3a = 0x21;
    *(uint8_t*)0x7fff001fed39 = 0x39;
    *(uint64_t*)0x7fff001fed38 = v4835;

    // 0x141422cd5: cmp r14, rax
    *(bytes<0>*)<sym> = t508;

    // 0x141422d03: and ebx, r9d
    *(bytes<0>*)<sym> = t509;

    // 0x141422d06: mov qword ptr [rbp - 0xe0], rbx
    *(uint8_t*)0x7fff001fed57 = t510;
    *(uint8_t*)0x7fff001fed56 = t511;
    *(uint8_t*)0x7fff001fed55 = t512;
    *(uint8_t*)0x7fff001fed54 = t513;
    *(uint8_t*)0x7fff001fed53 = t514;
    *(uint8_t*)0x7fff001fed52 = t515;
    *(uint8_t*)0x7fff001fed51 = t516;
    *(uint64_t*)0x7fff001fed50 = v5156;

    // 0x141422d17: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t517;
    *(uint8_t*)0x7fff001fed4e = t518;
    *(uint8_t*)0x7fff001fed4d = t519;
    *(uint8_t*)0x7fff001fed4c = t520;
    *(uint8_t*)0x7fff001fed4b = t521;
    *(uint8_t*)0x7fff001fed4a = t522;
    *(uint8_t*)0x7fff001fed49 = t523;
    *(uint64_t*)0x7fff001fed48 = v5185;

    // 0x141422e2a: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5502;

    // 0x141422e61: and eax, edx
    *(bytes<0>*)<sym> = t524;

    // 0x141422e66: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t525;
    *(uint8_t*)0x7fff001fee1e = t526;
    *(uint8_t*)0x7fff001fee1d = t527;
    *(uint8_t*)0x7fff001fee1c = t528;
    *(uint8_t*)0x7fff001fee1b = t529;
    *(uint8_t*)0x7fff001fee1a = t530;
    *(uint8_t*)0x7fff001fee19 = t531;
    *(uint64_t*)0x7fff001fee18 = v5554;

    // 0x141422e96: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = t532;
    *(uint8_t*)0x7fff001fed7e = t533;
    *(uint8_t*)0x7fff001fed7d = t534;
    *(uint8_t*)0x7fff001fed7c = t535;
    *(uint8_t*)0x7fff001fed7b = t536;
    *(uint8_t*)0x7fff001fed7a = t537;
    *(uint8_t*)0x7fff001fed79 = t538;
    *(uint64_t*)0x7fff001fed78 = v5623;

    // 0x141422ea3: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = t539;
    *(uint8_t*)0x7fff001fed96 = t540;
    *(uint8_t*)0x7fff001fed95 = t541;
    *(uint8_t*)0x7fff001fed94 = t542;
    *(uint8_t*)0x7fff001fed93 = t543;
    *(uint8_t*)0x7fff001fed92 = t544;
    *(uint8_t*)0x7fff001fed91 = t545;
    *(uint64_t*)0x7fff001fed90 = v5534;

    // 0x141422ebe: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t546;
    *(uint8_t*)0x7fff001fed86 = t547;
    *(uint8_t*)0x7fff001fed85 = t548;
    *(uint8_t*)0x7fff001fed84 = t549;
    *(uint8_t*)0x7fff001fed83 = t550;
    *(uint8_t*)0x7fff001fed82 = t551;
    *(uint8_t*)0x7fff001fed81 = t552;
    *(uint64_t*)0x7fff001fed80 = v5680;

    // 0x141422ed2: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t553;
    *(uint8_t*)0x7fff001fed8e = t554;
    *(uint8_t*)0x7fff001fed8d = t555;
    *(uint8_t*)0x7fff001fed8c = t556;
    *(uint8_t*)0x7fff001fed8b = t557;
    *(uint8_t*)0x7fff001fed8a = t558;
    *(uint8_t*)0x7fff001fed89 = t559;
    *(uint64_t*)0x7fff001fed88 = v5706;

    // 0x141422eec: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5737;

    // 0x141422f15: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5754;

    // 0x141422f25: test r9b, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141422f2c: cmp r9b, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141422f67: cmp dl, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141422f6e: test dil, 0x7f
    *(bytes<0>*)<sym> = 0x0;

    // 0x141422f7c: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141423090: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414230c3: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6366;

    // 0x1414230d4: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x6f;
    *(uint8_t*)0x7fff001fedf6 = 0x19;
    *(uint8_t*)0x7fff001fedf5 = 0xaa;
    *(uint8_t*)0x7fff001fedf4 = 0x31;
    *(uint8_t*)0x7fff001fedf3 = 0xf3;
    *(uint8_t*)0x7fff001fedf2 = 0x38;
    *(uint8_t*)0x7fff001fedf1 = 0xbb;
    *(uint64_t*)0x7fff001fedf0 = v6395;

    // 0x14142322c: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t560;
    *(uint8_t*)0x7fff001fede6 = t561;
    *(uint8_t*)0x7fff001fede5 = t562;
    *(uint8_t*)0x7fff001fede4 = t563;
    *(uint8_t*)0x7fff001fede3 = t564;
    *(uint8_t*)0x7fff001fede2 = t565;
    *(uint8_t*)0x7fff001fede1 = t566;
    *(uint64_t*)0x7fff001fede0 = v6795;

    // 0x141423285: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = t567;
    *(uint8_t*)0x7fff001fedee = t568;
    *(uint8_t*)0x7fff001feded = t569;
    *(uint8_t*)0x7fff001fedec = t570;
    *(uint8_t*)0x7fff001fedeb = t571;
    *(uint8_t*)0x7fff001fedea = t572;
    *(uint8_t*)0x7fff001fede9 = t573;
    *(uint64_t*)0x7fff001fede8 = v6913;

    // 0x141423360: cmp r9, rdx
    *(bytes<0>*)<sym> = t574;

    // 0x141423363: adc ecx, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t575;

    // 0x1414233a0: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = t576;
    *(uint8_t*)0x7fff001fee46 = t577;
    *(uint8_t*)0x7fff001fee45 = t578;
    *(uint8_t*)0x7fff001fee44 = t579;
    *(uint8_t*)0x7fff001fee43 = t580;
    *(uint8_t*)0x7fff001fee42 = t581;
    *(uint8_t*)0x7fff001fee41 = t582;
    *(uint64_t*)0x7fff001fee40 = v6921;

    // 0x1414233a4: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t583;
    *(uint8_t*)0x7fff001fee4e = t584;
    *(uint8_t*)0x7fff001fee4d = t585;
    *(uint8_t*)0x7fff001fee4c = t586;
    *(uint8_t*)0x7fff001fee4b = t587;
    *(uint8_t*)0x7fff001fee4a = t588;
    *(uint8_t*)0x7fff001fee49 = t589;
    *(uint64_t*)0x7fff001fee48 = v7255;

    // 0x1414233f6: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = t590;
    *(uint8_t*)0x7fff001fee16 = t591;
    *(uint8_t*)0x7fff001fee15 = t592;
    *(uint8_t*)0x7fff001fee14 = t593;
    *(uint8_t*)0x7fff001fee13 = t529;
    *(uint8_t*)0x7fff001fee12 = t530;
    *(uint8_t*)0x7fff001fee11 = t531;
    *(uint64_t*)0x7fff001fee10 = v7126;

    // 0x14142343b: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t594;
    *(uint8_t*)0x7fff001fee76 = t595;
    *(uint8_t*)0x7fff001fee75 = t596;
    *(uint8_t*)0x7fff001fee74 = t597;
    *(uint8_t*)0x7fff001fee73 = t598;
    *(uint8_t*)0x7fff001fee72 = t599;
    *(uint8_t*)0x7fff001fee71 = t600;
    *(uint64_t*)0x7fff001fee70 = v7467;

    // 0x141423455: mov qword ptr [r12 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7496;

    // 0x1414234af: mov qword ptr [rbp - 0x10], r13
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6901;

    // 0x1414234ba: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t601;
    *(uint8_t*)0x7fff001fef36 = t602;
    *(uint8_t*)0x7fff001fef35 = t603;
    *(uint8_t*)0x7fff001fef34 = t604;
    *(uint8_t*)0x7fff001fef33 = t605;
    *(uint8_t*)0x7fff001fef32 = t606;
    *(uint8_t*)0x7fff001fef31 = t607;
    *(uint64_t*)0x7fff001fef30 = v7634;

    // 0x1414234db: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t608;
    *(uint8_t*)0x7fff001fef3e = t609;
    *(uint8_t*)0x7fff001fef3d = t610;
    *(uint8_t*)0x7fff001fef3c = t611;
    *(uint8_t*)0x7fff001fef3b = t612;
    *(uint8_t*)0x7fff001fef3a = t613;
    *(uint8_t*)0x7fff001fef39 = t614;
    *(uint64_t*)0x7fff001fef38 = v7665;

    // 0x14142360b: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t615;
    *(uint8_t*)0x7fff001fee0e = t616;
    *(uint8_t*)0x7fff001fee0d = t617;
    *(uint8_t*)0x7fff001fee0c = t618;
    *(uint8_t*)0x7fff001fee0b = t619;
    *(uint8_t*)0x7fff001fee0a = t620;
    *(uint8_t*)0x7fff001fee09 = t621;
    *(uint64_t*)0x7fff001fee08 = v7956;

    // 0x14142362a: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t622;
    *(uint8_t*)0x7fff001fee06 = t623;
    *(uint8_t*)0x7fff001fee05 = t624;
    *(uint8_t*)0x7fff001fee04 = t625;
    *(uint8_t*)0x7fff001fee03 = t626;
    *(uint8_t*)0x7fff001fee02 = t627;
    *(uint8_t*)0x7fff001fee01 = t628;
    *(uint64_t*)0x7fff001fee00 = v7991;

    // 0x14142370b: mov qword ptr [r15 + 0x120], r9
    *(uint8_t*)0x7fff001fef67 = t629;
    *(uint8_t*)0x7fff001fef66 = t630;
    *(uint8_t*)0x7fff001fef65 = t631;
    *(uint8_t*)0x7fff001fef64 = t632;
    *(uint8_t*)0x7fff001fef63 = t633;
    *(uint8_t*)0x7fff001fef62 = t634;
    *(uint8_t*)0x7fff001fef61 = t635;
    *(uint64_t*)0x7fff001fef60 = v8276;

    // 0x141423727: mov qword ptr [r15 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t636;
    *(uint8_t*)0x7fff001fefb6 = t637;
    *(uint8_t*)0x7fff001fefb5 = t638;
    *(uint8_t*)0x7fff001fefb4 = t639;
    *(uint8_t*)0x7fff001fefb3 = t640;
    *(uint8_t*)0x7fff001fefb2 = t641;
    *(uint8_t*)0x7fff001fefb1 = t642;
    *(uint64_t*)0x7fff001fefb0 = v8313;

    // 0x141423774: mov qword ptr [r15 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t643;
    *(uint8_t*)0x7fff001fefde = t644;
    *(uint8_t*)0x7fff001fefdd = t645;
    *(uint8_t*)0x7fff001fefdc = t646;
    *(uint8_t*)0x7fff001fefdb = t647;
    *(uint8_t*)0x7fff001fefda = t648;
    *(uint8_t*)0x7fff001fefd9 = t649;
    *(uint64_t*)0x7fff001fefd8 = v8418;

    // 0x1404763d9: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0x63;
    *(uint64_t*)0x7fff001fee38 = 0x1404763de;

    // 0x1404763e6: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0x63;
    *(uint64_t*)0x7fff001feff8 = 0x1404763ea;

    // 0x9831cae27ba3261c: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t650;
    *(uint8_t*)0x9831cae27ba3261c = t650;

    // 0x9831cae27ba3261e: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t651;
    *(uint8_t*)0x9831cae27ba3261c = t651;

    // 0x9831cae27ba32620: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t652;
    *(uint8_t*)0x9831cae27ba3261c = t652;

    // 0x9831cae27ba32622: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t653;
    *(uint8_t*)0x9831cae27ba3261c = t653;

    // 0x9831cae27ba32624: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t654;
    *(uint8_t*)0x9831cae27ba3261c = t654;

    // 0x9831cae27ba32626: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t655;
    *(uint8_t*)0x9831cae27ba3261c = t655;

    // 0x9831cae27ba32628: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t656;
    *(uint8_t*)0x9831cae27ba3261c = t656;

    // 0x9831cae27ba3262a: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t657;
    *(uint8_t*)0x9831cae27ba3261c = t657;

    // 0x9831cae27ba3262c: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t658;
    *(uint8_t*)0x9831cae27ba3261c = t658;

    // 0x9831cae27ba3262e: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t659;
    *(uint8_t*)0x9831cae27ba3261c = t659;

    // 0x9831cae27ba32630: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t660;
    *(uint8_t*)0x9831cae27ba3261c = t660;

    // 0x9831cae27ba32632: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t661;
    *(uint8_t*)0x9831cae27ba3261c = t661;

    // 0x9831cae27ba32634: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t662;
    *(uint8_t*)0x9831cae27ba3261c = t662;

    // 0x9831cae27ba32636: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t663;
    *(uint8_t*)0x9831cae27ba3261c = t663;

    // 0x9831cae27ba32638: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t664;
    *(uint8_t*)0x9831cae27ba3261c = t664;

    // 0x9831cae27ba3263a: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t665;
    *(uint8_t*)0x9831cae27ba3261c = t665;

    // 0x9831cae27ba3263c: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t666;
    *(uint8_t*)0x9831cae27ba3261c = t666;

    // 0x9831cae27ba3263e: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t667;
    *(uint8_t*)0x9831cae27ba3261c = t667;

    // 0x9831cae27ba32640: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t668;
    *(uint8_t*)0x9831cae27ba3261c = t668;

    // 0x9831cae27ba32642: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t669;
    *(uint8_t*)0x9831cae27ba3261c = t669;

    // 0x9831cae27ba32644: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t670;
    *(uint8_t*)0x9831cae27ba3261c = t670;

    // 0x9831cae27ba32646: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t671;
    *(uint8_t*)0x9831cae27ba3261c = t671;

    // 0x9831cae27ba32648: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t672;
    *(uint8_t*)0x9831cae27ba3261c = t672;

    // 0x9831cae27ba3264a: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t673;
    *(uint8_t*)0x9831cae27ba3261c = t673;

    // 0x9831cae27ba3264c: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t674;
    *(uint8_t*)0x9831cae27ba3261c = t674;

    // 0x9831cae27ba3264e: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t675;
    *(uint8_t*)0x9831cae27ba3261c = t675;

    // 0x9831cae27ba32650: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t676;
    *(uint8_t*)0x9831cae27ba3261c = t676;

    // 0x9831cae27ba32652: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t677;
    *(uint8_t*)0x9831cae27ba3261c = t677;

    // 0x9831cae27ba32654: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t678;
    *(uint8_t*)0x9831cae27ba3261c = t678;

    // 0x9831cae27ba32656: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t679;
    *(uint8_t*)0x9831cae27ba3261c = t679;

    // 0x9831cae27ba32658: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t680;
    *(uint8_t*)0x9831cae27ba3261c = t680;

    // 0x9831cae27ba3265a: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t681;
    *(uint8_t*)0x9831cae27ba3261c = t681;

    // 0x9831cae27ba3265c: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t682;
    *(uint8_t*)0x9831cae27ba3261c = t682;

    // 0x9831cae27ba3265e: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t683;
    *(uint8_t*)0x9831cae27ba3261c = t683;

    // 0x9831cae27ba32660: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t684;
    *(uint8_t*)0x9831cae27ba3261c = t684;

    // 0x9831cae27ba32662: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t685;
    *(uint8_t*)0x9831cae27ba3261c = t685;

    // 0x9831cae27ba32664: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t686;
    *(uint8_t*)0x9831cae27ba3261c = t686;

    // 0x9831cae27ba32666: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t687;
    *(uint8_t*)0x9831cae27ba3261c = t687;

    // 0x9831cae27ba32668: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t688;
    *(uint8_t*)0x9831cae27ba3261c = t688;

    // 0x9831cae27ba3266a: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t689;
    *(uint8_t*)0x9831cae27ba3261c = t689;

    // 0x9831cae27ba3266c: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t690;
    *(uint8_t*)0x9831cae27ba3261c = t690;

    // 0x9831cae27ba3266e: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t691;
    *(uint8_t*)0x9831cae27ba3261c = t691;

    // 0x9831cae27ba32670: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t692;
    *(uint8_t*)0x9831cae27ba3261c = t692;
```
