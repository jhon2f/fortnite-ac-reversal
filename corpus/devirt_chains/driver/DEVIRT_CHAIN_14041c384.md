# Devirtualized pseudocode — chain driver_14041c384

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14041c384` |
| seed | `0xaf5faf9a96990c38` |
| insns_emulated | `3517` |
| expected_insns | `858` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x4749e42421f6d9c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 815 |
| raw mem_writes | 6318 |
| stmts after lifting | 2023 |
| constant-only writes before fold | 987 |
| constant-only writes after fold  | 987 |
| byte-stores coalesced | 108 |
| stmts killed by DCE | 443 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.42 |

## Final register state (meta.final_regs)

```
   rax = 0x4749e42421f5952
   rcx = 0x600000000400
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x4749e42421f6d9e
```

## CSE common sub-expressions

```
    t1 = (v3964 ^ v3962)
    t2 = (v3968 * v3962)
    t3 = (v3979 >> 0x3c)
    t4 = (v3988 >> 0x20)
    t5 = (v3990 >> (zext<64>(extract<7:0>(v3981)) & 0x3f))
    t6 = (v4006 ^ v4004)
    t7 = (v4008 * v4004)
    t8 = (v4019 >> 0x3c)
    t9 = (v4028 >> 0x20)
   t10 = (v4030 >> (zext<64>(extract<7:0>(v4021)) & 0x3f))
   t11 = (v3997 ^ v3975)
   t12 = (v4044 * v3962)
   t13 = (v4037 ^ v4015)
   t14 = (v4055 * v4004)
   t15 = (v4068 ^ v4066)
   t16 = (v4070 * v4066)
   t17 = (v4081 >> 0x3c)
   t18 = (v4090 >> 0x20)
   t19 = (v4092 >> (zext<64>(extract<7:0>(v4083)) & 0x3f))
   t20 = (v4099 ^ v4077)
   t21 = (v4106 * v4066)
   t22 = (v4113 ^ v4062)
   t23 = (v4126 ^ v4124)
   t24 = (v4128 * v4124)
   t25 = (v4139 >> 0x3c)
   t26 = (v4148 >> 0x20)
   t27 = (v4150 >> (zext<64>(extract<7:0>(v4141)) & 0x3f))
   t28 = (v4164 ^ v4117)
   t29 = (v4157 ^ v4135)
   t30 = (v4173 * v4124)
   t31 = (v4180 ^ v4062)
   t32 = (v4191 ^ v4184)
   t33 = (v4051 ^ v4062)
   t34 = (v4218 + v4200)
   t35 = (v4193 | v4166)
   t36 = concat(0x0, ((v4240 == 1) ? 0x1 : 0x0))
   t37 = (v4246 ^ v4244)
   t38 = (v4248 * v4244)
   t39 = (v4259 >> 0x3c)
   t40 = (v4268 >> 0x20)
   t41 = (v4270 >> (zext<64>(extract<7:0>(v4261)) & 0x3f))
   t42 = (v4277 ^ v4255)
   t43 = (v4284 * v4244)
   t44 = (v4291 ^ v4062)
   t45 = concat(0x0, ((v4310 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v4316)
   t47 = (v4341 ^ v4339)
   t48 = (v4345 * v4339)
   t49 = (v4356 >> 0x3c)
   t50 = (v4365 >> 0x20)
   t51 = (v4367 >> (zext<64>(extract<7:0>(v4358)) & 0x3f))
   t52 = (v4374 ^ v4352)
   t53 = (v4390 ^ v4388)
   t54 = (v4392 * v4388)
   t55 = (v4403 >> 0x3c)
   t56 = (v4412 >> 0x20)
   t57 = (v4414 >> (zext<64>(extract<7:0>(v4405)) & 0x3f))
   t58 = (v4381 * v4339)
   t59 = (v4421 ^ v4399)
   t60 = (v4432 * v4388)
   t61 = (v4439 ^ v4428)
   t62 = (v4452 ^ v4450)
   t63 = (v4456 * v4450)
   t64 = (v4467 >> 0x3c)
   t65 = (v4476 >> 0x20)
   t66 = (v4478 >> (zext<64>(extract<7:0>(v4469)) & 0x3f))
   t67 = (v4492 ^ v4443)
   t68 = (v4485 ^ v4463)
   t69 = (v4501 * v4450)
   t70 = (v4508 ^ v4428)
   t71 = (v4519 ^ v4512)
   t72 = (v4220 * v4324)
   t73 = (v4556 - v4530)
   t74 = (v4528 | v4494)
   t75 = concat(0x0, ((v4588 == 1) ? 0x1 : 0x0))
   t76 = (v4605 ^ v4603)
   t77 = (v4618 * v4603)
   t78 = (v4629 >> 0x3c)
   t79 = (v4638 >> 0x20)
   t80 = (v4640 >> (zext<64>(extract<7:0>(v4631)) & 0x3f))
   t81 = concat(0x0, (((v4588 == 1) ? 0x1 : 0x0) & 0x1))
   t82 = (v4647 ^ v4625)
   t83 = (v4661 * v4603)
   t84 = (v4668 ^ v4428)
   t85 = (v4679 ^ v4672)
   t86 = concat(0x0, ((v4693 == 1) ? 0x1 : 0x0))
   t87 = (v4712 ^ v4710)
   t88 = (v4714 * v4710)
   t89 = (v4725 >> 0x3c)
   t90 = (v4734 >> 0x20)
   t91 = (v4736 >> (zext<64>(extract<7:0>(v4727)) & 0x3f))
   t92 = zext<?>(v4751)
   t93 = zext<?>(v4754)
   t94 = (v4743 ^ v4721)
   t95 = (v4773 * v4710)
   t96 = (v4780 ^ v4428)
   t97 = (v4579 + v4530)
   t98 = (v4784 - v4791)
   t99 = (v4807 + v4799)
  t100 = (v4809 * v4755)
  t101 = (v4844 ^ v4840)
  t102 = (v4846 * v4840)
  t103 = (v4857 >> 0x3c)
  t104 = (v4866 >> 0x20)
  t105 = (v4868 >> (zext<64>(extract<7:0>(v4859)) & 0x3f))
  t106 = (v4875 ^ v4853)
  t107 = (v3966 ^ v4889)
  t108 = (v4891 * v4889)
  t109 = (v4902 >> 0x3c)
  t110 = (v4911 >> 0x20)
  t111 = (v4913 >> (zext<64>(extract<7:0>(v4904)) & 0x3f))
  t112 = (v4882 * v4840)
  t113 = (v4920 ^ v4898)
  t114 = (v4931 * v4889)
  t115 = (v4938 ^ v4927)
  t116 = (v4951 ^ v4949)
  t117 = (v4964 * v4949)
  t118 = (v4975 >> 0x3c)
  t119 = (v4984 >> 0x20)
  t120 = (v4986 >> (zext<64>(extract<7:0>(v4977)) & 0x3f))
  t121 = (v5000 ^ v4942)
  t122 = (v4993 ^ v4971)
  t123 = (v5009 * v4949)
  t124 = (v5016 ^ v4927)
  t125 = (v5027 ^ v5020)
  t126 = (v5029 | v5002)
  t127 = (v5045 ^ v5043)
  t128 = (v5047 * v5043)
  t129 = (v5058 >> 0x3c)
  t130 = (v5067 >> 0x20)
  t131 = (v5069 >> (zext<64>(extract<7:0>(v5060)) & 0x3f))
  t132 = (v5076 ^ v5054)
  t133 = (v5083 * v5043)
  t134 = (v5090 ^ v4927)
  t135 = (v5101 ^ v5094)
  t136 = (v5103 | v5036)
  t137 = concat(0x0, ((v5115 == 0) ? 0x1 : 0x0))
  t138 = (v4817 + v4791)
  t139 = zext<?>(v5284)
  t140 = (v5312 - v5276)
  t141 = (v5314 * v5285)
  t142 = (v5276 + v5322)
  t143 = (v5328 - v5326)
  t144 = (v5352 - v5344)
  t145 = (v5437 - v5276)
  t146 = (v5439 - v5322)
  t147 = (v5455 - v5433)
  t148 = (v5471 + v5463)
  t149 = (v5276 + v5130)
  t150 = (v5481 + v5322)
  t151 = (v5497 + v5433)
  t152 = (v5513 + v5505)
  t153 = (v5595 | v4317)
  t154 = (v5606 | v5588)
  t155 = (v5608 | v5597)
  t156 = (v5615 * v5576)
  t157 = (v5158 - v5637)
  t158 = (v5647 - v5637)
  t159 = (v5663 - v5659)
  t160 = (v5659 + v5637)
  t161 = (v5710 - v5712)
  t162 = (v5722 | v5586)
  t163 = (v5731 * v5714)
  t164 = (v5750 - v5712)
  t165 = (v5754 - v5733)
  t166 = (v5714 - v5733)
  t167 = (v5733 + v5712)
  t168 = (v5762 * v5604)
  t169 = (v5778 + v5786)
  t170 = (v5770 - v5786)
  t171 = (v5819 + v5792)
  t172 = (v5867 & v5865)
  t173 = (v5855 & v5865)
  t174 = (v5883 >> 0x24)
  t175 = zext<?>(v5901)
  t176 = zext<?>(v5917)
  t177 = zext<?>(v5941)
  t178 = (v5942 << 0x24)
  t179 = (v5844 - v5974)
  t180 = (v5724 | v5790)
  t181 = (v5991 * v5981)
  t182 = (v6004 - v5974)
  t183 = (v6013 - v5998)
  t184 = (v6029 + v6021)
  t185 = (v5981 - v5998)
  t186 = (v5998 + v5974)
  t187 = (v6082 + v6066)
  t188 = (v6138 | v5989)
  t189 = (v6145 | v5597)
  t190 = (v6161 * v6163)
  t191 = (v6163 - v5974)
  t192 = (v6169 * v6154)
  t193 = (v6165 - v5974)
  t194 = (v6181 - v6177)
  t195 = (v6203 + v5974)
  t196 = (v6229 * v6152)
  t197 = (v6251 - v6241)
  t198 = (v6277 - v6267)
  t199 = (v6279 - v6267)
  t200 = (v6267 + v6291)
  t201 = (v6295 - v6291)
  t202 = (v6353 - v6340)
  t203 = (v6372 | v4583)
  t204 = concat(extract<63:8>(v6477), ((v6379 == 0) ? 0x1 : 0x0))
  t205 = (v6492 * v6351)
  t206 = concat(extract<63:8>(v6477), (((v6379 == 0) ? 0x1 : 0x0) & 0x14))
  t207 = zext<?>(v6513)
  t208 = zext<?>(v6518)
  t209 = (v6519 * v6355)
  t210 = (v6494 - v6340)
  t211 = (v6340 + v6526)
  t212 = (v6530 - v6526)
  t213 = (v6355 - v6526)
  t214 = (v6586 + v6568)
  t215 = (v6620 ^ v4454)
  t216 = (v6635 * v6628)
  t217 = (v6641 * v6516)
  t218 = (v6637 - v6647)
  t219 = (v6649 - v6643)
  t220 = (v6647 + v6669)
  t221 = -(v6669)
  t222 = (v6693 + v6677)
  t223 = (v6730 * v6720)
  t224 = (v6764 * v6516)
  t225 = (v6762 - v6772)
  t226 = (v6794 + v6786)
  t227 = (v6786 + v5413)
  t228 = (v6824 + v6816)
  t229 = (v6842 + v6834)
  t230 = (v6778 + v4200)
  t231 = (v6907 * v6909)
  t232 = (v6915 * v6909)
  t233 = (v6921 + v6917)
  t234 = (v6931 | v4566)
  t235 = (v6933 * v6923)
  t236 = (v6917 - v6940)
  t237 = (v6944 + v6954)
  t238 = (v6956 * v6516)
  t239 = (v6944 - v6958)
  t240 = (v6970 + v6962)
  t241 = (v6992 + v6984)
  t242 = (v6984 - v7002)
  t243 = (v7006 + v6954)
  t244 = (v6911 + v2813)
  t245 = (v7026 + v6952)
  t246 = (v7034 + v6958)
  t247 = (v7050 + v7002)
  t248 = (v7074 + v7066)
  t249 = (v7076 + v5529)
  t250 = extract<63:56>(v2048)
  t251 = extract<55:48>(v2048)
  t252 = extract<47:40>(v2048)
  t253 = extract<39:32>(v2048)
  t254 = extract<31:24>(v2048)
  t255 = extract<23:16>(v2048)
  t256 = extract<15:8>(v2048)
  t257 = extract<63:56>(v2050)
  t258 = extract<55:48>(v2050)
  t259 = extract<47:40>(v2050)
  t260 = extract<39:32>(v2050)
  t261 = extract<31:24>(v2050)
  t262 = extract<23:16>(v2050)
  t263 = extract<15:8>(v2050)
  t264 = extract<63:56>(v2054)
  t265 = extract<55:48>(v2054)
  t266 = extract<47:40>(v2054)
  t267 = extract<39:32>(v2054)
  t268 = extract<31:24>(v2054)
  t269 = extract<23:16>(v2054)
  t270 = extract<15:8>(v2054)
  t271 = extract<63:56>(v2058)
  t272 = extract<55:48>(v2058)
  t273 = extract<47:40>(v2058)
  t274 = extract<39:32>(v2058)
  t275 = extract<31:24>(v2058)
  t276 = extract<23:16>(v2058)
  t277 = extract<15:8>(v2058)
  t278 = extract<63:56>(v2056)
  t279 = extract<55:48>(v2056)
  t280 = extract<47:40>(v2056)
  t281 = extract<39:32>(v2056)
  t282 = extract<31:24>(v2056)
  t283 = extract<23:16>(v2056)
  t284 = extract<15:8>(v2056)
  t285 = extract<63:56>(v2051)
  t286 = extract<55:48>(v2051)
  t287 = extract<47:40>(v2051)
  t288 = extract<39:32>(v2051)
  t289 = extract<31:24>(v2051)
  t290 = extract<23:16>(v2051)
  t291 = extract<15:8>(v2051)
  t292 = extract<63:56>(v2053)
  t293 = extract<55:48>(v2053)
  t294 = extract<47:40>(v2053)
  t295 = extract<39:32>(v2053)
  t296 = extract<31:24>(v2053)
  t297 = extract<23:16>(v2053)
  t298 = extract<15:8>(v2053)
  t299 = extract<63:56>(v2055)
  t300 = extract<55:48>(v2055)
  t301 = extract<47:40>(v2055)
  t302 = extract<39:32>(v2055)
  t303 = extract<31:24>(v2055)
  t304 = extract<23:16>(v2055)
  t305 = extract<15:8>(v2055)
  t306 = extract<63:56>(v2057)
  t307 = extract<55:48>(v2057)
  t308 = extract<47:40>(v2057)
  t309 = extract<39:32>(v2057)
  t310 = extract<31:24>(v2057)
  t311 = extract<23:16>(v2057)
  t312 = extract<15:8>(v2057)
  t313 = extract<63:56>(v2403)
  t314 = extract<55:48>(v2403)
  t315 = extract<47:40>(v2403)
  t316 = extract<39:32>(v2403)
  t317 = extract<31:24>(v2403)
  t318 = extract<23:16>(v2403)
  t319 = extract<15:8>(v2403)
  t320 = extract<63:56>(v2059)
  t321 = extract<55:48>(v2059)
  t322 = extract<47:40>(v2059)
  t323 = extract<39:32>(v2059)
  t324 = extract<31:24>(v2059)
  t325 = extract<23:16>(v2059)
  t326 = extract<15:8>(v2059)
  t327 = extract<63:56>(v2049)
  t328 = extract<55:48>(v2049)
  t329 = extract<47:40>(v2049)
  t330 = extract<39:32>(v2049)
  t331 = extract<31:24>(v2049)
  t332 = extract<23:16>(v2049)
  t333 = extract<15:8>(v2049)
  t334 = extract<63:56>(v3673)
  t335 = extract<55:48>(v3673)
  t336 = extract<47:40>(v3673)
  t337 = extract<39:32>(v3673)
  t338 = extract<31:24>(v3673)
  t339 = extract<23:16>(v3673)
  t340 = extract<15:8>(v3673)
  t341 = extract<63:56>(v4200)
  t342 = extract<55:48>(v4200)
  t343 = extract<47:40>(v4200)
  t344 = extract<39:32>(v4200)
  t345 = extract<31:24>(v4200)
  t346 = extract<23:16>(v4200)
  t347 = extract<15:8>(v4200)
  t348 = (v4295 - v4302)
  t349 = (extract<31:0>(v4314) & extract<31:0>(v4242))
  t350 = extract<63:56>(v4317)
  t351 = extract<55:48>(v4317)
  t352 = extract<47:40>(v4317)
  t353 = extract<39:32>(v4317)
  t354 = extract<31:24>(v4316)
  t355 = extract<23:16>(v4316)
  t356 = extract<15:8>(v4316)
  t357 = extract<63:56>(v4583)
  t358 = extract<55:48>(v4583)
  t359 = extract<47:40>(v4583)
  t360 = extract<39:32>(v4583)
  t361 = extract<31:24>(v4583)
  t362 = extract<23:16>(v4583)
  t363 = extract<15:8>(v4583)
  t364 = extract<63:56>(v4454)
  t365 = extract<55:48>(v4454)
  t366 = extract<47:40>(v4454)
  t367 = extract<39:32>(v4454)
  t368 = extract<31:24>(v4454)
  t369 = extract<23:16>(v4454)
  t370 = extract<15:8>(v4454)
  t371 = extract<63:56>(v4688)
  t372 = extract<55:48>(v4688)
  t373 = extract<47:40>(v4688)
  t374 = extract<39:32>(v4688)
  t375 = extract<31:24>(v4688)
  t376 = extract<23:16>(v4688)
  t377 = extract<15:8>(v4688)
  t378 = (((v4588 == 1) ? 0x1 : 0x0) & 0x1)
  t379 = zext<?>(v4750)
  t380 = (extract<31:0>(v4708) & v4751)
  t381 = extract<63:56>(v4755)
  t382 = extract<55:48>(v4755)
  t383 = extract<47:40>(v4755)
  t384 = extract<39:32>(v4755)
  t385 = extract<31:24>(v4754)
  t386 = extract<23:16>(v4754)
  t387 = extract<15:8>(v4754)
  t388 = extract<63:56>(v4842)
  t389 = extract<55:48>(v4842)
  t390 = extract<47:40>(v4842)
  t391 = extract<39:32>(v4842)
  t392 = extract<31:24>(v4842)
  t393 = extract<23:16>(v4842)
  t394 = extract<15:8>(v4842)
  t395 = extract<63:56>(v5145)
  t396 = extract<55:48>(v5145)
  t397 = extract<47:40>(v5145)
  t398 = extract<39:32>(v5145)
  t399 = extract<31:24>(v5145)
  t400 = extract<23:16>(v5145)
  t401 = extract<15:8>(v5145)
  t402 = extract<63:56>(v5160)
  t403 = extract<55:48>(v5160)
  t404 = extract<47:40>(v5160)
  t405 = extract<39:32>(v5160)
  t406 = extract<31:24>(v5160)
  t407 = extract<23:16>(v5160)
  t408 = extract<15:8>(v5160)
  t409 = extract<63:56>(v5173)
  t410 = extract<55:48>(v5173)
  t411 = extract<47:40>(v5173)
  t412 = extract<39:32>(v5173)
  t413 = extract<31:24>(v5173)
  t414 = extract<23:16>(v5173)
  t415 = extract<15:8>(v5173)
  t416 = extract<63:56>(v5186)
  t417 = extract<55:48>(v5186)
  t418 = extract<47:40>(v5186)
  t419 = extract<39:32>(v5186)
  t420 = extract<31:24>(v5186)
  t421 = extract<23:16>(v5186)
  t422 = extract<15:8>(v5186)
  t423 = extract<63:56>(v5199)
  t424 = extract<55:48>(v5199)
  t425 = extract<47:40>(v5199)
  t426 = extract<39:32>(v5199)
  t427 = extract<31:24>(v5199)
  t428 = extract<23:16>(v5199)
  t429 = extract<15:8>(v5199)
  t430 = extract<63:56>(v5212)
  t431 = extract<55:48>(v5212)
  t432 = extract<47:40>(v5212)
  t433 = extract<39:32>(v5212)
  t434 = extract<31:24>(v5212)
  t435 = extract<23:16>(v5212)
  t436 = extract<15:8>(v5212)
  t437 = (extract<31:0>(v5274) & 0x1)
  t438 = extract<63:56>(v5285)
  t439 = extract<55:48>(v5285)
  t440 = extract<47:40>(v5285)
  t441 = extract<39:32>(v5285)
  t442 = extract<31:24>(v5284)
  t443 = extract<23:16>(v5284)
  t444 = extract<15:8>(v5284)
  t445 = extract<63:56>(v5529)
  t446 = extract<55:48>(v5529)
  t447 = extract<47:40>(v5529)
  t448 = extract<39:32>(v5529)
  t449 = extract<31:24>(v5529)
  t450 = extract<23:16>(v5529)
  t451 = extract<15:8>(v5529)
  t452 = extract<63:56>(v5597)
  t453 = extract<55:48>(v5597)
  t454 = extract<47:40>(v5597)
  t455 = extract<39:32>(v5597)
  t456 = extract<31:24>(v5597)
  t457 = extract<23:16>(v5597)
  t458 = extract<15:8>(v5597)
  t459 = extract<63:56>(v5691)
  t460 = extract<55:48>(v5691)
  t461 = extract<47:40>(v5691)
  t462 = extract<39:32>(v5691)
  t463 = extract<31:24>(v5691)
  t464 = extract<23:16>(v5691)
  t465 = extract<15:8>(v5691)
  t466 = extract<63:56>(v5714)
  t467 = extract<55:48>(v5714)
  t468 = extract<47:40>(v5714)
  t469 = extract<39:32>(v5714)
  t470 = extract<31:24>(v5714)
  t471 = extract<23:16>(v5714)
  t472 = extract<15:8>(v5714)
  t473 = extract<63:56>(v5823)
  t474 = extract<55:48>(v5823)
  t475 = extract<47:40>(v5823)
  t476 = extract<39:32>(v5823)
  t477 = extract<31:24>(v5823)
  t478 = extract<23:16>(v5823)
  t479 = extract<15:8>(v5823)
  t480 = extract<31:0>(v5885)
  t481 = (v5876 - v5869)
  t482 = (extract<31:0>(v5885) + zext<?>(v5911))
  t483 = (v5917 - (v5901 + zext<?>(v5935)))
  t484 = extract<63:56>(v6383)
  t485 = extract<55:48>(v6383)
  t486 = extract<47:40>(v6383)
  t487 = extract<39:32>(v6383)
  t488 = extract<31:24>(v6383)
  t489 = extract<23:16>(v6383)
  t490 = extract<15:8>(v6383)
  t491 = extract<63:56>(v6396)
  t492 = extract<55:48>(v6396)
  t493 = extract<47:40>(v6396)
  t494 = extract<39:32>(v6396)
  t495 = extract<31:24>(v6396)
  t496 = extract<23:16>(v6396)
  t497 = extract<15:8>(v6396)
  t498 = extract<63:56>(v6409)
  t499 = extract<55:48>(v6409)
  t500 = extract<47:40>(v6409)
  t501 = extract<39:32>(v6409)
  t502 = extract<31:24>(v6409)
  t503 = extract<23:16>(v6409)
  t504 = extract<15:8>(v6409)
  t505 = extract<63:56>(v6086)
  t506 = extract<55:48>(v6086)
  t507 = extract<47:40>(v6086)
  t508 = extract<39:32>(v6086)
  t509 = extract<31:24>(v6086)
  t510 = extract<23:16>(v6086)
  t511 = extract<15:8>(v6086)
  t512 = extract<63:56>(v6112)
  t513 = extract<55:48>(v6112)
  t514 = extract<47:40>(v6112)
  t515 = extract<39:32>(v6112)
  t516 = extract<31:24>(v6112)
  t517 = extract<23:16>(v6112)
  t518 = extract<15:8>(v6112)
  t519 = extract<63:56>(v6211)
  t520 = extract<55:48>(v6211)
  t521 = extract<47:40>(v6211)
  t522 = extract<39:32>(v6211)
  t523 = extract<31:24>(v6211)
  t524 = extract<23:16>(v6211)
  t525 = extract<15:8>(v6211)
  t526 = extract<63:56>(v6323)
  t527 = extract<55:48>(v6323)
  t528 = extract<47:40>(v6323)
  t529 = extract<39:32>(v6323)
  t530 = extract<31:24>(v6323)
  t531 = extract<23:16>(v6323)
  t532 = extract<15:8>(v6323)
  t533 = extract<63:56>(v6477)
  t534 = extract<55:48>(v6477)
  t535 = extract<47:40>(v6477)
  t536 = extract<39:32>(v6477)
  t537 = extract<31:24>(v6477)
  t538 = extract<23:16>(v6477)
  t539 = extract<15:8>(v6477)
  t540 = (((v6379 == 0) ? 0x1 : 0x0) & 0x14)
  t541 = zext<?>(v6512)
  t542 = (v6513 | v5284)
  t543 = extract<63:56>(v6590)
  t544 = extract<55:48>(v6590)
  t545 = extract<47:40>(v6590)
  t546 = extract<39:32>(v6590)
  t547 = extract<31:24>(v6590)
  t548 = extract<23:16>(v6590)
  t549 = extract<15:8>(v6590)
  t550 = extract<63:56>(v6697)
  t551 = extract<55:48>(v6697)
  t552 = extract<47:40>(v6697)
  t553 = extract<39:32>(v6697)
  t554 = extract<31:24>(v6697)
  t555 = extract<23:16>(v6697)
  t556 = extract<15:8>(v6697)
  t557 = extract<63:56>(v6741)
  t558 = extract<55:48>(v6741)
  t559 = extract<47:40>(v6741)
  t560 = extract<39:32>(v6741)
  t561 = extract<31:24>(v6741)
  t562 = extract<23:16>(v6741)
  t563 = extract<15:8>(v6741)
  t564 = extract<63:56>(v6856)
  t565 = extract<55:48>(v6856)
  t566 = extract<47:40>(v6856)
  t567 = extract<39:32>(v6856)
  t568 = extract<31:24>(v6856)
  t569 = extract<23:16>(v6856)
  t570 = extract<15:8>(v6856)
  t571 = extract<63:56>(v6888)
  t572 = extract<55:48>(v6888)
  t573 = extract<47:40>(v6888)
  t574 = extract<39:32>(v6888)
  t575 = extract<31:24>(v6888)
  t576 = extract<23:16>(v6888)
  t577 = extract<15:8>(v6888)
  t578 = extract<7:0>(v7152)
  t579 = (0x2 * extract<7:0>(v7152))
  t580 = (0x3 * extract<7:0>(v7152))
  t581 = (0x4 * extract<7:0>(v7152))
  t582 = (0x5 * extract<7:0>(v7152))
  t583 = (0x6 * extract<7:0>(v7152))
  t584 = (0x7 * extract<7:0>(v7152))
  t585 = (0x8 * extract<7:0>(v7152))
  t586 = (0x9 * extract<7:0>(v7152))
  t587 = (0xa * extract<7:0>(v7152))
  t588 = (0xb * extract<7:0>(v7152))
  t589 = (0xc * extract<7:0>(v7152))
  t590 = (0xd * extract<7:0>(v7152))
  t591 = (0xe * extract<7:0>(v7152))
  t592 = (0xf * extract<7:0>(v7152))
  t593 = (0x10 * extract<7:0>(v7152))
  t594 = (0x11 * extract<7:0>(v7152))
  t595 = (0x12 * extract<7:0>(v7152))
  t596 = (0x13 * extract<7:0>(v7152))
  t597 = (0x14 * extract<7:0>(v7152))
  t598 = (0x15 * extract<7:0>(v7152))
  t599 = (0x16 * extract<7:0>(v7152))
  t600 = (0x17 * extract<7:0>(v7152))
  t601 = (0x18 * extract<7:0>(v7152))
  t602 = (0x19 * extract<7:0>(v7152))
  t603 = (0x1a * extract<7:0>(v7152))
  t604 = (0x1b * extract<7:0>(v7152))
  t605 = (0x1c * extract<7:0>(v7152))
  t606 = (0x1d * extract<7:0>(v7152))
  t607 = (0x1e * extract<7:0>(v7152))
  t608 = (0x1f * extract<7:0>(v7152))
  t609 = (0x20 * extract<7:0>(v7152))
  t610 = (0x21 * extract<7:0>(v7152))
  t611 = (0x22 * extract<7:0>(v7152))
  t612 = (0x23 * extract<7:0>(v7152))
  t613 = (0x24 * extract<7:0>(v7152))
  t614 = (0x25 * extract<7:0>(v7152))
  t615 = (0x26 * extract<7:0>(v7152))
  t616 = (0x27 * extract<7:0>(v7152))
  t617 = (0x28 * extract<7:0>(v7152))
  t618 = (0x29 * extract<7:0>(v7152))
  t619 = (0x2a * extract<7:0>(v7152))
  t620 = (0x2b * extract<7:0>(v7152))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1410fd29a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1407eda6f: mov rbp, rsp
    rbp = v2791;

    // 0x1407eda79: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x1407eda81: mov r11, qword ptr [r12 + 0x1a8]
    r11 = v2752;

    // 0x1407edabb: mov r14, qword ptr [r12 + 0xf0]
    r14 = v2406;

    // 0x1407edaca: mov rdx, rax
    rdx = v2861;

    // 0x1407edad4: mov rcx, rdx
    rcx = v2876;

    // 0x1407edae7: imul rsi, r15
    rsi = v2896;

    // 0x1407edb25: mov r10, r14
    r10 = v2859;

    // 0x1407edb28: xor r10, r9
    r10 = v2973;

    // 0x1407edb2f: mov rcx, r10
    rcx = v2984;

    // 0x1407edb36: mov r8, r10
    r8 = v2984;

    // 0x1407edb51: mov r10, r14
    r10 = v2859;

    // 0x1407edb54: xor r10, r9
    r10 = v3024;

    // 0x1407edb5b: mov rcx, r10
    rcx = v3035;

    // 0x1407edb62: mov rbx, r10
    rbx = v3035;

    // 0x1407edb76: mov r13, rbx
    r13 = v3071;

    // 0x1407edb83: mov r10, r14
    r10 = v2859;

    // 0x1407edb86: xor r10, r9
    r10 = v3084;

    // 0x1407edb8d: mov rcx, r10
    rcx = v3095;

    // 0x1407edb94: mov rbx, r10
    rbx = v3095;

    // 0x1407edbd3: mov r10, r14
    r10 = v2859;

    // 0x1407edbd6: xor r10, r9
    r10 = v3178;

    // 0x1407edbdd: mov rcx, r10
    rcx = v3189;

    // 0x1407edbe4: mov rbx, r10
    rbx = v3189;

    // 0x1407edc11: mov r10, r9
    r10 = v3247;

    // 0x1407edc34: or r8, rsi
    r8 = v3298;

    // 0x1407edc45: mov rsi, r9
    rsi = v3312;

    // 0x1407edc48: or rsi, rcx
    rsi = v3330;

    // 0x1407edc4f: or r8, rsi
    r8 = v3305;

    // 0x1407edc63: imul rcx, r8
    rcx = v3381;

    // 0x1407edc74: mov r9, rsi
    r9 = v3389;

    // 0x1407edc94: mov r8, r15
    r8 = v2857;

    // 0x1407edc9b: imul rcx, r15
    rcx = v3418;

    // 0x1407edc9f: mov r15, qword ptr [rbp - 0x80]
    r15 = v2813;

    // 0x1407edcb6: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x1407edcd8: imul rcx, r8
    rcx = v3501;

    // 0x1407edd02: mov r10, rsi
    r10 = v3556;

    // 0x1407edd05: imul r8, rdi
    r8 = v3540;

    // 0x1407edd09: mov rsi, r14
    rsi = v2859;

    // 0x1407edd1a: mov rax, rsi
    rax = v3572;

    // 0x1407edd20: mov rcx, rax
    rcx = v3583;

    // 0x1407edd5e: imul r9, qword ptr [r12 + 0x100]
    r9 = v2055;

    // 0x1407edd7b: add rax, rcx
    rax = v3588;

    // 0x1407edd83: mov r10, rax
    r10 = v3697;

    // 0x1407edd97: mov rdx, rax
    rdx = v3697;

    // 0x1407edda7: add r8, r8
    r8 = v3749;

    // 0x1407eddb7: add r8, rax
    r8 = v3697;

    // 0x1407eddda: mov rax, r10
    rax = v3729;

    // 0x1407ede08: imul rcx, rdi
    rcx = v3919;

    // 0x1407ede23: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x1407ede35: mov rsi, rcx
    rsi = v3960;

    // 0x1407ede38: mov r14, rcx
    r14 = v3960;

    // 0x1407ede3b: xor rsi, rax
    rsi = t1;

    // 0x1407ede3e: imul rsi, rax
    rsi = t2;

    // 0x1407ede42: mov rcx, rsi
    rcx = v3975;

    // 0x1407ede45: shr rcx, 0x3c
    rcx = t3;

    // 0x1407ede49: mov r9, rsi
    r9 = v3975;

    // 0x1407ede4c: shr r9, 0x20
    r9 = t4;

    // 0x1407ede50: shr r9, cl
    r9 = t5;

    // 0x1407ede5d: mov r8, r14
    r8 = v3966;

    // 0x1407ede60: xor r8, rdi
    r8 = t6;

    // 0x1407ede63: imul r8, rdi
    r8 = t7;

    // 0x1407ede67: mov rcx, r8
    rcx = v4015;

    // 0x1407ede6a: shr rcx, 0x3c
    rcx = t8;

    // 0x1407ede6e: mov rdx, r8
    rdx = v4015;

    // 0x1407ede71: shr rdx, 0x20
    rdx = t9;

    // 0x1407ede75: shr rdx, cl
    rdx = t10;

    // 0x1407ede78: xor r9, rsi
    r9 = t11;

    // 0x1407ede7b: imul r9, rax
    r9 = t12;

    // 0x1407ede7f: xor rdx, r8
    rdx = t13;

    // 0x1407ede82: imul rdx, rdi
    rdx = t14;

    // 0x1407ede90: mov rdi, r14
    rdi = v3966;

    // 0x1407ede93: xor rdi, rsi
    rdi = t15;

    // 0x1407ede96: imul rdi, rsi
    rdi = t16;

    // 0x1407ede9a: mov rcx, rdi
    rcx = v4077;

    // 0x1407ede9d: shr rcx, 0x3c
    rcx = t17;

    // 0x1407edea1: mov rax, rdi
    rax = v4077;

    // 0x1407edea4: shr rax, 0x20
    rax = t18;

    // 0x1407edea8: shr rax, cl
    rax = t19;

    // 0x1407edeab: xor rax, rdi
    rax = t20;

    // 0x1407edeae: imul rax, rsi
    rax = t21;

    // 0x1407edeb2: xor rax, rdx
    rax = t22;

    // 0x1407edebf: mov rdi, r14
    rdi = v3966;

    // 0x1407edec2: xor rdi, rsi
    rdi = t23;

    // 0x1407edec5: imul rdi, rsi
    rdi = t24;

    // 0x1407edec9: mov rcx, rdi
    rcx = v4135;

    // 0x1407edecc: shr rcx, 0x3c
    rcx = t25;

    // 0x1407eded0: mov r8, rdi
    r8 = v4135;

    // 0x1407eded3: shr r8, 0x20
    r8 = t26;

    // 0x1407eded7: shr r8, cl
    r8 = t27;

    // 0x1407edee4: xor rcx, rax
    rcx = t28;

    // 0x1407edee7: xor r8, rdi
    r8 = t29;

    // 0x1407edeea: imul r8, rsi
    r8 = t30;

    // 0x1407edeee: xor r8, rdx
    r8 = t31;

    // 0x1407edefb: xor rdi, r8
    rdi = t32;

    // 0x1407edefe: xor r9, rdx
    r9 = t33;

    // 0x1407edf12: add rax, r9
    rax = t34;

    // 0x1407edf17: or rdi, rcx
    rdi = t35;

    // 0x1407edf1a: sete sil
    rsi = t36;

    // 0x1407edf28: mov r8, r14
    r8 = v3966;

    // 0x1407edf2b: xor r8, rdi
    r8 = t37;

    // 0x1407edf2e: imul r8, rdi
    r8 = t38;

    // 0x1407edf32: mov rcx, r8
    rcx = v4255;

    // 0x1407edf35: shr rcx, 0x3c
    rcx = t39;

    // 0x1407edf39: mov r9, r8
    r9 = v4255;

    // 0x1407edf3c: shr r9, 0x20
    r9 = t40;

    // 0x1407edf40: shr r9, cl
    r9 = t41;

    // 0x1407edf43: xor r9, r8
    r9 = t42;

    // 0x1407edf46: imul r9, rdi
    r9 = t43;

    // 0x1407edf4a: xor r9, rdx
    r9 = t44;

    // 0x1407edf5f: sete cl
    rcx = t45;

    // 0x1407edf62: and ecx, esi
    rcx = t46;

    // 0x1407edf64: mov r10, rcx
    r10 = v4317;

    // 0x1407edf6b: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x1407edf7d: mov rdi, rcx
    rdi = v4337;

    // 0x1407edf80: mov rbx, rcx
    rbx = v4337;

    // 0x1407edf83: xor rdi, rsi
    rdi = t47;

    // 0x1407edf86: imul rdi, rsi
    rdi = t48;

    // 0x1407edf8a: mov rcx, rdi
    rcx = v4352;

    // 0x1407edf8d: shr rcx, 0x3c
    rcx = t49;

    // 0x1407edf91: mov rdx, rdi
    rdx = v4352;

    // 0x1407edf94: shr rdx, 0x20
    rdx = t50;

    // 0x1407edf98: shr rdx, cl
    rdx = t51;

    // 0x1407edf9b: xor rdx, rdi
    rdx = t52;

    // 0x1407edfa8: mov r9, rbx
    r9 = v4343;

    // 0x1407edfab: xor r9, r8
    r9 = t53;

    // 0x1407edfae: imul r9, r8
    r9 = t54;

    // 0x1407edfb2: mov rcx, r9
    rcx = v4399;

    // 0x1407edfb5: shr rcx, 0x3c
    rcx = t55;

    // 0x1407edfb9: mov rdi, r9
    rdi = v4399;

    // 0x1407edfbc: shr rdi, 0x20
    rdi = t56;

    // 0x1407edfc0: shr rdi, cl
    rdi = t57;

    // 0x1407edfc3: imul rdx, rsi
    rdx = t58;

    // 0x1407edfc7: xor rdi, r9
    rdi = t59;

    // 0x1407edfca: imul rdi, r8
    rdi = t60;

    // 0x1407edfce: xor rdi, rdx
    rdi = t61;

    // 0x1407edfdb: mov r8, rbx
    r8 = v4343;

    // 0x1407edfde: mov r15, rbx
    r15 = v4343;

    // 0x1407edfe1: xor r8, rsi
    r8 = t62;

    // 0x1407edfe4: imul r8, rsi
    r8 = t63;

    // 0x1407edfe8: mov rcx, r8
    rcx = v4463;

    // 0x1407edfeb: shr rcx, 0x3c
    rcx = t64;

    // 0x1407edfef: mov r9, r8
    r9 = v4463;

    // 0x1407edff2: shr r9, 0x20
    r9 = t65;

    // 0x1407edff6: shr r9, cl
    r9 = t66;

    // 0x1407ee003: xor rcx, rdi
    rcx = t67;

    // 0x1407ee006: xor r9, r8
    r9 = t68;

    // 0x1407ee009: imul r9, rsi
    r9 = t69;

    // 0x1407ee00d: xor r9, rdx
    r9 = t70;

    // 0x1407ee01a: xor rsi, r9
    rsi = t71;

    // 0x1407ee01d: mov r8, rsi
    r8 = v4521;

    // 0x1407ee020: imul rax, r10
    rax = t72;

    // 0x1407ee024: mov r10, qword ptr [rbp - 0x10]
    r10 = v2857;

    // 0x1407ee03f: sub rdi, rax
    rdi = t73;

    // 0x1407ee049: imul rdi, rsi
    rdi = v4558;

    // 0x1407ee04d: or r8, rcx
    r8 = t74;

    // 0x1407ee057: sete bl
    rbx = t75;

    // 0x1407ee064: mov r8, r15
    r8 = v4454;

    // 0x1407ee06e: xor r8, rsi
    r8 = t76;

    // 0x1407ee071: imul r8, rsi
    r8 = t77;

    // 0x1407ee075: mov rcx, r8
    rcx = v4625;

    // 0x1407ee078: shr rcx, 0x3c
    rcx = t78;

    // 0x1407ee07c: mov r9, r8
    r9 = v4625;

    // 0x1407ee07f: shr r9, 0x20
    r9 = t79;

    // 0x1407ee083: shr r9, cl
    r9 = t80;

    // 0x1407ee086: and bl, r10b
    rbx = t81;

    // 0x1407ee089: xor r9, r8
    r9 = t82;

    // 0x1407ee08c: imul r9, rsi
    r9 = t83;

    // 0x1407ee090: xor r9, rdx
    r9 = t84;

    // 0x1407ee09f: xor rsi, r9
    rsi = t85;

    // 0x1407ee0a9: sete cl
    rcx = t86;

    // 0x1407ee0ac: mov r10, rcx
    r10 = v4706;

    // 0x1407ee0b9: mov r8, r15
    r8 = v4454;

    // 0x1407ee0bc: xor r8, rsi
    r8 = t87;

    // 0x1407ee0bf: imul r8, rsi
    r8 = t88;

    // 0x1407ee0c3: mov rcx, r8
    rcx = v4721;

    // 0x1407ee0c6: shr rcx, 0x3c
    rcx = t89;

    // 0x1407ee0ca: mov r9, r8
    r9 = v4721;

    // 0x1407ee0cd: shr r9, 0x20
    r9 = t90;

    // 0x1407ee0d1: shr r9, cl
    r9 = t91;

    // 0x1407ee0d4: movzx ecx, bl
    rcx = t92;

    // 0x1407ee0d7: and r10d, ecx
    r10 = t93;

    // 0x1407ee0de: xor r9, r8
    r9 = t94;

    // 0x1407ee0e1: imul r9, rsi
    r9 = t95;

    // 0x1407ee0e5: xor r9, rdx
    r9 = t96;

    // 0x1407ee0e8: add rdi, rax
    rdi = t97;

    // 0x1407ee0eb: sub r9, rdi
    r9 = t98;

    // 0x1407ee0f8: add rsi, r9
    rsi = t99;

    // 0x1407ee0fb: imul rsi, r10
    rsi = t100;

    // 0x1407ee11b: mov r10, r14
    r10 = v3966;

    // 0x1407ee11e: mov r8, r14
    r8 = v3966;

    // 0x1407ee121: xor r8, rdx
    r8 = t101;

    // 0x1407ee124: imul r8, rdx
    r8 = t102;

    // 0x1407ee128: mov rcx, r8
    rcx = v4853;

    // 0x1407ee12b: shr rcx, 0x3c
    rcx = t103;

    // 0x1407ee12f: mov rax, r8
    rax = v4853;

    // 0x1407ee132: shr rax, 0x20
    rax = t104;

    // 0x1407ee136: shr rax, cl
    rax = t105;

    // 0x1407ee139: xor rax, r8
    rax = t106;

    // 0x1407ee146: xor r14, r9
    r14 = t107;

    // 0x1407ee149: imul r14, r9
    r14 = t108;

    // 0x1407ee14d: mov rcx, r14
    rcx = v4898;

    // 0x1407ee150: shr rcx, 0x3c
    rcx = t109;

    // 0x1407ee154: mov r8, r14
    r8 = v4898;

    // 0x1407ee157: shr r8, 0x20
    r8 = t110;

    // 0x1407ee15b: shr r8, cl
    r8 = t111;

    // 0x1407ee15e: imul rax, rdx
    rax = t112;

    // 0x1407ee162: xor r8, r14
    r8 = t113;

    // 0x1407ee165: imul r8, r9
    r8 = t114;

    // 0x1407ee169: xor r8, rax
    r8 = t115;

    // 0x1407ee176: mov r9, r10
    r9 = v4842;

    // 0x1407ee180: xor r9, rdx
    r9 = t116;

    // 0x1407ee183: imul r9, rdx
    r9 = t117;

    // 0x1407ee187: mov rcx, r9
    rcx = v4971;

    // 0x1407ee18a: shr rcx, 0x3c
    rcx = t118;

    // 0x1407ee18e: mov r14, r9
    r14 = v4971;

    // 0x1407ee191: shr r14, 0x20
    r14 = t119;

    // 0x1407ee195: shr r14, cl
    r14 = t120;

    // 0x1407ee1a2: xor rcx, r8
    rcx = t121;

    // 0x1407ee1a5: xor r14, r9
    r14 = t122;

    // 0x1407ee1a8: imul r14, rdx
    r14 = t123;

    // 0x1407ee1ac: xor r14, rax
    r14 = t124;

    // 0x1407ee1b9: xor rdx, r14
    rdx = t125;

    // 0x1407ee1bc: or rdx, rcx
    rdx = t126;

    // 0x1407ee1c9: mov r9, r10
    r9 = v4842;

    // 0x1407ee1cc: xor r9, r8
    r9 = t127;

    // 0x1407ee1cf: imul r9, r8
    r9 = t128;

    // 0x1407ee1d3: mov rcx, r9
    rcx = v5054;

    // 0x1407ee1d6: shr rcx, 0x3c
    rcx = t129;

    // 0x1407ee1da: mov r14, r9
    r14 = v5054;

    // 0x1407ee1dd: shr r14, 0x20
    r14 = t130;

    // 0x1407ee1e1: shr r14, cl
    r14 = t131;

    // 0x1407ee1e4: xor r14, r9
    r14 = t132;

    // 0x1407ee1e7: imul r14, r8
    r14 = t133;

    // 0x1407ee1eb: xor r14, rax
    r14 = t134;

    // 0x1407ee1f8: xor rax, r14
    rax = t135;

    // 0x1407ee1fb: or rax, rdx
    rax = t136;

    // 0x1407ee1fe: mov rcx, r12
    rcx = v2673;

    // 0x1407ee208: mov r14, qword ptr [r12]
    r14 = v2710;

    // 0x1407ee213: mov r10, qword ptr [r12 + 8]
    r10 = v2048;

    // 0x1407ee218: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1407ee226: mov rax, qword ptr [rcx + 0x50]
    rax = v2054;

    // 0x1407ee231: mov rax, qword ptr [rcx + 0xe8]
    rax = v2051;

    // 0x1407ee23f: mov rax, qword ptr [rcx + 0x120]
    rax = v2057;

    // 0x1407ee24d: mov rax, qword ptr [rcx + 0x150]
    rax = v2403;

    // 0x1407ee258: mov rax, qword ptr [rcx + 0x170]
    rax = v2049;

    // 0x1407ee287: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2916;

    // 0x1407ee2a9: setne cl
    rcx = t137;

    // 0x1407ee2ac: add rsi, rdi
    rsi = t138;

    // 0x1407ee2af: and ecx, ebx
    rcx = t139;

    // 0x1407ee2b5: mov rax, qword ptr [rbp - 0x28]
    rax = v3247;

    // 0x1407ee2c5: sub rdi, rsi
    rdi = t140;

    // 0x1407ee2c8: imul rdi, rcx
    rdi = t141;

    // 0x1407ee2cc: lea rcx, [rsi + rdi]
    rcx = t142;

    // 0x1407ee2da: sub rbx, rcx
    rbx = t143;

    // 0x1407ee2e1: mov r15, rax
    r15 = v5305;

    // 0x1407ee2e4: add rcx, rbx
    rcx = v5326;

    // 0x1407ee2f1: sub rax, rcx
    rax = t144;

    // 0x1407ee2fe: mov r13, qword ptr [rbp - 0x78]
    r13 = v2859;

    // 0x1407ee302: xor r13, r8
    r13 = v5362;

    // 0x1407ee309: mov rcx, r13
    rcx = v5373;

    // 0x1407ee310: mov r9, r13
    r9 = v5373;

    // 0x1407ee329: mov r11, qword ptr [rbp - 0x30]
    r11 = v3330;

    // 0x1407ee32d: imul rax, r11
    rax = v5354;

    // 0x1407ee331: mov rcx, r9
    rcx = v5413;

    // 0x1407ee334: sub rcx, rsi
    rcx = t145;

    // 0x1407ee337: sub rcx, rdi
    rcx = t146;

    // 0x1407ee33a: sub rcx, rbx
    rcx = v5447;

    // 0x1407ee33d: sub rcx, rax
    rcx = t147;

    // 0x1407ee34a: add r8, rcx
    r8 = t148;

    // 0x1407ee34d: add rsi, r14
    rsi = t149;

    // 0x1407ee350: add rsi, rdi
    rsi = t150;

    // 0x1407ee353: add rsi, rbx
    rsi = v5489;

    // 0x1407ee356: add rsi, rax
    rsi = t151;

    // 0x1407ee363: add rax, rsi
    rax = t152;

    // 0x1407ee366: mov r9, qword ptr [rbp - 0x38]
    r9 = v3312;

    // 0x1407ee36e: add rax, r8
    rax = v5515;

    // 0x1407ee375: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v2815;

    // 0x1407ee384: mov rax, rdx
    rax = v5255;

    // 0x1407ee38a: sub r10, rax
    r10 = v5143;

    // 0x1407ee38d: mov rdi, r15
    rdi = v5342;

    // 0x1407ee390: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4566;

    // 0x1407ee394: or r15, rcx
    r15 = v5586;

    // 0x1407ee397: mov r14, qword ptr [rbp - 0x60]
    r14 = v4755;

    // 0x1407ee39b: or r14, qword ptr [rbp - 0x68]
    r14 = t153;

    // 0x1407ee39f: mov rbx, qword ptr [rbp - 0x40]
    rbx = v5285;

    // 0x1407ee3a3: mov r8, rbx
    r8 = v5604;

    // 0x1407ee3a6: or r8, r15
    r8 = t154;

    // 0x1407ee3a9: or r8, r14
    r8 = t155;

    // 0x1407ee3b3: imul r8, r10
    r8 = t156;

    // 0x1407ee3b7: add r8, rax
    r8 = v5633;

    // 0x1407ee3c8: sub r12, r8
    r12 = t157;

    // 0x1407ee3cb: imul r12, r11
    r12 = v5651;

    // 0x1407ee3cf: sub rax, r8
    rax = t158;

    // 0x1407ee3d2: sub rax, r12
    rax = t159;

    // 0x1407ee3d5: add r12, r8
    r12 = t160;

    // 0x1407ee3dc: add r12, rax
    r12 = v5679;

    // 0x1407ee3e6: mov r9, qword ptr [rbp - 0x10]
    r9 = v5145;

    // 0x1407ee3ea: mov r11, qword ptr [rbp - 0x48]
    r11 = v5199;

    // 0x1407ee3ee: sub r9, r11
    r9 = t161;

    // 0x1407ee3f1: mov r8, r14
    r8 = v5597;

    // 0x1407ee3f4: or r8, rcx
    r8 = t162;

    // 0x1407ee3f7: mov rax, r8
    rax = v5724;

    // 0x1407ee3fa: imul rax, r9
    rax = t163;

    // 0x1407ee411: sub r10, r11
    r10 = t164;

    // 0x1407ee414: sub r10, rax
    r10 = t165;

    // 0x1407ee417: sub r9, rax
    r9 = t166;

    // 0x1407ee41a: add rax, r11
    rax = t167;

    // 0x1407ee41d: imul r10, rbx
    r10 = t168;

    // 0x1407ee421: mov r12, rbx
    r12 = v5604;

    // 0x1407ee424: add rax, r10
    rax = t169;

    // 0x1407ee427: sub r9, r10
    r9 = t170;

    // 0x1407ee42a: mov r11, qword ptr [rbp - 0x70]
    r11 = v3345;

    // 0x1407ee42e: mov r10, r11
    r10 = v5808;

    // 0x1407ee431: or r10, rdi
    r10 = v5810;

    // 0x1407ee434: imul r9, r10
    r9 = v5800;

    // 0x1407ee438: add r9, rax
    r9 = t171;

    // 0x1407ee442: mov r10, rdx
    r10 = v5255;

    // 0x1407ee445: mov r14, qword ptr [rbp - 0x98]
    r14 = v5160;

    // 0x1407ee44c: or r10, r14
    r10 = v5844;

    // 0x1407ee44f: lea rax, [rdx + r14]
    rax = v5844;

    // 0x1407ee453: mov rbx, rax
    rbx = v5853;

    // 0x1407ee463: mov r13, r14
    r13 = v5844;

    // 0x1407ee466: and r13, r10
    r13 = t172;

    // 0x1407ee469: and rbx, r10
    rbx = t173;

    // 0x1407ee46c: mov r9, r14
    r9 = v5844;

    // 0x1407ee46f: shr r9, 0x24
    r9 = t174;

    // 0x1407ee479: or ecx, r9d
    rcx = t175;

    // 0x1407ee47f: adc edx, r9d
    rdx = t176;

    // 0x1407ee488: sbb edx, ecx
    rdx = t177;

    // 0x1407ee494: mov r9, qword ptr [rbp - 0x110]
    r9 = v3590;

    // 0x1407ee49b: mov r10, qword ptr [rbp - 0x108]
    r10 = v3941;

    // 0x1407ee4a6: shl rdx, 0x24
    rdx = t178;

    // 0x1407ee4aa: or rdx, rax
    rdx = v5967;

    // 0x1407ee4ad: sub r14, rdx
    r14 = t179;

    // 0x1407ee4b0: mov r13, r12
    r13 = v5790;

    // 0x1407ee4b3: or r8, r12
    r8 = t180;

    // 0x1407ee4b6: imul r8, r14
    r8 = t181;

    // 0x1407ee4c7: mov r10, rsi
    r10 = v5548;

    // 0x1407ee4ca: sub rax, rdx
    rax = t182;

    // 0x1407ee4cd: sub rax, r8
    rax = t183;

    // 0x1407ee4da: add rcx, rax
    rcx = t184;

    // 0x1407ee4dd: sub r14, r8
    r14 = t185;

    // 0x1407ee4e0: lea rax, [r8 + rdx]
    rax = t186;

    // 0x1407ee4e8: mov r9, rdi
    r9 = v5584;

    // 0x1407ee4ef: add rax, rcx
    rax = v6047;

    // 0x1407ee4f2: sub r14, rcx
    r14 = v6039;

    // 0x1407ee4f5: imul r14, r11
    r14 = v6074;

    // 0x1407ee4f9: add r14, rax
    r14 = t187;

    // 0x1407ee506: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3363;

    // 0x1407ee50d: imul rax, rcx
    rax = v6094;

    // 0x1407ee51e: imul r12, qword ptr [rbp - 0xb8]
    r12 = v4842;

    // 0x1407ee530: imul rax, rcx
    rax = v6116;

    // 0x1407ee541: imul rbx, qword ptr [rbp - 0x120]
    rbx = v3470;

    // 0x1407ee549: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3330;

    // 0x1407ee550: or r15, r13
    r15 = t188;

    // 0x1407ee553: mov r11, r13
    r11 = v5989;

    // 0x1407ee556: or r15, qword ptr [rbp - 0x88]
    r15 = t189;

    // 0x1407ee567: mov rax, qword ptr [rbp - 0xb0]
    rax = v5173;

    // 0x1407ee56e: imul rsi, rax
    rsi = t190;

    // 0x1407ee572: sub rax, rdx
    rax = t191;

    // 0x1407ee575: imul rax, r15
    rax = t192;

    // 0x1407ee579: sub rsi, rdx
    rsi = t193;

    // 0x1407ee57c: sub rsi, rax
    rsi = t194;

    // 0x1407ee57f: mov r13, qword ptr [rbp - 0x38]
    r13 = v3312;

    // 0x1407ee587: add rsi, rax
    rsi = v6177;

    // 0x1407ee58a: add rsi, rdx
    rsi = t195;

    // 0x1407ee597: mov r8, qword ptr [rbp - 0xc0]
    r8 = v5225;

    // 0x1407ee5a2: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2859;

    // 0x1407ee5a6: sub rax, rcx
    rax = v6223;

    // 0x1407ee5a9: imul rax, r11
    rax = t196;

    // 0x1407ee5ad: add rax, rcx
    rax = v6237;

    // 0x1407ee5be: sub rcx, rax
    rcx = t197;

    // 0x1407ee5c5: add rcx, rax
    rcx = v6241;

    // 0x1407ee5d2: mov rax, qword ptr [rbp - 0x118]
    rax = v3883;

    // 0x1407ee5dd: sub rax, rcx
    rax = t198;

    // 0x1407ee5e0: imul rax, rdi
    rax = v6283;

    // 0x1407ee5e4: sub rdx, rcx
    rdx = t199;

    // 0x1407ee5e7: add rcx, rax
    rcx = t200;

    // 0x1407ee5ea: sub rdx, rax
    rdx = t201;

    // 0x1407ee5f1: add rdx, rcx
    rdx = v6303;

    // 0x1407ee5f4: mov rdi, qword ptr [rbp - 0x50]
    rdi = v5238;

    // 0x1407ee5ff: mov r13, r10
    r13 = v6011;

    // 0x1407ee605: mov r8, qword ptr [rbp - 0xd0]
    r8 = v5186;

    // 0x1407ee60c: mov rax, r8
    rax = v6351;

    // 0x1407ee60f: sub rax, rdi
    rax = t202;

    // 0x1407ee619: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v4688;

    // 0x1407ee620: or rcx, qword ptr [rbp - 0xf8]
    rcx = t203;

    // 0x1407ee627: mov r11, qword ptr [rbp - 0xc8]
    r11 = v2673;

    // 0x1407ee62e: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5529;

    // 0x1407ee635: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v5691;

    // 0x1407ee640: mov rcx, qword ptr [rbp - 0x90]
    rcx = v5823;

    // 0x1407ee66b: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3673;

    // 0x1407ee679: setne cl
    rcx = t204;

    // 0x1407ee686: imul rdx, r8
    rdx = t205;

    // 0x1407ee68a: or cl, r9b
    rcx = t204;

    // 0x1407ee68d: and cl, r10b
    rcx = t206;

    // 0x1407ee690: movzx ecx, cl
    rcx = t207;

    // 0x1407ee693: mov r10, qword ptr [rbp - 0x40]
    r10 = v5285;

    // 0x1407ee697: or ecx, r10d
    rcx = t208;

    // 0x1407ee69a: imul rcx, rax
    rcx = t209;

    // 0x1407ee69e: sub rdx, rdi
    rdx = t210;

    // 0x1407ee6a1: add rdi, rcx
    rdi = t211;

    // 0x1407ee6a4: sub rdx, rcx
    rdx = t212;

    // 0x1407ee6a7: sub rax, rcx
    rax = t213;

    // 0x1407ee6aa: mov r8, qword ptr [rbp - 0x28]
    r8 = v5584;

    // 0x1407ee6b2: add rdi, rdx
    rdi = v6538;

    // 0x1407ee6b5: sub rax, rdx
    rax = v6554;

    // 0x1407ee6b8: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3345;

    // 0x1407ee6bc: imul rax, rdx
    rax = v6576;

    // 0x1407ee6c0: add rax, rdi
    rax = t214;

    // 0x1407ee6e4: xor rcx, qword ptr [rbp - 0x100]
    rcx = t215;

    // 0x1407ee6f5: imul rax, rcx
    rax = t216;

    // 0x1407ee6f9: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5714;

    // 0x1407ee6fd: imul rsi, r10
    rsi = t217;

    // 0x1407ee701: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5199;

    // 0x1407ee705: sub rax, rcx
    rax = t218;

    // 0x1407ee708: sub rax, rsi
    rax = t219;

    // 0x1407ee70f: add rax, rsi
    rax = v6643;

    // 0x1407ee712: add rcx, rax
    rcx = t220;

    // 0x1407ee715: neg rax
    rax = t221;

    // 0x1407ee718: imul rax, rdx
    rax = v6685;

    // 0x1407ee71c: add rax, rcx
    rax = t222;

    // 0x1407ee726: mov rax, qword ptr [rbp - 0xe8]
    rax = v5212;

    // 0x1407ee72d: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v5259;

    // 0x1407ee734: sub rax, rcx
    rax = v6716;

    // 0x1407ee737: mov rbx, qword ptr [rbp - 0x38]
    rbx = v3312;

    // 0x1407ee73b: or r15, rbx
    r15 = v6154;

    // 0x1407ee73e: imul r15, rax
    r15 = t223;

    // 0x1407ee742: add r15, rcx
    r15 = v6737;

    // 0x1407ee756: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v5130;

    // 0x1407ee760: imul rax, r10
    rax = t224;

    // 0x1407ee771: sub rdx, rax
    rdx = t225;

    // 0x1407ee77e: add rsi, rdx
    rsi = t226;

    // 0x1407ee781: add rdx, qword ptr [rbp - 0x20]
    rdx = t227;

    // 0x1407ee789: sub rdx, rsi
    rdx = v6804;

    // 0x1407ee796: add rdi, rdx
    rdi = t228;

    // 0x1407ee799: add rsi, rax
    rsi = v6772;

    // 0x1407ee7a6: add rax, rsi
    rax = t229;

    // 0x1407ee7ad: add rax, rdi
    rax = v6844;

    // 0x1407ee7c8: add rcx, qword ptr [rbp - 0x128]
    rcx = t230;

    // 0x1407ee7e0: mov rdx, qword ptr [rbp - 0x68]
    rdx = v4317;

    // 0x1407ee7e4: imul rax, rdx
    rax = t231;

    // 0x1407ee7f2: imul rcx, rdx
    rcx = t232;

    // 0x1407ee800: add rdx, rcx
    rdx = t233;

    // 0x1407ee803: mov rsi, qword ptr [rbp - 0x60]
    rsi = v4755;

    // 0x1407ee807: or rsi, qword ptr [rbp - 0x58]
    rsi = t234;

    // 0x1407ee80b: imul rsi, rdx
    rsi = t235;

    // 0x1407ee80f: sub rcx, rsi
    rcx = t236;

    // 0x1407ee812: mov r9, rsi
    r9 = v6940;

    // 0x1407ee81f: lea rsi, [rcx + rdx]
    rsi = t237;

    // 0x1407ee823: imul rsi, r10
    rsi = t238;

    // 0x1407ee827: sub rcx, rsi
    rcx = t239;

    // 0x1407ee834: add rdi, rcx
    rdi = t240;

    // 0x1407ee83b: sub rcx, rdi
    rcx = v6962;

    // 0x1407ee848: add r8, rcx
    r8 = t241;

    // 0x1407ee84b: imul r8, qword ptr [rbp - 0x30]
    r8 = v6994;

    // 0x1407ee850: sub rcx, r8
    rcx = t242;

    // 0x1407ee853: add rcx, rdx
    rcx = t243;

    // 0x1407ee85a: add rax, qword ptr [rbp - 0x80]
    rax = t244;

    // 0x1407ee85e: add rax, r9
    rax = t245;

    // 0x1407ee861: add rax, rsi
    rax = t246;

    // 0x1407ee864: add rax, rdi
    rax = v7042;

    // 0x1407ee867: add rax, r8
    rax = t247;

    // 0x1407ee86a: add rax, rcx
    rax = v7058;

    // 0x1407ee877: add rcx, rax
    rcx = t248;

    // 0x1407ee87a: add rcx, qword ptr [rbp - 0x18]
    rcx = t249;

    // 0x1407ee87e: mov r12, r11
    r12 = v6381;

    // 0x1407ee888: pop rbp
    rbp = v2057;

    // 0x140458198: mov rsp, r12
    rsp = v7092;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6396;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6409;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6086;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6112;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6211;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6323;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6477;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6590;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v6697;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6741;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1404581a8: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t250;
    *(uint8_t*)0x7fff001fee4e = t251;
    *(uint8_t*)0x7fff001fee4d = t252;
    *(uint8_t*)0x7fff001fee4c = t253;
    *(uint8_t*)0x7fff001fee4b = t254;
    *(uint8_t*)0x7fff001fee4a = t255;
    *(uint8_t*)0x7fff001fee49 = t256;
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
    *(uint8_t*)0x7fff001fee77 = t257;
    *(uint8_t*)0x7fff001fee76 = t258;
    *(uint8_t*)0x7fff001fee75 = t259;
    *(uint8_t*)0x7fff001fee74 = t260;
    *(uint8_t*)0x7fff001fee73 = t261;
    *(uint8_t*)0x7fff001fee72 = t262;
    *(uint8_t*)0x7fff001fee71 = t263;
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
    *(uint8_t*)0x7fff001fee97 = t264;
    *(uint8_t*)0x7fff001fee96 = t265;
    *(uint8_t*)0x7fff001fee95 = t266;
    *(uint8_t*)0x7fff001fee94 = t267;
    *(uint8_t*)0x7fff001fee93 = t268;
    *(uint8_t*)0x7fff001fee92 = t269;
    *(uint8_t*)0x7fff001fee91 = t270;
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
    *(uint8_t*)0x7fff001feecf = t271;
    *(uint8_t*)0x7fff001feece = t272;
    *(uint8_t*)0x7fff001feecd = t273;
    *(uint8_t*)0x7fff001feecc = t274;
    *(uint8_t*)0x7fff001feecb = t275;
    *(uint8_t*)0x7fff001feeca = t276;
    *(uint8_t*)0x7fff001feec9 = t277;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t278;
    *(uint8_t*)0x7fff001fee26 = t279;
    *(uint8_t*)0x7fff001fee25 = t280;
    *(uint8_t*)0x7fff001fee24 = t281;
    *(uint8_t*)0x7fff001fee23 = t282;
    *(uint8_t*)0x7fff001fee22 = t283;
    *(uint8_t*)0x7fff001fee21 = t284;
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
    *(uint8_t*)0x7fff001fef2f = t285;
    *(uint8_t*)0x7fff001fef2e = t286;
    *(uint8_t*)0x7fff001fef2d = t287;
    *(uint8_t*)0x7fff001fef2c = t288;
    *(uint8_t*)0x7fff001fef2b = t289;
    *(uint8_t*)0x7fff001fef2a = t290;
    *(uint8_t*)0x7fff001fef29 = t291;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t292;
    *(uint8_t*)0x7fff001fef3e = t293;
    *(uint8_t*)0x7fff001fef3d = t294;
    *(uint8_t*)0x7fff001fef3c = t295;
    *(uint8_t*)0x7fff001fef3b = t296;
    *(uint8_t*)0x7fff001fef3a = t297;
    *(uint8_t*)0x7fff001fef39 = t298;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t299;
    *(uint8_t*)0x7fff001fef46 = t300;
    *(uint8_t*)0x7fff001fef45 = t301;
    *(uint8_t*)0x7fff001fef44 = t302;
    *(uint8_t*)0x7fff001fef43 = t303;
    *(uint8_t*)0x7fff001fef42 = t304;
    *(uint8_t*)0x7fff001fef41 = t305;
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
    *(uint8_t*)0x7fff001fef67 = t306;
    *(uint8_t*)0x7fff001fef66 = t307;
    *(uint8_t*)0x7fff001fef65 = t308;
    *(uint8_t*)0x7fff001fef64 = t309;
    *(uint8_t*)0x7fff001fef63 = t310;
    *(uint8_t*)0x7fff001fef62 = t311;
    *(uint8_t*)0x7fff001fef61 = t312;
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
    *(uint8_t*)0x7fff001fef97 = t313;
    *(uint8_t*)0x7fff001fef96 = t314;
    *(uint8_t*)0x7fff001fef95 = t315;
    *(uint8_t*)0x7fff001fef94 = t316;
    *(uint8_t*)0x7fff001fef93 = t317;
    *(uint8_t*)0x7fff001fef92 = t318;
    *(uint8_t*)0x7fff001fef91 = t319;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t320;
    *(uint8_t*)0x7fff001fef9e = t321;
    *(uint8_t*)0x7fff001fef9d = t322;
    *(uint8_t*)0x7fff001fef9c = t323;
    *(uint8_t*)0x7fff001fef9b = t324;
    *(uint8_t*)0x7fff001fef9a = t325;
    *(uint8_t*)0x7fff001fef99 = t326;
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
    *(uint8_t*)0x7fff001fefb7 = t327;
    *(uint8_t*)0x7fff001fefb6 = t328;
    *(uint8_t*)0x7fff001fefb5 = t329;
    *(uint8_t*)0x7fff001fefb4 = t330;
    *(uint8_t*)0x7fff001fefb3 = t331;
    *(uint8_t*)0x7fff001fefb2 = t332;
    *(uint8_t*)0x7fff001fefb1 = t333;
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

    // 0x14041c39b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1410fd2ab: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1410fd2b6: movups xmmword ptr [r12 + 0x198], xmm0
    *(uint128_t*)0x7fff001fefd8 = 0xf04e2d48731de87d4c42f3dbe602b2df;

    // 0x1410fd2cc: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2752;

    // 0x1407eda6e: push rbp
    *(uint8_t*)0x7fff001fee37 = t306;
    *(uint8_t*)0x7fff001fee36 = t307;
    *(uint8_t*)0x7fff001fee35 = t308;
    *(uint8_t*)0x7fff001fee34 = t309;
    *(uint8_t*)0x7fff001fee33 = t310;
    *(uint8_t*)0x7fff001fee32 = t311;
    *(uint8_t*)0x7fff001fee31 = t312;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1407edaa0: cmp r11, rax
    *(bytes<0>*)<sym> = 0x78baf365e9de6bb9;

    // 0x1407edaa3: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1407edab4: cmp r11, rax
    *(bytes<0>*)<sym> = 0x78baf365e9de6bba;

    // 0x1407edacd: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x40;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x3d;
    *(uint64_t*)0x7fff001fedb0 = v2813;

    // 0x1407edaf1: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v2916;

    // 0x1407edb01: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x3f32bf7edbdc00;

    // 0x1407edb14: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x6450bf5509fe26d1;

    // 0x1407edbb5: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v3082;

    // 0x1407edc14: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v3247;

    // 0x1407edc3a: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3312;

    // 0x1407edc41: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v3330;

    // 0x1407edc4b: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3345;

    // 0x1407edc52: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3363;

    // 0x1407edc97: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v2857;

    // 0x1407edcc1: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xf0;
    *(uint64_t*)0x7fff001fed10 = v3470;

    // 0x1407edd26: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = 0xb1;
    *(uint8_t*)0x7fff001fed26 = 0x7d;
    *(uint8_t*)0x7fff001fed25 = 0x39;
    *(uint8_t*)0x7fff001fed24 = 0x5e;
    *(uint8_t*)0x7fff001fed23 = 0x96;
    *(uint8_t*)0x7fff001fed22 = 0x91;
    *(uint8_t*)0x7fff001fed21 = 0xf8;
    *(uint64_t*)0x7fff001fed20 = v3590;

    // 0x1407edd3f: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v2859;

    // 0x1407edd67: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = t334;
    *(uint8_t*)0x7fff001fecfe = t335;
    *(uint8_t*)0x7fff001fecfd = t336;
    *(uint8_t*)0x7fff001fecfc = t337;
    *(uint8_t*)0x7fff001fecfb = t338;
    *(uint8_t*)0x7fff001fecfa = t339;
    *(uint8_t*)0x7fff001fecf9 = t340;
    *(uint64_t*)0x7fff001fecf8 = v3673;

    // 0x1407eddcf: cmp r8, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407eddd7: cmp r9, rdx
    *(bytes<0>*)<sym> = v3766;

    // 0x1407eddee: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x4;
    *(uint8_t*)0x7fff001fed1e = 0x74;
    *(uint8_t*)0x7fff001fed1d = 0x9e;
    *(uint8_t*)0x7fff001fed1c = 0x42;
    *(uint8_t*)0x7fff001fed1b = 0x42;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0x59;
    *(uint64_t*)0x7fff001fed18 = v3883;

    // 0x1407ede1c: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x4;
    *(uint8_t*)0x7fff001fed2e = 0x74;
    *(uint8_t*)0x7fff001fed2d = 0x9e;
    *(uint8_t*)0x7fff001fed2c = 0x42;
    *(uint8_t*)0x7fff001fed2b = 0x42;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0x59;
    *(uint64_t*)0x7fff001fed28 = v3941;

    // 0x1407edf01: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = t341;
    *(uint8_t*)0x7fff001fed0e = t342;
    *(uint8_t*)0x7fff001fed0d = t343;
    *(uint8_t*)0x7fff001fed0c = t344;
    *(uint8_t*)0x7fff001fed0b = t345;
    *(uint8_t*)0x7fff001fed0a = t346;
    *(uint8_t*)0x7fff001fed09 = t347;
    *(uint64_t*)0x7fff001fed08 = v4200;

    // 0x1407edf57: cmp r9, rcx
    *(bytes<0>*)<sym> = t348;

    // 0x1407edf62: and ecx, esi
    *(bytes<0>*)<sym> = t349;

    // 0x1407edf67: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t350;
    *(uint8_t*)0x7fff001fedce = t351;
    *(uint8_t*)0x7fff001fedcd = t352;
    *(uint8_t*)0x7fff001fedcc = t353;
    *(uint8_t*)0x7fff001fedcb = t354;
    *(uint8_t*)0x7fff001fedca = t355;
    *(uint8_t*)0x7fff001fedc9 = t356;
    *(uint64_t*)0x7fff001fedc8 = v4317;

    // 0x1407ee02b: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0xfd;
    *(uint8_t*)0x7fff001fed96 = 0x46;
    *(uint8_t*)0x7fff001fed95 = 0xc3;
    *(uint8_t*)0x7fff001fed94 = 0xe;
    *(uint8_t*)0x7fff001fed93 = 0x41;
    *(uint8_t*)0x7fff001fed92 = 0x8c;
    *(uint8_t*)0x7fff001fed91 = 0x46;
    *(uint64_t*)0x7fff001fed90 = v2815;

    // 0x1407ee045: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4566;

    // 0x1407ee050: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = t357;
    *(uint8_t*)0x7fff001fed3e = t358;
    *(uint8_t*)0x7fff001fed3d = t359;
    *(uint8_t*)0x7fff001fed3c = t360;
    *(uint8_t*)0x7fff001fed3b = t361;
    *(uint8_t*)0x7fff001fed3a = t362;
    *(uint8_t*)0x7fff001fed39 = t363;
    *(uint64_t*)0x7fff001fed38 = v4583;

    // 0x1407ee067: mov qword ptr [rbp - 0x100], r15
    *(uint8_t*)0x7fff001fed37 = t364;
    *(uint8_t*)0x7fff001fed36 = t365;
    *(uint8_t*)0x7fff001fed35 = t366;
    *(uint8_t*)0x7fff001fed34 = t367;
    *(uint8_t*)0x7fff001fed33 = t368;
    *(uint8_t*)0x7fff001fed32 = t369;
    *(uint8_t*)0x7fff001fed31 = t370;
    *(uint64_t*)0x7fff001fed30 = v4454;

    // 0x1407ee0a2: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t371;
    *(uint8_t*)0x7fff001fed46 = t372;
    *(uint8_t*)0x7fff001fed45 = t373;
    *(uint8_t*)0x7fff001fed44 = t374;
    *(uint8_t*)0x7fff001fed43 = t375;
    *(uint8_t*)0x7fff001fed42 = t376;
    *(uint8_t*)0x7fff001fed41 = t377;
    *(uint64_t*)0x7fff001fed40 = v4688;

    // 0x1407ee0d4: movzx ecx, bl
    *(bytes<0>*)<sym> = t378;
    *(bytes<0>*)<sym> = t379;

    // 0x1407ee0d7: and r10d, ecx
    *(bytes<0>*)<sym> = t380;

    // 0x1407ee0da: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = t381;
    *(uint8_t*)0x7fff001fedd6 = t382;
    *(uint8_t*)0x7fff001fedd5 = t383;
    *(uint8_t*)0x7fff001fedd4 = t384;
    *(uint8_t*)0x7fff001fedd3 = t385;
    *(uint8_t*)0x7fff001fedd2 = t386;
    *(uint8_t*)0x7fff001fedd1 = t387;
    *(uint64_t*)0x7fff001fedd0 = v4755;

    // 0x1407ee10b: cmp r11, rax
    *(bytes<0>*)<sym> = 0x6450bf5509fe26d2;

    // 0x1407ee179: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = t388;
    *(uint8_t*)0x7fff001fed7e = t389;
    *(uint8_t*)0x7fff001fed7d = t390;
    *(uint8_t*)0x7fff001fed7c = t391;
    *(uint8_t*)0x7fff001fed7b = t392;
    *(uint8_t*)0x7fff001fed7a = t393;
    *(uint8_t*)0x7fff001fed79 = t394;
    *(uint64_t*)0x7fff001fed78 = v4842;

    // 0x1407ee201: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v2673;

    // 0x1407ee20c: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = 0x4b;
    *(uint8_t*)0x7fff001fed5e = 0xa9;
    *(uint8_t*)0x7fff001fed5d = 0x1a;
    *(uint8_t*)0x7fff001fed5c = 0xc2;
    *(uint8_t*)0x7fff001fed5b = 0x8b;
    *(uint8_t*)0x7fff001fed5a = 0xca;
    *(uint8_t*)0x7fff001fed59 = 0xe2;
    *(uint64_t*)0x7fff001fed58 = v5130;

    // 0x1407ee21d: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t395;
    *(uint8_t*)0x7fff001fee26 = t396;
    *(uint8_t*)0x7fff001fee25 = t397;
    *(uint8_t*)0x7fff001fee24 = t398;
    *(uint8_t*)0x7fff001fee23 = t399;
    *(uint8_t*)0x7fff001fee22 = t400;
    *(uint8_t*)0x7fff001fee21 = t401;
    *(uint64_t*)0x7fff001fee20 = v5145;

    // 0x1407ee22a: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t402;
    *(uint8_t*)0x7fff001fed9e = t403;
    *(uint8_t*)0x7fff001fed9d = t404;
    *(uint8_t*)0x7fff001fed9c = t405;
    *(uint8_t*)0x7fff001fed9b = t406;
    *(uint8_t*)0x7fff001fed9a = t407;
    *(uint8_t*)0x7fff001fed99 = t408;
    *(uint64_t*)0x7fff001fed98 = v5160;

    // 0x1407ee238: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t409;
    *(uint8_t*)0x7fff001fed86 = t410;
    *(uint8_t*)0x7fff001fed85 = t411;
    *(uint8_t*)0x7fff001fed84 = t412;
    *(uint8_t*)0x7fff001fed83 = t413;
    *(uint8_t*)0x7fff001fed82 = t414;
    *(uint8_t*)0x7fff001fed81 = t415;
    *(uint64_t*)0x7fff001fed80 = v5173;

    // 0x1407ee246: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t416;
    *(uint8_t*)0x7fff001fed66 = t417;
    *(uint8_t*)0x7fff001fed65 = t418;
    *(uint8_t*)0x7fff001fed64 = t419;
    *(uint8_t*)0x7fff001fed63 = t420;
    *(uint8_t*)0x7fff001fed62 = t421;
    *(uint8_t*)0x7fff001fed61 = t422;
    *(uint64_t*)0x7fff001fed60 = v5186;

    // 0x1407ee254: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t423;
    *(uint8_t*)0x7fff001fedee = t424;
    *(uint8_t*)0x7fff001feded = t425;
    *(uint8_t*)0x7fff001fedec = t426;
    *(uint8_t*)0x7fff001fedeb = t427;
    *(uint8_t*)0x7fff001fedea = t428;
    *(uint8_t*)0x7fff001fede9 = t429;
    *(uint64_t*)0x7fff001fede8 = v5199;

    // 0x1407ee25f: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t430;
    *(uint8_t*)0x7fff001fed4e = t431;
    *(uint8_t*)0x7fff001fed4d = t432;
    *(uint8_t*)0x7fff001fed4c = t433;
    *(uint8_t*)0x7fff001fed4b = t434;
    *(uint8_t*)0x7fff001fed4a = t435;
    *(uint8_t*)0x7fff001fed49 = t436;
    *(uint64_t*)0x7fff001fed48 = v5212;

    // 0x1407ee26c: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0xe6;
    *(uint8_t*)0x7fff001fed72 = 0x2;
    *(uint8_t*)0x7fff001fed71 = 0xb2;
    *(uint64_t*)0x7fff001fed70 = v5225;

    // 0x1407ee279: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x4c;
    *(uint8_t*)0x7fff001fede2 = 0x42;
    *(uint8_t*)0x7fff001fede1 = 0xf3;
    *(uint64_t*)0x7fff001fede0 = v5238;

    // 0x1407ee29d: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5259;

    // 0x1407ee2af: and ecx, ebx
    *(bytes<0>*)<sym> = t437;

    // 0x1407ee2b1: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t438;
    *(uint8_t*)0x7fff001fedf6 = t439;
    *(uint8_t*)0x7fff001fedf5 = t440;
    *(uint8_t*)0x7fff001fedf4 = t441;
    *(uint8_t*)0x7fff001fedf3 = t442;
    *(uint8_t*)0x7fff001fedf2 = t443;
    *(uint8_t*)0x7fff001fedf1 = t444;
    *(uint64_t*)0x7fff001fedf0 = v5285;

    // 0x1407ee325: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0xc5;
    *(uint8_t*)0x7fff001fee16 = 0xb4;
    *(uint8_t*)0x7fff001fee15 = 0x7f;
    *(uint8_t*)0x7fff001fee14 = 0xd6;
    *(uint8_t*)0x7fff001fee13 = 0x91;
    *(uint8_t*)0x7fff001fee12 = 0xe;
    *(uint8_t*)0x7fff001fee11 = 0xa2;
    *(uint64_t*)0x7fff001fee10 = v5413;

    // 0x1407ee371: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t445;
    *(uint8_t*)0x7fff001fee1e = t446;
    *(uint8_t*)0x7fff001fee1d = t447;
    *(uint8_t*)0x7fff001fee1c = t448;
    *(uint8_t*)0x7fff001fee1b = t449;
    *(uint8_t*)0x7fff001fee1a = t450;
    *(uint8_t*)0x7fff001fee19 = t451;
    *(uint64_t*)0x7fff001fee18 = v5529;

    // 0x1407ee3ac: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = t452;
    *(uint8_t*)0x7fff001fedae = t453;
    *(uint8_t*)0x7fff001fedad = t454;
    *(uint8_t*)0x7fff001fedac = t455;
    *(uint8_t*)0x7fff001fedab = t456;
    *(uint8_t*)0x7fff001fedaa = t457;
    *(uint8_t*)0x7fff001feda9 = t458;
    *(uint64_t*)0x7fff001feda8 = v5597;

    // 0x1407ee3df: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = t459;
    *(uint8_t*)0x7fff001fed8e = t460;
    *(uint8_t*)0x7fff001fed8d = t461;
    *(uint8_t*)0x7fff001fed8c = t462;
    *(uint8_t*)0x7fff001fed8b = t463;
    *(uint8_t*)0x7fff001fed8a = t464;
    *(uint8_t*)0x7fff001fed89 = t465;
    *(uint64_t*)0x7fff001fed88 = v5691;

    // 0x1407ee3fe: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t466;
    *(uint8_t*)0x7fff001fee26 = t467;
    *(uint8_t*)0x7fff001fee25 = t468;
    *(uint8_t*)0x7fff001fee24 = t469;
    *(uint8_t*)0x7fff001fee23 = t470;
    *(uint8_t*)0x7fff001fee22 = t471;
    *(uint8_t*)0x7fff001fee21 = t472;
    *(uint64_t*)0x7fff001fee20 = v5714;

    // 0x1407ee43b: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = t473;
    *(uint8_t*)0x7fff001feda6 = t474;
    *(uint8_t*)0x7fff001feda5 = t475;
    *(uint8_t*)0x7fff001feda4 = t476;
    *(uint8_t*)0x7fff001feda3 = t477;
    *(uint8_t*)0x7fff001feda2 = t478;
    *(uint8_t*)0x7fff001feda1 = t479;
    *(uint64_t*)0x7fff001feda0 = v5823;

    // 0x1407ee479: or ecx, r9d
    *(bytes<0>*)<sym> = t480;

    // 0x1407ee47c: cmp rbx, r13
    *(bytes<0>*)<sym> = t481;

    // 0x1407ee47f: adc edx, r9d
    *(bytes<0>*)<sym> = t482;

    // 0x1407ee485: cmp rbx, rax
    *(bytes<0>*)<sym> = v5876;

    // 0x1407ee488: sbb edx, ecx
    *(bytes<0>*)<sym> = t483;

    // 0x1407ee4a2: mov qword ptr [rcx + r9], r10
    *(uint8_t*)0x7fff001ff00f = 0x4;
    *(uint8_t*)0x7fff001ff00e = 0x74;
    *(uint8_t*)0x7fff001ff00d = 0x9e;
    *(uint8_t*)0x7fff001ff00c = 0x42;
    *(uint8_t*)0x7fff001ff00b = 0x42;
    *(uint8_t*)0x7fff001ff00a = 0x1f;
    *(uint8_t*)0x7fff001ff009 = 0x59;
    *(uint64_t*)0x7fff001ff008 = v5954;

    // 0x1407ee4eb: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5584;

    // 0x1407ee632: mov qword ptr [r11], rcx
    *(uint8_t*)0x7fff001fee47 = t484;
    *(uint8_t*)0x7fff001fee46 = t485;
    *(uint8_t*)0x7fff001fee45 = t486;
    *(uint8_t*)0x7fff001fee44 = t487;
    *(uint8_t*)0x7fff001fee43 = t488;
    *(uint8_t*)0x7fff001fee42 = t489;
    *(uint8_t*)0x7fff001fee41 = t490;
    *(uint64_t*)0x7fff001fee40 = v6383;

    // 0x1407ee63c: mov qword ptr [r11 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t491;
    *(uint8_t*)0x7fff001fee4e = t492;
    *(uint8_t*)0x7fff001fee4d = t493;
    *(uint8_t*)0x7fff001fee4c = t494;
    *(uint8_t*)0x7fff001fee4b = t495;
    *(uint8_t*)0x7fff001fee4a = t496;
    *(uint8_t*)0x7fff001fee49 = t497;
    *(uint64_t*)0x7fff001fee48 = v6396;

    // 0x1407ee647: mov qword ptr [r11 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t498;
    *(uint8_t*)0x7fff001fee76 = t499;
    *(uint8_t*)0x7fff001fee75 = t500;
    *(uint8_t*)0x7fff001fee74 = t501;
    *(uint8_t*)0x7fff001fee73 = t502;
    *(uint8_t*)0x7fff001fee72 = t503;
    *(uint8_t*)0x7fff001fee71 = t504;
    *(uint64_t*)0x7fff001fee70 = v6409;

    // 0x1407ee64b: mov qword ptr [r11 + 0x50], r14
    *(uint8_t*)0x7fff001fee97 = t505;
    *(uint8_t*)0x7fff001fee96 = t506;
    *(uint8_t*)0x7fff001fee95 = t507;
    *(uint8_t*)0x7fff001fee94 = t508;
    *(uint8_t*)0x7fff001fee93 = t509;
    *(uint8_t*)0x7fff001fee92 = t510;
    *(uint8_t*)0x7fff001fee91 = t511;
    *(uint64_t*)0x7fff001fee90 = v6086;

    // 0x1407ee64f: mov qword ptr [r11 + 0x88], r12
    *(uint8_t*)0x7fff001feecf = t512;
    *(uint8_t*)0x7fff001feece = t513;
    *(uint8_t*)0x7fff001feecd = t514;
    *(uint8_t*)0x7fff001feecc = t515;
    *(uint8_t*)0x7fff001feecb = t516;
    *(uint8_t*)0x7fff001feeca = t517;
    *(uint8_t*)0x7fff001feec9 = t518;
    *(uint64_t*)0x7fff001feec8 = v6112;

    // 0x1407ee656: mov qword ptr [r11 + 0xa8], rbx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v6132;

    // 0x1407ee65d: mov qword ptr [r11 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t519;
    *(uint8_t*)0x7fff001fef2e = t520;
    *(uint8_t*)0x7fff001fef2d = t521;
    *(uint8_t*)0x7fff001fef2c = t522;
    *(uint8_t*)0x7fff001fef2b = t523;
    *(uint8_t*)0x7fff001fef2a = t524;
    *(uint8_t*)0x7fff001fef29 = t525;
    *(uint64_t*)0x7fff001fef28 = v6211;

    // 0x1407ee664: mov qword ptr [r11 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t526;
    *(uint8_t*)0x7fff001fef36 = t527;
    *(uint8_t*)0x7fff001fef35 = t528;
    *(uint8_t*)0x7fff001fef34 = t529;
    *(uint8_t*)0x7fff001fef33 = t530;
    *(uint8_t*)0x7fff001fef32 = t531;
    *(uint8_t*)0x7fff001fef31 = t532;
    *(uint64_t*)0x7fff001fef30 = v6323;

    // 0x1407ee672: mov qword ptr [r11 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t533;
    *(uint8_t*)0x7fff001fef46 = t534;
    *(uint8_t*)0x7fff001fef45 = t535;
    *(uint8_t*)0x7fff001fef44 = t536;
    *(uint8_t*)0x7fff001fef43 = t537;
    *(uint8_t*)0x7fff001fef42 = t538;
    *(uint8_t*)0x7fff001fef41 = t539;
    *(uint64_t*)0x7fff001fef40 = v6477;

    // 0x1407ee690: movzx ecx, cl
    *(bytes<0>*)<sym> = t540;
    *(bytes<0>*)<sym> = t541;

    // 0x1407ee697: or ecx, r10d
    *(bytes<0>*)<sym> = t542;

    // 0x1407ee6c3: mov qword ptr [r11 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t543;
    *(uint8_t*)0x7fff001fef66 = t544;
    *(uint8_t*)0x7fff001fef65 = t545;
    *(uint8_t*)0x7fff001fef64 = t546;
    *(uint8_t*)0x7fff001fef63 = t547;
    *(uint8_t*)0x7fff001fef62 = t548;
    *(uint8_t*)0x7fff001fef61 = t549;
    *(uint64_t*)0x7fff001fef60 = v6590;

    // 0x1407ee71f: mov qword ptr [r11 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t550;
    *(uint8_t*)0x7fff001fef96 = t551;
    *(uint8_t*)0x7fff001fef95 = t552;
    *(uint8_t*)0x7fff001fef94 = t553;
    *(uint8_t*)0x7fff001fef93 = t554;
    *(uint8_t*)0x7fff001fef92 = t555;
    *(uint8_t*)0x7fff001fef91 = t556;
    *(uint64_t*)0x7fff001fef90 = v6697;

    // 0x1407ee745: mov qword ptr [r11 + 0x170], r15
    *(uint8_t*)0x7fff001fefb7 = t557;
    *(uint8_t*)0x7fff001fefb6 = t558;
    *(uint8_t*)0x7fff001fefb5 = t559;
    *(uint8_t*)0x7fff001fefb4 = t560;
    *(uint8_t*)0x7fff001fefb3 = t561;
    *(uint8_t*)0x7fff001fefb2 = t562;
    *(uint8_t*)0x7fff001fefb1 = t563;
    *(uint64_t*)0x7fff001fefb0 = v6741;

    // 0x1407ee7b0: mov qword ptr [r11 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t564;
    *(uint8_t*)0x7fff001fefde = t565;
    *(uint8_t*)0x7fff001fefdd = t566;
    *(uint8_t*)0x7fff001fefdc = t567;
    *(uint8_t*)0x7fff001fefdb = t568;
    *(uint8_t*)0x7fff001fefda = t569;
    *(uint8_t*)0x7fff001fefd9 = t570;
    *(uint64_t*)0x7fff001fefd8 = v6856;

    // 0x1407ee7c1: mov qword ptr [r11 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0xf9;
    *(uint8_t*)0x7fff001fefe6 = 0xde;
    *(uint8_t*)0x7fff001fefe5 = 0xc0;
    *(uint8_t*)0x7fff001fefe4 = 0x3b;
    *(uint8_t*)0x7fff001fefe3 = 0xe1;
    *(uint8_t*)0x7fff001fefe2 = 0xb7;
    *(uint8_t*)0x7fff001fefe1 = 0x37;
    *(uint64_t*)0x7fff001fefe0 = v6875;

    // 0x1407ee7cf: mov qword ptr [r11 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = t571;
    *(uint8_t*)0x7fff001fefee = t572;
    *(uint8_t*)0x7fff001fefed = t573;
    *(uint8_t*)0x7fff001fefec = t574;
    *(uint8_t*)0x7fff001fefeb = t575;
    *(uint8_t*)0x7fff001fefea = t576;
    *(uint8_t*)0x7fff001fefe9 = t577;
    *(uint64_t*)0x7fff001fefe8 = v6888;

    // 0x14045819b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0x81;
    *(uint64_t*)0x7fff001fee38 = 0x1404581a0;

    // 0x1404581a8: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0x81;
    *(uint64_t*)0x7fff001feff8 = 0x1404581ac;

    // 0x4749e42421f5952: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t578;
    *(uint8_t*)0x4749e42421f5952 = t578;

    // 0x4749e42421f5954: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t579;
    *(uint8_t*)0x4749e42421f5952 = t579;

    // 0x4749e42421f5956: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t580;
    *(uint8_t*)0x4749e42421f5952 = t580;

    // 0x4749e42421f5958: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t581;
    *(uint8_t*)0x4749e42421f5952 = t581;

    // 0x4749e42421f595a: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t582;
    *(uint8_t*)0x4749e42421f5952 = t582;

    // 0x4749e42421f595c: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t583;
    *(uint8_t*)0x4749e42421f5952 = t583;

    // 0x4749e42421f595e: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t584;
    *(uint8_t*)0x4749e42421f5952 = t584;

    // 0x4749e42421f5960: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t585;
    *(uint8_t*)0x4749e42421f5952 = t585;

    // 0x4749e42421f5962: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t586;
    *(uint8_t*)0x4749e42421f5952 = t586;

    // 0x4749e42421f5964: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t587;
    *(uint8_t*)0x4749e42421f5952 = t587;

    // 0x4749e42421f5966: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t588;
    *(uint8_t*)0x4749e42421f5952 = t588;

    // 0x4749e42421f5968: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t589;
    *(uint8_t*)0x4749e42421f5952 = t589;

    // 0x4749e42421f596a: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t590;
    *(uint8_t*)0x4749e42421f5952 = t590;

    // 0x4749e42421f596c: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t591;
    *(uint8_t*)0x4749e42421f5952 = t591;

    // 0x4749e42421f596e: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t592;
    *(uint8_t*)0x4749e42421f5952 = t592;

    // 0x4749e42421f5970: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t593;
    *(uint8_t*)0x4749e42421f5952 = t593;

    // 0x4749e42421f5972: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t594;
    *(uint8_t*)0x4749e42421f5952 = t594;

    // 0x4749e42421f5974: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t595;
    *(uint8_t*)0x4749e42421f5952 = t595;

    // 0x4749e42421f5976: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t596;
    *(uint8_t*)0x4749e42421f5952 = t596;

    // 0x4749e42421f5978: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t597;
    *(uint8_t*)0x4749e42421f5952 = t597;

    // 0x4749e42421f597a: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t598;
    *(uint8_t*)0x4749e42421f5952 = t598;

    // 0x4749e42421f597c: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t599;
    *(uint8_t*)0x4749e42421f5952 = t599;

    // 0x4749e42421f597e: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t600;
    *(uint8_t*)0x4749e42421f5952 = t600;

    // 0x4749e42421f5980: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t601;
    *(uint8_t*)0x4749e42421f5952 = t601;

    // 0x4749e42421f5982: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t602;
    *(uint8_t*)0x4749e42421f5952 = t602;

    // 0x4749e42421f5984: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t603;
    *(uint8_t*)0x4749e42421f5952 = t603;

    // 0x4749e42421f5986: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t604;
    *(uint8_t*)0x4749e42421f5952 = t604;

    // 0x4749e42421f5988: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t605;
    *(uint8_t*)0x4749e42421f5952 = t605;

    // 0x4749e42421f598a: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t606;
    *(uint8_t*)0x4749e42421f5952 = t606;

    // 0x4749e42421f598c: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t607;
    *(uint8_t*)0x4749e42421f5952 = t607;

    // 0x4749e42421f598e: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t608;
    *(uint8_t*)0x4749e42421f5952 = t608;

    // 0x4749e42421f5990: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t609;
    *(uint8_t*)0x4749e42421f5952 = t609;

    // 0x4749e42421f5992: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t610;
    *(uint8_t*)0x4749e42421f5952 = t610;

    // 0x4749e42421f5994: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t611;
    *(uint8_t*)0x4749e42421f5952 = t611;

    // 0x4749e42421f5996: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t612;
    *(uint8_t*)0x4749e42421f5952 = t612;

    // 0x4749e42421f5998: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t613;
    *(uint8_t*)0x4749e42421f5952 = t613;

    // 0x4749e42421f599a: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t614;
    *(uint8_t*)0x4749e42421f5952 = t614;

    // 0x4749e42421f599c: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t615;
    *(uint8_t*)0x4749e42421f5952 = t615;

    // 0x4749e42421f599e: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t616;
    *(uint8_t*)0x4749e42421f5952 = t616;

    // 0x4749e42421f59a0: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t617;
    *(uint8_t*)0x4749e42421f5952 = t617;

    // 0x4749e42421f59a2: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t618;
    *(uint8_t*)0x4749e42421f5952 = t618;

    // 0x4749e42421f59a4: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t619;
    *(uint8_t*)0x4749e42421f5952 = t619;

    // 0x4749e42421f59a6: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t620;
    *(uint8_t*)0x4749e42421f5952 = t620;
```
