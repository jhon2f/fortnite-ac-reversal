# Devirtualized pseudocode — chain adll_182222b73

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x182222b73` |
| seed | `0xe75b6c2e34885eee` |
| insns_emulated | `983` |
| expected_insns | `892` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18005c69d)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18005c69d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 870 |
| raw mem_writes | 1187 |
| stmts after lifting | 2057 |
| constant-only writes before fold | 1113 |
| constant-only writes after fold  | 1113 |
| byte-stores coalesced | 115 |
| stmts killed by DCE | 483 |
| CSE duplicate RHS avoided | 17 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x8b49c41cd1dd4635
   rdx = 0xa2d8faba5cdb3ed0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18005c69d
```

## CSE common sub-expressions

```
    t1 = (v2811 - v2792)
    t2 = (v3117 + v2966)
    t3 = (v3119 + v2966)
    t4 = (v3121 + v3186)
    t5 = (v3366 - v3009)
    t6 = (v3806 - v3808)
    t7 = (v3810 - v3826)
    t8 = (v3841 + v3833)
    t9 = (v3826 + v3808)
   t10 = (v3913 ^ v3911)
   t11 = (v3915 * v3911)
   t12 = (v3926 >> 0x3c)
   t13 = (v3935 >> 0x20)
   t14 = (v3937 >> (zext<64>(extract<7:0>(v3928)) & 0x3f))
   t15 = (v3944 ^ v3922)
   t16 = (v3955 * v3911)
   t17 = (v3968 ^ v3966)
   t18 = (v3970 * v3966)
   t19 = (v3981 >> 0x3c)
   t20 = (v3990 >> 0x20)
   t21 = (v3992 >> (zext<64>(extract<7:0>(v3983)) & 0x3f))
   t22 = (v3999 ^ v3977)
   t23 = (v4006 * v3966)
   t24 = (v4013 ^ v3962)
   t25 = (v4026 ^ v4024)
   t26 = (v4028 * v4024)
   t27 = (v4039 >> 0x3c)
   t28 = (v4048 >> 0x20)
   t29 = (v4050 >> (zext<64>(extract<7:0>(v4041)) & 0x3f))
   t30 = (v4064 + v4017)
   t31 = (v4057 ^ v4035)
   t32 = (v4074 * v4024)
   t33 = (v4081 ^ v3962)
   t34 = (v4094 ^ v4092)
   t35 = (v4107 * v4092)
   t36 = (v4118 >> 0x3c)
   t37 = (v4127 >> 0x20)
   t38 = (v4129 >> (zext<64>(extract<7:0>(v4120)) & 0x3f))
   t39 = (v4143 ^ v4085)
   t40 = (v4136 ^ v4114)
   t41 = (v4152 * v4092)
   t42 = (v4159 ^ v3962)
   t43 = (v4170 ^ v4163)
   t44 = (v4172 | v4145)
   t45 = concat(0x0, ((v4214 == 1) ? 0x1 : 0x0))
   t46 = (v3009 ^ v4218)
   t47 = (v4220 * v4218)
   t48 = (v4231 >> 0x3c)
   t49 = (v4240 >> 0x20)
   t50 = (v4242 >> (zext<64>(extract<7:0>(v4233)) & 0x3f))
   t51 = (v4249 ^ v4227)
   t52 = (v4256 * v4218)
   t53 = (v4263 ^ v3962)
   t54 = concat(0x0, ((v4282 == 1) ? 0x1 : 0x0))
   t55 = zext<?>(v4288)
   t56 = (v4311 ^ v4307)
   t57 = (v4313 * v4307)
   t58 = (v4324 >> 0x3c)
   t59 = (v4333 >> 0x20)
   t60 = (v4335 >> (zext<64>(extract<7:0>(v4326)) & 0x3f))
   t61 = (v4351 ^ v4349)
   t62 = (v4353 * v4349)
   t63 = (v4364 >> 0x3c)
   t64 = (v4373 >> 0x20)
   t65 = (v4375 >> (zext<64>(extract<7:0>(v4366)) & 0x3f))
   t66 = (v4342 ^ v4320)
   t67 = (v4389 * v4307)
   t68 = (v4382 ^ v4360)
   t69 = (v4400 * v4349)
   t70 = (v4407 ^ v4396)
   t71 = (v4418 ^ v4411)
   t72 = (v4431 ^ v4427)
   t73 = (v4433 * v4427)
   t74 = (v4444 >> 0x3c)
   t75 = (v4453 >> 0x20)
   t76 = (v4455 >> (zext<64>(extract<7:0>(v4446)) & 0x3f))
   t77 = (v4462 ^ v4440)
   t78 = (v4469 * v4427)
   t79 = (v4476 ^ v4396)
   t80 = (v4487 ^ v4480)
   t81 = (v4066 * v4289)
   t82 = (v4522 - v4496)
   t83 = (v4489 | v4420)
   t84 = concat(extract<63:8>(v4440), ((v4541 == 1) ? 0x1 : 0x0))
   t85 = (v4547 ^ v4545)
   t86 = (v4549 * v4545)
   t87 = (v4560 >> 0x3c)
   t88 = (v4569 >> 0x20)
   t89 = (v4571 >> (zext<64>(extract<7:0>(v4562)) & 0x3f))
   t90 = (v4578 ^ v4556)
   t91 = (v4585 * v4545)
   t92 = concat(0x0, (0x1 & ((v4541 == 1) ? 0x1 : 0x0)))
   t93 = (v4592 ^ v4396)
   t94 = concat(0x0, ((v4620 == 1) ? 0x1 : 0x0))
   t95 = zext<?>(v4627)
   t96 = zext<?>(v4630)
   t97 = (v4653 ^ v4651)
   t98 = (v4655 * v4651)
   t99 = (v4666 >> 0x3c)
  t100 = (v4675 >> 0x20)
  t101 = (v4677 >> (zext<64>(extract<7:0>(v4668)) & 0x3f))
  t102 = (v4684 ^ v4662)
  t103 = (v4691 * v4651)
  t104 = (v4698 ^ v4396)
  t105 = (v4532 + v4496)
  t106 = (v4728 - v4720)
  t107 = (v4738 + v4730)
  t108 = (v4740 * v4638)
  t109 = (v4788 + v4720)
  t110 = -(v4956)
  t111 = (v4966 - v4792)
  t112 = (v5174 - v4989)
  t113 = (v5186 + v5176)
  t114 = (v4958 - v5206)
  t115 = (v5222 + v5214)
  t116 = (v5632 + v5614)
  t117 = (v5656 + v5648)
  t118 = (v4792 + v2996)
  t119 = (v5666 + v5206)
  t120 = (v5690 + v5682)
  t121 = (v5749 - v5747)
  t122 = (v5751 - v5740)
  t123 = (v5782 + v5780)
  t124 = (v5870 | v5877)
  t125 = (v5784 * v5893)
  t126 = (v5796 + v5900)
  t127 = zext<?>(v5938)
  t128 = zext<?>(v5941)
  t129 = (v5942 + v5942)
  t130 = (v5936 + v5957)
  t131 = (v5959 - v5949)
  t132 = (v5961 & v5971)
  t133 = (v5980 >> 0x21)
  t134 = (v5936 >> 0x20)
  t135 = zext<?>(v5996)
  t136 = zext<?>(v6012)
  t137 = (v5963 & v5971)
  t138 = zext<?>(v6036)
  t139 = zext<?>(v6045)
  t140 = (v6046 << 0x21)
  t141 = (v6054 | v6021)
  t142 = (v6087 - v6061)
  t143 = (v6097 * v6099)
  t144 = (v6061 + v6101)
  t145 = (v5747 - v6105)
  t146 = (v6079 + v6133)
  t147 = (v6101 + v6151)
  t148 = (v6163 - v6155)
  t149 = (v6173 - v6105)
  t150 = (v6105 + v6151)
  t151 = (v6175 - v6151)
  t152 = (v6199 * v5877)
  t153 = (v6183 + v6201)
  t154 = (v6191 - v6201)
  t155 = (v6165 - v6201)
  t156 = (v6205 + v6231)
  t157 = (v6221 - v6231)
  t158 = (v6213 - v6231)
  t159 = (v6308 + v3186)
  t160 = (v6318 * v6099)
  t161 = (v6337 * v6099)
  t162 = (v6343 * v6099)
  t163 = (v6335 | v6149)
  t164 = (v6351 | v6235)
  t165 = (v6360 | v6367)
  t166 = (v6383 * v6310)
  t167 = (v6390 + v6396)
  t168 = (v6436 + v2792)
  t169 = (v6438 * v5893)
  t170 = (v6446 + v6450)
  t171 = (v6479 * v6497)
  t172 = (v6503 - v6499)
  t173 = (v6497 - v6499)
  t174 = (v6521 - v6499)
  t175 = (v6499 + v6450)
  t176 = (v6513 - v6539)
  t177 = (v6523 - v6539)
  t178 = (v6531 + v6539)
  t179 = (v6612 + v6614)
  t180 = (v6624 - v6616)
  t181 = (v6634 + v6626)
  t182 = (v6658 + v6345)
  t183 = (v6614 + v6654)
  t184 = (v6674 - v6672)
  t185 = (v6345 - v6668)
  t186 = (v6692 + v6684)
  t187 = (v6694 * v6367)
  t188 = (v6367 * v6676)
  t189 = (v6646 - v6614)
  t190 = (v6710 - v6654)
  t191 = (v6718 - v6706)
  t192 = (v6734 + v6726)
  t193 = (v6744 - v6614)
  t194 = (v6746 - v6654)
  t195 = (v6754 - v6706)
  t196 = (v6778 + v6672)
  t197 = (v6676 - v6706)
  t198 = (v6780 + v6706)
  t199 = (v6788 - v6804)
  t200 = (v6770 - v6804)
  t201 = (v6796 + v6804)
  t202 = (v6881 - v6883)
  t203 = (v6893 * v6885)
  t204 = (v6883 + v6895)
  t205 = (v6907 - v6899)
  t206 = (v6895 + v6917)
  t207 = (v6885 - v6921)
  t208 = (v6937 - v6899)
  t209 = (v6899 + v6917)
  t210 = (v6939 - v6917)
  t211 = (v7074 - v7072)
  t212 = (v7084 + v7076)
  t213 = (v7106 - v7098)
  t214 = (v7116 + v7108)
  t215 = (v7098 + v2996)
  t216 = (v7134 + v7126)
  t217 = (v6684 - v6702)
  t218 = (v7177 + v7169)
  t219 = (v7169 - v7187)
  t220 = (v7199 + v7191)
  t221 = (v7221 + v7213)
  t222 = (v7243 + v7235)
  t223 = (v6339 + v3115)
  t224 = (v7257 + v6668)
  t225 = (v7265 + v6702)
  t226 = (v7273 + v7187)
  t227 = (v7313 + v7305)
  t228 = (v7315 + v5717)
  t229 = (v7475 * v7473)
  t230 = (v7481 >> 0x20)
  t231 = (v7490 >> 0x3c)
  t232 = (v7483 >> (zext<64>(extract<7:0>(v7492)) & 0x3f))
  t233 = (v7499 ^ v7477)
  t234 = (v7506 * v7473)
  t235 = (v7513 ^ v7365)
  t236 = (v7524 * v7517)
  t237 = (v7530 ^ v7526)
  t238 = (v7517 * v7547)
  t239 = (v7553 ^ v7549)
  t240 = (v7572 * v7471)
  t241 = extract<127:64>((zext<?>(v7572) * zext<?>(v7471)))
  t242 = extract<63:0>(bvudiv(concat(v7575, v7574), zext<?>(v7375)))
  t243 = extract<63:0>(bvurem(concat(v7575, v7574), zext<?>(v7375)))
  t244 = extract<63:56>(v2056)
  t245 = extract<55:48>(v2056)
  t246 = extract<47:40>(v2056)
  t247 = extract<39:32>(v2056)
  t248 = extract<31:24>(v2056)
  t249 = extract<23:16>(v2056)
  t250 = extract<15:8>(v2056)
  t251 = extract<63:56>(v2055)
  t252 = extract<55:48>(v2055)
  t253 = extract<47:40>(v2055)
  t254 = extract<39:32>(v2055)
  t255 = extract<31:24>(v2055)
  t256 = extract<23:16>(v2055)
  t257 = extract<15:8>(v2055)
  t258 = extract<63:56>(v2049)
  t259 = extract<55:48>(v2049)
  t260 = extract<47:40>(v2049)
  t261 = extract<39:32>(v2049)
  t262 = extract<31:24>(v2049)
  t263 = extract<23:16>(v2049)
  t264 = extract<15:8>(v2049)
  t265 = extract<63:56>(v2053)
  t266 = extract<55:48>(v2053)
  t267 = extract<47:40>(v2053)
  t268 = extract<39:32>(v2053)
  t269 = extract<31:24>(v2053)
  t270 = extract<23:16>(v2053)
  t271 = extract<15:8>(v2053)
  t272 = extract<63:56>(v2054)
  t273 = extract<55:48>(v2054)
  t274 = extract<47:40>(v2054)
  t275 = extract<39:32>(v2054)
  t276 = extract<31:24>(v2054)
  t277 = extract<23:16>(v2054)
  t278 = extract<15:8>(v2054)
  t279 = extract<63:56>(v2050)
  t280 = extract<55:48>(v2050)
  t281 = extract<47:40>(v2050)
  t282 = extract<39:32>(v2050)
  t283 = extract<31:24>(v2050)
  t284 = extract<23:16>(v2050)
  t285 = extract<15:8>(v2050)
  t286 = extract<63:56>(v2059)
  t287 = extract<55:48>(v2059)
  t288 = extract<47:40>(v2059)
  t289 = extract<39:32>(v2059)
  t290 = extract<31:24>(v2059)
  t291 = extract<23:16>(v2059)
  t292 = extract<15:8>(v2059)
  t293 = extract<63:56>(v2058)
  t294 = extract<55:48>(v2058)
  t295 = extract<47:40>(v2058)
  t296 = extract<39:32>(v2058)
  t297 = extract<31:24>(v2058)
  t298 = extract<23:16>(v2058)
  t299 = extract<15:8>(v2058)
  t300 = extract<63:56>(v2057)
  t301 = extract<55:48>(v2057)
  t302 = extract<47:40>(v2057)
  t303 = extract<39:32>(v2057)
  t304 = extract<31:24>(v2057)
  t305 = extract<23:16>(v2057)
  t306 = extract<15:8>(v2057)
  t307 = extract<63:56>(v2048)
  t308 = extract<55:48>(v2048)
  t309 = extract<47:40>(v2048)
  t310 = extract<39:32>(v2048)
  t311 = extract<31:24>(v2048)
  t312 = extract<23:16>(v2048)
  t313 = extract<15:8>(v2048)
  t314 = extract<63:56>(v2051)
  t315 = extract<55:48>(v2051)
  t316 = extract<47:40>(v2051)
  t317 = extract<39:32>(v2051)
  t318 = extract<31:24>(v2051)
  t319 = extract<23:16>(v2051)
  t320 = extract<15:8>(v2051)
  t321 = extract<63:56>(v2792)
  t322 = extract<55:48>(v2792)
  t323 = extract<47:40>(v2792)
  t324 = extract<39:32>(v2792)
  t325 = extract<31:24>(v2792)
  t326 = extract<23:16>(v2792)
  t327 = extract<15:8>(v2792)
  t328 = extract<63:56>(v3024)
  t329 = extract<55:48>(v3024)
  t330 = extract<47:40>(v3024)
  t331 = extract<39:32>(v3024)
  t332 = extract<31:24>(v3024)
  t333 = extract<23:16>(v3024)
  t334 = extract<15:8>(v3024)
  t335 = extract<63:56>(v3037)
  t336 = extract<55:48>(v3037)
  t337 = extract<47:40>(v3037)
  t338 = extract<39:32>(v3037)
  t339 = extract<31:24>(v3037)
  t340 = extract<23:16>(v3037)
  t341 = extract<15:8>(v3037)
  t342 = extract<63:56>(v3050)
  t343 = extract<55:48>(v3050)
  t344 = extract<47:40>(v3050)
  t345 = extract<39:32>(v3050)
  t346 = extract<31:24>(v3050)
  t347 = extract<23:16>(v3050)
  t348 = extract<15:8>(v3050)
  t349 = extract<63:56>(v3063)
  t350 = extract<55:48>(v3063)
  t351 = extract<47:40>(v3063)
  t352 = extract<39:32>(v3063)
  t353 = extract<31:24>(v3063)
  t354 = extract<23:16>(v3063)
  t355 = extract<15:8>(v3063)
  t356 = extract<63:56>(v3076)
  t357 = extract<55:48>(v3076)
  t358 = extract<47:40>(v3076)
  t359 = extract<39:32>(v3076)
  t360 = extract<31:24>(v3076)
  t361 = extract<23:16>(v3076)
  t362 = extract<15:8>(v3076)
  t363 = extract<63:56>(v3089)
  t364 = extract<55:48>(v3089)
  t365 = extract<47:40>(v3089)
  t366 = extract<39:32>(v3089)
  t367 = extract<31:24>(v3089)
  t368 = extract<23:16>(v3089)
  t369 = extract<15:8>(v3089)
  t370 = extract<63:56>(v3216)
  t371 = extract<55:48>(v3216)
  t372 = extract<47:40>(v3216)
  t373 = extract<39:32>(v3216)
  t374 = extract<31:24>(v3216)
  t375 = extract<23:16>(v3216)
  t376 = extract<15:8>(v3216)
  t377 = extract<63:56>(v3235)
  t378 = extract<55:48>(v3235)
  t379 = extract<47:40>(v3235)
  t380 = extract<39:32>(v3235)
  t381 = extract<31:24>(v3235)
  t382 = extract<23:16>(v3235)
  t383 = extract<15:8>(v3235)
  t384 = extract<63:56>(v3254)
  t385 = extract<55:48>(v3254)
  t386 = extract<47:40>(v3254)
  t387 = extract<39:32>(v3254)
  t388 = extract<31:24>(v3254)
  t389 = extract<23:16>(v3254)
  t390 = extract<15:8>(v3254)
  t391 = extract<63:56>(v3009)
  t392 = extract<55:48>(v3009)
  t393 = extract<47:40>(v3009)
  t394 = extract<39:32>(v3009)
  t395 = extract<31:24>(v3009)
  t396 = extract<23:16>(v3009)
  t397 = extract<15:8>(v3009)
  t398 = (v4267 - v4274)
  t399 = (extract<31:0>(v4286) & extract<31:0>(v4216))
  t400 = extract<63:56>(v4289)
  t401 = extract<55:48>(v4289)
  t402 = extract<47:40>(v4289)
  t403 = extract<39:32>(v4289)
  t404 = extract<31:24>(v4288)
  t405 = extract<23:16>(v4288)
  t406 = extract<15:8>(v4288)
  t407 = (v4605 - v4612)
  t408 = (0x1 & ((v4541 == 1) ? 0x1 : 0x0))
  t409 = zext<?>(v4626)
  t410 = (extract<31:0>(v4624) & v4627)
  t411 = extract<63:56>(v4631)
  t412 = extract<55:48>(v4631)
  t413 = extract<47:40>(v4631)
  t414 = extract<39:32>(v4631)
  t415 = extract<31:24>(v4630)
  t416 = extract<23:16>(v4630)
  t417 = extract<15:8>(v4630)
  t418 = extract<63:56>(v4702)
  t419 = extract<55:48>(v4702)
  t420 = extract<47:40>(v4702)
  t421 = extract<39:32>(v4702)
  t422 = extract<31:24>(v4702)
  t423 = extract<23:16>(v4702)
  t424 = extract<15:8>(v4702)
  t425 = extract<63:56>(v5717)
  t426 = extract<55:48>(v5717)
  t427 = extract<47:40>(v5717)
  t428 = extract<39:32>(v5717)
  t429 = extract<31:24>(v5717)
  t430 = extract<23:16>(v5717)
  t431 = extract<15:8>(v5717)
  t432 = extract<63:56>(v5725)
  t433 = extract<55:48>(v5725)
  t434 = extract<47:40>(v5725)
  t435 = extract<39:32>(v5725)
  t436 = extract<31:24>(v5725)
  t437 = extract<23:16>(v5725)
  t438 = extract<15:8>(v5725)
  t439 = extract<63:56>(v5904)
  t440 = extract<55:48>(v5904)
  t441 = extract<47:40>(v5904)
  t442 = extract<39:32>(v5904)
  t443 = extract<31:24>(v5904)
  t444 = extract<23:16>(v5904)
  t445 = extract<15:8>(v5904)
  t446 = extract<31:0>(v5936)
  t447 = (v5938 & 0x3805e496)
  t448 = (extract<31:0>(v5989) & 0x2829edd9)
  t449 = (v5973 - v5957)
  t450 = (extract<31:0>(v5982) + zext<?>(v6006))
  t451 = (v5973 - v6021)
  t452 = (v6012 - (v5996 + zext<?>(v6030)))
  t453 = (v6036 + 0x5414f6ec)
  t454 = extract<63:56>(v6289)
  t455 = extract<55:48>(v6289)
  t456 = extract<47:40>(v6289)
  t457 = extract<39:32>(v6289)
  t458 = extract<31:24>(v6289)
  t459 = extract<23:16>(v6289)
  t460 = extract<15:8>(v6289)
  t461 = extract<63:56>(v6320)
  t462 = extract<55:48>(v6320)
  t463 = extract<47:40>(v6320)
  t464 = extract<39:32>(v6320)
  t465 = extract<31:24>(v6320)
  t466 = extract<23:16>(v6320)
  t467 = extract<15:8>(v6320)
  t468 = extract<63:56>(v6415)
  t469 = extract<55:48>(v6415)
  t470 = extract<47:40>(v6415)
  t471 = extract<39:32>(v6415)
  t472 = extract<31:24>(v6415)
  t473 = extract<23:16>(v6415)
  t474 = extract<15:8>(v6415)
  t475 = extract<63:56>(v6458)
  t476 = extract<55:48>(v6458)
  t477 = extract<47:40>(v6458)
  t478 = extract<39:32>(v6458)
  t479 = extract<31:24>(v6458)
  t480 = extract<23:16>(v6458)
  t481 = extract<15:8>(v6458)
  t482 = extract<63:56>(v6479)
  t483 = extract<55:48>(v6479)
  t484 = extract<47:40>(v6479)
  t485 = extract<39:32>(v6479)
  t486 = extract<63:56>(v6593)
  t487 = extract<55:48>(v6593)
  t488 = extract<47:40>(v6593)
  t489 = extract<39:32>(v6593)
  t490 = extract<31:24>(v6593)
  t491 = extract<23:16>(v6593)
  t492 = extract<15:8>(v6593)
  t493 = extract<63:56>(v6860)
  t494 = extract<55:48>(v6860)
  t495 = extract<47:40>(v6860)
  t496 = extract<39:32>(v6860)
  t497 = extract<31:24>(v6860)
  t498 = extract<23:16>(v6860)
  t499 = extract<15:8>(v6860)
  t500 = extract<63:56>(v6987)
  t501 = extract<55:48>(v6987)
  t502 = extract<47:40>(v6987)
  t503 = extract<39:32>(v6987)
  t504 = extract<31:24>(v6987)
  t505 = extract<23:16>(v6987)
  t506 = extract<15:8>(v6987)
  t507 = extract<63:56>(v7150)
  t508 = extract<55:48>(v7150)
  t509 = extract<47:40>(v7150)
  t510 = extract<39:32>(v7150)
  t511 = extract<31:24>(v7150)
  t512 = extract<23:16>(v7150)
  t513 = extract<15:8>(v7150)
  t514 = extract<63:56>(v7401)
  t515 = extract<55:48>(v7401)
  t516 = extract<47:40>(v7401)
  t517 = extract<39:32>(v7401)
  t518 = extract<31:24>(v7401)
  t519 = extract<23:16>(v7401)
  t520 = extract<15:8>(v7401)
  t521 = extract<63:56>(v7391)
  t522 = extract<55:48>(v7391)
  t523 = extract<47:40>(v7391)
  t524 = extract<39:32>(v7391)
  t525 = extract<31:24>(v7391)
  t526 = extract<23:16>(v7391)
  t527 = extract<15:8>(v7391)
  t528 = extract<63:56>(v7357)
  t529 = extract<55:48>(v7357)
  t530 = extract<47:40>(v7357)
  t531 = extract<39:32>(v7357)
  t532 = extract<31:24>(v7357)
  t533 = extract<23:16>(v7357)
  t534 = extract<15:8>(v7357)
  t535 = (v7413 & v7532)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18221a0f4: pop rax
    rax = v2497;

    // 0x18221a122: pop rbx
    rbx = v2056;

    // 0x18221a123: pop rax
    rax = v2598;

    // 0x182245656: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18229753e: mov rbp, rsp
    rbp = v2770;

    // 0x182297548: mov r9, qword ptr [r12 + 0x50]
    r9 = v2054;

    // 0x18229754d: mov rdx, qword ptr [r12 + 0x148]
    rdx = v2484;

    // 0x18229755c: mov rsi, r12
    rsi = v2673;

    // 0x18229755f: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;

    // 0x18229756b: sub rax, r9
    rax = t1;

    // 0x182297588: mov rbx, rdi
    rbx = v2849;

    // 0x1822975c1: mov rcx, rdx
    rcx = v2794;

    // 0x1822975c7: mov r10, rcx
    r10 = v2926;

    // 0x1822975ee: or r11, rbx
    r11 = v2851;

    // 0x1822975f9: mov rdi, qword ptr [rsi]
    rdi = v2710;

    // 0x182297600: mov r13, qword ptr [rsi + 8]
    r13 = v2056;

    // 0x18229760c: mov rdi, qword ptr [rsi + 0x28]
    rdi = v2055;

    // 0x182297617: mov rcx, qword ptr [rsi + 0x30]
    rcx = v2049;

    // 0x182297622: mov rcx, qword ptr [rsi + 0x38]
    rcx = v2053;

    // 0x18229762a: mov rcx, qword ptr [rsi + 0xd8]
    rcx = v2059;

    // 0x182297638: mov rcx, qword ptr [rsi + 0x130]
    rcx = v2057;

    // 0x182297643: mov rdi, qword ptr [rsi + 0x168]
    rdi = v2051;

    // 0x182297651: mov rcx, qword ptr [rsi + 0x188]
    rcx = v2598;

    // 0x18229765c: mov r8, qword ptr [rsi + 0x190]
    r8 = v2652;

    // 0x182297663: mov rdx, qword ptr [rsi + 0x68]
    rdx = v2050;

    // 0x182297667: mov rcx, qword ptr [rsi + 0x118]
    rcx = v2058;

    // 0x18229766e: mov rbx, qword ptr [rsi + 0x160]
    rbx = v2048;

    // 0x182297683: mov rsi, r14
    rsi = v3123;

    // 0x1822976c3: add rdx, r15
    rdx = t2;

    // 0x1822976cd: add rcx, r15
    rcx = t3;

    // 0x1822976d7: add rbx, rax
    rbx = t4;

    // 0x1822976de: mov rax, r14
    rax = v3123;

    // 0x1822976ef: or rax, rdi
    rax = v3138;

    // 0x182297713: mov rsi, rcx
    rsi = v3339;

    // 0x182297721: mov rax, rcx
    rax = v3339;

    // 0x182297724: sub rax, r13
    rax = t5;

    // 0x182297767: mov r9, r8
    r9 = v3115;

    // 0x182297771: mov rsi, rcx
    rsi = v3339;

    // 0x182297774: mov rdx, rcx
    rdx = v3339;

    // 0x18229778b: add rdi, rax
    rdi = v3441;

    // 0x1822977f6: mov rsi, r9
    rsi = v3449;

    // 0x18229780c: imul rdi, rax
    rdi = v3628;

    // 0x182297846: imul r9, qword ptr [rbp - 8]
    r9 = v3667;

    // 0x18229786b: mov r10, qword ptr [rbp - 0x58]
    r10 = v3102;

    // 0x182297890: add r10, rbx
    r10 = v3769;

    // 0x182297893: mov rax, qword ptr [rbp - 0x20]
    rax = v2849;

    // 0x18229789f: mov r8, rdx
    r8 = v3464;

    // 0x1822978a2: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3050;

    // 0x1822978a6: sub r8, rdx
    r8 = t6;

    // 0x1822978a9: mov r9, r11
    r9 = v2974;

    // 0x1822978bd: sub r8, rdi
    r8 = t7;

    // 0x1822978ca: add r10, r8
    r10 = t8;

    // 0x1822978d1: add rdi, rdx
    rdi = t9;

    // 0x1822978d4: add rdi, r10
    rdi = v3855;

    // 0x1822978f4: mov rcx, qword ptr [r9 + rdx]
    rcx = v3402;

    // 0x182297909: mov r9, r13
    r9 = v3009;

    // 0x18229790c: xor r9, r8
    r9 = t10;

    // 0x18229790f: imul r9, r8
    r9 = t11;

    // 0x182297913: mov rcx, r9
    rcx = v3922;

    // 0x182297916: shr rcx, 0x3c
    rcx = t12;

    // 0x18229791a: mov rsi, r9
    rsi = v3922;

    // 0x18229791d: shr rsi, 0x20
    rsi = t13;

    // 0x182297921: shr rsi, cl
    rsi = t14;

    // 0x182297932: xor rsi, r9
    rsi = t15;

    // 0x182297935: imul rsi, r8
    rsi = t16;

    // 0x182297943: mov r8, r13
    r8 = v3009;

    // 0x182297946: xor r8, rdi
    r8 = t17;

    // 0x182297949: imul r8, rdi
    r8 = t18;

    // 0x18229794d: mov rcx, r8
    rcx = v3977;

    // 0x182297950: shr rcx, 0x3c
    rcx = t19;

    // 0x182297954: mov r9, r8
    r9 = v3977;

    // 0x182297957: shr r9, 0x20
    r9 = t20;

    // 0x18229795b: shr r9, cl
    r9 = t21;

    // 0x18229795e: xor r9, r8
    r9 = t22;

    // 0x182297961: imul r9, rdi
    r9 = t23;

    // 0x182297965: xor r9, rsi
    r9 = t24;

    // 0x182297972: mov r15, r13
    r15 = v3009;

    // 0x182297975: xor r15, r10
    r15 = t25;

    // 0x182297978: imul r15, r10
    r15 = t26;

    // 0x18229797c: mov rcx, r15
    rcx = v4035;

    // 0x18229797f: shr rcx, 0x3c
    rcx = t27;

    // 0x182297983: mov r8, r15
    r8 = v4035;

    // 0x182297986: shr r8, 0x20
    r8 = t28;

    // 0x18229798a: shr r8, cl
    r8 = t29;

    // 0x182297997: add rdi, r9
    rdi = t30;

    // 0x18229799a: xor r8, r15
    r8 = t31;

    // 0x18229799d: imul r8, r10
    r8 = t32;

    // 0x1822979a1: xor r8, rsi
    r8 = t33;

    // 0x1822979ae: mov r10, r13
    r10 = v3009;

    // 0x1822979b5: xor r10, r9
    r10 = t34;

    // 0x1822979b8: imul r10, r9
    r10 = t35;

    // 0x1822979bc: mov rcx, r10
    rcx = v4114;

    // 0x1822979bf: shr rcx, 0x3c
    rcx = t36;

    // 0x1822979c3: mov r15, r10
    r15 = v4114;

    // 0x1822979c6: shr r15, 0x20
    r15 = t37;

    // 0x1822979ca: shr r15, cl
    r15 = t38;

    // 0x1822979d7: xor rcx, r8
    rcx = t39;

    // 0x1822979da: xor r15, r10
    r15 = t40;

    // 0x1822979dd: imul r15, r9
    r15 = t41;

    // 0x1822979e1: xor r15, rsi
    r15 = t42;

    // 0x1822979ee: xor r9, r15
    r9 = t43;

    // 0x1822979f5: add rdx, qword ptr [rbp - 0x68]
    rdx = v2966;

    // 0x182297a03: or r9, rcx
    r9 = t44;

    // 0x182297a06: sete r8b
    r8 = t45;

    // 0x182297a14: xor r13, r9
    r13 = t46;

    // 0x182297a17: imul r13, r9
    r13 = t47;

    // 0x182297a1b: mov rcx, r13
    rcx = v4227;

    // 0x182297a1e: shr rcx, 0x3c
    rcx = t48;

    // 0x182297a22: mov r15, r13
    r15 = v4227;

    // 0x182297a25: shr r15, 0x20
    r15 = t49;

    // 0x182297a29: shr r15, cl
    r15 = t50;

    // 0x182297a2c: xor r15, r13
    r15 = t51;

    // 0x182297a2f: imul r15, r9
    r15 = t52;

    // 0x182297a33: xor r15, rsi
    r15 = t53;

    // 0x182297a48: sete al
    rax = t54;

    // 0x182297a4b: and eax, r8d
    rax = t55;

    // 0x182297a5f: mov rbx, qword ptr [rbp - 0x48]
    rbx = v3076;

    // 0x182297a63: mov r9, rbx
    r9 = v4309;

    // 0x182297a66: xor r9, r8
    r9 = t56;

    // 0x182297a69: imul r9, r8
    r9 = t57;

    // 0x182297a6d: mov rcx, r9
    rcx = v4320;

    // 0x182297a70: shr rcx, 0x3c
    rcx = t58;

    // 0x182297a74: mov rsi, r9
    rsi = v4320;

    // 0x182297a77: shr rsi, 0x20
    rsi = t59;

    // 0x182297a7b: shr rsi, cl
    rsi = t60;

    // 0x182297a88: mov r15, rbx
    r15 = v4309;

    // 0x182297a8b: xor r15, r10
    r15 = t61;

    // 0x182297a8e: imul r15, r10
    r15 = t62;

    // 0x182297a92: mov rcx, r15
    rcx = v4360;

    // 0x182297a95: shr rcx, 0x3c
    rcx = t63;

    // 0x182297a99: mov r13, r15
    r13 = v4360;

    // 0x182297a9c: shr r13, 0x20
    r13 = t64;

    // 0x182297aa0: shr r13, cl
    r13 = t65;

    // 0x182297aa3: xor rsi, r9
    rsi = t66;

    // 0x182297aa6: imul rsi, r8
    rsi = t67;

    // 0x182297aaa: xor r13, r15
    r13 = t68;

    // 0x182297aad: imul r13, r10
    r13 = t69;

    // 0x182297ab1: xor r13, rsi
    r13 = t70;

    // 0x182297abe: xor r10, r13
    r10 = t71;

    // 0x182297acb: mov rdx, rbx
    rdx = v4309;

    // 0x182297ace: mov r9, rbx
    r9 = v4309;

    // 0x182297ad1: xor r9, r8
    r9 = t72;

    // 0x182297ad4: imul r9, r8
    r9 = t73;

    // 0x182297ad8: mov rcx, r9
    rcx = v4440;

    // 0x182297adb: shr rcx, 0x3c
    rcx = t74;

    // 0x182297adf: mov r15, r9
    r15 = v4440;

    // 0x182297ae2: shr r15, 0x20
    r15 = t75;

    // 0x182297ae6: shr r15, cl
    r15 = t76;

    // 0x182297ae9: xor r15, r9
    r15 = t77;

    // 0x182297aec: imul r15, r8
    r15 = t78;

    // 0x182297af0: xor r15, rsi
    r15 = t79;

    // 0x182297afd: xor rcx, r15
    rcx = t80;

    // 0x182297b00: imul rdi, rax
    rdi = t81;

    // 0x182297b07: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3586;

    // 0x182297b1e: sub r8, rdi
    r8 = t82;

    // 0x182297b21: imul r8, rax
    r8 = v4524;

    // 0x182297b25: or rcx, r10
    rcx = t83;

    // 0x182297b28: sete r9b
    r9 = t84;

    // 0x182297b36: mov r15, rdx
    r15 = v4429;

    // 0x182297b39: xor r15, r10
    r15 = t85;

    // 0x182297b3c: imul r15, r10
    r15 = t86;

    // 0x182297b40: mov rcx, r15
    rcx = v4556;

    // 0x182297b43: shr rcx, 0x3c
    rcx = t87;

    // 0x182297b47: mov r13, r15
    r13 = v4556;

    // 0x182297b4a: shr r13, 0x20
    r13 = t88;

    // 0x182297b4e: shr r13, cl
    r13 = t89;

    // 0x182297b51: xor r13, r15
    r13 = t90;

    // 0x182297b54: imul r13, r10
    r13 = t91;

    // 0x182297b58: mov rax, rbx
    rax = v4502;

    // 0x182297b5b: and al, r9b
    rax = t92;

    // 0x182297b5e: xor r13, rsi
    r13 = t93;

    // 0x182297b73: sete cl
    rcx = t94;

    // 0x182297b76: movzx eax, al
    rax = t95;

    // 0x182297b79: and ecx, eax
    rcx = t96;

    // 0x182297b7b: mov r10, rcx
    r10 = v4631;

    // 0x182297b8c: mov r9, rdx
    r9 = v4429;

    // 0x182297b8f: xor r9, rax
    r9 = t97;

    // 0x182297b92: imul r9, rax
    r9 = t98;

    // 0x182297b96: mov rcx, r9
    rcx = v4662;

    // 0x182297b99: shr rcx, 0x3c
    rcx = t99;

    // 0x182297b9d: mov rdx, r9
    rdx = v4662;

    // 0x182297ba0: shr rdx, 0x20
    rdx = t100;

    // 0x182297ba4: shr rdx, cl
    rdx = t101;

    // 0x182297ba7: xor rdx, r9
    rdx = t102;

    // 0x182297baa: imul rdx, rax
    rdx = t103;

    // 0x182297bae: xor rdx, rsi
    rdx = t104;

    // 0x182297bb8: add r8, rdi
    r8 = t105;

    // 0x182297bbb: mov rax, rdx
    rax = v4702;

    // 0x182297bbe: sub rax, r8
    rax = t106;

    // 0x182297bcb: add rdi, rax
    rdi = t107;

    // 0x182297bd8: mov r9, r14
    r9 = v3123;

    // 0x182297bdb: xor r9, rax
    r9 = v4748;

    // 0x182297be2: mov rcx, r9
    rcx = v4759;

    // 0x182297be9: mov rsi, r9
    rsi = v4759;

    // 0x182297bf3: imul rdi, r10
    rdi = t108;

    // 0x182297bf7: add rdi, r8
    rdi = t109;

    // 0x182297c0b: mov r9, r14
    r9 = v3123;

    // 0x182297c0e: xor r9, r8
    r9 = v4811;

    // 0x182297c15: mov rcx, r9
    rcx = v4822;

    // 0x182297c1c: mov rax, r9
    rax = v4822;

    // 0x182297c3a: mov r9, r14
    r9 = v3123;

    // 0x182297c3d: xor r9, r8
    r9 = v4869;

    // 0x182297c44: mov rcx, r9
    rcx = v4880;

    // 0x182297c4b: mov r10, r9
    r10 = v4880;

    // 0x182297c7c: mov r8, qword ptr [rbp - 8]
    r8 = v2881;

    // 0x182297c83: mov rax, rdi
    rax = v4792;

    // 0x182297c86: neg rax
    rax = t110;

    // 0x182297c93: sub rbx, rdi
    rbx = t111;

    // 0x182297ca1: imul rbx, rdx
    rbx = v4968;

    // 0x182297cb6: mov r15, r14
    r15 = v3123;

    // 0x182297cb9: xor r15, r10
    r15 = v5002;

    // 0x182297cc0: mov rcx, r15
    rcx = v5013;

    // 0x182297cc7: mov r13, r15
    r13 = v5013;

    // 0x182297d01: mov r9, rdx
    r9 = v5087;

    // 0x182297d12: xor r14, rdx
    r14 = v5107;

    // 0x182297d19: mov rcx, r14
    rcx = v5116;

    // 0x182297d20: mov r8, r14
    r8 = v5116;

    // 0x182297d3b: mov rsi, rax
    rsi = v4958;

    // 0x182297d3e: sub rsi, rbx
    rsi = t112;

    // 0x182297d4e: add r14, rsi
    r14 = t113;

    // 0x182297d55: add rbx, r14
    rbx = v4989;

    // 0x182297d58: sub rax, rbx
    rax = t114;

    // 0x182297d65: add r11, rax
    r11 = t115;

    // 0x182297d72: mov rdx, r10
    rdx = v5079;

    // 0x182297d75: mov r13, r10
    r13 = v5079;

    // 0x182297d78: xor r13, r9
    r13 = v5232;

    // 0x182297d7f: mov rcx, r13
    rcx = v5245;

    // 0x182297d86: mov r10, r13
    r10 = v5245;

    // 0x182297d9a: mov rax, rdx
    rax = v5234;

    // 0x182297d9d: mov r15, rdx
    r15 = v5234;

    // 0x182297da0: xor rax, r8
    rax = v5274;

    // 0x182297da7: mov rcx, rax
    rcx = v5287;

    // 0x182297dae: mov rdx, rax
    rdx = v5287;

    // 0x182297de0: mov r13, r15
    r13 = v5278;

    // 0x182297de3: mov r8, r15
    r8 = v5278;

    // 0x182297de6: xor r8, rax
    r8 = v5354;

    // 0x182297ded: mov rcx, r8
    rcx = v5367;

    // 0x182297df4: mov r10, r8
    r10 = v5367;

    // 0x182297e15: mov r8, qword ptr [rbp - 0x20]
    r8 = v2849;

    // 0x182297e26: mov r15, rcx
    r15 = v5434;

    // 0x182297e43: mov r9, r13
    r9 = v5356;

    // 0x182297e4d: xor r9, r8
    r9 = v5469;

    // 0x182297e54: mov rcx, r9
    rcx = v5491;

    // 0x182297e5b: mov r10, r9
    r10 = v5491;

    // 0x182297e89: mov r9, rcx
    r9 = v5554;

    // 0x182297e96: mov r8, r13
    r8 = v5356;

    // 0x182297e99: xor r8, rax
    r8 = v5563;

    // 0x182297ea0: mov rcx, r8
    rcx = v5574;

    // 0x182297ea7: mov r10, r8
    r10 = v5574;

    // 0x182297ebf: sub rsi, r14
    rsi = v5176;

    // 0x182297ec2: add rsi, r10
    rsi = t116;

    // 0x182297ec5: sub rsi, r11
    rsi = v5640;

    // 0x182297ed2: add rax, rsi
    rax = t117;

    // 0x182297ed5: add rdi, qword ptr [rbp - 0x70]
    rdi = t118;

    // 0x182297ed9: add rdi, rbx
    rdi = t119;

    // 0x182297edc: add rdi, r11
    rdi = v5674;

    // 0x182297ee9: add rcx, rdi
    rcx = t120;

    // 0x182297eec: mov rdx, r9
    rdx = v5561;

    // 0x182297efa: add rcx, rax
    rcx = v5692;

    // 0x182297efd: mov rdi, rcx
    rdi = v5717;

    // 0x182297f14: mov r9, qword ptr [rbp - 0xd8]
    r9 = v2794;

    // 0x182297f1b: mov rax, qword ptr [rbp - 0x30]
    rax = v3009;

    // 0x182297f1f: sub rax, r9
    rax = t121;

    // 0x182297f22: sub rax, rcx
    rax = t122;

    // 0x182297f25: mov rsi, rcx
    rsi = v5740;

    // 0x182297f2f: mov rcx, rax
    rcx = v5759;

    // 0x182297f3c: add rax, rcx
    rax = t123;

    // 0x182297f61: mov rcx, rdx
    rcx = v5700;

    // 0x182297f64: or rcx, r15
    rcx = v5440;

    // 0x182297f6b: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3556;

    // 0x182297f6f: or rdx, r8
    rdx = v5810;

    // 0x182297f76: mov r10, qword ptr [rbp - 0x88]
    r10 = v4976;

    // 0x182297f7d: or rdx, r10
    rdx = v5868;

    // 0x182297f80: mov r15, qword ptr [rbp - 0x18]
    r15 = v4631;

    // 0x182297f84: or rdx, r15
    rdx = t124;

    // 0x182297f87: or rdx, rcx
    rdx = v5879;

    // 0x182297f8a: or rdx, qword ptr [rbp - 8]
    rdx = v5886;

    // 0x182297f8e: imul rax, rdx
    rax = t125;

    // 0x182297f92: add rsi, rax
    rsi = t126;

    // 0x182297f95: mov r13, qword ptr [rbp - 0x40]
    r13 = v2807;

    // 0x182297fa1: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v3063;

    // 0x182297fa8: mov eax, ebx
    rax = t127;

    // 0x182297faa: and eax, 0x3805e496
    rax = t128;

    // 0x182297faf: add rax, rax
    rax = t129;

    // 0x182297fbc: lea rcx, [rbx + rsi]
    rcx = t130;

    // 0x182297fc0: mov rdi, rcx
    rdi = v5959;

    // 0x182297fc3: sub rcx, rax
    rcx = t131;

    // 0x182297fd0: and rdi, r8
    rdi = t132;

    // 0x182297fd3: mov rax, rbx
    rax = v5936;

    // 0x182297fd6: shr rax, 0x21
    rax = t133;

    // 0x182297fda: shr rbx, 0x20
    rbx = t134;

    // 0x182297fde: and ebx, 0x2829edd9
    rbx = t135;

    // 0x182297fe7: adc eax, 0
    rax = t136;

    // 0x182297fea: and rcx, r8
    rcx = t137;

    // 0x182297ff0: sbb eax, ebx
    rax = t138;

    // 0x182297ff2: add eax, 0x5414f6ec
    rax = t139;

    // 0x182297ff7: shl rax, 0x21
    rax = t140;

    // 0x182297ffb: or rax, rcx
    rax = t141;

    // 0x182298018: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v3037;

    // 0x18229801f: sub rdi, rax
    rdi = t142;

    // 0x182298022: mov r8, rdi
    r8 = v6089;

    // 0x182298025: mov r14, qword ptr [rbp - 0xb8]
    r14 = v4289;

    // 0x18229802c: imul r8, r14
    r8 = t143;

    // 0x182298030: add rax, r8
    rax = t144;

    // 0x18229804d: sub r9, rax
    r9 = t145;

    // 0x182298050: add rcx, r9
    rcx = t146;

    // 0x182298053: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v4504;

    // 0x18229805a: imul rcx, rbx
    rcx = v6141;

    // 0x18229805e: add r8, rcx
    r8 = t147;

    // 0x182298061: mov r9, rdi
    r9 = v6089;

    // 0x182298064: sub r9, r8
    r9 = t148;

    // 0x182298067: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3011;

    // 0x18229806b: sub rdi, rax
    rdi = t149;

    // 0x18229806e: add rax, rcx
    rax = t150;

    // 0x182298071: sub rdi, rcx
    rdi = t151;

    // 0x182298074: mov rcx, r9
    rcx = v6165;

    // 0x182298077: imul rcx, r15
    rcx = t152;

    // 0x18229807b: add rax, rcx
    rax = t153;

    // 0x18229807e: sub rdi, rcx
    rdi = t154;

    // 0x182298081: sub r9, rcx
    r9 = t155;

    // 0x182298084: mov rcx, rdi
    rcx = v6213;

    // 0x182298087: imul rcx, r10
    rcx = v6229;

    // 0x18229808b: mov r15, r10
    r15 = v5868;

    // 0x18229808e: add rax, rcx
    rax = t156;

    // 0x182298091: sub r9, rcx
    r9 = t157;

    // 0x182298094: sub rdi, rcx
    rdi = t158;

    // 0x182298097: mov rsi, qword ptr [rbp - 8]
    rsi = v5087;

    // 0x18229809f: add rax, r9
    rax = v6237;

    // 0x1822980a2: sub rdi, r9
    rdi = v6253;

    // 0x1822980a5: mov r9, qword ptr [rbp - 0x80]
    r9 = v5830;

    // 0x1822980ad: add rdi, rax
    rdi = v6267;

    // 0x1822980b4: mov rax, qword ptr [rbp - 0x28]
    rax = v3050;

    // 0x1822980b8: add rax, qword ptr [rbp - 0x60]
    rax = t159;

    // 0x1822980bc: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3254;

    // 0x1822980c0: imul rcx, r14
    rcx = t160;

    // 0x1822980c8: mov r8, r14
    r8 = v6099;

    // 0x1822980d5: imul rdi, r14
    rdi = t161;

    // 0x1822980e3: imul rcx, r14
    rcx = t162;

    // 0x1822980e7: mov r10, rbx
    r10 = v6149;

    // 0x1822980ea: or r8, rbx
    r8 = t163;

    // 0x1822980ed: mov r13, r15
    r13 = v6235;

    // 0x1822980f0: or r8, r15
    r8 = t164;

    // 0x1822980f3: mov rbx, qword ptr [rbp - 0x18]
    rbx = v4631;

    // 0x1822980f7: or r8, rbx
    r8 = t165;

    // 0x1822980fa: or r8, r9
    r8 = v6369;

    // 0x1822980fd: or r8, rsi
    r8 = v6376;

    // 0x182298100: imul r8, rax
    r8 = t166;

    // 0x182298104: mov r15, qword ptr [rbp - 0x108]
    r15 = v3147;

    // 0x182298112: add r8, r12
    r8 = t167;

    // 0x182298115: mov r12, qword ptr [rbp - 0x40]
    r12 = v2807;

    // 0x18229811e: mov r8, qword ptr [rbp - 0x68]
    r8 = v2966;

    // 0x182298122: add r8, qword ptr [rbp - 0x120]
    r8 = t168;

    // 0x182298129: imul r8, rdx
    r8 = t169;

    // 0x182298134: add r8, r11
    r8 = t170;

    // 0x18229813c: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5850;

    // 0x182298140: or rdx, rbx
    rdx = v6367;

    // 0x182298147: mov r8, qword ptr [rbp - 0x110]
    r8 = v3216;

    // 0x18229814e: imul rdx, r8
    rdx = t171;

    // 0x182298152: mov rax, qword ptr [rbp - 0xe8]
    rax = v4183;

    // 0x182298159: sub rax, rdx
    rax = t172;

    // 0x18229815c: sub r8, rdx
    r8 = t173;

    // 0x18229815f: mov r14, qword ptr [rbp - 0x118]
    r14 = v3235;

    // 0x182298166: sub r14, rdx
    r14 = t174;

    // 0x182298169: add rdx, r11
    rdx = t175;

    // 0x18229816c: imul rax, r13
    rax = v6505;

    // 0x182298170: sub r8, rax
    r8 = t176;

    // 0x182298173: sub r14, rax
    r14 = t177;

    // 0x182298176: add rdx, rax
    rdx = t178;

    // 0x18229817d: sub r14, r8
    r14 = v6551;

    // 0x182298180: add rdx, r8
    rdx = v6559;

    // 0x182298187: mov rsi, r9
    rsi = v6283;

    // 0x18229818a: add rdx, r14
    rdx = v6579;

    // 0x182298192: mov rdx, r15
    rdx = v6394;

    // 0x182298195: mov r9, qword ptr [rbp - 0x28]
    r9 = v6320;

    // 0x182298199: add rdx, r9
    rdx = t179;

    // 0x18229819c: mov rax, qword ptr [rbp - 0x90]
    rax = v5740;

    // 0x1822981a3: sub rax, rdx
    rax = t180;

    // 0x1822981b0: add r8, rax
    r8 = t181;

    // 0x1822981b3: mov rax, qword ptr [rbp - 0x100]
    rax = v3498;

    // 0x1822981c1: imul r8, r10
    r8 = v6636;

    // 0x1822981cf: add r15, rcx
    r15 = t182;

    // 0x1822981d2: imul r15, r10
    r15 = v6660;

    // 0x1822981d6: lea r11, [r9 + r8]
    r11 = t183;

    // 0x1822981da: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3254;

    // 0x1822981de: sub rdx, r11
    rdx = t184;

    // 0x1822981e1: sub rcx, r15
    rcx = t185;

    // 0x1822981ee: add r14, rcx
    r14 = t186;

    // 0x1822981f1: imul r14, rbx
    r14 = t187;

    // 0x1822981f5: imul rbx, rdx
    rbx = t188;

    // 0x1822981f9: sub rax, r9
    rax = t189;

    // 0x1822981fc: sub rax, r8
    rax = t190;

    // 0x1822981ff: sub rax, rbx
    rax = t191;

    // 0x18229820c: add r12, rax
    r12 = t192;

    // 0x18229820f: mov rax, qword ptr [rbp - 0x60]
    rax = v3186;

    // 0x182298213: sub rax, r9
    rax = t193;

    // 0x182298216: sub rax, r8
    rax = t194;

    // 0x182298219: sub rax, rbx
    rax = t195;

    // 0x18229821c: add rax, qword ptr [rbp - 0xa8]
    rax = v6762;

    // 0x182298223: mov r9, qword ptr [rbp - 0x38]
    r9 = v6396;

    // 0x182298227: add r9, r11
    r9 = t196;

    // 0x18229822a: sub rdx, rbx
    rdx = t197;

    // 0x18229822d: add r9, rbx
    r9 = t198;

    // 0x182298230: imul r12, r13
    r12 = v6736;

    // 0x182298234: sub rdx, r12
    rdx = t199;

    // 0x182298237: sub rax, r12
    rax = t200;

    // 0x18229823a: add r9, r12
    r9 = t201;

    // 0x18229823d: mov r11, qword ptr [rbp - 8]
    r11 = v5087;

    // 0x182298245: sub rax, rdx
    rax = v6816;

    // 0x182298248: add r9, rdx
    r9 = v6824;

    // 0x18229824b: mov rbx, rsi
    rbx = v6591;

    // 0x182298252: add r9, rax
    r9 = v6846;

    // 0x182298255: mov r12, qword ptr [rbp - 0x40]
    r12 = v2807;

    // 0x182298261: mov r9, qword ptr [rbp - 0x150]
    r9 = v3089;

    // 0x182298268: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3076;

    // 0x18229826c: sub r9, rsi
    r9 = t202;

    // 0x18229826f: mov rax, qword ptr [rbp - 0x10]
    rax = v6479;

    // 0x182298273: imul rax, r9
    rax = t203;

    // 0x182298277: add rsi, rax
    rsi = t204;

    // 0x18229827a: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3898;

    // 0x182298281: sub rdx, rsi
    rdx = t205;

    // 0x182298284: imul rdx, r13
    rdx = v6909;

    // 0x182298288: add rax, rdx
    rax = t206;

    // 0x18229828b: sub r9, rax
    r9 = t207;

    // 0x18229828e: mov r8, qword ptr [rbp - 0x158]
    r8 = v3024;

    // 0x182298295: sub r8, rsi
    r8 = t208;

    // 0x182298298: add rsi, rdx
    rsi = t209;

    // 0x18229829b: sub r8, rdx
    r8 = t210;

    // 0x1822982a2: add rsi, r9
    rsi = v6947;

    // 0x1822982a5: sub r8, r9
    r8 = v6955;

    // 0x1822982ac: add r8, rsi
    r8 = v6967;

    // 0x1822982b7: mov r8, qword ptr [rbp - 0x58]
    r8 = v3102;

    // 0x1822982cf: mov r8, qword ptr [rbp - 0x160]
    r8 = v2911;

    // 0x1822982d6: or r8, qword ptr [rbp - 0x30]
    r8 = v5810;

    // 0x1822982da: or r8, rbx
    r8 = v6854;

    // 0x1822982dd: or r8, r11
    r8 = v6832;

    // 0x1822982e4: add r8, qword ptr [rbp - 0x140]
    r8 = v3402;

    // 0x1822982f3: mov rax, qword ptr [rbp - 0xd0]
    rax = v4702;

    // 0x1822982fa: mov r8, qword ptr [rbp - 0xc8]
    r8 = v5156;

    // 0x182298301: sub r8, rax
    r8 = t211;

    // 0x18229830e: add rsi, r8
    rsi = t212;

    // 0x182298315: add rsi, rax
    rsi = v7072;

    // 0x182298318: mov rax, qword ptr [rbp - 0x20]
    rax = v5614;

    // 0x18229831c: sub rax, rsi
    rax = t213;

    // 0x182298329: add r8, rax
    r8 = t214;

    // 0x18229832c: add rsi, qword ptr [rbp - 0x70]
    rsi = t215;

    // 0x18229833a: add r9, rsi
    r9 = t216;

    // 0x18229833d: mov rax, qword ptr [rbp - 0x98]
    rax = v5561;

    // 0x182298348: add r9, r8
    r9 = v7136;

    // 0x182298353: sub rcx, r14
    rcx = t217;

    // 0x182298360: add rsi, rcx
    rsi = t218;

    // 0x182298363: imul rsi, r13
    rsi = v7179;

    // 0x182298367: sub rcx, rsi
    rcx = t219;

    // 0x182298374: add r8, rcx
    r8 = t220;

    // 0x18229837b: sub rcx, r8
    rcx = v7191;

    // 0x182298388: add r9, rcx
    r9 = t221;

    // 0x182298393: sub rcx, r9
    rcx = v7213;

    // 0x1822983a0: add r10, rcx
    r10 = t222;

    // 0x1822983a7: add rdi, qword ptr [rbp - 0x148]
    rdi = t223;

    // 0x1822983ae: add rdi, r15
    rdi = t224;

    // 0x1822983b1: add rdi, r14
    rdi = t225;

    // 0x1822983b4: add rdi, rsi
    rdi = t226;

    // 0x1822983b7: add rdi, r8
    rdi = v7281;

    // 0x1822983ba: add rdi, r9
    rdi = v7289;

    // 0x1822983bd: add rdi, r10
    rdi = v7297;

    // 0x1822983ca: add rax, rdi
    rax = t227;

    // 0x1822983cd: add rax, qword ptr [rbp - 0xb0]
    rax = t228;

    // 0x1822983db: pop rbp
    rbp = v2057;

    // 0x182220664: mov rsp, r12
    rsp = v6868;

    // 0x18221a20d: mov rbx, qword ptr [rsp + 0x10]
    rbx = v5904;

    // 0x18221a212: mov r12, qword ptr [rsp + 0x18]
    r12 = 0x600000000400;

    // 0x18221a217: movups xmm7, xmmword ptr [rsp + 0x20]
    zmm7 = 0x0;

    // 0x18221a21c: mov r15, qword ptr [rsp + 0x30]
    r15 = v2055;

    // 0x18221a221: mov rdx, qword ptr [rsp + 0x38]
    rdx = v6289;

    // 0x18221a226: mov r13, qword ptr [rsp + 0x40]
    r13 = v6415;

    // 0x18221a22b: movups xmm0, xmmword ptr [rsp + 0x48]
    zmm0 = 0x0;

    // 0x18221a230: mov r14, qword ptr [rsp + 0x58]
    r14 = v6458;

    // 0x18221a235: movups xmm14, xmmword ptr [rsp + 0x60]
    zmm14 = 0x0;

    // 0x18221a23b: mov r8, qword ptr [rsp + 0x70]
    r8 = v6593;

    // 0x18221a240: movups xmm6, xmmword ptr [rsp + 0x78]
    zmm6 = 0x0;

    // 0x18221a245: movups xmm12, xmmword ptr [rsp + 0x88]
    zmm12 = 0x0;

    // 0x18221a256: movups xmm8, xmmword ptr [rsp + 0xa0]
    zmm8 = 0x0;

    // 0x18221a25f: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x18221a268: movups xmm9, xmmword ptr [rsp + 0xc0]
    zmm9 = 0x0;

    // 0x18221a271: movups xmm11, xmmword ptr [rsp + 0xd0]
    zmm11 = 0x0;

    // 0x18221a27a: mov rdi, qword ptr [rsp + 0xe0]
    rdi = v2059;

    // 0x18221a282: movups xmm15, xmmword ptr [rsp + 0xe8]
    zmm15 = 0x0;

    // 0x18221a28b: movups xmm5, xmmword ptr [rsp + 0xf8]
    zmm5 = 0x0;

    // 0x18221a293: movups xmm3, xmmword ptr [rsp + 0x108]
    zmm3 = 0x0;

    // 0x18221a2a3: mov rsi, qword ptr [rsp + 0x120]
    rsi = v2058;

    // 0x18221a2ab: movups xmm10, xmmword ptr [rsp + 0x128]
    zmm10 = 0x0;

    // 0x18221a2b4: mov rbp, qword ptr [rsp + 0x138]
    rbp = v2057;

    // 0x18221a2bc: movups xmm4, xmmword ptr [rsp + 0x140]
    zmm4 = 0x0;

    // 0x18221a2c4: movups xmm2, xmmword ptr [rsp + 0x158]
    zmm2 = 0x0;

    // 0x18221a2cc: mov rcx, qword ptr [rsp + 0x168]
    rcx = v6860;

    // 0x18221a2d4: mov r9, qword ptr [rsp + 0x170]
    r9 = v6987;

    // 0x18221a2dc: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x18221a2e4: mov rax, qword ptr [rsp + 0x190]
    rax = v7053;

    // 0x18005c624: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18005c625: mov r10, rcx
    r10 = v7411;

    // 0x18005c632: mov rsi, rdx
    rsi = v7365;

    // 0x18005c635: imul rsi, r11
    rsi = t229;

    // 0x18005c639: mov rax, rsi
    rax = v7477;

    // 0x18005c63c: shr rax, 0x20
    rax = t230;

    // 0x18005c640: mov rcx, rsi
    rcx = v7477;

    // 0x18005c643: shr rcx, 0x3c
    rcx = t231;

    // 0x18005c647: shr rax, cl
    rax = t232;

    // 0x18005c64a: xor rax, rsi
    rax = t233;

    // 0x18005c64d: imul rax, r11
    rax = t234;

    // 0x18005c651: xor rax, rdx
    rax = t235;

    // 0x18005c65e: imul rdx, rax
    rdx = t236;

    // 0x18005c66c: xor rcx, rdx
    rcx = t237;

    // 0x18005c67e: imul rax, rdx
    rax = t238;

    // 0x18005c68c: xor rsi, rax
    rsi = t239;

    // 0x18005c68f: mov r11, rcx
    r11 = v7532;

    // 0x18005c697: mov rax, r11
    rax = v7562;

    // 0x18005c69a: mul r10
    rax = t240;
    rdx = t241;

    // 0x18005c69d: div r8
    rax = t242;
    rdx = t243;

    // 0x18221a000: mov qword ptr [rsp + 0x10], rbx
    *(uint8_t*)0x7fff001fee4f = t244;
    *(uint8_t*)0x7fff001fee4e = t245;
    *(uint8_t*)0x7fff001fee4d = t246;
    *(uint8_t*)0x7fff001fee4c = t247;
    *(uint8_t*)0x7fff001fee4b = t248;
    *(uint8_t*)0x7fff001fee4a = t249;
    *(uint8_t*)0x7fff001fee49 = t250;
    *(uint64_t*)0x7fff001fee48 = v2056;

    // 0x18221a005: mov qword ptr [rsp + 0x18], r12
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x60;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x4;
    *(uint64_t*)0x7fff001fee50 = 0x600000000400;

    // 0x18221a00a: movups xmmword ptr [rsp + 0x20], xmm7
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

    // 0x18221a00f: mov qword ptr [rsp + 0x30], r15
    *(uint8_t*)0x7fff001fee6f = t251;
    *(uint8_t*)0x7fff001fee6e = t252;
    *(uint8_t*)0x7fff001fee6d = t253;
    *(uint8_t*)0x7fff001fee6c = t254;
    *(uint8_t*)0x7fff001fee6b = t255;
    *(uint8_t*)0x7fff001fee6a = t256;
    *(uint8_t*)0x7fff001fee69 = t257;
    *(uint64_t*)0x7fff001fee68 = v2055;

    // 0x18221a014: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fee77 = t258;
    *(uint8_t*)0x7fff001fee76 = t259;
    *(uint8_t*)0x7fff001fee75 = t260;
    *(uint8_t*)0x7fff001fee74 = t261;
    *(uint8_t*)0x7fff001fee73 = t262;
    *(uint8_t*)0x7fff001fee72 = t263;
    *(uint8_t*)0x7fff001fee71 = t264;
    *(uint64_t*)0x7fff001fee70 = v2049;

    // 0x18221a019: mov qword ptr [rsp + 0x40], r13
    *(uint8_t*)0x7fff001fee7f = t265;
    *(uint8_t*)0x7fff001fee7e = t266;
    *(uint8_t*)0x7fff001fee7d = t267;
    *(uint8_t*)0x7fff001fee7c = t268;
    *(uint8_t*)0x7fff001fee7b = t269;
    *(uint8_t*)0x7fff001fee7a = t270;
    *(uint8_t*)0x7fff001fee79 = t271;
    *(uint64_t*)0x7fff001fee78 = v2053;

    // 0x18221a01e: movups xmmword ptr [rsp + 0x48], xmm0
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

    // 0x18221a023: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t272;
    *(uint8_t*)0x7fff001fee96 = t273;
    *(uint8_t*)0x7fff001fee95 = t274;
    *(uint8_t*)0x7fff001fee94 = t275;
    *(uint8_t*)0x7fff001fee93 = t276;
    *(uint8_t*)0x7fff001fee92 = t277;
    *(uint8_t*)0x7fff001fee91 = t278;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x18221a028: movups xmmword ptr [rsp + 0x60], xmm14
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

    // 0x18221a02e: mov qword ptr [rsp + 0x70], r8
    *(uint8_t*)0x7fff001feeaf = t279;
    *(uint8_t*)0x7fff001feeae = t280;
    *(uint8_t*)0x7fff001feead = t281;
    *(uint8_t*)0x7fff001feeac = t282;
    *(uint8_t*)0x7fff001feeab = t283;
    *(uint8_t*)0x7fff001feeaa = t284;
    *(uint8_t*)0x7fff001feea9 = t285;
    *(uint64_t*)0x7fff001feea8 = v2050;

    // 0x18221a033: movups xmmword ptr [rsp + 0x78], xmm6
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint8_t*)0x7fff001feeb8 = 0x0;
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint128_t*)0x7fff001feeb0 = 0x0;

    // 0x18221a038: movups xmmword ptr [rsp + 0x88], xmm12
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint8_t*)0x7fff001feec8 = 0x0;
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint128_t*)0x7fff001feec0 = 0x0;

    // 0x18221a041: mov qword ptr [rsp + 0x98], r10
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = 0x0;

    // 0x18221a049: movups xmmword ptr [rsp + 0xa0], xmm8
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

    // 0x18221a052: movups xmmword ptr [rsp + 0xb0], xmm13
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

    // 0x18221a05b: movups xmmword ptr [rsp + 0xc0], xmm9
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint8_t*)0x7fff001fef00 = 0x0;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x18221a064: movups xmmword ptr [rsp + 0xd0], xmm11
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

    // 0x18221a06d: mov qword ptr [rsp + 0xe0], rdi
    *(uint8_t*)0x7fff001fef1f = t286;
    *(uint8_t*)0x7fff001fef1e = t287;
    *(uint8_t*)0x7fff001fef1d = t288;
    *(uint8_t*)0x7fff001fef1c = t289;
    *(uint8_t*)0x7fff001fef1b = t290;
    *(uint8_t*)0x7fff001fef1a = t291;
    *(uint8_t*)0x7fff001fef19 = t292;
    *(uint64_t*)0x7fff001fef18 = v2059;

    // 0x18221a075: movups xmmword ptr [rsp + 0xe8], xmm15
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

    // 0x18221a07e: movups xmmword ptr [rsp + 0xf8], xmm5
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint8_t*)0x7fff001fef38 = 0x0;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint128_t*)0x7fff001fef30 = 0x0;

    // 0x18221a086: movups xmmword ptr [rsp + 0x108], xmm3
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

    // 0x18221a08e: mov qword ptr [rsp + 0x118], r11
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint64_t*)0x7fff001fef50 = 0x0;

    // 0x18221a096: mov qword ptr [rsp + 0x120], rsi
    *(uint8_t*)0x7fff001fef5f = t293;
    *(uint8_t*)0x7fff001fef5e = t294;
    *(uint8_t*)0x7fff001fef5d = t295;
    *(uint8_t*)0x7fff001fef5c = t296;
    *(uint8_t*)0x7fff001fef5b = t297;
    *(uint8_t*)0x7fff001fef5a = t298;
    *(uint8_t*)0x7fff001fef59 = t299;
    *(uint64_t*)0x7fff001fef58 = v2058;

    // 0x18221a09e: movups xmmword ptr [rsp + 0x128], xmm10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint8_t*)0x7fff001fef68 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x18221a0a7: mov qword ptr [rsp + 0x138], rbp
    *(uint8_t*)0x7fff001fef77 = t300;
    *(uint8_t*)0x7fff001fef76 = t301;
    *(uint8_t*)0x7fff001fef75 = t302;
    *(uint8_t*)0x7fff001fef74 = t303;
    *(uint8_t*)0x7fff001fef73 = t304;
    *(uint8_t*)0x7fff001fef72 = t305;
    *(uint8_t*)0x7fff001fef71 = t306;
    *(uint64_t*)0x7fff001fef70 = v2057;

    // 0x18221a0af: movups xmmword ptr [rsp + 0x140], xmm4
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef80 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;

    // 0x18221a0c0: mov qword ptr [rsp + 0x158], rax
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x7f;
    *(uint8_t*)0x7fff001fef8c = 0xff;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x1f;
    *(uint8_t*)0x7fff001fef89 = 0xf0;
    *(uint64_t*)0x7fff001fef88 = v2484;

    // 0x18221a0c9: movups xmmword ptr [rsp + 0x158], xmm2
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

    // 0x18221a0d1: mov qword ptr [rsp + 0x168], rcx
    *(uint8_t*)0x7fff001fefa7 = t307;
    *(uint8_t*)0x7fff001fefa6 = t308;
    *(uint8_t*)0x7fff001fefa5 = t309;
    *(uint8_t*)0x7fff001fefa4 = t310;
    *(uint8_t*)0x7fff001fefa3 = t311;
    *(uint8_t*)0x7fff001fefa2 = t312;
    *(uint8_t*)0x7fff001fefa1 = t313;
    *(uint64_t*)0x7fff001fefa0 = v2048;

    // 0x18221a0d9: mov qword ptr [rsp + 0x170], r9
    *(uint8_t*)0x7fff001fefaf = t314;
    *(uint8_t*)0x7fff001fefae = t315;
    *(uint8_t*)0x7fff001fefad = t316;
    *(uint8_t*)0x7fff001fefac = t317;
    *(uint8_t*)0x7fff001fefab = t318;
    *(uint8_t*)0x7fff001fefaa = t319;
    *(uint8_t*)0x7fff001fefa9 = t320;
    *(uint64_t*)0x7fff001fefa8 = v2051;

    // 0x18221a0e1: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint8_t*)0x7fff001fefb8 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x18221a0e9: push rax
    *(uint64_t*)0x7fff001fee30 = v2497;

    // 0x18221a0ec: mov qword ptr [rsp + 0x190], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v2584;

    // 0x18221a0f5: mov qword ptr [rsp + 0x190], rax
    *(uint64_t*)0x7fff001fefc8 = v2598;

    // 0x18221a108: push rax
    *(uint64_t*)0x7fff001fee28 = v2598;

    // 0x18221a109: push rbx
    *(uint8_t*)0x7fff001fee27 = t244;
    *(uint8_t*)0x7fff001fee26 = t245;
    *(uint8_t*)0x7fff001fee25 = t246;
    *(uint8_t*)0x7fff001fee24 = t247;
    *(uint8_t*)0x7fff001fee23 = t248;
    *(uint8_t*)0x7fff001fee22 = t249;
    *(uint8_t*)0x7fff001fee21 = t250;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x18221a11a: mov qword ptr [rsp + 0x1b0], rbx
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x1;
    *(uint8_t*)0x7fff001fefd3 = 0x7f;
    *(uint8_t*)0x7fff001fefd2 = 0xff;
    *(uint8_t*)0x7fff001fefd1 = 0xbd;
    *(uint64_t*)0x7fff001fefd0 = v2652;

    // 0x182222b8a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x182245667: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x182245678: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18229753d: push rbp
    *(uint8_t*)0x7fff001fee37 = t300;
    *(uint8_t*)0x7fff001fee36 = t301;
    *(uint8_t*)0x7fff001fee35 = t302;
    *(uint8_t*)0x7fff001fee34 = t303;
    *(uint8_t*)0x7fff001fee33 = t304;
    *(uint8_t*)0x7fff001fee32 = t305;
    *(uint8_t*)0x7fff001fee31 = t306;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x182297555: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xf0;
    *(uint64_t*)0x7fff001fed58 = v2794;

    // 0x18229756e: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = t321;
    *(uint8_t*)0x7fff001fed16 = t322;
    *(uint8_t*)0x7fff001fed15 = t323;
    *(uint8_t*)0x7fff001fed14 = t324;
    *(uint8_t*)0x7fff001fed13 = t325;
    *(uint8_t*)0x7fff001fed12 = t326;
    *(uint8_t*)0x7fff001fed11 = t327;
    *(uint64_t*)0x7fff001fed10 = v2792;

    // 0x182297581: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xe76f8f62d81db7fc;

    // 0x18229758b: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v2849;

    // 0x18229759b: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x22a80954203fedc6;

    // 0x1822975a2: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v2881;

    // 0x1822975b3: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x22a80954203fedc5;

    // 0x1822975ba: mov qword ptr [rbp - 0x160], r11
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v2911;

    // 0x1822975d7: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = 0x27;
    *(uint8_t*)0x7fff001fed06 = 0x74;
    *(uint8_t*)0x7fff001fed05 = 0x40;
    *(uint8_t*)0x7fff001fed04 = 0xf8;
    *(uint8_t*)0x7fff001fed03 = 0xe3;
    *(uint8_t*)0x7fff001fed02 = 0x50;
    *(uint8_t*)0x7fff001fed01 = 0x44;
    *(uint64_t*)0x7fff001fed00 = v2938;

    // 0x1822975f5: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xee;
    *(uint64_t*)0x7fff001fedf0 = v2807;

    // 0x1822975fc: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0xd0;
    *(uint8_t*)0x7fff001fedc6 = 0xb6;
    *(uint8_t*)0x7fff001fedc5 = 0x2a;
    *(uint8_t*)0x7fff001fedc4 = 0x96;
    *(uint8_t*)0x7fff001fedc3 = 0x46;
    *(uint8_t*)0x7fff001fedc2 = 0x87;
    *(uint8_t*)0x7fff001fedc1 = 0x2f;
    *(uint64_t*)0x7fff001fedc0 = v2996;

    // 0x182297608: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3011;

    // 0x182297610: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = t328;
    *(uint8_t*)0x7fff001fecde = t329;
    *(uint8_t*)0x7fff001fecdd = t330;
    *(uint8_t*)0x7fff001fecdc = t331;
    *(uint8_t*)0x7fff001fecdb = t332;
    *(uint8_t*)0x7fff001fecda = t333;
    *(uint8_t*)0x7fff001fecd9 = t334;
    *(uint64_t*)0x7fff001fecd8 = v3024;

    // 0x18229761b: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t335;
    *(uint8_t*)0x7fff001fed46 = t336;
    *(uint8_t*)0x7fff001fed45 = t337;
    *(uint8_t*)0x7fff001fed44 = t338;
    *(uint8_t*)0x7fff001fed43 = t339;
    *(uint8_t*)0x7fff001fed42 = t340;
    *(uint8_t*)0x7fff001fed41 = t341;
    *(uint64_t*)0x7fff001fed40 = v3037;

    // 0x182297626: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t342;
    *(uint8_t*)0x7fff001fee0e = t343;
    *(uint8_t*)0x7fff001fee0d = t344;
    *(uint8_t*)0x7fff001fee0c = t345;
    *(uint8_t*)0x7fff001fee0b = t346;
    *(uint8_t*)0x7fff001fee0a = t347;
    *(uint8_t*)0x7fff001fee09 = t348;
    *(uint64_t*)0x7fff001fee08 = v3050;

    // 0x182297631: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t349;
    *(uint8_t*)0x7fff001fed56 = t350;
    *(uint8_t*)0x7fff001fed55 = t351;
    *(uint8_t*)0x7fff001fed54 = t352;
    *(uint8_t*)0x7fff001fed53 = t353;
    *(uint8_t*)0x7fff001fed52 = t354;
    *(uint8_t*)0x7fff001fed51 = t355;
    *(uint64_t*)0x7fff001fed50 = v3063;

    // 0x18229763f: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t356;
    *(uint8_t*)0x7fff001fedee = t357;
    *(uint8_t*)0x7fff001feded = t358;
    *(uint8_t*)0x7fff001fedec = t359;
    *(uint8_t*)0x7fff001fedeb = t360;
    *(uint8_t*)0x7fff001fedea = t361;
    *(uint8_t*)0x7fff001fede9 = t362;
    *(uint64_t*)0x7fff001fede8 = v3076;

    // 0x18229764a: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = t363;
    *(uint8_t*)0x7fff001fece6 = t364;
    *(uint8_t*)0x7fff001fece5 = t365;
    *(uint8_t*)0x7fff001fece4 = t366;
    *(uint8_t*)0x7fff001fece3 = t367;
    *(uint8_t*)0x7fff001fece2 = t368;
    *(uint8_t*)0x7fff001fece1 = t369;
    *(uint64_t*)0x7fff001fece0 = v3089;

    // 0x182297658: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3102;

    // 0x18229769d: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0xad;
    *(uint8_t*)0x7fff001fed2e = 0x2e;
    *(uint8_t*)0x7fff001fed2d = 0x13;
    *(uint8_t*)0x7fff001fed2c = 0xe5;
    *(uint8_t*)0x7fff001fed2b = 0x9;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xbc;
    *(uint64_t*)0x7fff001fed28 = v3147;

    // 0x1822976a7: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = 0x52;
    *(uint8_t*)0x7fff001fed0e = 0xd1;
    *(uint8_t*)0x7fff001fed0d = 0x6c;
    *(uint8_t*)0x7fff001fed0c = 0x1b;
    *(uint8_t*)0x7fff001fed0b = 0xf6;
    *(uint8_t*)0x7fff001fed0a = 0xc0;
    *(uint8_t*)0x7fff001fed09 = 0x53;
    *(uint64_t*)0x7fff001fed08 = v3165;

    // 0x1822976bb: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x59;
    *(uint8_t*)0x7fff001fedd6 = 0x7b;
    *(uint8_t*)0x7fff001fedd5 = 0xa1;
    *(uint8_t*)0x7fff001fedd4 = 0x13;
    *(uint8_t*)0x7fff001fedd3 = 0xc6;
    *(uint8_t*)0x7fff001fedd2 = 0xe3;
    *(uint8_t*)0x7fff001fedd1 = 0x66;
    *(uint64_t*)0x7fff001fedd0 = v3186;

    // 0x1822976bf: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = 0xda;
    *(uint8_t*)0x7fff001fedce = 0xc5;
    *(uint8_t*)0x7fff001fedcd = 0xe8;
    *(uint8_t*)0x7fff001fedcc = 0x37;
    *(uint8_t*)0x7fff001fedcb = 0x70;
    *(uint8_t*)0x7fff001fedca = 0xef;
    *(uint8_t*)0x7fff001fedc9 = 0xe9;
    *(uint64_t*)0x7fff001fedc8 = v2966;

    // 0x1822976c6: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t370;
    *(uint8_t*)0x7fff001fed26 = t371;
    *(uint8_t*)0x7fff001fed25 = t372;
    *(uint8_t*)0x7fff001fed24 = t373;
    *(uint8_t*)0x7fff001fed23 = t374;
    *(uint8_t*)0x7fff001fed22 = t375;
    *(uint8_t*)0x7fff001fed21 = t376;
    *(uint64_t*)0x7fff001fed20 = v3216;

    // 0x1822976d0: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t377;
    *(uint8_t*)0x7fff001fed1e = t378;
    *(uint8_t*)0x7fff001fed1d = t379;
    *(uint8_t*)0x7fff001fed1c = t380;
    *(uint8_t*)0x7fff001fed1b = t381;
    *(uint8_t*)0x7fff001fed1a = t382;
    *(uint8_t*)0x7fff001fed19 = t383;
    *(uint64_t*)0x7fff001fed18 = v3235;

    // 0x1822976da: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = t384;
    *(uint8_t*)0x7fff001fede6 = t385;
    *(uint8_t*)0x7fff001fede5 = t386;
    *(uint8_t*)0x7fff001fede4 = t387;
    *(uint8_t*)0x7fff001fede3 = t388;
    *(uint8_t*)0x7fff001fede2 = t389;
    *(uint8_t*)0x7fff001fede1 = t390;
    *(uint64_t*)0x7fff001fede0 = v3254;

    // 0x1822976e5: cmp rdi, rsi
    *(bytes<0>*)<sym> = v3138;

    // 0x18229771d: mov qword ptr [rsi + rax], rdi
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x82;
    *(uint8_t*)0x1a = 0x1d;
    *(uint8_t*)0x19 = 0x38;
    *(uint64_t*)0x18 = v3331;

    // 0x182297738: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = 0x23;
    *(uint8_t*)0x7fff001fecfe = 0x62;
    *(uint8_t*)0x7fff001fecfd = 0x7a;
    *(uint8_t*)0x7fff001fecfc = 0x7b;
    *(uint8_t*)0x7fff001fecfb = 0x28;
    *(uint8_t*)0x7fff001fecfa = 0x5b;
    *(uint8_t*)0x7fff001fecf9 = 0x5f;
    *(uint64_t*)0x7fff001fecf8 = v3382;

    // 0x18229774c: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0x9c;
    *(uint8_t*)0x7fff001fecf6 = 0xda;
    *(uint8_t*)0x7fff001fecf5 = 0xd8;
    *(uint8_t*)0x7fff001fecf4 = 0xec;
    *(uint8_t*)0x7fff001fecf3 = 0x5a;
    *(uint8_t*)0x7fff001fecf2 = 0x1b;
    *(uint8_t*)0x7fff001fecf1 = 0x9c;
    *(uint64_t*)0x7fff001fecf0 = v3402;

    // 0x182297753: mov qword ptr [rax + r13], rsi
    *(uint8_t*)0x7 = 0x9c;
    *(uint8_t*)0x6 = 0xda;
    *(uint8_t*)0x5 = 0xd8;
    *(uint8_t*)0x4 = 0xec;
    *(uint8_t*)0x3 = 0x5a;
    *(uint8_t*)0x2 = 0x1b;
    *(uint8_t*)0x1 = 0x9c;
    *(uint64_t*)0x0 = v3402;

    // 0x18229776a: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x1;
    *(uint8_t*)0x7fff001feceb = 0x7f;
    *(uint8_t*)0x7fff001fecea = 0xff;
    *(uint8_t*)0x7fff001fece9 = 0xbd;
    *(uint64_t*)0x7fff001fece8 = v3115;

    // 0x18229779b: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x7d;
    *(uint8_t*)0x7fff001fed36 = 0xba;
    *(uint8_t*)0x7fff001fed35 = 0xa8;
    *(uint8_t*)0x7fff001fed34 = 0xd1;
    *(uint8_t*)0x7fff001fed33 = 0xe6;
    *(uint8_t*)0x7fff001fed32 = 0x54;
    *(uint8_t*)0x7fff001fed31 = 0x1e;
    *(uint64_t*)0x7fff001fed30 = v3498;

    // 0x1822977b9: mov qword ptr [rsi + rdi], rax
    *(uint8_t*)0x1821d38e7 = 0x0;
    *(uint8_t*)0x1821d38e6 = 0x0;
    *(uint8_t*)0x1821d38e5 = 0x0;
    *(uint8_t*)0x1821d38e4 = 0x0;
    *(uint8_t*)0x1821d38e3 = 0x58;
    *(uint8_t*)0x1821d38e2 = 0xa8;
    *(uint8_t*)0x1821d38e1 = 0xdd;
    *(uint64_t*)0x1821d38e0 = v3518;

    // 0x1822977c9: cmp r12, rax
    *(bytes<0>*)<sym> = 0x2f633f3d25296f69;

    // 0x1822977cf: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3556;

    // 0x1822977df: cmp r12, rsi
    *(bytes<0>*)<sym> = 0x2f633f3d25296f6a;

    // 0x1822977e5: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3586;

    // 0x18229789b: mov qword ptr [r9 + rdi], r10
    *(uint8_t*)0x1821d38ef = 0x0;
    *(uint8_t*)0x1821d38ee = 0x0;
    *(uint8_t*)0x1821d38ed = 0x0;
    *(uint8_t*)0x1821d38ec = 0x0;
    *(uint8_t*)0x1821d38eb = 0x38;
    *(uint8_t*)0x1821d38ea = 0xd5;
    *(uint8_t*)0x1821d38e9 = 0xe2;
    *(uint64_t*)0x1821d38e8 = v3781;

    // 0x1822978f8: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x9c;
    *(uint8_t*)0x7fff001fed3e = 0xda;
    *(uint8_t*)0x7fff001fed3d = 0xd8;
    *(uint8_t*)0x7fff001fed3c = 0xec;
    *(uint8_t*)0x7fff001fed3b = 0x5a;
    *(uint8_t*)0x7fff001fed3a = 0x1b;
    *(uint8_t*)0x7fff001fed39 = 0x9c;
    *(uint64_t*)0x7fff001fed38 = v3898;

    // 0x1822979b1: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = t391;
    *(uint8_t*)0x7fff001fee06 = t392;
    *(uint8_t*)0x7fff001fee05 = t393;
    *(uint8_t*)0x7fff001fee04 = t394;
    *(uint8_t*)0x7fff001fee03 = t395;
    *(uint8_t*)0x7fff001fee02 = t396;
    *(uint8_t*)0x7fff001fee01 = t397;
    *(uint64_t*)0x7fff001fee00 = v3009;

    // 0x1822979f9: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0xda;
    *(uint8_t*)0x7fff001fed4e = 0xc5;
    *(uint8_t*)0x7fff001fed4d = 0xe8;
    *(uint8_t*)0x7fff001fed4c = 0x37;
    *(uint8_t*)0x7fff001fed4b = 0x70;
    *(uint8_t*)0x7fff001fed4a = 0xef;
    *(uint8_t*)0x7fff001fed49 = 0xe9;
    *(uint64_t*)0x7fff001fed48 = v4183;

    // 0x182297a40: cmp r15, rcx
    *(bytes<0>*)<sym> = t398;

    // 0x182297a4b: and eax, r8d
    *(bytes<0>*)<sym> = t399;

    // 0x182297a4e: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t400;
    *(uint8_t*)0x7fff001fed7e = t401;
    *(uint8_t*)0x7fff001fed7d = t402;
    *(uint8_t*)0x7fff001fed7c = t403;
    *(uint8_t*)0x7fff001fed7b = t404;
    *(uint8_t*)0x7fff001fed7a = t405;
    *(uint8_t*)0x7fff001fed79 = t406;
    *(uint64_t*)0x7fff001fed78 = v4289;

    // 0x182297b0d: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4504;

    // 0x182297b6b: cmp r13, rcx
    *(bytes<0>*)<sym> = t407;

    // 0x182297b76: movzx eax, al
    *(bytes<0>*)<sym> = t408;
    *(bytes<0>*)<sym> = t409;

    // 0x182297b79: and ecx, eax
    *(bytes<0>*)<sym> = t410;

    // 0x182297b7e: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t411;
    *(uint8_t*)0x7fff001fee1e = t412;
    *(uint8_t*)0x7fff001fee1d = t413;
    *(uint8_t*)0x7fff001fee1c = t414;
    *(uint8_t*)0x7fff001fee1b = t415;
    *(uint8_t*)0x7fff001fee1a = t416;
    *(uint8_t*)0x7fff001fee19 = t417;
    *(uint64_t*)0x7fff001fee18 = v4631;

    // 0x182297bb1: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t418;
    *(uint8_t*)0x7fff001fed66 = t419;
    *(uint8_t*)0x7fff001fed65 = t420;
    *(uint8_t*)0x7fff001fed64 = t421;
    *(uint8_t*)0x7fff001fed63 = t422;
    *(uint8_t*)0x7fff001fed62 = t423;
    *(uint8_t*)0x7fff001fed61 = t424;
    *(uint64_t*)0x7fff001fed60 = v4702;

    // 0x182297c9a: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4976;

    // 0x182297ce8: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x3ad76747b6c8c25;

    // 0x182297d04: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5087;

    // 0x182297d34: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0x71;
    *(uint8_t*)0x7fff001fed6e = 0xbd;
    *(uint8_t*)0x7fff001fed6d = 0x9f;
    *(uint8_t*)0x7fff001fed6c = 0xa7;
    *(uint8_t*)0x7fff001fed6b = 0x86;
    *(uint8_t*)0x7fff001fed6a = 0x10;
    *(uint8_t*)0x7fff001fed69 = 0x59;
    *(uint64_t*)0x7fff001fed68 = v5156;

    // 0x182297e29: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5434;

    // 0x182297e46: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5356;

    // 0x182297e79: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x723e511f0b983c9;

    // 0x182297ebb: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = 0xae;
    *(uint8_t*)0x7fff001fee16 = 0x95;
    *(uint8_t*)0x7fff001fee15 = 0xf1;
    *(uint8_t*)0x7fff001fee14 = 0x7e;
    *(uint8_t*)0x7fff001fee13 = 0x92;
    *(uint8_t*)0x7fff001fee12 = 0x4d;
    *(uint8_t*)0x7fff001fee11 = 0xd7;
    *(uint64_t*)0x7fff001fee10 = v5614;

    // 0x182297eef: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5561;

    // 0x182297f00: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t425;
    *(uint8_t*)0x7fff001fed86 = t426;
    *(uint8_t*)0x7fff001fed85 = t427;
    *(uint8_t*)0x7fff001fed84 = t428;
    *(uint8_t*)0x7fff001fed83 = t429;
    *(uint8_t*)0x7fff001fed82 = t430;
    *(uint8_t*)0x7fff001fed81 = t431;
    *(uint64_t*)0x7fff001fed80 = v5717;

    // 0x182297f28: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x7e;
    *(uint8_t*)0x7fff001feda6 = 0x8d;
    *(uint8_t*)0x7fff001feda5 = 0xbd;
    *(uint8_t*)0x7fff001feda4 = 0xbb;
    *(uint8_t*)0x7fff001feda3 = 0x9e;
    *(uint8_t*)0x7fff001feda2 = 0x12;
    *(uint8_t*)0x7fff001feda1 = 0x19;
    *(uint64_t*)0x7fff001feda0 = v5740;

    // 0x182297f5d: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5810;

    // 0x182297f67: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5830;

    // 0x182297f72: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v5850;

    // 0x182297f99: mov qword ptr [r13], rdi
    *(uint8_t*)0x7fff001fee47 = t432;
    *(uint8_t*)0x7fff001fee46 = t433;
    *(uint8_t*)0x7fff001fee45 = t434;
    *(uint8_t*)0x7fff001fee44 = t435;
    *(uint8_t*)0x7fff001fee43 = t436;
    *(uint8_t*)0x7fff001fee42 = t437;
    *(uint8_t*)0x7fff001fee41 = t438;
    *(uint64_t*)0x7fff001fee40 = v5725;

    // 0x182297f9d: mov qword ptr [r13 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t439;
    *(uint8_t*)0x7fff001fee4e = t440;
    *(uint8_t*)0x7fff001fee4d = t441;
    *(uint8_t*)0x7fff001fee4c = t442;
    *(uint8_t*)0x7fff001fee4b = t443;
    *(uint8_t*)0x7fff001fee4a = t444;
    *(uint8_t*)0x7fff001fee49 = t445;
    *(uint64_t*)0x7fff001fee48 = v5904;

    // 0x182297fa8: mov eax, ebx
    *(bytes<0>*)<sym> = t446;

    // 0x182297faa: and eax, 0x3805e496
    *(bytes<0>*)<sym> = t447;

    // 0x182297fde: and ebx, 0x2829edd9
    *(bytes<0>*)<sym> = t448;

    // 0x182297fe4: cmp rdi, rsi
    *(bytes<0>*)<sym> = t449;

    // 0x182297fe7: adc eax, 0
    *(bytes<0>*)<sym> = t450;

    // 0x182297fed: cmp rdi, rcx
    *(bytes<0>*)<sym> = t451;

    // 0x182297ff0: sbb eax, ebx
    *(bytes<0>*)<sym> = t452;

    // 0x182297ff2: add eax, 0x5414f6ec
    *(bytes<0>*)<sym> = t453;

    // 0x1822980b0: mov qword ptr [r13 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t454;
    *(uint8_t*)0x7fff001fee76 = t455;
    *(uint8_t*)0x7fff001fee75 = t456;
    *(uint8_t*)0x7fff001fee74 = t457;
    *(uint8_t*)0x7fff001fee73 = t458;
    *(uint8_t*)0x7fff001fee72 = t459;
    *(uint8_t*)0x7fff001fee71 = t460;
    *(uint64_t*)0x7fff001fee70 = v6289;

    // 0x1822980c4: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t461;
    *(uint8_t*)0x7fff001fee0e = t462;
    *(uint8_t*)0x7fff001fee0d = t463;
    *(uint8_t*)0x7fff001fee0c = t464;
    *(uint8_t*)0x7fff001fee0b = t465;
    *(uint8_t*)0x7fff001fee0a = t466;
    *(uint8_t*)0x7fff001fee09 = t467;
    *(uint64_t*)0x7fff001fee08 = v6320;

    // 0x18229810e: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = 0xa6;
    *(uint8_t*)0x7fff001fedfe = 0x84;
    *(uint8_t*)0x7fff001fedfd = 0x5e;
    *(uint8_t*)0x7fff001fedfc = 0xec;
    *(uint8_t*)0x7fff001fedfb = 0x39;
    *(uint8_t*)0x7fff001fedfa = 0x1c;
    *(uint8_t*)0x7fff001fedf9 = 0x99;
    *(uint64_t*)0x7fff001fedf8 = v6396;

    // 0x182298119: mov qword ptr [r12 + 0x38], r8
    *(uint8_t*)0x7fff001fee7f = t468;
    *(uint8_t*)0x7fff001fee7e = t469;
    *(uint8_t*)0x7fff001fee7d = t470;
    *(uint8_t*)0x7fff001fee7c = t471;
    *(uint8_t*)0x7fff001fee7b = t472;
    *(uint8_t*)0x7fff001fee7a = t473;
    *(uint8_t*)0x7fff001fee79 = t474;
    *(uint64_t*)0x7fff001fee78 = v6415;

    // 0x182298137: mov qword ptr [r12 + 0x50], r8
    *(uint8_t*)0x7fff001fee97 = t475;
    *(uint8_t*)0x7fff001fee96 = t476;
    *(uint8_t*)0x7fff001fee95 = t477;
    *(uint8_t*)0x7fff001fee94 = t478;
    *(uint8_t*)0x7fff001fee93 = t479;
    *(uint8_t*)0x7fff001fee92 = t480;
    *(uint8_t*)0x7fff001fee91 = t481;
    *(uint64_t*)0x7fff001fee90 = v6458;

    // 0x182298143: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t482;
    *(uint8_t*)0x7fff001fee26 = t483;
    *(uint8_t*)0x7fff001fee25 = t484;
    *(uint8_t*)0x7fff001fee24 = t485;
    *(uint8_t*)0x7fff001fee23 = t415;
    *(uint8_t*)0x7fff001fee22 = t416;
    *(uint8_t*)0x7fff001fee21 = t417;
    *(uint64_t*)0x7fff001fee20 = v6479;

    // 0x18229818d: mov qword ptr [r12 + 0x68], rdx
    *(uint8_t*)0x7fff001feeaf = t486;
    *(uint8_t*)0x7fff001feeae = t487;
    *(uint8_t*)0x7fff001feead = t488;
    *(uint8_t*)0x7fff001feeac = t489;
    *(uint8_t*)0x7fff001feeab = t490;
    *(uint8_t*)0x7fff001feeaa = t491;
    *(uint8_t*)0x7fff001feea9 = t492;
    *(uint64_t*)0x7fff001feea8 = v6593;

    // 0x182298259: mov qword ptr [r12 + 0x160], r9
    *(uint8_t*)0x7fff001fefa7 = t493;
    *(uint8_t*)0x7fff001fefa6 = t494;
    *(uint8_t*)0x7fff001fefa5 = t495;
    *(uint8_t*)0x7fff001fefa4 = t496;
    *(uint8_t*)0x7fff001fefa3 = t497;
    *(uint8_t*)0x7fff001fefa2 = t498;
    *(uint8_t*)0x7fff001fefa1 = t499;
    *(uint64_t*)0x7fff001fefa0 = v6860;

    // 0x1822982af: mov qword ptr [r12 + 0x168], r8
    *(uint8_t*)0x7fff001fefaf = t500;
    *(uint8_t*)0x7fff001fefae = t501;
    *(uint8_t*)0x7fff001fefad = t502;
    *(uint8_t*)0x7fff001fefac = t503;
    *(uint8_t*)0x7fff001fefab = t504;
    *(uint8_t*)0x7fff001fefaa = t505;
    *(uint8_t*)0x7fff001fefa9 = t506;
    *(uint64_t*)0x7fff001fefa8 = v6987;

    // 0x1822982eb: mov qword ptr [r12 + 0x188], r8
    *(uint8_t*)0x7fff001fefcf = 0x9c;
    *(uint8_t*)0x7fff001fefce = 0xda;
    *(uint8_t*)0x7fff001fefcd = 0xd8;
    *(uint8_t*)0x7fff001fefcc = 0xec;
    *(uint8_t*)0x7fff001fefcb = 0x5a;
    *(uint8_t*)0x7fff001fefca = 0x1b;
    *(uint8_t*)0x7fff001fefc9 = 0x9c;
    *(uint64_t*)0x7fff001fefc8 = v7053;

    // 0x18229834b: mov qword ptr [r12 + 0x198], r9
    *(uint8_t*)0x7fff001fefdf = t507;
    *(uint8_t*)0x7fff001fefde = t508;
    *(uint8_t*)0x7fff001fefdd = t509;
    *(uint8_t*)0x7fff001fefdc = t510;
    *(uint8_t*)0x7fff001fefdb = t511;
    *(uint8_t*)0x7fff001fefda = t512;
    *(uint8_t*)0x7fff001fefd9 = t513;
    *(uint64_t*)0x7fff001fefd8 = v7150;

    // 0x182220667: call 0x18221a20d
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x82;
    *(uint8_t*)0x7fff001fee3a = 0x22;
    *(uint8_t*)0x7fff001fee39 = 0x6;
    *(uint64_t*)0x7fff001fee38 = 0x18222066c;

    // 0x182220674: call 0x18005c622
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x82;
    *(uint8_t*)0x7fff001feffa = 0x22;
    *(uint8_t*)0x7fff001feff9 = 0x6;
    *(uint64_t*)0x7fff001feff8 = 0x182220679;

    // 0x18005c622: push rsi
    *(uint8_t*)0x7fff001feff7 = t514;
    *(uint8_t*)0x7fff001feff6 = t515;
    *(uint8_t*)0x7fff001feff5 = t516;
    *(uint8_t*)0x7fff001feff4 = t517;
    *(uint8_t*)0x7fff001feff3 = t518;
    *(uint8_t*)0x7fff001feff2 = t519;
    *(uint8_t*)0x7fff001feff1 = t520;
    *(uint64_t*)0x7fff001feff0 = v7401;

    // 0x18005c623: push rdi
    *(uint8_t*)0x7fff001fefef = t521;
    *(uint8_t*)0x7fff001fefee = t522;
    *(uint8_t*)0x7fff001fefed = t523;
    *(uint8_t*)0x7fff001fefec = t524;
    *(uint8_t*)0x7fff001fefeb = t525;
    *(uint8_t*)0x7fff001fefea = t526;
    *(uint8_t*)0x7fff001fefe9 = t527;
    *(uint64_t*)0x7fff001fefe8 = v7391;

    // 0x18005c624: push rbx
    *(uint8_t*)0x7fff001fefe7 = t528;
    *(uint8_t*)0x7fff001fefe6 = t529;
    *(uint8_t*)0x7fff001fefe5 = t530;
    *(uint8_t*)0x7fff001fefe4 = t531;
    *(uint8_t*)0x7fff001fefe3 = t532;
    *(uint8_t*)0x7fff001fefe2 = t533;
    *(uint8_t*)0x7fff001fefe1 = t534;
    *(uint64_t*)0x7fff001fefe0 = v7357;

    // 0x18005c66f: test r9, r9
    *(bytes<0>*)<sym> = v7413;

    // 0x18005c692: test r9, rcx
    *(bytes<0>*)<sym> = t535;
```
