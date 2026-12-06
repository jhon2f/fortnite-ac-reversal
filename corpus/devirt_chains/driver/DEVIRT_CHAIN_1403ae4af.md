# Devirtualized pseudocode — chain driver_1403ae4af

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ae4af` |
| seed | `0x790e6dd043f6bf14` |
| insns_emulated | `3207` |
| expected_insns | `796` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb473ee7ac7c8cced` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 764 |
| raw mem_writes | 5719 |
| stmts after lifting | 1869 |
| constant-only writes before fold | 870 |
| constant-only writes after fold  | 870 |
| byte-stores coalesced | 99 |
| stmts killed by DCE | 391 |
| CSE duplicate RHS avoided | 61 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 4.32 |

## Final register state (meta.final_regs)

```
   rax = 0xb473ee7ac7c8ba93
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb473ee7ac7c8ccef
```

## CSE common sub-expressions

```
    t1 = (v3366 ^ v3364)
    t2 = (v3368 * v3364)
    t3 = (v3379 >> 0x3c)
    t4 = (v3388 >> 0x20)
    t5 = (v3390 >> (zext<64>(extract<7:0>(v3381)) & 0x3f))
    t6 = (v3397 ^ v3375)
    t7 = (v3423 * v3364)
    t8 = (v3436 ^ v3434)
    t9 = (v3438 * v3434)
   t10 = (v3449 >> 0x3c)
   t11 = (v3458 >> 0x20)
   t12 = (v3460 >> (zext<64>(extract<7:0>(v3451)) & 0x3f))
   t13 = (v3467 ^ v3445)
   t14 = (v3474 * v3434)
   t15 = (v3481 ^ v3430)
   t16 = (v3492 ^ v3485)
   t17 = (v3503 ^ v3501)
   t18 = (v3505 * v3501)
   t19 = (v3516 >> 0x3c)
   t20 = (v3525 >> 0x20)
   t21 = (v3527 >> (zext<64>(extract<7:0>(v3518)) & 0x3f))
   t22 = (v3534 ^ v3512)
   t23 = (v3541 * v3501)
   t24 = (v3548 ^ v3430)
   t25 = (v3570 ^ v3552)
   t26 = (v3572 | v3494)
   t27 = concat(0x0, ((v3591 == 1) ? 0x1 : 0x0))
   t28 = (v3597 ^ v3595)
   t29 = (v3599 * v3595)
   t30 = (v3610 >> 0x3c)
   t31 = (v3619 >> 0x20)
   t32 = (v3621 >> (zext<64>(extract<7:0>(v3612)) & 0x3f))
   t33 = (v3628 ^ v3606)
   t34 = (v3635 * v3595)
   t35 = (v3642 ^ v3430)
   t36 = concat(0x0, ((v3668 == 1) ? 0x1 : 0x0))
   t37 = (v3674 ^ v3672)
   t38 = (v3676 * v3672)
   t39 = (v3687 >> 0x3c)
   t40 = (v3696 >> 0x20)
   t41 = (v3698 >> (zext<64>(extract<7:0>(v3689)) & 0x3f))
   t42 = zext<?>(v3712)
   t43 = (v3705 ^ v3683)
   t44 = (v3731 * v3672)
   t45 = (v3744 ^ v3742)
   t46 = (v3746 * v3742)
   t47 = (v3757 >> 0x3c)
   t48 = (v3766 >> 0x20)
   t49 = (v3768 >> (zext<64>(extract<7:0>(v3759)) & 0x3f))
   t50 = (v3775 ^ v3753)
   t51 = (v3782 * v3742)
   t52 = (v3789 ^ v3738)
   t53 = (v3813 ^ v3806)
   t54 = concat(0x0, ((v3827 == 0) ? 0x1 : 0x0))
   t55 = (v3855 ^ v3842)
   t56 = (v3857 * v3842)
   t57 = (v3868 >> 0x3c)
   t58 = (v3877 >> 0x20)
   t59 = (v3879 >> (zext<64>(extract<7:0>(v3870)) & 0x3f))
   t60 = (v3886 ^ v3864)
   t61 = (v3893 * v3842)
   t62 = (v3900 ^ v3738)
   t63 = (v3911 ^ v3904)
   t64 = concat(0x0, ((v3925 == 0) ? 0x1 : 0x0))
   t65 = (v3931 ^ v3929)
   t66 = (v3933 * v3929)
   t67 = (v3944 >> 0x3c)
   t68 = (v3953 >> 0x20)
   t69 = (v3955 >> (zext<64>(extract<7:0>(v3946)) & 0x3f))
   t70 = (v3962 ^ v3940)
   t71 = (v3969 * v3929)
   t72 = (v3976 ^ v3738)
   t73 = (v3987 ^ v3980)
   t74 = concat(0x0, ((v4001 == 0) ? 0x1 : 0x0))
   t75 = (v3920 | v3822)
   t76 = (v4005 | v3996)
   t77 = concat(0x0, ((v4024 == 1) ? 0x1 : 0x0))
   t78 = (v4032 ^ v4030)
   t79 = (v4034 * v4030)
   t80 = (v4045 >> 0x3c)
   t81 = (v4054 >> 0x20)
   t82 = (v4056 >> (zext<64>(extract<7:0>(v4047)) & 0x3f))
   t83 = zext<?>(v4070)
   t84 = (v4063 ^ v4041)
   t85 = (v4089 * v4030)
   t86 = (v4102 ^ v4100)
   t87 = (v4104 * v4100)
   t88 = (v4115 >> 0x3c)
   t89 = (v4124 >> 0x20)
   t90 = (v4126 >> (zext<64>(extract<7:0>(v4117)) & 0x3f))
   t91 = (v4133 ^ v4111)
   t92 = (v4140 * v4100)
   t93 = (v4147 ^ v4096)
   t94 = (v4160 ^ v4158)
   t95 = (v4162 * v4158)
   t96 = (v4173 >> 0x3c)
   t97 = (v4182 >> 0x20)
   t98 = (v4184 >> (zext<64>(extract<7:0>(v4175)) & 0x3f))
   t99 = (v4198 ^ v4151)
  t100 = (v4191 ^ v4169)
  t101 = (v4207 * v4158)
  t102 = (v4214 ^ v4096)
  t103 = (v4225 ^ v4218)
  t104 = (v4227 | v4200)
  t105 = (v4243 ^ v4241)
  t106 = (v4245 * v4241)
  t107 = (v4256 >> 0x3c)
  t108 = (v4265 >> 0x20)
  t109 = (v4267 >> (zext<64>(extract<7:0>(v4258)) & 0x3f))
  t110 = (v4274 ^ v4252)
  t111 = (v4281 * v4241)
  t112 = (v4292 ^ v4096)
  t113 = (v4301 ^ v4294)
  t114 = (v4303 | v4234)
  t115 = concat(0x0, ((v4324 == 1) ? 0x1 : 0x0))
  t116 = zext<?>(v4330)
  t117 = (v4351 ^ v4349)
  t118 = (v4353 * v4349)
  t119 = (v4364 >> 0x3c)
  t120 = (v4373 >> 0x20)
  t121 = (v4375 >> (zext<64>(extract<7:0>(v4366)) & 0x3f))
  t122 = (v4382 ^ v4360)
  t123 = (v4389 * v4349)
  t124 = (v4288 ^ v4396)
  t125 = (v4407 ^ v4400)
  t126 = (v4418 ^ v4416)
  t127 = (v4420 * v4416)
  t128 = (v4431 >> 0x3c)
  t129 = (v4440 >> 0x20)
  t130 = (v4442 >> (zext<64>(extract<7:0>(v4433)) & 0x3f))
  t131 = (v4449 ^ v4427)
  t132 = (v4456 * v4416)
  t133 = (v4463 ^ v4396)
  t134 = (v4476 ^ v4474)
  t135 = (v4478 * v4474)
  t136 = (v4489 >> 0x3c)
  t137 = (v4498 >> 0x20)
  t138 = (v4500 >> (zext<64>(extract<7:0>(v4491)) & 0x3f))
  t139 = (v4514 ^ v4467)
  t140 = (v4516 | v4409)
  t141 = (v4507 ^ v4485)
  t142 = (v4530 * v4474)
  t143 = (v4537 ^ v4396)
  t144 = (v4548 ^ v4541)
  t145 = (v4550 | v4523)
  t146 = concat(0x0, ((v4593 == 1) ? 0x1 : 0x0))
  t147 = (v3927 | v3829)
  t148 = (v4003 | v4599)
  t149 = (v4681 | v4606)
  t150 = (v4701 | v4655)
  t151 = (v4739 * v4721)
  t152 = (v4745 + v4741)
  t153 = (v4761 | v4757)
  t154 = (v4763 | v4661)
  t155 = (v4781 | v4655)
  t156 = (v4799 | v4788)
  t157 = (v4813 * v4806)
  t158 = (v4819 + v4815)
  t159 = (v4755 * v2055)
  t160 = (v5045 ^ v5043)
  t161 = (v5047 * v5043)
  t162 = (v5058 >> 0x3c)
  t163 = (v5067 >> 0x20)
  t164 = (v5069 >> (zext<64>(extract<7:0>(v5060)) & 0x3f))
  t165 = (v5076 ^ v5054)
  t166 = (v5095 * v5043)
  t167 = (v5108 ^ v5106)
  t168 = (v5110 * v5106)
  t169 = (v5121 >> 0x3c)
  t170 = (v5130 >> 0x20)
  t171 = (v5132 >> (zext<64>(extract<7:0>(v5123)) & 0x3f))
  t172 = (v5102 ^ v3430)
  t173 = (v5139 ^ v5117)
  t174 = (v5164 * v5106)
  t175 = (v5171 ^ v3738)
  t176 = (v5193 + v5146)
  t177 = (v5195 * v4759)
  t178 = (v5207 - v5203)
  t179 = (v5217 + v5203)
  t180 = (v5229 - v5221)
  t181 = (v5239 + v5231)
  t182 = (v5241 * v4795)
  t183 = (v5255 ^ v5253)
  t184 = (v5257 * v5253)
  t185 = (v5268 >> 0x3c)
  t186 = (v5277 >> 0x20)
  t187 = (v5279 >> (zext<64>(extract<7:0>(v5270)) & 0x3f))
  t188 = (v5249 + v5221)
  t189 = (v5286 ^ v5264)
  t190 = (v5301 * v5253)
  t191 = (v5308 ^ v4096)
  t192 = (v5330 - v5293)
  t193 = (v5346 - v5293)
  t194 = (v5348 - v5342)
  t195 = (v5364 + v5356)
  t196 = (v3362 ^ v5374)
  t197 = (v5376 * v5374)
  t198 = (v5387 >> 0x3c)
  t199 = (v5396 >> 0x20)
  t200 = (v5398 >> (zext<64>(extract<7:0>(v5389)) & 0x3f))
  t201 = (v5405 ^ v5383)
  t202 = (v5412 * v5374)
  t203 = (v5419 ^ v4396)
  t204 = (v5366 * v4331)
  t205 = (v5342 + v5430)
  t206 = (v5434 + v5293)
  t207 = (v5448 + v5423)
  t208 = (v5423 - v5293)
  t209 = (v5464 - v5342)
  t210 = (v5472 - v5430)
  t211 = (v5488 - v5436)
  t212 = (v5512 + v5504)
  t213 = (v5436 + v5446)
  t214 = (v5538 + v5530)
  t215 = (v5586 - v5592)
  t216 = (v5594 + v5577)
  t217 = (v5610 + v5602)
  t218 = (v5592 + v5620)
  t219 = (v5588 - v5624)
  t220 = (v5640 + v5632)
  t221 = (v5642 * v4795)
  t222 = (v5654 - v5624)
  t223 = (v5624 + v5650)
  t224 = (v5656 - v5650)
  t225 = (v5650 + v5620)
  t226 = (v5664 + v5688)
  t227 = (v5680 + v5688)
  t228 = zext<?>(v5746)
  t229 = zext<?>(v5756)
  t230 = (v5784 | v4795)
  t231 = (v5791 | v5798)
  t232 = -(v5702)
  t233 = (v5814 * v5807)
  t234 = (v5822 + v5700)
  t235 = (v5858 - v5714)
  t236 = (v5868 + v5860)
  t237 = (v5878 * v5870)
  t238 = (v5891 + v5885)
  t239 = (v5920 * v5922)
  t240 = (v5930 | v5928)
  t241 = (v5932 * v5922)
  t242 = (v5945 * v5943)
  t243 = (v5947 + v5924)
  t244 = (v5939 * v5918)
  t245 = (v5963 * v5922)
  t246 = (v5922 * v5943)
  t247 = (v5965 + v5959)
  t248 = (v5969 + v5959)
  t249 = (v6075 * v5928)
  t250 = (v6083 + v6071)
  t251 = -(v6087)
  t252 = -(v6125)
  t253 = -(v6185)
  t254 = (v6201 - v6197)
  t255 = (v6209 * v6217)
  t256 = (v6219 + v6197)
  t257 = (v6185 + v6223)
  t258 = (v5807 | v6069)
  t259 = -(v6223)
  t260 = (v6246 * v6239)
  t261 = (v6254 + v6231)
  t262 = (v6290 - v5723)
  t263 = (v6300 + v6292)
  t264 = zext<?>(v6312)
  t265 = (v6313 | v6239)
  t266 = (v6320 * v6302)
  t267 = (v6333 + v6327)
  t268 = (v6360 + v5146)
  t269 = (v6362 * v6370)
  t270 = (v6376 - v6372)
  t271 = (v6386 + v6378)
  t272 = (v6388 * v6217)
  t273 = (v6396 + v6372)
  t274 = (v6410 - v6402)
  t275 = (v6420 + v6412)
  t276 = (v6422 * v5928)
  t277 = (v6430 + v6402)
  t278 = (v6442 - v6434)
  t279 = (v6458 + v6434)
  t280 = (v6468 - v6460)
  t281 = (v6434 + v6456)
  t282 = (v6494 + v6486)
  t283 = (v6538 * v6370)
  t284 = (v6544 * v6370)
  t285 = (v6550 + v6546)
  t286 = (v6546 - v6560)
  t287 = (v6572 + v6564)
  t288 = (v6574 * v6400)
  t289 = (v6564 - v6582)
  t290 = (v6594 + v6586)
  t291 = (v6586 - v6604)
  t292 = (v6616 + v6608)
  t293 = (v6618 * v5928)
  t294 = (v6608 - v6626)
  t295 = (v6638 + v6630)
  t296 = (v6660 + v6652)
  t297 = (v6540 + v3305)
  t298 = (v6674 + v6560)
  t299 = (v6682 + v6582)
  t300 = (v6690 + v6604)
  t301 = (v6698 + v6626)
  t302 = (v6730 + v6722)
  t303 = (v6732 + v5554)
  t304 = extract<63:56>(v2048)
  t305 = extract<55:48>(v2048)
  t306 = extract<47:40>(v2048)
  t307 = extract<39:32>(v2048)
  t308 = extract<31:24>(v2048)
  t309 = extract<23:16>(v2048)
  t310 = extract<15:8>(v2048)
  t311 = extract<63:56>(v2050)
  t312 = extract<55:48>(v2050)
  t313 = extract<47:40>(v2050)
  t314 = extract<39:32>(v2050)
  t315 = extract<31:24>(v2050)
  t316 = extract<23:16>(v2050)
  t317 = extract<15:8>(v2050)
  t318 = extract<63:56>(v2054)
  t319 = extract<55:48>(v2054)
  t320 = extract<47:40>(v2054)
  t321 = extract<39:32>(v2054)
  t322 = extract<31:24>(v2054)
  t323 = extract<23:16>(v2054)
  t324 = extract<15:8>(v2054)
  t325 = extract<63:56>(v2058)
  t326 = extract<55:48>(v2058)
  t327 = extract<47:40>(v2058)
  t328 = extract<39:32>(v2058)
  t329 = extract<31:24>(v2058)
  t330 = extract<23:16>(v2058)
  t331 = extract<15:8>(v2058)
  t332 = extract<63:56>(v2056)
  t333 = extract<55:48>(v2056)
  t334 = extract<47:40>(v2056)
  t335 = extract<39:32>(v2056)
  t336 = extract<31:24>(v2056)
  t337 = extract<23:16>(v2056)
  t338 = extract<15:8>(v2056)
  t339 = extract<63:56>(v2051)
  t340 = extract<55:48>(v2051)
  t341 = extract<47:40>(v2051)
  t342 = extract<39:32>(v2051)
  t343 = extract<31:24>(v2051)
  t344 = extract<23:16>(v2051)
  t345 = extract<15:8>(v2051)
  t346 = extract<63:56>(v2053)
  t347 = extract<55:48>(v2053)
  t348 = extract<47:40>(v2053)
  t349 = extract<39:32>(v2053)
  t350 = extract<31:24>(v2053)
  t351 = extract<23:16>(v2053)
  t352 = extract<15:8>(v2053)
  t353 = extract<63:56>(v2055)
  t354 = extract<55:48>(v2055)
  t355 = extract<47:40>(v2055)
  t356 = extract<39:32>(v2055)
  t357 = extract<31:24>(v2055)
  t358 = extract<23:16>(v2055)
  t359 = extract<15:8>(v2055)
  t360 = extract<63:56>(v2057)
  t361 = extract<55:48>(v2057)
  t362 = extract<47:40>(v2057)
  t363 = extract<39:32>(v2057)
  t364 = extract<31:24>(v2057)
  t365 = extract<23:16>(v2057)
  t366 = extract<15:8>(v2057)
  t367 = extract<63:56>(v2403)
  t368 = extract<55:48>(v2403)
  t369 = extract<47:40>(v2403)
  t370 = extract<39:32>(v2403)
  t371 = extract<31:24>(v2403)
  t372 = extract<23:16>(v2403)
  t373 = extract<15:8>(v2403)
  t374 = extract<63:56>(v2059)
  t375 = extract<55:48>(v2059)
  t376 = extract<47:40>(v2059)
  t377 = extract<39:32>(v2059)
  t378 = extract<31:24>(v2059)
  t379 = extract<23:16>(v2059)
  t380 = extract<15:8>(v2059)
  t381 = extract<63:56>(v2049)
  t382 = extract<55:48>(v2049)
  t383 = extract<47:40>(v2049)
  t384 = extract<39:32>(v2049)
  t385 = extract<31:24>(v2049)
  t386 = extract<23:16>(v2049)
  t387 = extract<15:8>(v2049)
  t388 = extract<63:56>(v3430)
  t389 = extract<55:48>(v3430)
  t390 = extract<47:40>(v3430)
  t391 = extract<39:32>(v3430)
  t392 = extract<31:24>(v3430)
  t393 = extract<23:16>(v3430)
  t394 = extract<15:8>(v3430)
  t395 = (v3646 - v3653)
  t396 = (extract<31:0>(v3670) & extract<31:0>(v3593))
  t397 = extract<63:56>(v3713)
  t398 = extract<55:48>(v3713)
  t399 = extract<47:40>(v3713)
  t400 = extract<39:32>(v3713)
  t401 = extract<31:24>(v3712)
  t402 = extract<23:16>(v3712)
  t403 = extract<15:8>(v3712)
  t404 = (extract<31:0>(v4028) & 0x1)
  t405 = extract<63:56>(v4071)
  t406 = extract<55:48>(v4071)
  t407 = extract<47:40>(v4071)
  t408 = extract<39:32>(v4071)
  t409 = extract<31:24>(v4070)
  t410 = extract<23:16>(v4070)
  t411 = extract<15:8>(v4070)
  t412 = (extract<31:0>(v4328) & 0x1)
  t413 = extract<63:56>(v4331)
  t414 = extract<55:48>(v4331)
  t415 = extract<47:40>(v4331)
  t416 = extract<39:32>(v4331)
  t417 = extract<31:24>(v4330)
  t418 = extract<23:16>(v4330)
  t419 = extract<15:8>(v4330)
  t420 = extract<63:56>(v4606)
  t421 = extract<55:48>(v4606)
  t422 = extract<47:40>(v4606)
  t423 = extract<39:32>(v4606)
  t424 = extract<31:24>(v4606)
  t425 = extract<23:16>(v4606)
  t426 = extract<15:8>(v4606)
  t427 = extract<63:56>(v4683)
  t428 = extract<55:48>(v4683)
  t429 = extract<47:40>(v4683)
  t430 = extract<39:32>(v4683)
  t431 = extract<31:24>(v4683)
  t432 = extract<23:16>(v4683)
  t433 = extract<15:8>(v4683)
  t434 = extract<63:56>(v4655)
  t435 = extract<55:48>(v4655)
  t436 = extract<47:40>(v4655)
  t437 = extract<39:32>(v4655)
  t438 = extract<63:56>(v4831)
  t439 = extract<55:48>(v4831)
  t440 = extract<47:40>(v4831)
  t441 = extract<39:32>(v4831)
  t442 = extract<31:24>(v4831)
  t443 = extract<23:16>(v4831)
  t444 = extract<15:8>(v4831)
  t445 = extract<63:56>(v4874)
  t446 = extract<55:48>(v4874)
  t447 = extract<47:40>(v4874)
  t448 = extract<39:32>(v4874)
  t449 = extract<31:24>(v4874)
  t450 = extract<23:16>(v4874)
  t451 = extract<15:8>(v4874)
  t452 = extract<63:56>(v4887)
  t453 = extract<55:48>(v4887)
  t454 = extract<47:40>(v4887)
  t455 = extract<39:32>(v4887)
  t456 = extract<31:24>(v4887)
  t457 = extract<23:16>(v4887)
  t458 = extract<15:8>(v4887)
  t459 = extract<63:56>(v4902)
  t460 = extract<55:48>(v4902)
  t461 = extract<47:40>(v4902)
  t462 = extract<39:32>(v4902)
  t463 = extract<31:24>(v4902)
  t464 = extract<23:16>(v4902)
  t465 = extract<15:8>(v4902)
  t466 = extract<63:56>(v4915)
  t467 = extract<55:48>(v4915)
  t468 = extract<47:40>(v4915)
  t469 = extract<39:32>(v4915)
  t470 = extract<31:24>(v4915)
  t471 = extract<23:16>(v4915)
  t472 = extract<15:8>(v4915)
  t473 = extract<63:56>(v4928)
  t474 = extract<55:48>(v4928)
  t475 = extract<47:40>(v4928)
  t476 = extract<39:32>(v4928)
  t477 = extract<31:24>(v4928)
  t478 = extract<23:16>(v4928)
  t479 = extract<15:8>(v4928)
  t480 = extract<63:56>(v4941)
  t481 = extract<55:48>(v4941)
  t482 = extract<47:40>(v4941)
  t483 = extract<39:32>(v4941)
  t484 = extract<31:24>(v4941)
  t485 = extract<23:16>(v4941)
  t486 = extract<15:8>(v4941)
  t487 = extract<63:56>(v5146)
  t488 = extract<55:48>(v5146)
  t489 = extract<47:40>(v5146)
  t490 = extract<39:32>(v5146)
  t491 = extract<31:24>(v5146)
  t492 = extract<23:16>(v5146)
  t493 = extract<15:8>(v5146)
  t494 = extract<63:56>(v5175)
  t495 = extract<55:48>(v5175)
  t496 = extract<47:40>(v5175)
  t497 = extract<39:32>(v5175)
  t498 = extract<31:24>(v5175)
  t499 = extract<23:16>(v5175)
  t500 = extract<15:8>(v5175)
  t501 = extract<63:56>(v5312)
  t502 = extract<55:48>(v5312)
  t503 = extract<47:40>(v5312)
  t504 = extract<39:32>(v5312)
  t505 = extract<31:24>(v5312)
  t506 = extract<23:16>(v5312)
  t507 = extract<15:8>(v5312)
  t508 = extract<63:56>(v5554)
  t509 = extract<55:48>(v5554)
  t510 = extract<47:40>(v5554)
  t511 = extract<39:32>(v5554)
  t512 = extract<31:24>(v5554)
  t513 = extract<23:16>(v5554)
  t514 = extract<15:8>(v5554)
  t515 = extract<31:0>(v4606)
  t516 = (v5746 & 0x3a)
  t517 = extract<63:56>(v5757)
  t518 = extract<55:48>(v5757)
  t519 = extract<47:40>(v5757)
  t520 = extract<39:32>(v5757)
  t521 = extract<31:24>(v5756)
  t522 = extract<23:16>(v5756)
  t523 = extract<15:8>(v5756)
  t524 = extract<63:56>(v5826)
  t525 = extract<55:48>(v5826)
  t526 = extract<47:40>(v5826)
  t527 = extract<39:32>(v5826)
  t528 = extract<31:24>(v5826)
  t529 = extract<23:16>(v5826)
  t530 = extract<15:8>(v5826)
  t531 = extract<63:56>(v5899)
  t532 = extract<55:48>(v5899)
  t533 = extract<47:40>(v5899)
  t534 = extract<39:32>(v5899)
  t535 = extract<31:24>(v5899)
  t536 = extract<23:16>(v5899)
  t537 = extract<15:8>(v5899)
  t538 = extract<63:56>(v6013)
  t539 = extract<55:48>(v6013)
  t540 = extract<47:40>(v6013)
  t541 = extract<39:32>(v6013)
  t542 = extract<31:24>(v6013)
  t543 = extract<23:16>(v6013)
  t544 = extract<15:8>(v6013)
  t545 = extract<63:56>(v6145)
  t546 = extract<55:48>(v6145)
  t547 = extract<47:40>(v6145)
  t548 = extract<39:32>(v6145)
  t549 = extract<31:24>(v6145)
  t550 = extract<23:16>(v6145)
  t551 = extract<15:8>(v6145)
  t552 = extract<63:56>(v6164)
  t553 = extract<55:48>(v6164)
  t554 = extract<47:40>(v6164)
  t555 = extract<39:32>(v6164)
  t556 = extract<31:24>(v6164)
  t557 = extract<23:16>(v6164)
  t558 = extract<15:8>(v6164)
  t559 = extract<63:56>(v6258)
  t560 = extract<55:48>(v6258)
  t561 = extract<47:40>(v6258)
  t562 = extract<39:32>(v6258)
  t563 = extract<31:24>(v6258)
  t564 = extract<23:16>(v6258)
  t565 = extract<15:8>(v6258)
  t566 = (v5756 & 0x1)
  t567 = extract<63:56>(v6341)
  t568 = extract<55:48>(v6341)
  t569 = extract<47:40>(v6341)
  t570 = extract<39:32>(v6341)
  t571 = extract<31:24>(v6341)
  t572 = extract<23:16>(v6341)
  t573 = extract<15:8>(v6341)
  t574 = extract<63:56>(v6508)
  t575 = extract<55:48>(v6508)
  t576 = extract<47:40>(v6508)
  t577 = extract<39:32>(v6508)
  t578 = extract<31:24>(v6508)
  t579 = extract<23:16>(v6508)
  t580 = extract<15:8>(v6508)
  t581 = extract<63:56>(v5456)
  t582 = extract<55:48>(v5456)
  t583 = extract<47:40>(v5456)
  t584 = extract<39:32>(v5456)
  t585 = extract<31:24>(v5456)
  t586 = extract<23:16>(v5456)
  t587 = extract<15:8>(v5456)
  t588 = extract<7:0>(v6806)
  t589 = (0x2 * extract<7:0>(v6806))
  t590 = (0x3 * extract<7:0>(v6806))
  t591 = (0x4 * extract<7:0>(v6806))
  t592 = (0x5 * extract<7:0>(v6806))
  t593 = (0x6 * extract<7:0>(v6806))
  t594 = (0x7 * extract<7:0>(v6806))
  t595 = (0x8 * extract<7:0>(v6806))
  t596 = (0x9 * extract<7:0>(v6806))
  t597 = (0xa * extract<7:0>(v6806))
  t598 = (0xb * extract<7:0>(v6806))
  t599 = (0xc * extract<7:0>(v6806))
  t600 = (0xd * extract<7:0>(v6806))
  t601 = (0xe * extract<7:0>(v6806))
  t602 = (0xf * extract<7:0>(v6806))
  t603 = (0x10 * extract<7:0>(v6806))
  t604 = (0x11 * extract<7:0>(v6806))
  t605 = (0x12 * extract<7:0>(v6806))
  t606 = (0x13 * extract<7:0>(v6806))
  t607 = (0x14 * extract<7:0>(v6806))
  t608 = (0x15 * extract<7:0>(v6806))
  t609 = (0x16 * extract<7:0>(v6806))
  t610 = (0x17 * extract<7:0>(v6806))
  t611 = (0x18 * extract<7:0>(v6806))
  t612 = (0x19 * extract<7:0>(v6806))
  t613 = (0x1a * extract<7:0>(v6806))
  t614 = (0x1b * extract<7:0>(v6806))
  t615 = (0x1c * extract<7:0>(v6806))
  t616 = (0x1d * extract<7:0>(v6806))
  t617 = (0x1e * extract<7:0>(v6806))
  t618 = (0x1f * extract<7:0>(v6806))
  t619 = (0x20 * extract<7:0>(v6806))
  t620 = (0x21 * extract<7:0>(v6806))
  t621 = (0x22 * extract<7:0>(v6806))
  t622 = (0x23 * extract<7:0>(v6806))
  t623 = (0x24 * extract<7:0>(v6806))
  t624 = (0x25 * extract<7:0>(v6806))
  t625 = (0x26 * extract<7:0>(v6806))
  t626 = (0x27 * extract<7:0>(v6806))
  t627 = (0x28 * extract<7:0>(v6806))
  t628 = (0x29 * extract<7:0>(v6806))
  t629 = (0x2a * extract<7:0>(v6806))
  t630 = (0x2b * extract<7:0>(v6806))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1423ccfbd: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142122f3c: mov rbp, rsp
    rbp = v2770;

    // 0x142122f46: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x142122f55: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x142122f87: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x142122f93: mov rax, r8
    rax = v2792;

    // 0x142122fb6: imul rdx, r15
    rdx = v2889;

    // 0x142122fec: imul r10, rbx
    r10 = v2947;

    // 0x142123005: mov r11, rcx
    r11 = v2984;

    // 0x142123013: mov rcx, rdi
    rcx = v2856;

    // 0x142123024: mov rax, rcx
    rax = v3012;

    // 0x14212302a: mov rsi, rax
    rsi = v3023;

    // 0x142123075: mov r10, r9
    r10 = v2805;

    // 0x142123078: add rax, rsi
    rax = v3028;

    // 0x142123088: add r9, r9
    r9 = v3131;

    // 0x142123090: lea rdi, [rax + rsi]
    rdi = v3146;

    // 0x142123094: mov r8, rdi
    r8 = v3148;

    // 0x142123097: sub rdi, r9
    rdi = v3148;

    // 0x14212309a: mov r9, rax
    r9 = v3113;

    // 0x1421230f1: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x142123103: mov rax, rdx
    rax = v3287;

    // 0x142123123: mov rdi, rax
    rdi = v3348;

    // 0x142123126: imul rsi, rbx
    rsi = v3338;

    // 0x14212312a: mov r11, qword ptr [r12 + 0x50]
    r11 = v2054;

    // 0x142123139: mov r8, r11
    r8 = v3362;

    // 0x14212313c: xor r8, rax
    r8 = t1;

    // 0x14212313f: imul r8, rax
    r8 = t2;

    // 0x142123143: mov rcx, r8
    rcx = v3375;

    // 0x142123146: shr rcx, 0x3c
    rcx = t3;

    // 0x14212314a: mov rdx, r8
    rdx = v3375;

    // 0x14212314d: shr rdx, 0x20
    rdx = t4;

    // 0x142123151: shr rdx, cl
    rdx = t5;

    // 0x14212315b: xor rdx, r8
    rdx = t6;

    // 0x14212315e: imul rdx, rax
    rdx = t7;

    // 0x14212316c: mov rsi, r11
    rsi = v3362;

    // 0x14212316f: xor rsi, rax
    rsi = t8;

    // 0x142123172: imul rsi, rax
    rsi = t9;

    // 0x142123176: mov rcx, rsi
    rcx = v3445;

    // 0x142123179: shr rcx, 0x3c
    rcx = t10;

    // 0x14212317d: mov r8, rsi
    r8 = v3445;

    // 0x142123180: shr r8, 0x20
    r8 = t11;

    // 0x142123184: shr r8, cl
    r8 = t12;

    // 0x142123187: xor r8, rsi
    r8 = t13;

    // 0x14212318a: imul r8, rax
    r8 = t14;

    // 0x14212318e: xor r8, rdx
    r8 = t15;

    // 0x14212319b: xor rsi, r8
    rsi = t16;

    // 0x1421231a8: mov r8, r11
    r8 = v3362;

    // 0x1421231ab: xor r8, rax
    r8 = t17;

    // 0x1421231ae: imul r8, rax
    r8 = t18;

    // 0x1421231b2: mov rcx, r8
    rcx = v3512;

    // 0x1421231b5: shr rcx, 0x3c
    rcx = t19;

    // 0x1421231b9: mov r9, r8
    r9 = v3512;

    // 0x1421231bc: shr r9, 0x20
    r9 = t20;

    // 0x1421231c0: shr r9, cl
    r9 = t21;

    // 0x1421231c3: xor r9, r8
    r9 = t22;

    // 0x1421231c6: imul r9, rax
    r9 = t23;

    // 0x1421231ca: xor r9, rdx
    r9 = t24;

    // 0x1421231db: xor rcx, r9
    rcx = t25;

    // 0x1421231e0: or rcx, rsi
    rcx = t26;

    // 0x1421231e3: sete al
    rax = t27;

    // 0x1421231f0: mov r8, r11
    r8 = v3362;

    // 0x1421231f3: xor r8, rsi
    r8 = t28;

    // 0x1421231f6: imul r8, rsi
    r8 = t29;

    // 0x1421231fa: mov rcx, r8
    rcx = v3606;

    // 0x1421231fd: shr rcx, 0x3c
    rcx = t30;

    // 0x142123201: mov r9, r8
    r9 = v3606;

    // 0x142123204: shr r9, 0x20
    r9 = t31;

    // 0x142123208: shr r9, cl
    r9 = t32;

    // 0x14212320b: xor r9, r8
    r9 = t33;

    // 0x14212320e: imul r9, rsi
    r9 = t34;

    // 0x142123212: xor r9, rdx
    r9 = t35;

    // 0x142123224: sete dl
    rdx = t36;

    // 0x142123231: mov r9, r11
    r9 = v3362;

    // 0x142123234: xor r9, rsi
    r9 = t37;

    // 0x142123237: imul r9, rsi
    r9 = t38;

    // 0x14212323b: mov rcx, r9
    rcx = v3683;

    // 0x14212323e: shr rcx, 0x3c
    rcx = t39;

    // 0x142123242: mov r8, r9
    r8 = v3683;

    // 0x142123245: shr r8, 0x20
    r8 = t40;

    // 0x142123249: shr r8, cl
    r8 = t41;

    // 0x14212324c: and edx, eax
    rdx = t42;

    // 0x142123252: xor r8, r9
    r8 = t43;

    // 0x142123255: imul r8, rsi
    r8 = t44;

    // 0x142123263: mov rsi, r11
    rsi = v3362;

    // 0x142123266: xor rsi, rax
    rsi = t45;

    // 0x142123269: imul rsi, rax
    rsi = t46;

    // 0x14212326d: mov rcx, rsi
    rcx = v3753;

    // 0x142123270: shr rcx, 0x3c
    rcx = t47;

    // 0x142123274: mov r9, rsi
    r9 = v3753;

    // 0x142123277: shr r9, 0x20
    r9 = t48;

    // 0x14212327b: shr r9, cl
    r9 = t49;

    // 0x14212327e: xor r9, rsi
    r9 = t50;

    // 0x142123281: imul r9, rax
    r9 = t51;

    // 0x14212328e: xor r9, r8
    r9 = t52;

    // 0x14212329d: xor r14, r9
    r14 = t53;

    // 0x1421232a0: setne al
    rax = t54;

    // 0x1421232b5: mov r12, r11
    r12 = v3362;

    // 0x1421232b8: xor r12, rax
    r12 = t55;

    // 0x1421232bb: imul r12, rax
    r12 = t56;

    // 0x1421232bf: mov rcx, r12
    rcx = v3864;

    // 0x1421232c2: shr rcx, 0x3c
    rcx = t57;

    // 0x1421232c6: mov r9, r12
    r9 = v3864;

    // 0x1421232c9: shr r9, 0x20
    r9 = t58;

    // 0x1421232cd: shr r9, cl
    r9 = t59;

    // 0x1421232d0: xor r9, r12
    r9 = t60;

    // 0x1421232d3: imul r9, rax
    r9 = t61;

    // 0x1421232d7: xor r9, r8
    r9 = t62;

    // 0x1421232e7: xor rax, r9
    rax = t63;

    // 0x1421232ea: setne r12b
    r12 = t64;

    // 0x1421232f8: mov rdx, r11
    rdx = v3362;

    // 0x1421232fb: xor rdx, r9
    rdx = t65;

    // 0x1421232fe: imul rdx, r9
    rdx = t66;

    // 0x142123302: mov rcx, rdx
    rcx = v3940;

    // 0x142123305: shr rcx, 0x3c
    rcx = t67;

    // 0x142123309: mov r13, rdx
    r13 = v3940;

    // 0x14212330c: shr r13, 0x20
    r13 = t68;

    // 0x142123310: shr r13, cl
    r13 = t69;

    // 0x142123313: xor r13, rdx
    r13 = t70;

    // 0x142123316: imul r13, r9
    r13 = t71;

    // 0x14212331a: xor r13, r8
    r13 = t72;

    // 0x142123329: xor rcx, r13
    rcx = t73;

    // 0x14212332c: setne sil
    rsi = t74;

    // 0x142123330: or rax, r14
    rax = t75;

    // 0x142123335: or rax, rcx
    rax = t76;

    // 0x142123338: sete dl
    rdx = t77;

    // 0x14212333b: mov rdi, rdx
    rdi = v4026;

    // 0x142123348: mov rdx, r11
    rdx = v3362;

    // 0x14212334b: xor rdx, rax
    rdx = t78;

    // 0x14212334e: imul rdx, rax
    rdx = t79;

    // 0x142123352: mov rcx, rdx
    rcx = v4041;

    // 0x142123355: shr rcx, 0x3c
    rcx = t80;

    // 0x142123359: mov r14, rdx
    r14 = v4041;

    // 0x14212335c: shr r14, 0x20
    r14 = t81;

    // 0x142123360: shr r14, cl
    r14 = t82;

    // 0x142123363: and edi, r15d
    rdi = t83;

    // 0x14212336a: xor r14, rdx
    r14 = t84;

    // 0x14212336d: imul r14, rax
    r14 = t85;

    // 0x14212337b: mov r9, r11
    r9 = v3362;

    // 0x14212337e: xor r9, rdx
    r9 = t86;

    // 0x142123381: imul r9, rdx
    r9 = t87;

    // 0x142123385: mov rcx, r9
    rcx = v4111;

    // 0x142123388: shr rcx, 0x3c
    rcx = t88;

    // 0x14212338c: mov rax, r9
    rax = v4111;

    // 0x14212338f: shr rax, 0x20
    rax = t89;

    // 0x142123393: shr rax, cl
    rax = t90;

    // 0x142123396: xor rax, r9
    rax = t91;

    // 0x142123399: imul rax, rdx
    rax = t92;

    // 0x14212339d: xor rax, r14
    rax = t93;

    // 0x1421233aa: mov r9, r11
    r9 = v3362;

    // 0x1421233ad: xor r9, rdx
    r9 = t94;

    // 0x1421233b0: imul r9, rdx
    r9 = t95;

    // 0x1421233b4: mov rcx, r9
    rcx = v4169;

    // 0x1421233b7: shr rcx, 0x3c
    rcx = t96;

    // 0x1421233bb: mov r15, r9
    r15 = v4169;

    // 0x1421233be: shr r15, 0x20
    r15 = t97;

    // 0x1421233c2: shr r15, cl
    r15 = t98;

    // 0x1421233cf: xor rcx, rax
    rcx = t99;

    // 0x1421233d2: xor r15, r9
    r15 = t100;

    // 0x1421233d5: imul r15, rdx
    r15 = t101;

    // 0x1421233d9: xor r15, r14
    r15 = t102;

    // 0x1421233e6: xor r9, r15
    r9 = t103;

    // 0x1421233e9: or r9, rcx
    r9 = t104;

    // 0x1421233f6: mov r15, r11
    r15 = v3362;

    // 0x1421233f9: xor r15, rdx
    r15 = t105;

    // 0x1421233fc: imul r15, rdx
    r15 = t106;

    // 0x142123400: mov rcx, r15
    rcx = v4252;

    // 0x142123403: shr rcx, 0x3c
    rcx = t107;

    // 0x142123407: mov rax, r15
    rax = v4252;

    // 0x14212340a: shr rax, 0x20
    rax = t108;

    // 0x14212340e: shr rax, cl
    rax = t109;

    // 0x142123411: xor rax, r15
    rax = t110;

    // 0x142123414: imul rax, rdx
    rax = t111;

    // 0x142123418: mov rcx, rax
    rcx = v4288;

    // 0x14212341b: xor rcx, r14
    rcx = t112;

    // 0x142123428: xor rdx, rcx
    rdx = t113;

    // 0x142123431: or rdx, r9
    rdx = t114;

    // 0x142123439: sete cl
    rcx = t115;

    // 0x14212343c: and ecx, ebx
    rcx = t116;

    // 0x14212344c: mov r9, r11
    r9 = v3362;

    // 0x14212344f: xor r9, rdx
    r9 = t117;

    // 0x142123452: imul r9, rdx
    r9 = t118;

    // 0x142123456: mov rcx, r9
    rcx = v4360;

    // 0x142123459: shr rcx, 0x3c
    rcx = t119;

    // 0x14212345d: mov rbx, r9
    rbx = v4360;

    // 0x142123460: shr rbx, 0x20
    rbx = t120;

    // 0x142123464: shr rbx, cl
    rbx = t121;

    // 0x142123467: xor rbx, r9
    rbx = t122;

    // 0x14212346a: imul rbx, rdx
    rbx = t123;

    // 0x14212346e: xor rax, rbx
    rax = t124;

    // 0x14212347b: xor r9, rax
    r9 = t125;

    // 0x142123488: mov r13, r11
    r13 = v3362;

    // 0x14212348b: xor r13, rdx
    r13 = t126;

    // 0x14212348e: imul r13, rdx
    r13 = t127;

    // 0x142123492: mov rcx, r13
    rcx = v4427;

    // 0x142123495: shr rcx, 0x3c
    rcx = t128;

    // 0x142123499: mov rax, r13
    rax = v4427;

    // 0x14212349c: shr rax, 0x20
    rax = t129;

    // 0x1421234a0: shr rax, cl
    rax = t130;

    // 0x1421234a3: xor rax, r13
    rax = t131;

    // 0x1421234a6: imul rax, rdx
    rax = t132;

    // 0x1421234aa: xor rax, rbx
    rax = t133;

    // 0x1421234b7: mov rdi, r11
    rdi = v3362;

    // 0x1421234ba: xor rdi, rdx
    rdi = t134;

    // 0x1421234bd: imul rdi, rdx
    rdi = t135;

    // 0x1421234c1: mov rcx, rdi
    rcx = v4485;

    // 0x1421234c4: shr rcx, 0x3c
    rcx = t136;

    // 0x1421234c8: mov r13, rdi
    r13 = v4485;

    // 0x1421234cb: shr r13, 0x20
    r13 = t137;

    // 0x1421234cf: shr r13, cl
    r13 = t138;

    // 0x1421234dc: xor rcx, rax
    rcx = t139;

    // 0x1421234df: or rcx, r9
    rcx = t140;

    // 0x1421234e2: xor r13, rdi
    r13 = t141;

    // 0x1421234e5: imul r13, rdx
    r13 = t142;

    // 0x1421234e9: xor r13, rbx
    r13 = t143;

    // 0x1421234f6: xor rdx, r13
    rdx = t144;

    // 0x1421234f9: mov r13, qword ptr [rbp - 0x28]
    r13 = v2984;

    // 0x142123500: mov r9, r10
    r9 = v3111;

    // 0x14212350c: or rdx, rcx
    rdx = t145;

    // 0x14212350f: sete dil
    rdi = t146;

    // 0x142123513: mov rdx, rdi
    rdx = v4595;

    // 0x142123516: or r12, qword ptr [rbp - 8]
    r12 = t147;

    // 0x14212351a: or rsi, r12
    rsi = t148;

    // 0x142123527: mov rdi, r13
    rdi = v4557;

    // 0x142123534: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4331;

    // 0x142123538: or rcx, rax
    rcx = v4646;

    // 0x14212353b: mov r10, rcx
    r10 = v4648;

    // 0x142123544: mov r12, rcx
    r12 = v4657;

    // 0x142123551: or rax, rsi
    rax = t149;

    // 0x14212355b: or rax, rdx
    rax = v4683;

    // 0x14212355e: mov r13, rdx
    r13 = v4624;

    // 0x142123568: or rax, r10
    rax = t150;

    // 0x14212357c: imul rcx, rax
    rcx = t151;

    // 0x14212358a: add rax, rcx
    rax = t152;

    // 0x14212358d: mov rdx, rax
    rdx = v4747;

    // 0x142123595: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3713;

    // 0x142123599: mov rax, rsi
    rax = v4759;

    // 0x14212359c: or rax, r15
    rax = t153;

    // 0x1421235a3: or rax, r12
    rax = t154;

    // 0x1421235a6: or rax, r10
    rax = t155;

    // 0x1421235a9: mov r12, qword ptr [rbp - 0x50]
    r12 = v4071;

    // 0x1421235ad: mov rcx, r12
    rcx = v4795;

    // 0x1421235b0: or rcx, r13
    rcx = v4797;

    // 0x1421235b3: or rcx, rax
    rcx = t156;

    // 0x1421235c0: imul rax, rcx
    rax = t157;

    // 0x1421235ce: add rcx, rax
    rcx = t158;

    // 0x1421235d1: mov rax, qword ptr [rbp - 0x58]
    rax = v2673;

    // 0x1421235d5: imul rdx, qword ptr [rax + 0x100]
    rdx = t159;

    // 0x1421235f3: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x1421235fa: mov rcx, qword ptr [rax + 8]
    rcx = v2048;

    // 0x142123602: mov rcx, qword ptr [rax + 0x30]
    rcx = v2050;

    // 0x142123611: mov rdx, qword ptr [rax + 0x88]
    rdx = v2058;

    // 0x14212361f: mov rdx, qword ptr [rax + 0xf8]
    rdx = v2053;

    // 0x14212362d: mov rdx, qword ptr [rax + 0x120]
    rdx = v2057;

    // 0x14212363b: mov rdx, qword ptr [rax + 0x170]
    rdx = v2049;

    // 0x142123649: mov rax, qword ptr [rbp - 0x38]
    rax = v3044;

    // 0x14212364d: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3071;

    // 0x142123651: mov r10, qword ptr [rbp - 0x20]
    r10 = v3404;

    // 0x142123698: mov r10, r11
    r10 = v3362;

    // 0x14212369b: xor r10, r9
    r10 = t160;

    // 0x14212369e: imul r10, r9
    r10 = t161;

    // 0x1421236a2: mov rcx, r10
    rcx = v5054;

    // 0x1421236a5: shr rcx, 0x3c
    rcx = t162;

    // 0x1421236a9: mov r13, r10
    r13 = v5054;

    // 0x1421236ac: shr r13, 0x20
    r13 = t163;

    // 0x1421236b0: shr r13, cl
    r13 = t164;

    // 0x1421236bb: xor r13, r10
    r13 = t165;

    // 0x1421236be: imul r13, r9
    r13 = t166;

    // 0x1421236cc: mov r9, r11
    r9 = v3362;

    // 0x1421236cf: xor r9, rax
    r9 = t167;

    // 0x1421236d2: imul r9, rax
    r9 = t168;

    // 0x1421236d6: mov rcx, r9
    rcx = v5117;

    // 0x1421236d9: shr rcx, 0x3c
    rcx = t169;

    // 0x1421236dd: mov rdx, r9
    rdx = v5117;

    // 0x1421236e0: shr rdx, 0x20
    rdx = t170;

    // 0x1421236e4: shr rdx, cl
    rdx = t171;

    // 0x1421236e7: xor r13, qword ptr [rbp - 0x78]
    r13 = t172;

    // 0x1421236ef: xor rdx, r9
    rdx = t173;

    // 0x1421236f2: imul rdx, rax
    rdx = t174;

    // 0x1421236f6: xor rdx, r8
    rdx = t175;

    // 0x142123707: add rcx, r13
    rcx = t176;

    // 0x14212370a: imul rcx, rsi
    rcx = t177;

    // 0x142123718: sub rax, rcx
    rax = t178;

    // 0x14212371b: imul rax, r15
    rax = v5209;

    // 0x14212371f: add rax, rcx
    rax = t179;

    // 0x142123722: mov rcx, rdx
    rcx = v5175;

    // 0x142123725: sub rcx, rax
    rcx = t180;

    // 0x142123732: add r8, rcx
    r8 = t181;

    // 0x142123735: imul r8, r12
    r8 = t182;

    // 0x142123743: mov r13, r11
    r13 = v3362;

    // 0x142123746: xor r13, r9
    r13 = t183;

    // 0x142123749: imul r13, r9
    r13 = t184;

    // 0x14212374d: mov rcx, r13
    rcx = v5264;

    // 0x142123750: shr rcx, 0x3c
    rcx = t185;

    // 0x142123754: mov rdx, r13
    rdx = v5264;

    // 0x142123757: shr rdx, 0x20
    rdx = t186;

    // 0x14212375b: shr rdx, cl
    rdx = t187;

    // 0x14212375e: add r8, rax
    r8 = t188;

    // 0x142123761: xor rdx, r13
    rdx = t189;

    // 0x142123764: imul rdx, r9
    rdx = t190;

    // 0x142123768: xor rdx, r14
    rdx = t191;

    // 0x142123779: sub r14, r8
    r14 = t192;

    // 0x14212377c: mov r15, qword ptr [rbp - 0x48]
    r15 = v4657;

    // 0x142123780: imul r14, r15
    r14 = v5332;

    // 0x142123784: mov rax, rdx
    rax = v5312;

    // 0x142123787: sub rax, r8
    rax = t193;

    // 0x14212378a: sub rax, r14
    rax = t194;

    // 0x142123797: add rdi, rax
    rdi = t195;

    // 0x1421237a4: xor r11, r9
    r11 = t196;

    // 0x1421237a7: imul r11, r9
    r11 = t197;

    // 0x1421237ab: mov rcx, r11
    rcx = v5383;

    // 0x1421237ae: shr rcx, 0x3c
    rcx = t198;

    // 0x1421237b2: mov rax, r11
    rax = v5383;

    // 0x1421237b5: shr rax, 0x20
    rax = t199;

    // 0x1421237b9: shr rax, cl
    rax = t200;

    // 0x1421237bc: xor rax, r11
    rax = t201;

    // 0x1421237bf: imul rax, r9
    rax = t202;

    // 0x1421237c3: xor rax, rbx
    rax = t203;

    // 0x1421237c6: imul rdi, qword ptr [rbp - 0x40]
    rdi = t204;

    // 0x1421237cb: lea rcx, [r14 + rdi]
    rcx = t205;

    // 0x1421237cf: add rcx, r8
    rcx = t206;

    // 0x1421237dc: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4861;

    // 0x1421237e3: add rbx, rax
    rbx = t207;

    // 0x1421237e6: sub rax, r8
    rax = t208;

    // 0x1421237e9: sub rax, r14
    rax = t209;

    // 0x1421237ec: sub rax, rdi
    rax = t210;

    // 0x1421237f9: sub r8, rcx
    r8 = t211;

    // 0x1421237fc: mov rdi, qword ptr [rbp - 0x98]
    rdi = v4633;

    // 0x142123807: sub rax, r8
    rax = v5480;

    // 0x142123814: add r9, rax
    r9 = t212;

    // 0x142123817: add rcx, rdx
    rcx = t213;

    // 0x14212381a: add rcx, r8
    rcx = v5522;

    // 0x142123827: add rdx, rcx
    rdx = t214;

    // 0x14212382a: mov rax, qword ptr [rbp - 0x88]
    rax = v4624;

    // 0x142123835: add rdx, r9
    rdx = v5540;

    // 0x142123846: mov r14, qword ptr [rbp - 0x70]
    r14 = v3111;

    // 0x142123857: mov r9, qword ptr [rbp - 0xf8]
    r9 = v2792;

    // 0x142123862: mov r10, qword ptr [rbp - 0x80]
    r10 = v4874;

    // 0x142123866: sub r9, r10
    r9 = t215;

    // 0x142123869: add r9, rcx
    r9 = t216;

    // 0x142123876: add rcx, r9
    rcx = t217;

    // 0x142123879: imul rcx, qword ptr [rbp - 8]
    rcx = v5612;

    // 0x14212387e: add r10, rcx
    r10 = t218;

    // 0x142123881: sub r8, r10
    r8 = t219;

    // 0x14212388e: add r9, r8
    r9 = t220;

    // 0x142123891: imul r9, r12
    r9 = t221;

    // 0x142123895: mov r8, qword ptr [rbp - 0x90]
    r8 = v4915;

    // 0x14212389c: sub r8, r10
    r8 = t222;

    // 0x14212389f: add r10, r9
    r10 = t223;

    // 0x1421238a2: sub r8, r9
    r8 = t224;

    // 0x1421238a5: add r9, rcx
    r9 = t225;

    // 0x1421238a8: imul r8, r15
    r8 = v5672;

    // 0x1421238ac: add r10, r8
    r10 = t226;

    // 0x1421238af: mov r11, r10
    r11 = v5692;

    // 0x1421238b2: add r9, r8
    r9 = t227;

    // 0x1421238bf: mov r8, r14
    r8 = v5575;

    // 0x1421238d6: mov r14, qword ptr [rbp - 0x18]
    r14 = v2824;

    // 0x1421238dd: or r14d, dword ptr [rbp - 0xb8]
    r14 = t228;

    // 0x1421238e8: and r14d, r8d
    r14 = t229;

    // 0x1421238f6: or r14, r15
    r14 = v5340;

    // 0x1421238f9: or r14, r12
    r14 = t230;

    // 0x1421238fc: mov r8, qword ptr [rbp - 0xa8]
    r8 = v4655;

    // 0x142123903: or r14, r8
    r14 = t231;

    // 0x142123906: or r8, rax
    r8 = v5798;

    // 0x142123909: neg r9
    r9 = t232;

    // 0x14212390c: imul r9, r8
    r9 = t233;

    // 0x142123910: add r9, r11
    r9 = t234;

    // 0x142123913: mov r12, qword ptr [rbp - 0x58]
    r12 = v2673;

    // 0x142123920: mov r9, qword ptr [rbp - 0xa0]
    r9 = v4887;

    // 0x142123927: sub r9, r10
    r9 = t235;

    // 0x142123934: add rsi, r9
    rsi = t236;

    // 0x142123937: or r14, rax
    r14 = v5800;

    // 0x14212393a: imul r14, rsi
    r14 = t237;

    // 0x14212394b: add rsi, r14
    rsi = t238;

    // 0x142123961: mov r11, qword ptr [rbp - 0xb0]
    r11 = v4902;

    // 0x142123968: imul r9, r11
    r9 = t239;

    // 0x14212396c: mov r15, qword ptr [rbp - 0x40]
    r15 = v4331;

    // 0x142123970: mov r13, qword ptr [rbp - 0xc0]
    r13 = v4683;

    // 0x142123977: or r13, r15
    r13 = t240;

    // 0x14212397a: imul r13, r11
    r13 = t241;

    // 0x142123988: mov r14, r13
    r14 = v5939;

    // 0x14212398b: imul r14, r10
    r14 = t242;

    // 0x14212398f: add r14, r9
    r14 = t243;

    // 0x142123992: imul r13, rsi
    r13 = t244;

    // 0x1421239a0: imul rsi, r11
    rsi = t245;

    // 0x1421239a4: imul r11, r10
    r11 = t246;

    // 0x1421239a8: add rsi, r13
    rsi = t247;

    // 0x1421239ab: add r11, r13
    r11 = t248;

    // 0x1421239b2: add r14, rsi
    r14 = v5951;

    // 0x1421239b5: sub r11, rsi
    r11 = v5981;

    // 0x1421239bc: add r11, r14
    r11 = v5993;

    // 0x1421239d1: mov r14, qword ptr [rbp - 0x100]
    r14 = v2856;

    // 0x1421239db: sub rsi, r14
    rsi = v6036;

    // 0x1421239de: add rsi, qword ptr [rbp - 0xf0]
    rsi = v3192;

    // 0x1421239e5: mov r9, qword ptr [rbp - 0xe8]
    r9 = v3287;

    // 0x1421239ec: sub r9, r14
    r9 = v6059;

    // 0x1421239ef: mov r11, qword ptr [rbp - 0x48]
    r11 = v4657;

    // 0x1421239f3: imul r9, r11
    r9 = v6061;

    // 0x1421239fa: imul rsi, r15
    rsi = t249;

    // 0x1421239fe: add rsi, r9
    rsi = t250;

    // 0x142123a0f: sub r9, rsi
    r9 = t251;

    // 0x142123a16: mov r13, rdi
    r13 = v5498;

    // 0x142123a19: lea r10, [rsi + r14]
    r10 = v6087;

    // 0x142123a1d: add r10, r9
    r10 = v6115;

    // 0x142123a20: add r9, rsi
    r9 = v6087;

    // 0x142123a23: neg r9
    r9 = t252;

    // 0x142123a2a: add r9, r10
    r9 = v6117;

    // 0x142123a35: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v4831;

    // 0x142123a55: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v4928;

    // 0x142123a5c: sub rsi, rdi
    rsi = t253;

    // 0x142123a5f: mov r14, qword ptr [rbp - 8]
    r14 = v4757;

    // 0x142123a63: imul rsi, r14
    rsi = v6187;

    // 0x142123a67: sub r9, rdi
    r9 = t253;

    // 0x142123a6a: sub r9, rsi
    r9 = t254;

    // 0x142123a6d: mov r10, qword ptr [rbp - 0x50]
    r10 = v4071;

    // 0x142123a71: imul r9, r10
    r9 = t255;

    // 0x142123a75: add r9, rsi
    r9 = t256;

    // 0x142123a78: add rdi, r9
    rdi = t257;

    // 0x142123a7b: or r8, r11
    r8 = t258;

    // 0x142123a7e: neg r9
    r9 = t259;

    // 0x142123a81: imul r9, r8
    r9 = t260;

    // 0x142123a85: add r9, rdi
    r9 = t261;

    // 0x142123a90: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v4846;

    // 0x142123a9f: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v4941;

    // 0x142123aa6: sub rdx, rcx
    rdx = t262;

    // 0x142123ab3: add rsi, rdx
    rsi = t263;

    // 0x142123ab6: mov r9, qword ptr [rbp - 0x18]
    r9 = v5757;

    // 0x142123aba: and r9d, 1
    r9 = t264;

    // 0x142123abe: or r9, r8
    r9 = t265;

    // 0x142123ac1: imul r9, rsi
    r9 = t266;

    // 0x142123ad2: add rsi, r9
    rsi = t267;

    // 0x142123ae7: add rcx, qword ptr [rbp - 0x38]
    rcx = t268;

    // 0x142123aeb: mov r8, qword ptr [rbp - 0x60]
    r8 = v3713;

    // 0x142123aef: imul rcx, r8
    rcx = t269;

    // 0x142123af3: mov rsi, qword ptr [rbp - 0x30]
    rsi = v5175;

    // 0x142123af7: sub rsi, rcx
    rsi = t270;

    // 0x142123b04: add rdx, rsi
    rdx = t271;

    // 0x142123b07: imul rdx, r10
    rdx = t272;

    // 0x142123b0b: mov r9, r10
    r9 = v6217;

    // 0x142123b0e: add rdx, rcx
    rdx = t273;

    // 0x142123b11: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5312;

    // 0x142123b15: sub rsi, rdx
    rsi = t274;

    // 0x142123b22: add rcx, rsi
    rcx = t275;

    // 0x142123b25: imul rcx, r15
    rcx = t276;

    // 0x142123b29: add rcx, rdx
    rcx = t277;

    // 0x142123b36: sub rdx, rcx
    rdx = t278;

    // 0x142123b3d: mov r10, qword ptr [rbp - 0x10]
    r10 = v4861;

    // 0x142123b41: lea rsi, [rdx + r10]
    rsi = v6456;

    // 0x142123b45: add rsi, rcx
    rsi = t279;

    // 0x142123b52: sub rdi, rsi
    rdi = t280;

    // 0x142123b55: add rcx, r10
    rcx = t281;

    // 0x142123b58: add rcx, rdx
    rcx = v6478;

    // 0x142123b65: add rdx, rcx
    rdx = t282;

    // 0x142123b6c: add rdx, rdi
    rdx = v6496;

    // 0x142123b89: imul rcx, r8
    rcx = t283;

    // 0x142123b97: imul rsi, r8
    rsi = t284;

    // 0x142123ba5: add rdx, rsi
    rdx = t285;

    // 0x142123ba8: imul rdx, r14
    rdx = v6552;

    // 0x142123bac: sub rsi, rdx
    rsi = t286;

    // 0x142123bb9: add rdi, rsi
    rdi = t287;

    // 0x142123bbc: imul rdi, r9
    rdi = t288;

    // 0x142123bc0: sub rsi, rdi
    rsi = t289;

    // 0x142123bcd: add r8, rsi
    r8 = t290;

    // 0x142123bd0: imul r8, r11
    r8 = v6596;

    // 0x142123bd4: sub rsi, r8
    rsi = t291;

    // 0x142123be1: add r9, rsi
    r9 = t292;

    // 0x142123be4: imul r9, r15
    r9 = t293;

    // 0x142123be8: sub rsi, r9
    rsi = t294;

    // 0x142123bf5: add r10, rsi
    r10 = t295;

    // 0x142123bfc: sub rsi, r10
    rsi = v6630;

    // 0x142123c09: add r11, rsi
    r11 = t296;

    // 0x142123c10: add rcx, qword ptr [rbp - 0x108]
    rcx = t297;

    // 0x142123c17: add rcx, rdx
    rcx = t298;

    // 0x142123c1a: add rcx, rdi
    rcx = t299;

    // 0x142123c1d: add rcx, r8
    rcx = t300;

    // 0x142123c20: add rcx, r9
    rcx = t301;

    // 0x142123c23: add rcx, r10
    rcx = v6706;

    // 0x142123c26: add rcx, r11
    rcx = v6714;

    // 0x142123c33: add rdx, rcx
    rdx = t302;

    // 0x142123c36: add rdx, qword ptr [rbp - 0x20]
    rdx = t303;

    // 0x142123c41: pop rbp
    rbp = v2057;

    // 0x14040b12a: mov rsp, r12
    rsp = v5834;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5826;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5899;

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
    rsi = v6013;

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
    rax = v6145;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6164;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6258;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v6277;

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
    rdx = v6341;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14040b13a: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t304;
    *(uint8_t*)0x7fff001fee4e = t305;
    *(uint8_t*)0x7fff001fee4d = t306;
    *(uint8_t*)0x7fff001fee4c = t307;
    *(uint8_t*)0x7fff001fee4b = t308;
    *(uint8_t*)0x7fff001fee4a = t309;
    *(uint8_t*)0x7fff001fee49 = t310;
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
    *(uint8_t*)0x7fff001fee77 = t311;
    *(uint8_t*)0x7fff001fee76 = t312;
    *(uint8_t*)0x7fff001fee75 = t313;
    *(uint8_t*)0x7fff001fee74 = t314;
    *(uint8_t*)0x7fff001fee73 = t315;
    *(uint8_t*)0x7fff001fee72 = t316;
    *(uint8_t*)0x7fff001fee71 = t317;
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
    *(uint8_t*)0x7fff001fee97 = t318;
    *(uint8_t*)0x7fff001fee96 = t319;
    *(uint8_t*)0x7fff001fee95 = t320;
    *(uint8_t*)0x7fff001fee94 = t321;
    *(uint8_t*)0x7fff001fee93 = t322;
    *(uint8_t*)0x7fff001fee92 = t323;
    *(uint8_t*)0x7fff001fee91 = t324;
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
    *(uint8_t*)0x7fff001feecf = t325;
    *(uint8_t*)0x7fff001feece = t326;
    *(uint8_t*)0x7fff001feecd = t327;
    *(uint8_t*)0x7fff001feecc = t328;
    *(uint8_t*)0x7fff001feecb = t329;
    *(uint8_t*)0x7fff001feeca = t330;
    *(uint8_t*)0x7fff001feec9 = t331;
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
    *(uint8_t*)0x7fff001fee27 = t332;
    *(uint8_t*)0x7fff001fee26 = t333;
    *(uint8_t*)0x7fff001fee25 = t334;
    *(uint8_t*)0x7fff001fee24 = t335;
    *(uint8_t*)0x7fff001fee23 = t336;
    *(uint8_t*)0x7fff001fee22 = t337;
    *(uint8_t*)0x7fff001fee21 = t338;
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
    *(uint8_t*)0x7fff001fef2f = t339;
    *(uint8_t*)0x7fff001fef2e = t340;
    *(uint8_t*)0x7fff001fef2d = t341;
    *(uint8_t*)0x7fff001fef2c = t342;
    *(uint8_t*)0x7fff001fef2b = t343;
    *(uint8_t*)0x7fff001fef2a = t344;
    *(uint8_t*)0x7fff001fef29 = t345;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t346;
    *(uint8_t*)0x7fff001fef3e = t347;
    *(uint8_t*)0x7fff001fef3d = t348;
    *(uint8_t*)0x7fff001fef3c = t349;
    *(uint8_t*)0x7fff001fef3b = t350;
    *(uint8_t*)0x7fff001fef3a = t351;
    *(uint8_t*)0x7fff001fef39 = t352;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t353;
    *(uint8_t*)0x7fff001fef46 = t354;
    *(uint8_t*)0x7fff001fef45 = t355;
    *(uint8_t*)0x7fff001fef44 = t356;
    *(uint8_t*)0x7fff001fef43 = t357;
    *(uint8_t*)0x7fff001fef42 = t358;
    *(uint8_t*)0x7fff001fef41 = t359;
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
    *(uint8_t*)0x7fff001fef67 = t360;
    *(uint8_t*)0x7fff001fef66 = t361;
    *(uint8_t*)0x7fff001fef65 = t362;
    *(uint8_t*)0x7fff001fef64 = t363;
    *(uint8_t*)0x7fff001fef63 = t364;
    *(uint8_t*)0x7fff001fef62 = t365;
    *(uint8_t*)0x7fff001fef61 = t366;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t367;
    *(uint8_t*)0x7fff001fef96 = t368;
    *(uint8_t*)0x7fff001fef95 = t369;
    *(uint8_t*)0x7fff001fef94 = t370;
    *(uint8_t*)0x7fff001fef93 = t371;
    *(uint8_t*)0x7fff001fef92 = t372;
    *(uint8_t*)0x7fff001fef91 = t373;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t374;
    *(uint8_t*)0x7fff001fef9e = t375;
    *(uint8_t*)0x7fff001fef9d = t376;
    *(uint8_t*)0x7fff001fef9c = t377;
    *(uint8_t*)0x7fff001fef9b = t378;
    *(uint8_t*)0x7fff001fef9a = t379;
    *(uint8_t*)0x7fff001fef99 = t380;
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
    *(uint8_t*)0x7fff001fefb7 = t381;
    *(uint8_t*)0x7fff001fefb6 = t382;
    *(uint8_t*)0x7fff001fefb5 = t383;
    *(uint8_t*)0x7fff001fefb4 = t384;
    *(uint8_t*)0x7fff001fefb3 = t385;
    *(uint8_t*)0x7fff001fefb2 = t386;
    *(uint8_t*)0x7fff001fefb1 = t387;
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

    // 0x1403ae4c6: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1423ccfce: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1423ccfdf: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142122f3b: push rbp
    *(uint8_t*)0x7fff001fee37 = t360;
    *(uint8_t*)0x7fff001fee36 = t361;
    *(uint8_t*)0x7fff001fee35 = t362;
    *(uint8_t*)0x7fff001fee34 = t363;
    *(uint8_t*)0x7fff001fee33 = t364;
    *(uint8_t*)0x7fff001fee32 = t365;
    *(uint8_t*)0x7fff001fee31 = t366;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142122f4e: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xf0;
    *(uint64_t*)0x7fff001fed38 = v2792;

    // 0x142122f69: cmp r9, rax
    *(bytes<0>*)<sym> = 0x2b61b148fc3932eb;

    // 0x142122f6f: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2824;

    // 0x142122f80: cmp r9, rax
    *(bytes<0>*)<sym> = 0x2b61b148fc3932ec;

    // 0x142122fc6: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xd7b3fea578cf67a;

    // 0x142122fff: cmp r9, rax
    *(bytes<0>*)<sym> = 0xcbdc7835f8dbb100;

    // 0x142123008: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v2984;

    // 0x14212300c: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v2856;

    // 0x14212303f: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3044;

    // 0x14212304a: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v3071;

    // 0x1421230c3: cmp rdi, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421230c6: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0xc7;
    *(uint8_t*)0x7fff001fed42 = 0xc8;
    *(uint8_t*)0x7fff001fed41 = 0xba;
    *(uint64_t*)0x7fff001fed40 = v3192;

    // 0x1421230d4: cmp r8, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421230ea: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0xb4;
    *(uint8_t*)0x7fff001fed4e = 0x73;
    *(uint8_t*)0x7fff001fed4d = 0xee;
    *(uint8_t*)0x7fff001fed4c = 0x7a;
    *(uint8_t*)0x7fff001fed4b = 0xc7;
    *(uint8_t*)0x7fff001fed4a = 0xc8;
    *(uint8_t*)0x7fff001fed49 = 0xba;
    *(uint64_t*)0x7fff001fed48 = v3287;

    // 0x1421230f9: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x40;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x3d;
    *(uint64_t*)0x7fff001fed28 = v3305;

    // 0x142123157: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v3404;

    // 0x1421231cd: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t388;
    *(uint8_t*)0x7fff001fedbe = t389;
    *(uint8_t*)0x7fff001fedbd = t390;
    *(uint8_t*)0x7fff001fedbc = t391;
    *(uint8_t*)0x7fff001fedbb = t392;
    *(uint8_t*)0x7fff001fedba = t393;
    *(uint8_t*)0x7fff001fedb9 = t394;
    *(uint64_t*)0x7fff001fedb8 = v3430;

    // 0x142123221: cmp r9, rcx
    *(bytes<0>*)<sym> = t395;

    // 0x14212324c: and edx, eax
    *(bytes<0>*)<sym> = t396;

    // 0x14212324e: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t397;
    *(uint8_t*)0x7fff001fedd6 = t398;
    *(uint8_t*)0x7fff001fedd5 = t399;
    *(uint8_t*)0x7fff001fedd4 = t400;
    *(uint8_t*)0x7fff001fedd3 = t401;
    *(uint8_t*)0x7fff001fedd2 = t402;
    *(uint8_t*)0x7fff001fedd1 = t403;
    *(uint64_t*)0x7fff001fedd0 = v3713;

    // 0x1421232a3: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v3829;

    // 0x1421232b1: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xee;
    *(uint64_t*)0x7fff001fedd8 = v2673;

    // 0x142123363: and edi, r15d
    *(bytes<0>*)<sym> = t404;

    // 0x142123366: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t405;
    *(uint8_t*)0x7fff001fede6 = t406;
    *(uint8_t*)0x7fff001fede5 = t407;
    *(uint8_t*)0x7fff001fede4 = t408;
    *(uint8_t*)0x7fff001fede3 = t409;
    *(uint8_t*)0x7fff001fede2 = t410;
    *(uint8_t*)0x7fff001fede1 = t411;
    *(uint64_t*)0x7fff001fede0 = v4071;

    // 0x14212343c: and ecx, ebx
    *(bytes<0>*)<sym> = t412;

    // 0x14212343e: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t413;
    *(uint8_t*)0x7fff001fedf6 = t414;
    *(uint8_t*)0x7fff001fedf5 = t415;
    *(uint8_t*)0x7fff001fedf4 = t416;
    *(uint8_t*)0x7fff001fedf3 = t417;
    *(uint8_t*)0x7fff001fedf2 = t418;
    *(uint8_t*)0x7fff001fedf1 = t419;
    *(uint64_t*)0x7fff001fedf0 = v4331;

    // 0x142123503: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0xbe;
    *(uint8_t*)0x7fff001fedc6 = 0xa9;
    *(uint8_t*)0x7fff001fedc5 = 0x7d;
    *(uint8_t*)0x7fff001fedc4 = 0x38;
    *(uint8_t*)0x7fff001fedc3 = 0xe0;
    *(uint8_t*)0x7fff001fedc2 = 0x9a;
    *(uint8_t*)0x7fff001fedc1 = 0x75;
    *(uint64_t*)0x7fff001fedc0 = v3111;

    // 0x14212351d: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t420;
    *(uint8_t*)0x7fff001fed7e = t421;
    *(uint8_t*)0x7fff001fed7d = t422;
    *(uint8_t*)0x7fff001fed7c = t423;
    *(uint8_t*)0x7fff001fed7b = t424;
    *(uint8_t*)0x7fff001fed7a = t425;
    *(uint8_t*)0x7fff001fed79 = t426;
    *(uint64_t*)0x7fff001fed78 = v4606;

    // 0x14212352d: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4633;

    // 0x142123547: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4657;

    // 0x142123554: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t427;
    *(uint8_t*)0x7fff001fed76 = t428;
    *(uint8_t*)0x7fff001fed75 = t429;
    *(uint8_t*)0x7fff001fed74 = t430;
    *(uint8_t*)0x7fff001fed73 = t431;
    *(uint8_t*)0x7fff001fed72 = t432;
    *(uint8_t*)0x7fff001fed71 = t433;
    *(uint64_t*)0x7fff001fed70 = v4683;

    // 0x142123561: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4624;

    // 0x14212356b: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = t434;
    *(uint8_t*)0x7fff001fed8e = t435;
    *(uint8_t*)0x7fff001fed8d = t436;
    *(uint8_t*)0x7fff001fed8c = t437;
    *(uint8_t*)0x7fff001fed8b = t417;
    *(uint8_t*)0x7fff001fed8a = t418;
    *(uint8_t*)0x7fff001fed89 = t419;
    *(uint64_t*)0x7fff001fed88 = v4655;

    // 0x14212359f: mov qword ptr [rbp - 8], r15
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v4757;

    // 0x1421235dd: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t438;
    *(uint8_t*)0x7fff001fed66 = t439;
    *(uint8_t*)0x7fff001fed65 = t440;
    *(uint8_t*)0x7fff001fed64 = t441;
    *(uint8_t*)0x7fff001fed63 = t442;
    *(uint8_t*)0x7fff001fed62 = t443;
    *(uint8_t*)0x7fff001fed61 = t444;
    *(uint64_t*)0x7fff001fed60 = v4831;

    // 0x1421235ec: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4846;

    // 0x1421235f6: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0xf4;
    *(uint8_t*)0x7fff001fee26 = 0xc4;
    *(uint8_t*)0x7fff001fee25 = 0x90;
    *(uint8_t*)0x7fff001fee24 = 0x16;
    *(uint8_t*)0x7fff001fee23 = 0x71;
    *(uint8_t*)0x7fff001fee22 = 0x48;
    *(uint8_t*)0x7fff001fee21 = 0x3c;
    *(uint64_t*)0x7fff001fee20 = v4861;

    // 0x1421235fe: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t445;
    *(uint8_t*)0x7fff001fedb6 = t446;
    *(uint8_t*)0x7fff001fedb5 = t447;
    *(uint8_t*)0x7fff001fedb4 = t448;
    *(uint8_t*)0x7fff001fedb3 = t449;
    *(uint8_t*)0x7fff001fedb2 = t450;
    *(uint8_t*)0x7fff001fedb1 = t451;
    *(uint64_t*)0x7fff001fedb0 = v4874;

    // 0x142123606: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t452;
    *(uint8_t*)0x7fff001fed96 = t453;
    *(uint8_t*)0x7fff001fed95 = t454;
    *(uint8_t*)0x7fff001fed94 = t455;
    *(uint8_t*)0x7fff001fed93 = t456;
    *(uint8_t*)0x7fff001fed92 = t457;
    *(uint8_t*)0x7fff001fed91 = t458;
    *(uint64_t*)0x7fff001fed90 = v4887;

    // 0x142123618: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t459;
    *(uint8_t*)0x7fff001fed86 = t460;
    *(uint8_t*)0x7fff001fed85 = t461;
    *(uint8_t*)0x7fff001fed84 = t462;
    *(uint8_t*)0x7fff001fed83 = t463;
    *(uint8_t*)0x7fff001fed82 = t464;
    *(uint8_t*)0x7fff001fed81 = t465;
    *(uint64_t*)0x7fff001fed80 = v4902;

    // 0x142123626: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t466;
    *(uint8_t*)0x7fff001feda6 = t467;
    *(uint8_t*)0x7fff001feda5 = t468;
    *(uint8_t*)0x7fff001feda4 = t469;
    *(uint8_t*)0x7fff001feda3 = t470;
    *(uint8_t*)0x7fff001feda2 = t471;
    *(uint8_t*)0x7fff001feda1 = t472;
    *(uint64_t*)0x7fff001feda0 = v4915;

    // 0x142123634: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t473;
    *(uint8_t*)0x7fff001fed6e = t474;
    *(uint8_t*)0x7fff001fed6d = t475;
    *(uint8_t*)0x7fff001fed6c = t476;
    *(uint8_t*)0x7fff001fed6b = t477;
    *(uint8_t*)0x7fff001fed6a = t478;
    *(uint8_t*)0x7fff001fed69 = t479;
    *(uint64_t*)0x7fff001fed68 = v4928;

    // 0x142123642: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t480;
    *(uint8_t*)0x7fff001fed5e = t481;
    *(uint8_t*)0x7fff001fed5d = t482;
    *(uint8_t*)0x7fff001fed5c = t483;
    *(uint8_t*)0x7fff001fed5b = t484;
    *(uint8_t*)0x7fff001fed5a = t485;
    *(uint8_t*)0x7fff001fed59 = t486;
    *(uint64_t*)0x7fff001fed58 = v4941;

    // 0x142123655: mov qword ptr [rdx + rax], r10
    *(uint8_t*)0x7fff001ff00f = 0xb4;
    *(uint8_t*)0x7fff001ff00e = 0x73;
    *(uint8_t*)0x7fff001ff00d = 0xee;
    *(uint8_t*)0x7fff001ff00c = 0x7a;
    *(uint8_t*)0x7fff001ff00b = 0xc7;
    *(uint8_t*)0x7fff001ff00a = 0xc8;
    *(uint8_t*)0x7fff001ff009 = 0xba;
    *(uint64_t*)0x7fff001ff008 = v4958;

    // 0x14212366e: cmp rax, 0x60
    *(bytes<0>*)<sym> = 0x400;

    // 0x1421236b7: mov byte ptr [rax + rdx], dil
    *(uint8_t*)0x7fff001fedc8 = 0xdb;

    // 0x1421236eb: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = t487;
    *(uint8_t*)0x7fff001fedfe = t488;
    *(uint8_t*)0x7fff001fedfd = t489;
    *(uint8_t*)0x7fff001fedfc = t490;
    *(uint8_t*)0x7fff001fedfb = t491;
    *(uint8_t*)0x7fff001fedfa = t492;
    *(uint8_t*)0x7fff001fedf9 = t493;
    *(uint64_t*)0x7fff001fedf8 = v5146;

    // 0x1421236f9: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t494;
    *(uint8_t*)0x7fff001fee06 = t495;
    *(uint8_t*)0x7fff001fee05 = t496;
    *(uint8_t*)0x7fff001fee04 = t497;
    *(uint8_t*)0x7fff001fee03 = t498;
    *(uint8_t*)0x7fff001fee02 = t499;
    *(uint8_t*)0x7fff001fee01 = t500;
    *(uint64_t*)0x7fff001fee00 = v5175;

    // 0x14212376b: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t501;
    *(uint8_t*)0x7fff001fee0e = t502;
    *(uint8_t*)0x7fff001fee0d = t503;
    *(uint8_t*)0x7fff001fee0c = t504;
    *(uint8_t*)0x7fff001fee0b = t505;
    *(uint8_t*)0x7fff001fee0a = t506;
    *(uint8_t*)0x7fff001fee09 = t507;
    *(uint64_t*)0x7fff001fee08 = v5312;

    // 0x142123838: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t508;
    *(uint8_t*)0x7fff001fee16 = t509;
    *(uint8_t*)0x7fff001fee15 = t510;
    *(uint8_t*)0x7fff001fee14 = t511;
    *(uint8_t*)0x7fff001fee13 = t512;
    *(uint8_t*)0x7fff001fee12 = t513;
    *(uint8_t*)0x7fff001fee11 = t514;
    *(uint64_t*)0x7fff001fee10 = v5554;

    // 0x1421238dd: or r14d, dword ptr [rbp - 0xb8]
    *(bytes<0>*)<sym> = t515;

    // 0x1421238e8: and r14d, r8d
    *(bytes<0>*)<sym> = t516;

    // 0x1421238eb: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = t517;
    *(uint8_t*)0x7fff001fee1e = t518;
    *(uint8_t*)0x7fff001fee1d = t519;
    *(uint8_t*)0x7fff001fee1c = t520;
    *(uint8_t*)0x7fff001fee1b = t521;
    *(uint8_t*)0x7fff001fee1a = t522;
    *(uint8_t*)0x7fff001fee19 = t523;
    *(uint64_t*)0x7fff001fee18 = v5757;

    // 0x142123917: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = t508;
    *(uint8_t*)0x7fff001fee46 = t509;
    *(uint8_t*)0x7fff001fee45 = t510;
    *(uint8_t*)0x7fff001fee44 = t511;
    *(uint8_t*)0x7fff001fee43 = t512;
    *(uint8_t*)0x7fff001fee42 = t513;
    *(uint8_t*)0x7fff001fee41 = t514;
    *(uint64_t*)0x7fff001fee40 = v5554;

    // 0x14212391b: mov qword ptr [r12 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t524;
    *(uint8_t*)0x7fff001fee4e = t525;
    *(uint8_t*)0x7fff001fee4d = t526;
    *(uint8_t*)0x7fff001fee4c = t527;
    *(uint8_t*)0x7fff001fee4b = t528;
    *(uint8_t*)0x7fff001fee4a = t529;
    *(uint8_t*)0x7fff001fee49 = t530;
    *(uint64_t*)0x7fff001fee48 = v5826;

    // 0x14212394e: mov qword ptr [r12 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t531;
    *(uint8_t*)0x7fff001fee76 = t532;
    *(uint8_t*)0x7fff001fee75 = t533;
    *(uint8_t*)0x7fff001fee74 = t534;
    *(uint8_t*)0x7fff001fee73 = t535;
    *(uint8_t*)0x7fff001fee72 = t536;
    *(uint8_t*)0x7fff001fee71 = t537;
    *(uint64_t*)0x7fff001fee70 = v5899;

    // 0x1421239bf: mov qword ptr [r12 + 0x88], r11
    *(uint8_t*)0x7fff001feecf = t538;
    *(uint8_t*)0x7fff001feece = t539;
    *(uint8_t*)0x7fff001feecd = t540;
    *(uint8_t*)0x7fff001feecc = t541;
    *(uint8_t*)0x7fff001feecb = t542;
    *(uint8_t*)0x7fff001feeca = t543;
    *(uint8_t*)0x7fff001feec9 = t544;
    *(uint64_t*)0x7fff001feec8 = v6013;

    // 0x142123a2d: mov qword ptr [r12 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = t545;
    *(uint8_t*)0x7fff001fef36 = t546;
    *(uint8_t*)0x7fff001fef35 = t547;
    *(uint8_t*)0x7fff001fef34 = t548;
    *(uint8_t*)0x7fff001fef33 = t549;
    *(uint8_t*)0x7fff001fef32 = t550;
    *(uint8_t*)0x7fff001fef31 = t551;
    *(uint64_t*)0x7fff001fef30 = v6145;

    // 0x142123a3c: mov qword ptr [r12 + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t552;
    *(uint8_t*)0x7fff001fef46 = t553;
    *(uint8_t*)0x7fff001fef45 = t554;
    *(uint8_t*)0x7fff001fef44 = t555;
    *(uint8_t*)0x7fff001fef43 = t556;
    *(uint8_t*)0x7fff001fef42 = t557;
    *(uint8_t*)0x7fff001fef41 = t558;
    *(uint64_t*)0x7fff001fef40 = v6164;

    // 0x142123a88: mov qword ptr [r12 + 0x120], r9
    *(uint8_t*)0x7fff001fef67 = t559;
    *(uint8_t*)0x7fff001fef66 = t560;
    *(uint8_t*)0x7fff001fef65 = t561;
    *(uint8_t*)0x7fff001fef64 = t562;
    *(uint8_t*)0x7fff001fef63 = t563;
    *(uint8_t*)0x7fff001fef62 = t564;
    *(uint8_t*)0x7fff001fef61 = t565;
    *(uint64_t*)0x7fff001fef60 = v6258;

    // 0x142123a97: mov qword ptr [r12 + 0x128], rdx
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v6277;

    // 0x142123aba: and r9d, 1
    *(bytes<0>*)<sym> = t566;

    // 0x142123ad5: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t567;
    *(uint8_t*)0x7fff001fefb6 = t568;
    *(uint8_t*)0x7fff001fefb5 = t569;
    *(uint8_t*)0x7fff001fefb4 = t570;
    *(uint8_t*)0x7fff001fefb3 = t571;
    *(uint8_t*)0x7fff001fefb2 = t572;
    *(uint8_t*)0x7fff001fefb1 = t573;
    *(uint64_t*)0x7fff001fefb0 = v6341;

    // 0x142123b6f: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t574;
    *(uint8_t*)0x7fff001fefde = t575;
    *(uint8_t*)0x7fff001fefdd = t576;
    *(uint8_t*)0x7fff001fefdc = t577;
    *(uint8_t*)0x7fff001fefdb = t578;
    *(uint8_t*)0x7fff001fefda = t579;
    *(uint8_t*)0x7fff001fefd9 = t580;
    *(uint64_t*)0x7fff001fefd8 = v6508;

    // 0x142123b77: mov qword ptr [r12 + 0x1a0], rbx
    *(uint8_t*)0x7fff001fefe7 = t581;
    *(uint8_t*)0x7fff001fefe6 = t582;
    *(uint8_t*)0x7fff001fefe5 = t583;
    *(uint8_t*)0x7fff001fefe4 = t584;
    *(uint8_t*)0x7fff001fefe3 = t585;
    *(uint8_t*)0x7fff001fefe2 = t586;
    *(uint8_t*)0x7fff001fefe1 = t587;
    *(uint64_t*)0x7fff001fefe0 = v5456;

    // 0x14040b12d: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0xb1;
    *(uint64_t*)0x7fff001fee38 = 0x14040b132;

    // 0x14040b13a: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0xb1;
    *(uint64_t*)0x7fff001feff8 = 0x14040b13e;

    // 0xb473ee7ac7c8ba93: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t588;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t588;

    // 0xb473ee7ac7c8ba95: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t589;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t589;

    // 0xb473ee7ac7c8ba97: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t590;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t590;

    // 0xb473ee7ac7c8ba99: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t591;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t591;

    // 0xb473ee7ac7c8ba9b: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t592;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t592;

    // 0xb473ee7ac7c8ba9d: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t593;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t593;

    // 0xb473ee7ac7c8ba9f: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t594;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t594;

    // 0xb473ee7ac7c8baa1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t595;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t595;

    // 0xb473ee7ac7c8baa3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t596;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t596;

    // 0xb473ee7ac7c8baa5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t597;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t597;

    // 0xb473ee7ac7c8baa7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t598;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t598;

    // 0xb473ee7ac7c8baa9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t599;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t599;

    // 0xb473ee7ac7c8baab: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t600;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t600;

    // 0xb473ee7ac7c8baad: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t601;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t601;

    // 0xb473ee7ac7c8baaf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t602;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t602;

    // 0xb473ee7ac7c8bab1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t603;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t603;

    // 0xb473ee7ac7c8bab3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t604;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t604;

    // 0xb473ee7ac7c8bab5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t605;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t605;

    // 0xb473ee7ac7c8bab7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t606;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t606;

    // 0xb473ee7ac7c8bab9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t607;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t607;

    // 0xb473ee7ac7c8babb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t608;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t608;

    // 0xb473ee7ac7c8babd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t609;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t609;

    // 0xb473ee7ac7c8babf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t610;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t610;

    // 0xb473ee7ac7c8bac1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t611;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t611;

    // 0xb473ee7ac7c8bac3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t612;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t612;

    // 0xb473ee7ac7c8bac5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t613;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t613;

    // 0xb473ee7ac7c8bac7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t614;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t614;

    // 0xb473ee7ac7c8bac9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t615;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t615;

    // 0xb473ee7ac7c8bacb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t616;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t616;

    // 0xb473ee7ac7c8bacd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t617;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t617;

    // 0xb473ee7ac7c8bacf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t618;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t618;

    // 0xb473ee7ac7c8bad1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t619;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t619;

    // 0xb473ee7ac7c8bad3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t620;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t620;

    // 0xb473ee7ac7c8bad5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t621;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t621;

    // 0xb473ee7ac7c8bad7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t622;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t622;

    // 0xb473ee7ac7c8bad9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t623;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t623;

    // 0xb473ee7ac7c8badb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t624;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t624;

    // 0xb473ee7ac7c8badd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t625;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t625;

    // 0xb473ee7ac7c8badf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t626;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t626;

    // 0xb473ee7ac7c8bae1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t627;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t627;

    // 0xb473ee7ac7c8bae3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t628;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t628;

    // 0xb473ee7ac7c8bae5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t629;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t629;

    // 0xb473ee7ac7c8bae7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t630;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t630;
```
