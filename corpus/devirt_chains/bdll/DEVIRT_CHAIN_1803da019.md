# Devirtualized pseudocode — chain bdll_1803da019

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803da019` |
| seed | `0xdd3adaf185cf75` |
| insns_emulated | `3794` |
| expected_insns | `1093` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc81c892fb47dd714` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1073 |
| raw mem_writes | 6527 |
| stmts after lifting | 2506 |
| constant-only writes before fold | 1381 |
| constant-only writes after fold  | 1381 |
| byte-stores coalesced | 136 |
| stmts killed by DCE | 744 |
| CSE duplicate RHS avoided | 59 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.54 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xc81c892fb47dd716
```

## CSE common sub-expressions

```
    t1 = (v2867 - v2792)
    t2 = (v2869 - v2811)
    t3 = (v2896 + v2888)
    t4 = (v2811 + v2792)
    t5 = (v2912 + v2906)
    t6 = (v3573 - v3284)
    t7 = (v3575 - v3347)
    t8 = (v3591 + v3583)
    t9 = (v3284 + v3601)
   t10 = (v3603 + v3347)
   t11 = (v3633 - v3450)
   t12 = (v3659 + v3651)
   t13 = (v3669 + v3450)
   t14 = (v3703 - v3696)
   t15 = (v3713 + v3705)
   t16 = (v3696 + v3601)
   t17 = (v3727 + v3723)
   t18 = (v3761 - v3754)
   t19 = (v3771 + v3763)
   t20 = (v3754 + v3601)
   t21 = (v3785 + v3781)
   t22 = (v3831 - v3824)
   t23 = (v3843 + v3835)
   t24 = (v3824 + v3601)
   t25 = (v3868 + v3864)
   t26 = (v3833 - v3886)
   t27 = (v3901 + v3893)
   t28 = (v3452 - v3601)
   t29 = (v3917 + v3924)
   t30 = (v3932 - v3886)
   t31 = (v3940 - v3911)
   t32 = (v3956 + v3948)
   t33 = (v4028 + v3924)
   t34 = (v4035 - v3886)
   t35 = (v4043 - v3911)
   t36 = (v4067 + v4059)
   t37 = (v3886 + v3601)
   t38 = (v4077 + v3911)
   t39 = zext<?>(v4124)
   t40 = zext<?>(v4129)
   t41 = (v4137 >> 0x1d)
   t42 = concat(0x0, ((v4157 == 1) ? 0x1 : 0x0))
   t43 = zext<?>(v4165)
   t44 = (v4174 << 0x1d)
   t45 = (v4130 | v4176)
   t46 = (v4190 >> 0x3a)
   t47 = concat(extract<63:8>(v4166), ((v4204 == 1) ? 0x1 : 0x0))
   t48 = concat(0x0, (((v4157 == 1) ? 0x1 : 0x0) & ((v4204 == 1) ? 0x1 : 0x0)))
   t49 = concat(0x0, ((((v4157 == 1) ? 0x1 : 0x0) & ((v4204 == 1) ? 0x1 : 0x0)) + extract<7:0>(v4192)))
   t50 = (v4223 & v4183)
   t51 = zext<?>(v4233)
   t52 = (v4234 << 0x3a)
   t53 = (v4225 | v4236)
   t54 = (v4139 - zext<?>(v4265))
   t55 = zext<?>(v4335)
   t56 = zext<?>(v4338)
   t57 = zext<?>(v4346)
   t58 = (v4354 >> 0x1a)
   t59 = zext<?>(v4365)
   t60 = zext<?>(v4368)
   t61 = zext<?>(v4384)
   t62 = zext<?>(v4393)
   t63 = (v4385 << 0x1a)
   t64 = (v4347 | v4401)
   t65 = (v4415 >> 0x34)
   t66 = concat(extract<63:16>(v4417), (extract<15:0>(v4417) + zext<?>(v4426)))
   t67 = (v4440 & v4408)
   t68 = zext<?>(v4450)
   t69 = (v4451 << 0x34)
   t70 = (v4442 | v4453)
   t71 = (v4488 - zext<?>(v4482))
   t72 = (v4490 - zext<?>(v4500))
   t73 = (v4568 - v4561)
   t74 = (v4578 + v4570)
   t75 = (v4561 + v4356)
   t76 = concat(extract<63:8>(v4592), 0x22)
   t77 = (v4600 + v4588)
   t78 = (v5195 ^ v5191)
   t79 = (v5197 * v5191)
   t80 = (v5208 >> 0x3c)
   t81 = (v5236 >> 0xa)
   t82 = zext<?>(v5247)
   t83 = (v5240 >> (zext<64>(extract<7:0>(v5210)) & 0x3f))
   t84 = (v5250 ^ v5204)
   t85 = (v5257 * v5191)
   t86 = (v5270 ^ v5268)
   t87 = (v5272 * v5268)
   t88 = (v5283 >> 0x3c)
   t89 = (v5292 >> 0xa)
   t90 = zext<?>(v5303)
   t91 = (v5296 >> (zext<64>(extract<7:0>(v5285)) & 0x3f))
   t92 = (v5306 ^ v5279)
   t93 = (v5313 * v5268)
   t94 = (v5264 ^ v5320)
   t95 = (v5369 ^ v5362)
   t96 = concat(0x0, ((v5383 == 1) ? 0x1 : 0x0))
   t97 = (v5413 ^ v5411)
   t98 = (v5415 * v5411)
   t99 = (v5426 >> 0x3c)
  t100 = (v5435 >> 0xa)
  t101 = zext<?>(v5446)
  t102 = (v5439 >> (zext<64>(extract<7:0>(v5428)) & 0x3f))
  t103 = (v5449 ^ v5422)
  t104 = (v5460 * v5411)
  t105 = (v5467 ^ v5320)
  t106 = (v5478 ^ v5471)
  t107 = concat(0x0, ((v5485 == 1) ? 0x1 : 0x0))
  t108 = (v5508 ^ v5506)
  t109 = (v5510 * v5506)
  t110 = (v5521 >> 0x3c)
  t111 = (v5530 >> 0xa)
  t112 = zext<?>(v5541)
  t113 = (v5534 >> (zext<64>(extract<7:0>(v5523)) & 0x3f))
  t114 = (v5544 ^ v5517)
  t115 = (v5574 * v5506)
  t116 = zext<?>(v5585)
  t117 = concat(extract<63:8>(v5586), (((v5383 == 1) ? 0x1 : 0x0) & ((v5485 == 1) ? 0x1 : 0x0)))
  t118 = concat(extract<63:8>(v5586), 0x0)
  t119 = (v5581 ^ v5320)
  t120 = (v5609 ^ v5602)
  t121 = concat(0x0, ((v5623 == 1) ? 0x1 : 0x0))
  t122 = (v5193 ^ v5645)
  t123 = (v5647 * v5645)
  t124 = (v5658 >> 0x3c)
  t125 = (v5667 >> 0xa)
  t126 = zext<?>(v5678)
  t127 = (v5671 >> (zext<64>(extract<7:0>(v5660)) & 0x3f))
  t128 = (v5681 ^ v5654)
  t129 = (v5688 * v5645)
  t130 = (v5695 ^ v5320)
  t131 = (v5699 - v5183)
  t132 = (v5819 + v5740)
  t133 = (v6417 - v6399)
  t134 = (v6427 + v6419)
  t135 = (v6476 + v6478)
  t136 = (v6480 + v6469)
  t137 = (v6496 - v6478)
  t138 = (v6498 - v6469)
  t139 = (v6514 + v6506)
  t140 = zext<?>(v6660)
  t141 = zext<?>(v6689)
  t142 = zext<?>(v6711)
  t143 = (v6712 | v6459)
  t144 = (v6735 - v6728)
  t145 = (v6737 + v6745)
  t146 = (v6719 - v6761)
  t147 = (v6769 + v6745)
  t148 = (v6747 - v6791)
  t149 = (v6826 - v6787)
  t150 = (v6850 + v6842)
  t151 = (v6864 - v6866)
  t152 = (v6920 + v6914)
  t153 = (v6949 + v6866)
  t154 = (v6964 - v6956)
  t155 = (v6974 + v6966)
  t156 = (v6982 - v6956)
  t157 = (v6992 + v6974)
  t158 = (v7014 - v7010)
  t159 = (v7022 + v6974)
  t160 = (v7000 - v7010)
  t161 = (v7064 + v7010)
  t162 = (v7112 + v7104)
  t163 = (v7158 - v6787)
  t164 = (v7190 + v7182)
  t165 = (v6787 + v6761)
  t166 = (v7262 + v7254)
  t167 = (v7286 - v7288)
  t168 = (v7354 - zext<?>(v7348))
  t169 = zext<?>(v7366)
  t170 = concat(extract<63:8>(v7367), (((v5623 == 1) ? 0x1 : 0x0) & ((v5485 == 1) ? 0x1 : 0x0)))
  t171 = concat(extract<63:8>(v7367), 0x0)
  t172 = (v7474 - zext<?>(v7468))
  t173 = (v7476 - zext<?>(v7511))
  t174 = -(v7620)
  t175 = -(v7288)
  t176 = -(zext<?>(v7687))
  t177 = (v7732 | v5378)
  t178 = (v7734 | v5480)
  t179 = concat(0x7fff001fee, ((v7746 == 0) ? 0x1 : 0x0))
  t180 = concat(0x0, (0x1 | ((v7746 == 0) ? 0x1 : 0x0)))
  t181 = zext<?>(v7871)
  t182 = zext<?>(v7874)
  t183 = (v7889 * v7882)
  t184 = (v7895 * v7882)
  t185 = (v7897 + v7288)
  t186 = (v7891 + zext<?>(v7903))
  t187 = zext<?>(v8328)
  t188 = (v8435 * v8433)
  t189 = (v8441 >> 0x20)
  t190 = (v8450 >> 0x3c)
  t191 = (v8443 >> (zext<64>(extract<7:0>(v8452)) & 0x3f))
  t192 = (v8459 ^ v8437)
  t193 = (v8466 * v8433)
  t194 = (v8473 ^ v8431)
  t195 = (v8484 * v8477)
  t196 = -(v8486)
  t197 = (v8502 * v8477)
  t198 = -(v8504)
  t199 = (v8520 * v8477)
  t200 = -(v8522)
  t201 = (v8538 * v8477)
  t202 = -(v8540)
  t203 = (v8556 * v8477)
  t204 = (v8562 ^ v8431)
  t205 = (v8564 ^ v8558)
  t206 = (v8578 * v8477)
  t207 = (v8584 - v8580)
  t208 = extract<63:56>(v2059)
  t209 = extract<55:48>(v2059)
  t210 = extract<47:40>(v2059)
  t211 = extract<39:32>(v2059)
  t212 = extract<31:24>(v2059)
  t213 = extract<23:16>(v2059)
  t214 = extract<15:8>(v2059)
  t215 = extract<63:56>(v2050)
  t216 = extract<55:48>(v2050)
  t217 = extract<47:40>(v2050)
  t218 = extract<39:32>(v2050)
  t219 = extract<31:24>(v2050)
  t220 = extract<23:16>(v2050)
  t221 = extract<15:8>(v2050)
  t222 = extract<63:56>(v2056)
  t223 = extract<55:48>(v2056)
  t224 = extract<47:40>(v2056)
  t225 = extract<39:32>(v2056)
  t226 = extract<31:24>(v2056)
  t227 = extract<23:16>(v2056)
  t228 = extract<15:8>(v2056)
  t229 = extract<63:56>(v2048)
  t230 = extract<55:48>(v2048)
  t231 = extract<47:40>(v2048)
  t232 = extract<39:32>(v2048)
  t233 = extract<31:24>(v2048)
  t234 = extract<23:16>(v2048)
  t235 = extract<15:8>(v2048)
  t236 = extract<63:56>(v2049)
  t237 = extract<55:48>(v2049)
  t238 = extract<47:40>(v2049)
  t239 = extract<39:32>(v2049)
  t240 = extract<31:24>(v2049)
  t241 = extract<23:16>(v2049)
  t242 = extract<15:8>(v2049)
  t243 = extract<63:56>(v2055)
  t244 = extract<55:48>(v2055)
  t245 = extract<47:40>(v2055)
  t246 = extract<39:32>(v2055)
  t247 = extract<31:24>(v2055)
  t248 = extract<23:16>(v2055)
  t249 = extract<15:8>(v2055)
  t250 = extract<63:56>(v2054)
  t251 = extract<55:48>(v2054)
  t252 = extract<47:40>(v2054)
  t253 = extract<39:32>(v2054)
  t254 = extract<31:24>(v2054)
  t255 = extract<23:16>(v2054)
  t256 = extract<15:8>(v2054)
  t257 = extract<63:56>(v2051)
  t258 = extract<55:48>(v2051)
  t259 = extract<47:40>(v2051)
  t260 = extract<39:32>(v2051)
  t261 = extract<31:24>(v2051)
  t262 = extract<23:16>(v2051)
  t263 = extract<15:8>(v2051)
  t264 = extract<63:56>(v2247)
  t265 = extract<55:48>(v2247)
  t266 = extract<47:40>(v2247)
  t267 = extract<39:32>(v2247)
  t268 = extract<31:24>(v2247)
  t269 = extract<23:16>(v2247)
  t270 = extract<15:8>(v2247)
  t271 = extract<63:56>(v2058)
  t272 = extract<55:48>(v2058)
  t273 = extract<47:40>(v2058)
  t274 = extract<39:32>(v2058)
  t275 = extract<31:24>(v2058)
  t276 = extract<23:16>(v2058)
  t277 = extract<15:8>(v2058)
  t278 = extract<63:56>(v2053)
  t279 = extract<55:48>(v2053)
  t280 = extract<47:40>(v2053)
  t281 = extract<39:32>(v2053)
  t282 = extract<31:24>(v2053)
  t283 = extract<23:16>(v2053)
  t284 = extract<15:8>(v2053)
  t285 = extract<63:56>(v2057)
  t286 = extract<55:48>(v2057)
  t287 = extract<47:40>(v2057)
  t288 = extract<39:32>(v2057)
  t289 = extract<31:24>(v2057)
  t290 = extract<23:16>(v2057)
  t291 = extract<15:8>(v2057)
  t292 = extract<63:56>(v2792)
  t293 = extract<55:48>(v2792)
  t294 = extract<47:40>(v2792)
  t295 = extract<39:32>(v2792)
  t296 = extract<31:24>(v2792)
  t297 = extract<23:16>(v2792)
  t298 = extract<15:8>(v2792)
  t299 = extract<63:56>(v2869)
  t300 = extract<55:48>(v2869)
  t301 = extract<47:40>(v2869)
  t302 = extract<39:32>(v2869)
  t303 = extract<31:24>(v2869)
  t304 = extract<23:16>(v2869)
  t305 = extract<15:8>(v2869)
  t306 = extract<63:56>(v3411)
  t307 = extract<55:48>(v3411)
  t308 = extract<47:40>(v3411)
  t309 = extract<39:32>(v3411)
  t310 = extract<31:24>(v3411)
  t311 = extract<23:16>(v3411)
  t312 = extract<15:8>(v3411)
  t313 = extract<63:56>(v3424)
  t314 = extract<55:48>(v3424)
  t315 = extract<47:40>(v3424)
  t316 = extract<39:32>(v3424)
  t317 = extract<31:24>(v3424)
  t318 = extract<23:16>(v3424)
  t319 = extract<15:8>(v3424)
  t320 = extract<63:56>(v3437)
  t321 = extract<55:48>(v3437)
  t322 = extract<47:40>(v3437)
  t323 = extract<39:32>(v3437)
  t324 = extract<31:24>(v3437)
  t325 = extract<23:16>(v3437)
  t326 = extract<15:8>(v3437)
  t327 = extract<63:56>(v3467)
  t328 = extract<55:48>(v3467)
  t329 = extract<47:40>(v3467)
  t330 = extract<39:32>(v3467)
  t331 = extract<31:24>(v3467)
  t332 = extract<23:16>(v3467)
  t333 = extract<15:8>(v3467)
  t334 = extract<63:56>(v3450)
  t335 = extract<55:48>(v3450)
  t336 = extract<47:40>(v3450)
  t337 = extract<39:32>(v3450)
  t338 = extract<31:24>(v3450)
  t339 = extract<23:16>(v3450)
  t340 = extract<15:8>(v3450)
  t341 = extract<63:56>(v3673)
  t342 = extract<55:48>(v3673)
  t343 = extract<47:40>(v3673)
  t344 = extract<39:32>(v3673)
  t345 = extract<31:24>(v3673)
  t346 = extract<23:16>(v3673)
  t347 = extract<15:8>(v3673)
  t348 = extract<63:56>(v4105)
  t349 = extract<55:48>(v4105)
  t350 = extract<47:40>(v4105)
  t351 = extract<39:32>(v4105)
  t352 = extract<31:24>(v4105)
  t353 = extract<23:16>(v4105)
  t354 = extract<15:8>(v4105)
  t355 = extract<31:0>((0x10 + v3601))
  t356 = (v4124 & 0x1fffffff)
  t357 = (v4129 - 0x10)
  t358 = (extract<31:0>(v4141) + extract<31:0>(v4163))
  t359 = (v4165 & 0x1fffffff)
  t360 = ((((v4157 == 1) ? 0x1 : 0x0) & ((v4204 == 1) ? 0x1 : 0x0)) + extract<7:0>(v4192))
  t361 = zext<?>(v4232)
  t362 = extract<63:56>(v4243)
  t363 = extract<55:48>(v4243)
  t364 = extract<47:40>(v4243)
  t365 = extract<39:32>(v4243)
  t366 = extract<31:24>(v4243)
  t367 = extract<23:16>(v4243)
  t368 = extract<15:8>(v4243)
  t369 = extract<31:0>(v4271)
  t370 = (v4335 & 0x3ffffff)
  t371 = (v4124 & 0x3ffffff)
  t372 = extract<31:0>(v4358)
  t373 = (v4365 & 0x3ffffff)
  t374 = (v4346 - v4338)
  t375 = (extract<31:0>(v4358) + zext<?>(v4378))
  t376 = (0x3ffffff & v4384)
  t377 = (v4393 - v4368)
  t378 = (extract<15:0>(v4417) + zext<?>(v4426))
  t379 = zext<?>(v4449)
  t380 = extract<63:56>(v4460)
  t381 = extract<55:48>(v4460)
  t382 = extract<47:40>(v4460)
  t383 = extract<39:32>(v4460)
  t384 = extract<31:24>(v4460)
  t385 = extract<23:16>(v4460)
  t386 = extract<15:8>(v4460)
  t387 = extract<63:56>(v4648)
  t388 = extract<55:48>(v4648)
  t389 = extract<47:40>(v4648)
  t390 = extract<39:32>(v4648)
  t391 = extract<31:24>(v4648)
  t392 = extract<23:16>(v4648)
  t393 = extract<15:8>(v4648)
  t394 = extract<31:0>(v5210)
  t395 = extract<31:0>(v5285)
  t396 = extract<63:56>(v5378)
  t397 = extract<55:48>(v5378)
  t398 = extract<47:40>(v5378)
  t399 = extract<39:32>(v5378)
  t400 = extract<31:24>(v5378)
  t401 = extract<23:16>(v5378)
  t402 = extract<15:8>(v5378)
  t403 = extract<31:0>(v5428)
  t404 = extract<63:56>(v5480)
  t405 = extract<55:48>(v5480)
  t406 = extract<47:40>(v5480)
  t407 = extract<39:32>(v5480)
  t408 = extract<31:24>(v5480)
  t409 = extract<23:16>(v5480)
  t410 = extract<15:8>(v5480)
  t411 = ((v5485 == 1) ? 0x1 : 0x0)
  t412 = extract<31:0>(v5523)
  t413 = extract<31:0>(v5398)
  t414 = extract<63:56>(v5618)
  t415 = extract<55:48>(v5618)
  t416 = extract<47:40>(v5618)
  t417 = extract<39:32>(v5618)
  t418 = extract<31:24>(v5618)
  t419 = extract<23:16>(v5618)
  t420 = extract<15:8>(v5618)
  t421 = extract<31:0>(v5636)
  t422 = extract<31:0>(v5660)
  t423 = extract<63:56>(v6429)
  t424 = extract<55:48>(v6429)
  t425 = extract<47:40>(v6429)
  t426 = extract<39:32>(v6429)
  t427 = extract<31:24>(v6429)
  t428 = extract<23:16>(v6429)
  t429 = extract<15:8>(v6429)
  t430 = extract<63:56>(v6641)
  t431 = extract<55:48>(v6641)
  t432 = extract<47:40>(v6641)
  t433 = extract<39:32>(v6641)
  t434 = extract<31:24>(v6641)
  t435 = extract<23:16>(v6641)
  t436 = extract<15:8>(v6641)
  t437 = (extract<31:0>(v6488) >> 0x4)
  t438 = extract<63:56>(v6661)
  t439 = extract<55:48>(v6661)
  t440 = extract<47:40>(v6661)
  t441 = extract<39:32>(v6661)
  t442 = extract<31:24>(v6660)
  t443 = extract<23:16>(v6660)
  t444 = extract<15:8>(v6660)
  t445 = (v6660 * 0x3c8f)
  t446 = (v6689 & 0x3ffc)
  t447 = extract<63:56>(v6928)
  t448 = extract<55:48>(v6928)
  t449 = extract<47:40>(v6928)
  t450 = extract<39:32>(v6928)
  t451 = extract<31:24>(v6928)
  t452 = extract<23:16>(v6928)
  t453 = extract<15:8>(v6928)
  t454 = extract<63:56>(v7128)
  t455 = extract<55:48>(v7128)
  t456 = extract<47:40>(v7128)
  t457 = extract<39:32>(v7128)
  t458 = extract<31:24>(v7128)
  t459 = extract<23:16>(v7128)
  t460 = extract<15:8>(v7128)
  t461 = extract<63:56>(v7763)
  t462 = extract<55:48>(v7763)
  t463 = extract<47:40>(v7763)
  t464 = extract<39:32>(v7763)
  t465 = extract<31:24>(v7763)
  t466 = extract<23:16>(v7763)
  t467 = extract<15:8>(v7763)
  t468 = extract<63:56>(v7776)
  t469 = extract<55:48>(v7776)
  t470 = extract<47:40>(v7776)
  t471 = extract<39:32>(v7776)
  t472 = extract<31:24>(v7776)
  t473 = extract<23:16>(v7776)
  t474 = extract<15:8>(v7776)
  t475 = extract<63:56>(v7276)
  t476 = extract<55:48>(v7276)
  t477 = extract<47:40>(v7276)
  t478 = extract<39:32>(v7276)
  t479 = extract<31:24>(v7276)
  t480 = extract<23:16>(v7276)
  t481 = extract<15:8>(v7276)
  t482 = extract<63:56>(v7800)
  t483 = extract<55:48>(v7800)
  t484 = extract<47:40>(v7800)
  t485 = extract<39:32>(v7800)
  t486 = extract<31:24>(v7800)
  t487 = extract<23:16>(v7800)
  t488 = extract<15:8>(v7800)
  t489 = extract<63:56>(v7334)
  t490 = extract<55:48>(v7334)
  t491 = extract<47:40>(v7334)
  t492 = extract<39:32>(v7334)
  t493 = extract<31:24>(v7334)
  t494 = extract<23:16>(v7334)
  t495 = extract<15:8>(v7334)
  t496 = extract<63:56>(v7681)
  t497 = extract<55:48>(v7681)
  t498 = extract<47:40>(v7681)
  t499 = extract<39:32>(v7681)
  t500 = (0x1 | ((v7746 == 0) ? 0x1 : 0x0))
  t501 = zext<?>(v7870)
  t502 = (v7871 & 0x1)
  t503 = extract<63:56>(v7909)
  t504 = extract<55:48>(v7909)
  t505 = extract<47:40>(v7909)
  t506 = extract<39:32>(v7909)
  t507 = extract<31:24>(v7909)
  t508 = extract<23:16>(v7909)
  t509 = extract<15:8>(v7909)
  t510 = extract<63:56>(v7901)
  t511 = extract<55:48>(v7901)
  t512 = extract<47:40>(v7901)
  t513 = extract<39:32>(v7901)
  t514 = extract<31:24>(v7901)
  t515 = extract<23:16>(v7901)
  t516 = extract<15:8>(v7901)
  t517 = concat(v7918, v7919, v7920, v7921, v7922, v7923, v7924, v7925, v7929, v7930, v7931, v7932, v7933, v7934, v7935, v7936)
  t518 = extract<63:56>(v8292)
  t519 = extract<55:48>(v8292)
  t520 = extract<47:40>(v8292)
  t521 = extract<39:32>(v8292)
  t522 = extract<31:24>(v8292)
  t523 = extract<23:16>(v8292)
  t524 = extract<15:8>(v8292)
  t525 = extract<63:56>(v8296)
  t526 = extract<55:48>(v8296)
  t527 = extract<47:40>(v8296)
  t528 = extract<39:32>(v8296)
  t529 = extract<31:24>(v8296)
  t530 = extract<23:16>(v8296)
  t531 = extract<15:8>(v8296)
  t532 = extract<63:56>(v8312)
  t533 = extract<55:48>(v8312)
  t534 = extract<47:40>(v8312)
  t535 = extract<39:32>(v8312)
  t536 = extract<31:24>(v8312)
  t537 = extract<23:16>(v8312)
  t538 = extract<15:8>(v8312)
  t539 = extract<63:56>(v8270)
  t540 = extract<55:48>(v8270)
  t541 = extract<47:40>(v8270)
  t542 = extract<39:32>(v8270)
  t543 = extract<31:24>(v8270)
  t544 = extract<23:16>(v8270)
  t545 = extract<15:8>(v8270)
  t546 = extract<63:56>(v8304)
  t547 = extract<55:48>(v8304)
  t548 = extract<47:40>(v8304)
  t549 = extract<39:32>(v8304)
  t550 = extract<31:24>(v8304)
  t551 = extract<23:16>(v8304)
  t552 = extract<15:8>(v8304)
  t553 = extract<7:0>(v8580)
  t554 = (0x2 * extract<7:0>(v8580))
  t555 = (0x3 * extract<7:0>(v8580))
  t556 = (0x4 * extract<7:0>(v8580))
  t557 = (0x5 * extract<7:0>(v8580))
  t558 = (0x6 * extract<7:0>(v8580))
  t559 = (0x7 * extract<7:0>(v8580))
  t560 = (0x8 * extract<7:0>(v8580))
  t561 = (0x9 * extract<7:0>(v8580))
  t562 = (0xa * extract<7:0>(v8580))
  t563 = (0xb * extract<7:0>(v8580))
  t564 = (0xc * extract<7:0>(v8580))
  t565 = (0xd * extract<7:0>(v8580))
  t566 = (0xe * extract<7:0>(v8580))
  t567 = (0xf * extract<7:0>(v8580))
  t568 = (0x10 * extract<7:0>(v8580))
  t569 = (0x11 * extract<7:0>(v8580))
  t570 = (0x12 * extract<7:0>(v8580))
  t571 = (0x13 * extract<7:0>(v8580))
  t572 = (0x14 * extract<7:0>(v8580))
  t573 = (0x15 * extract<7:0>(v8580))
  t574 = (0x16 * extract<7:0>(v8580))
  t575 = (0x17 * extract<7:0>(v8580))
  t576 = (0x18 * extract<7:0>(v8580))
  t577 = (0x19 * extract<7:0>(v8580))
  t578 = (0x1a * extract<7:0>(v8580))
  t579 = (0x1b * extract<7:0>(v8580))
  t580 = (0x1c * extract<7:0>(v8580))
  t581 = (0x1d * extract<7:0>(v8580))
  t582 = (0x1e * extract<7:0>(v8580))
  t583 = (0x1f * extract<7:0>(v8580))
  t584 = (0x20 * extract<7:0>(v8580))
  t585 = (0x21 * extract<7:0>(v8580))
  t586 = (0x22 * extract<7:0>(v8580))
  t587 = (0x23 * extract<7:0>(v8580))
  t588 = (0x24 * extract<7:0>(v8580))
  t589 = (0x25 * extract<7:0>(v8580))
  t590 = (0x26 * extract<7:0>(v8580))
  t591 = (0x27 * extract<7:0>(v8580))
  t592 = (0x28 * extract<7:0>(v8580))
  t593 = (0x29 * extract<7:0>(v8580))
  t594 = (0x2a * extract<7:0>(v8580))
  t595 = (0x2b * extract<7:0>(v8580))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181580f50: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1814b9697: mov rbp, rsp
    rbp = v2770;

    // 0x1814b96a1: mov r8, qword ptr [r12 + 0xb8]
    r8 = v2054;

    // 0x1814b96ad: mov r14, qword ptr [r12 + 0x170]
    r14 = v2411;

    // 0x1814b96b5: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x1814b96fc: sub rax, r8
    rax = t1;

    // 0x1814b9703: sub rax, rdi
    rax = t2;

    // 0x1814b9710: add rcx, rax
    rcx = t3;

    // 0x1814b9713: imul rcx, rdx
    rcx = v2898;

    // 0x1814b9717: mov r11, rdx
    r11 = v2865;

    // 0x1814b971a: add rdi, r8
    rdi = t4;

    // 0x1814b971d: add rdi, rcx
    rdi = t5;

    // 0x1814b972a: mov r8, r14
    r8 = v2805;

    // 0x1814b972d: xor r8, rax
    r8 = v2928;

    // 0x1814b9734: mov rdx, r8
    rdx = v2939;

    // 0x1814b9744: mov r9, r8
    r9 = v2939;

    // 0x1814b9762: mov r8, r14
    r8 = v2805;

    // 0x1814b9765: xor r8, rax
    r8 = v3000;

    // 0x1814b976c: mov rdx, r8
    rdx = v3011;

    // 0x1814b9773: mov r10, r8
    r10 = v3011;

    // 0x1814b97a3: mov r10, r14
    r10 = v2805;

    // 0x1814b97a6: xor r10, rax
    r10 = v3073;

    // 0x1814b97ad: mov rdx, r10
    rdx = v3084;

    // 0x1814b97b4: mov rbx, r10
    rbx = v3084;

    // 0x1814b97f2: mov r10, r14
    r10 = v2805;

    // 0x1814b97fc: xor r10, r8
    r10 = v3175;

    // 0x1814b9803: mov rdx, r10
    rdx = v3197;

    // 0x1814b980a: mov rbx, r10
    rbx = v3197;

    // 0x1814b9838: mov rdx, rcx
    rdx = v3262;

    // 0x1814b9859: mov r13, r15
    r13 = v2807;

    // 0x1814b987a: add rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x1814b9886: mov r8, r11
    r8 = v2910;

    // 0x1814b9889: imul rax, r11
    rax = v3312;

    // 0x1814b98c0: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1814b98cb: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x1814b98d4: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x1814b98e0: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x1814b98ef: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v2055;

    // 0x1814b98f7: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2398;

    // 0x1814b990b: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x1814b997c: mov r9, qword ptr [rbp - 0x20]
    r9 = v2869;

    // 0x1814b9980: mov rdi, r9
    rdi = v3571;

    // 0x1814b9983: sub rdi, rbx
    rdi = t6;

    // 0x1814b9986: sub rdi, rax
    rdi = t7;

    // 0x1814b9993: add r10, rdi
    r10 = t8;

    // 0x1814b9996: mov r14, qword ptr [rbp - 0x40]
    r14 = v2792;

    // 0x1814b999a: add rbx, r14
    rbx = t9;

    // 0x1814b999d: add rbx, rax
    rbx = t10;

    // 0x1814b99a4: add rbx, r10
    rbx = v3611;

    // 0x1814b99b8: sub rax, rsi
    rax = t11;

    // 0x1814b99c5: add rdi, rax
    rdi = t12;

    // 0x1814b99c8: imul rdi, r8
    rdi = v3661;

    // 0x1814b99cc: add rdi, rsi
    rdi = t13;

    // 0x1814b99ea: mov rdi, r9
    rdi = v3571;

    // 0x1814b99ed: sub rdi, rax
    rdi = t14;

    // 0x1814b99fa: add r10, rdi
    r10 = t15;

    // 0x1814b99fd: imul r10, r8
    r10 = v3715;

    // 0x1814b9a01: add rax, r14
    rax = t16;

    // 0x1814b9a04: add rax, r10
    rax = t17;

    // 0x1814b9a22: mov rdi, r9
    rdi = v3571;

    // 0x1814b9a25: sub rdi, rax
    rdi = t18;

    // 0x1814b9a32: add r10, rdi
    r10 = t19;

    // 0x1814b9a35: imul r10, r8
    r10 = v3773;

    // 0x1814b9a39: add rax, r14
    rax = t20;

    // 0x1814b9a3c: add rax, r10
    rax = t21;

    // 0x1814b9a5a: mov rax, r9
    rax = v3571;

    // 0x1814b9a5d: mov r10, r9
    r10 = v3571;

    // 0x1814b9a60: sub rax, r15
    rax = t22;

    // 0x1814b9a6d: add rdi, rax
    rdi = t23;

    // 0x1814b9a74: imul rdi, r8
    rdi = v3845;

    // 0x1814b9a78: add r15, r14
    r15 = t24;

    // 0x1814b9a7b: add r15, rdi
    r15 = t25;

    // 0x1814b9a8b: sub r10, rdi
    r10 = t26;

    // 0x1814b9a98: add rax, r10
    rax = t27;

    // 0x1814b9a9b: imul rax, r8
    rax = v3903;

    // 0x1814b9aac: sub r11, r14
    r11 = t28;

    // 0x1814b9aaf: add rbx, r11
    rbx = t29;

    // 0x1814b9ab2: sub rbx, rdi
    rbx = t30;

    // 0x1814b9ab5: sub rbx, rax
    rbx = t31;

    // 0x1814b9ac2: add r10, rbx
    r10 = t32;

    // 0x1814b9b05: add rbx, r11
    rbx = t33;

    // 0x1814b9b08: sub rbx, rdi
    rbx = t34;

    // 0x1814b9b0b: sub rbx, rax
    rbx = t35;

    // 0x1814b9b0e: sub rbx, r10
    rbx = v4051;

    // 0x1814b9b1b: add r8, rbx
    r8 = t36;

    // 0x1814b9b1e: add rdi, r14
    rdi = t37;

    // 0x1814b9b21: add rdi, rax
    rdi = t38;

    // 0x1814b9b24: add rdi, r10
    rdi = v4085;

    // 0x1814b9b2b: add rdi, r8
    rdi = v4093;

    // 0x1814b9b32: lea r8d, [r14 + 0x10]
    r8 = t39;

    // 0x1814b9b36: mov eax, r8d
    rax = t39;

    // 0x1814b9b39: and eax, 0x1fffffff
    rax = t40;

    // 0x1814b9b3e: mov r10, r14
    r10 = v3601;

    // 0x1814b9b41: mov r13, r14
    r13 = v3601;

    // 0x1814b9b44: shr r10, 0x1d
    r10 = t41;

    // 0x1814b9b4d: setb bl
    rbx = t42;

    // 0x1814b9b50: add r10d, ebx
    r10 = t43;

    // 0x1814b9b53: mov r14, r10
    r14 = v4166;

    // 0x1814b9b56: shl r14, 0x1d
    r14 = t44;

    // 0x1814b9b5a: or rax, r14
    rax = t45;

    // 0x1814b9b5d: mov r14, r13
    r14 = v4139;

    // 0x1814b9b60: shr r14, 0x3a
    r14 = t46;

    // 0x1814b9b6b: sete r10b
    r10 = t47;

    // 0x1814b9b6f: and bl, r10b
    rbx = t48;

    // 0x1814b9b72: add bl, r14b
    rbx = t49;

    // 0x1814b9b7f: and r14, rax
    r14 = t50;

    // 0x1814b9b82: movzx eax, bl
    rax = t51;

    // 0x1814b9b85: shl rax, 0x3a
    rax = t52;

    // 0x1814b9b89: or r14, rax
    r14 = t53;

    // 0x1814b9b93: mov r11, qword ptr [rbp - 0x18]
    r11 = v3506;

    // 0x1814b9b97: sub r14, r11
    r14 = v4243;

    // 0x1814b9b9a: mov rcx, r13
    rcx = v4139;

    // 0x1814b9b9d: mov r9, qword ptr [rbp - 0x48]
    r9 = v3519;

    // 0x1814b9ba1: sbb r13, r9
    r13 = t54;

    // 0x1814b9bb3: mov rdx, r14
    rdx = v4298;

    // 0x1814b9bb6: add rdx, r11
    rdx = v4261;

    // 0x1814b9bc0: mov r12, r13
    r12 = v4294;

    // 0x1814b9bcb: mov r10d, ecx
    r10 = t55;

    // 0x1814b9bce: and r10d, ebx
    r10 = t56;

    // 0x1814b9bd1: and r8d, ebx
    r8 = t57;

    // 0x1814b9bd4: mov rax, rcx
    rax = v4271;

    // 0x1814b9bd7: mov rdi, rcx
    rdi = v4271;

    // 0x1814b9bda: shr rax, 0x1a
    rax = t58;

    // 0x1814b9bde: mov ecx, eax
    rcx = t59;

    // 0x1814b9be0: and ecx, ebx
    rcx = t60;

    // 0x1814b9be5: adc eax, 0
    rax = t61;

    // 0x1814b9be8: and ebx, eax
    rbx = t62;

    // 0x1814b9bea: shl rax, 0x1a
    rax = t63;

    // 0x1814b9bee: or r8, rax
    r8 = t64;

    // 0x1814b9bf1: mov rax, rdi
    rax = v4356;

    // 0x1814b9bf4: shr rax, 0x34
    rax = t65;

    // 0x1814b9bfa: adc ax, 0
    rax = t66;

    // 0x1814b9c08: and rcx, r8
    rcx = t67;

    // 0x1814b9c0b: movzx eax, ax
    rax = t68;

    // 0x1814b9c0e: shl rax, 0x34
    rax = t69;

    // 0x1814b9c12: or rcx, rax
    rcx = t70;

    // 0x1814b9c1c: mov r8, rcx
    r8 = v4460;

    // 0x1814b9c1f: sub r8, r11
    r8 = v4478;

    // 0x1814b9c22: mov rbx, rdi
    rbx = v4356;

    // 0x1814b9c25: sbb rbx, r9
    rbx = t71;

    // 0x1814b9c28: sub r8, r14
    r8 = v4480;

    // 0x1814b9c2b: sbb rbx, r13
    rbx = t72;

    // 0x1814b9c38: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3454;

    // 0x1814b9c4f: add r8, rdx
    r8 = v4304;

    // 0x1814b9c5f: mov r13, qword ptr [rbp - 0x38]
    r13 = v3300;

    // 0x1814b9c66: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2869;

    // 0x1814b9c6a: sub rdx, rcx
    rdx = t73;

    // 0x1814b9c77: add rax, rdx
    rax = t74;

    // 0x1814b9c7a: imul rax, qword ptr [rbp - 0x10]
    rax = v4580;

    // 0x1814b9c7f: add rcx, rdi
    rcx = t75;

    // 0x1814b9c82: mov rdi, rcx
    rdi = v4592;

    // 0x1814b9c8f: mov r15, qword ptr [rbp - 0x98]
    r15 = v2805;

    // 0x1814b9c96: mov r9, r15
    r9 = v4604;

    // 0x1814b9c99: xor r9, r14
    r9 = v4602;

    // 0x1814b9ca0: mov rdx, r9
    rdx = v4615;

    // 0x1814b9ca7: mov rsi, r9
    rsi = v4615;

    // 0x1814b9caa: mov cl, byte ptr [rbp - 0x30]
    rcx = t76;

    // 0x1814b9cb5: add rdi, rax
    rdi = t77;

    // 0x1814b9cbf: mov r12, rsi
    r12 = v4667;

    // 0x1814b9ccc: mov r10, r15
    r10 = v4604;

    // 0x1814b9ccf: mov rdi, r15
    rdi = v4604;

    // 0x1814b9cd2: xor r10, rsi
    r10 = v4676;

    // 0x1814b9cd9: mov rdx, r10
    rdx = v4689;

    // 0x1814b9ce7: mov r9, r10
    r9 = v4689;

    // 0x1814b9d14: mov r10, r15
    r10 = v4604;

    // 0x1814b9d17: xor r10, rsi
    r10 = v4772;

    // 0x1814b9d1e: mov rdx, r10
    rdx = v4783;

    // 0x1814b9d25: mov r11, r10
    r11 = v4783;

    // 0x1814b9d53: mov r11, r15
    r11 = v4604;

    // 0x1814b9d56: xor r11, r10
    r11 = v4843;

    // 0x1814b9d5d: mov rdx, r11
    rdx = v4854;

    // 0x1814b9d64: mov r14, r11
    r14 = v4854;

    // 0x1814b9d9a: mov r10, qword ptr [rbp - 0x10]
    r10 = v3345;

    // 0x1814b9dae: sub r11, r14
    r11 = v4939;

    // 0x1814b9db8: imul r11, rdx
    r11 = v4941;

    // 0x1814b9dd0: xor r15, r10
    r15 = v4982;

    // 0x1814b9dd7: mov rdx, r15
    rdx = v4991;

    // 0x1814b9dde: mov r12, r15
    r12 = v4991;

    // 0x1814b9e10: mov r15, rdx
    r15 = v5058;

    // 0x1814b9e21: mov r10, rdi
    r10 = v4680;

    // 0x1814b9e24: xor r10, rsi
    r10 = v5078;

    // 0x1814b9e2b: mov rdx, r10
    rdx = v5089;

    // 0x1814b9e32: mov rdi, r10
    rdi = v5089;

    // 0x1814b9e3c: shr rdi, cl
    rdi = v5106;

    // 0x1814b9e50: add r11, r14
    r11 = v4962;

    // 0x1814b9e53: mov rax, rdi
    rax = v5133;

    // 0x1814b9e6a: add r13, r11
    r13 = v5151;

    // 0x1814b9e77: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2792;

    // 0x1814b9e7b: mov r11, rsi
    r11 = v5193;

    // 0x1814b9e7e: xor r11, r10
    r11 = t78;

    // 0x1814b9e81: imul r11, r10
    r11 = t79;

    // 0x1814b9e85: mov rdx, r11
    rdx = v5204;

    // 0x1814b9e88: shr rdx, 0x3c
    rdx = t80;

    // 0x1814b9e8c: mov r15, qword ptr [rbp - 0x38]
    r15 = v3300;

    // 0x1814b9e97: mov r9, r11
    r9 = v5204;

    // 0x1814b9e9c: shr r9, cl
    r9 = t81;

    // 0x1814b9e9f: mov ecx, edx
    rcx = t82;

    // 0x1814b9ea1: shr r9, cl
    r9 = t83;

    // 0x1814b9ea4: xor r9, r11
    r9 = t84;

    // 0x1814b9ea7: imul r9, r10
    r9 = t85;

    // 0x1814b9eb5: mov r14, rsi
    r14 = v5193;

    // 0x1814b9eb8: xor r14, r10
    r14 = t86;

    // 0x1814b9ebb: imul r14, r10
    r14 = t87;

    // 0x1814b9ebf: mov rdx, r14
    rdx = v5279;

    // 0x1814b9ec2: shr rdx, 0x3c
    rdx = t88;

    // 0x1814b9ec6: mov r11, r14
    r11 = v5279;

    // 0x1814b9ecb: shr r11, cl
    r11 = t89;

    // 0x1814b9ece: mov ecx, edx
    rcx = t90;

    // 0x1814b9ed0: shr r11, cl
    r11 = t91;

    // 0x1814b9ed3: xor r11, r14
    r11 = t92;

    // 0x1814b9ed6: imul r11, r10
    r11 = t93;

    // 0x1814b9edd: mov r12, qword ptr [rbp - 0xc0]
    r12 = v3394;

    // 0x1814b9eff: xor r9, r11
    r9 = t94;

    // 0x1814b9f0e: xor rcx, r9
    rcx = t95;

    // 0x1814b9f18: sete dl
    rdx = t96;

    // 0x1814b9f1b: mov rdi, rdx
    rdi = v5396;

    // 0x1814b9f2f: mov r10, rsi
    r10 = v5193;

    // 0x1814b9f32: xor r10, r9
    r10 = t97;

    // 0x1814b9f35: imul r10, r9
    r10 = t98;

    // 0x1814b9f39: mov rdx, r10
    rdx = v5422;

    // 0x1814b9f3c: shr rdx, 0x3c
    rdx = t99;

    // 0x1814b9f40: mov r15, r10
    r15 = v5422;

    // 0x1814b9f45: shr r15, cl
    r15 = t100;

    // 0x1814b9f48: mov ecx, edx
    rcx = t101;

    // 0x1814b9f4a: shr r15, cl
    r15 = t102;

    // 0x1814b9f57: xor r15, r10
    r15 = t103;

    // 0x1814b9f5a: imul r15, r9
    r15 = t104;

    // 0x1814b9f5e: xor r15, r11
    r15 = t105;

    // 0x1814b9f6b: xor rcx, r15
    rcx = t106;

    // 0x1814b9f79: sete bl
    rbx = t107;

    // 0x1814b9f89: mov r9, rsi
    r9 = v5193;

    // 0x1814b9f8c: xor r9, r8
    r9 = t108;

    // 0x1814b9f8f: imul r9, r8
    r9 = t109;

    // 0x1814b9f93: mov rdx, r9
    rdx = v5517;

    // 0x1814b9f96: shr rdx, 0x3c
    rdx = t110;

    // 0x1814b9f9a: mov r10, r9
    r10 = v5517;

    // 0x1814b9f9f: shr r10, cl
    r10 = t111;

    // 0x1814b9fa2: mov ecx, edx
    rcx = t112;

    // 0x1814b9fa4: shr r10, cl
    r10 = t113;

    // 0x1814b9fb1: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4105;

    // 0x1814b9fba: xor r10, r9
    r10 = t114;

    // 0x1814b9fbd: imul r10, r8
    r10 = t115;

    // 0x1814b9fc1: mov r8d, edi
    r8 = t116;

    // 0x1814b9fc4: and r8b, bl
    r8 = t117;

    // 0x1814b9fc7: and r8b, r12b
    r8 = t118;

    // 0x1814b9fca: xor r10, r11
    r10 = t119;

    // 0x1814b9fd9: xor rcx, r10
    rcx = t120;

    // 0x1814b9fe3: sete dl
    rdx = t121;

    // 0x1814b9ff3: xor rsi, rdi
    rsi = t122;

    // 0x1814b9ff6: imul rsi, rdi
    rsi = t123;

    // 0x1814b9ffa: mov rdx, rsi
    rdx = v5654;

    // 0x1814b9ffd: shr rdx, 0x3c
    rdx = t124;

    // 0x1814ba001: mov r9, rsi
    r9 = v5654;

    // 0x1814ba006: shr r9, cl
    r9 = t125;

    // 0x1814ba009: mov ecx, edx
    rcx = t126;

    // 0x1814ba00b: shr r9, cl
    r9 = t127;

    // 0x1814ba00e: xor r9, rsi
    r9 = t128;

    // 0x1814ba011: imul r9, rdi
    r9 = t129;

    // 0x1814ba015: xor r9, r11
    r9 = t130;

    // 0x1814ba018: mov r12, r13
    r12 = v5183;

    // 0x1814ba01f: sub r9, r13
    r9 = t131;

    // 0x1814ba022: mov rbx, r14
    rbx = v5358;

    // 0x1814ba029: sub r9, r14
    r9 = v5719;

    // 0x1814ba048: mov r11, rax
    r11 = v5750;

    // 0x1814ba04b: mov r15, rax
    r15 = v5750;

    // 0x1814ba04e: xor r11, r10
    r11 = v5754;

    // 0x1814ba055: mov rdx, r11
    rdx = v5767;

    // 0x1814ba05c: mov r13, qword ptr [rbp - 0x38]
    r13 = v3300;

    // 0x1814ba067: mov rdi, r11
    rdi = v5767;

    // 0x1814ba07e: add r14, r9
    r14 = t132;

    // 0x1814ba092: mov r10, r15
    r10 = v5758;

    // 0x1814ba095: mov rsi, r15
    rsi = v5758;

    // 0x1814ba098: xor r10, r9
    r10 = v5840;

    // 0x1814ba09f: mov rdx, r10
    rdx = v5853;

    // 0x1814ba0a6: mov r11, r10
    r11 = v5853;

    // 0x1814ba0b0: shr r11, cl
    r11 = v5870;

    // 0x1814ba0cc: mov r15, qword ptr [rbp - 0xb8]
    r15 = v4024;

    // 0x1814ba0da: add r13, r12
    r13 = v5706;

    // 0x1814ba117: mov r10, rsi
    r10 = v5844;

    // 0x1814ba11a: mov rbx, rsi
    rbx = v5844;

    // 0x1814ba11d: xor r10, r8
    r10 = v5992;

    // 0x1814ba124: mov rdx, r10
    rdx = v6005;

    // 0x1814ba12b: mov r11, r10
    r11 = v6005;

    // 0x1814ba142: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3454;

    // 0x1814ba146: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4648;

    // 0x1814ba17b: mov r10, rbx
    r10 = v5996;

    // 0x1814ba185: xor r10, r8
    r10 = v6096;

    // 0x1814ba18c: mov rdx, r10
    rdx = v6118;

    // 0x1814ba193: mov r11, r10
    r11 = v6118;

    // 0x1814ba1d5: xor rbx, r10
    rbx = v6211;

    // 0x1814ba1dc: mov rdx, rbx
    rdx = v6220;

    // 0x1814ba1e3: mov rsi, rbx
    rsi = v6220;

    // 0x1814ba201: mov rax, rsi
    rax = v6264;

    // 0x1814ba208: sub rax, qword ptr [rbp - 0x70]
    rax = v6284;

    // 0x1814ba20c: sub rax, r14
    rax = v6292;

    // 0x1814ba20f: sub rax, r9
    rax = v6300;

    // 0x1814ba226: add r13, r9
    r13 = v6326;

    // 0x1814ba245: add rax, rcx
    rax = v6344;

    // 0x1814ba256: mov r13, qword ptr [rbp - 0x38]
    r13 = v3300;

    // 0x1814ba261: mov rax, qword ptr [rbp - 0x78]
    rax = v3411;

    // 0x1814ba265: sub rax, rcx
    rax = t133;

    // 0x1814ba272: add rcx, rax
    rcx = t134;

    // 0x1814ba2aa: mov r8, qword ptr [rbp - 0x40]
    r8 = v2792;

    // 0x1814ba2ae: add rdi, r8
    rdi = t135;

    // 0x1814ba2b1: add rdi, rax
    rdi = t136;

    // 0x1814ba2b4: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3450;

    // 0x1814ba2b8: sub rcx, r8
    rcx = t137;

    // 0x1814ba2bb: sub rcx, rax
    rcx = t138;

    // 0x1814ba2c8: add rax, rcx
    rax = t139;

    // 0x1814ba2d0: mov r10, qword ptr [rbp - 0x50]
    r10 = v5899;

    // 0x1814ba2d4: or r10, qword ptr [rbp - 0x58]
    r10 = v5345;

    // 0x1814ba2e4: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v2835;

    // 0x1814ba2eb: or rcx, r8
    rcx = v6539;

    // 0x1814ba2ee: mov r11, qword ptr [rbp - 0x30]
    r11 = v5058;

    // 0x1814ba2f2: or rcx, r11
    rcx = v6566;

    // 0x1814ba2f5: or rcx, r10
    rcx = v6530;

    // 0x1814ba2ff: mov r8, rcx
    r8 = v6575;

    // 0x1814ba302: mov r12, qword ptr [rbp - 0x10]
    r12 = v5952;

    // 0x1814ba306: or r8, r12
    r8 = v6595;

    // 0x1814ba309: or r8, qword ptr [rbp - 0x18]
    r8 = v6354;

    // 0x1814ba323: add r8, rdi
    r8 = v6488;

    // 0x1814ba32a: shr edi, cl
    rdi = t140;

    // 0x1814ba339: mov eax, edi
    rax = t140;

    // 0x1814ba33b: imul eax, edx
    rax = t141;

    // 0x1814ba34d: and eax, ecx
    rax = t142;

    // 0x1814ba34f: or rax, rsi
    rax = t143;

    // 0x1814ba35f: mov r8, qword ptr [rbp - 0x88]
    r8 = v3437;

    // 0x1814ba366: sub r8, r9
    r8 = t144;

    // 0x1814ba373: add r8, rdi
    r8 = t145;

    // 0x1814ba376: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3262;

    // 0x1814ba37e: add r9, rsi
    r9 = v6728;

    // 0x1814ba381: sub rax, r9
    rax = t146;

    // 0x1814ba384: add rax, rdi
    rax = t147;

    // 0x1814ba387: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4949;

    // 0x1814ba38b: imul rax, rdx
    rax = v6777;

    // 0x1814ba38f: add rsi, rax
    rsi = v6787;

    // 0x1814ba392: sub r8, rsi
    r8 = t148;

    // 0x1814ba395: mov r14, r8
    r14 = v6799;

    // 0x1814ba398: mov rsi, r8
    rsi = v6799;

    // 0x1814ba39f: mov rcx, r11
    rcx = v6566;

    // 0x1814ba3b2: sub rdi, rax
    rdi = t149;

    // 0x1814ba3b5: sub rdi, r14
    rdi = v6834;

    // 0x1814ba3c2: add r11, rdi
    r11 = t150;

    // 0x1814ba3c9: mov r15, qword ptr [rbp - 0xc8]
    r15 = v4243;

    // 0x1814ba3d0: mov rbx, qword ptr [rbp - 0x40]
    rbx = v2792;

    // 0x1814ba3d4: sub r15, rbx
    r15 = t151;

    // 0x1814ba3db: mov rdi, r10
    rdi = v6530;

    // 0x1814ba3de: or rdi, r12
    rdi = v6595;

    // 0x1814ba3e1: mov r8, rdx
    r8 = v6785;

    // 0x1814ba3e4: or r8, rcx
    r8 = v6889;

    // 0x1814ba3e7: or r8, rdi
    r8 = v6891;

    // 0x1814ba3ea: mov r12, qword ptr [rbp - 0x18]
    r12 = v6354;

    // 0x1814ba3ee: or r8, r12
    r8 = v6898;

    // 0x1814ba3f1: imul r8, qword ptr [rbp - 0x78]
    r8 = v6429;

    // 0x1814ba404: add rcx, r8
    rcx = t152;

    // 0x1814ba41b: add r8, rbx
    r8 = t153;

    // 0x1814ba41e: mov r13, qword ptr [rbp - 0x90]
    r13 = v3424;

    // 0x1814ba425: sub r13, r8
    r13 = t154;

    // 0x1814ba432: lea r10, [rbx + r13]
    r10 = t155;

    // 0x1814ba43b: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3467;

    // 0x1814ba442: sub rcx, r8
    rcx = t156;

    // 0x1814ba445: sub rcx, r10
    rcx = v6984;

    // 0x1814ba448: add rcx, rbx
    rcx = t157;

    // 0x1814ba44b: mov rdx, rcx
    rdx = v7000;

    // 0x1814ba44e: imul rdx, qword ptr [rbp - 0x20]
    rdx = v7008;

    // 0x1814ba453: sub r13, r10
    r13 = v6966;

    // 0x1814ba456: sub r13, rdx
    r13 = t158;

    // 0x1814ba459: add r13, rbx
    r13 = t159;

    // 0x1814ba45c: mov rbx, r13
    rbx = v7030;

    // 0x1814ba464: sub rcx, rdx
    rcx = t160;

    // 0x1814ba467: sub rcx, rbx
    rcx = v7044;

    // 0x1814ba46e: add r10, r8
    r10 = v6956;

    // 0x1814ba471: add r10, rdx
    r10 = t161;

    // 0x1814ba474: sub r13, rbx
    r13 = v7030;

    // 0x1814ba477: add r10, rbx
    r10 = v7072;

    // 0x1814ba47a: sub r13, rcx
    r13 = v7080;

    // 0x1814ba47d: add r10, rcx
    r10 = v7088;

    // 0x1814ba48a: add rcx, r10
    rcx = t162;

    // 0x1814ba491: mov rdx, r12
    rdx = v6905;

    // 0x1814ba494: add rcx, r13
    rcx = v7114;

    // 0x1814ba4a8: mov r12, qword ptr [rbp - 0x38]
    r12 = v3300;

    // 0x1814ba4b2: sub rcx, rax
    rcx = t163;

    // 0x1814ba4b5: sub rcx, r14
    rcx = v7166;

    // 0x1814ba4b8: sub rcx, r11
    rcx = v7174;

    // 0x1814ba4c5: add rdi, rcx
    rdi = t164;

    // 0x1814ba4c8: add rax, r9
    rax = t165;

    // 0x1814ba4cb: sub rsi, r14
    rsi = v6809;

    // 0x1814ba4ce: add rax, r14
    rax = v7200;

    // 0x1814ba4d1: sub rsi, r11
    rsi = v7208;

    // 0x1814ba4d4: add rax, r11
    rax = v7216;

    // 0x1814ba4d7: mov r8, qword ptr [rbp - 0x10]
    r8 = v5952;

    // 0x1814ba4df: sub rsi, rdi
    rsi = v7224;

    // 0x1814ba4e2: add rax, rdi
    rax = v7232;

    // 0x1814ba4ef: add r10, rax
    r10 = t166;

    // 0x1814ba4f6: add r10, rsi
    r10 = v7264;

    // 0x1814ba4f9: mov r14, qword ptr [rbp - 0x120]
    r14 = v4460;

    // 0x1814ba500: mov rcx, r14
    rcx = v7284;

    // 0x1814ba503: mov r13, qword ptr [rbp - 0x40]
    r13 = v2792;

    // 0x1814ba507: sub rcx, r13
    rcx = t167;

    // 0x1814ba50a: sub rcx, r15
    rcx = v7290;

    // 0x1814ba511: add rcx, r15
    rcx = v6876;

    // 0x1814ba514: lea rax, [rcx + r13]
    rax = v7288;

    // 0x1814ba51f: mov r11, rdx
    r11 = v7126;

    // 0x1814ba522: add rcx, rax
    rcx = v7318;

    // 0x1814ba525: mov rdi, qword ptr [rbp - 0x140]
    rdi = v3493;

    // 0x1814ba52c: mov r8, qword ptr [rbp - 0xc8]
    r8 = v4243;

    // 0x1814ba533: sub r8, rdi
    r8 = v7344;

    // 0x1814ba536: mov rsi, r13
    rsi = v7288;

    // 0x1814ba539: mov rdx, qword ptr [rbp - 0x148]
    rdx = v3480;

    // 0x1814ba540: sbb rsi, rdx
    rsi = t168;

    // 0x1814ba543: mov eax, dword ptr [rbp - 0x48]
    rax = t169;

    // 0x1814ba546: and al, byte ptr [rbp - 2]
    rax = t170;

    // 0x1814ba549: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v3394;

    // 0x1814ba550: and al, bl
    rax = t171;

    // 0x1814ba555: mov r15, qword ptr [rbp - 0xf8]
    r15 = v5396;

    // 0x1814ba55f: mov r9, r12
    r9 = v7149;

    // 0x1814ba572: mov rax, r8
    rax = v7346;

    // 0x1814ba579: mov r8, rax
    r8 = v7427;

    // 0x1814ba57c: mov rbx, rax
    rbx = v7427;

    // 0x1814ba57f: mov rax, rdi
    rax = v7342;

    // 0x1814ba582: add r8, rdi
    r8 = v7342;

    // 0x1814ba585: mov rdi, rsi
    rdi = v7421;

    // 0x1814ba58b: mov r12, qword ptr [rbp - 0xb8]
    r12 = v4024;

    // 0x1814ba595: mov r15, r14
    r15 = v7284;

    // 0x1814ba598: sub r15, rax
    r15 = v7464;

    // 0x1814ba59b: mov rax, r13
    rax = v7288;

    // 0x1814ba59e: sbb rax, rdx
    rax = t172;

    // 0x1814ba5a3: mov r14, rbx
    r14 = v7433;

    // 0x1814ba5a9: sbb rdx, rsi
    rdx = v7484;

    // 0x1814ba5ac: sub r15, rbx
    r15 = v7466;

    // 0x1814ba5af: sbb rax, rsi
    rax = t173;

    // 0x1814ba5ba: add r8, r15
    r8 = v7529;

    // 0x1814ba5d1: mov r9, qword ptr [rbp - 0xe0]
    r9 = v6083;

    // 0x1814ba5db: sub r14, r15
    r14 = v7493;

    // 0x1814ba5de: sbb rdx, rax
    rdx = v7501;

    // 0x1814ba5e9: mov r15, r9
    r15 = v7569;

    // 0x1814ba5ec: add r14, r8
    r14 = v7533;

    // 0x1814ba5f2: mov rsi, qword ptr [rbp - 0x98]
    rsi = v2805;

    // 0x1814ba5f9: mov rax, qword ptr [rbp - 0xd8]
    rax = v6661;

    // 0x1814ba600: sub rsi, rax
    rsi = t174;

    // 0x1814ba60b: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v5996;

    // 0x1814ba612: sub rdi, rax
    rdi = t174;

    // 0x1814ba615: add rax, rsi
    rax = v7620;

    // 0x1814ba618: sub rdi, rsi
    rdi = v7636;

    // 0x1814ba61b: mov rsi, r11
    rsi = v7332;

    // 0x1814ba61e: or rsi, qword ptr [rbp - 0x10]
    rsi = v5952;

    // 0x1814ba626: add rdi, rax
    rdi = v7644;

    // 0x1814ba629: mov r9, rdi
    r9 = v7673;

    // 0x1814ba62c: mov rdi, qword ptr [rbp - 0x150]
    rdi = v3545;

    // 0x1814ba633: sub rdi, r13
    rdi = t175;

    // 0x1814ba636: mov r8, qword ptr [rbp - 0x158]
    r8 = v3532;

    // 0x1814ba63d: sbb r8, 0
    r8 = t176;

    // 0x1814ba647: mov rbx, qword ptr [rbp - 0x80]
    rbx = v6539;

    // 0x1814ba657: mov r12, rbx
    r12 = v7723;

    // 0x1814ba65a: mov rax, qword ptr [rbp - 0x100]
    rax = v5618;

    // 0x1814ba661: or rax, qword ptr [rbp - 0x110]
    rax = t177;

    // 0x1814ba668: or rax, qword ptr [rbp - 0x108]
    rax = t178;

    // 0x1814ba66f: mov rax, qword ptr [rbp - 0x130]
    rax = v2673;

    // 0x1814ba676: mov rbx, qword ptr [rbp - 0x28]
    rbx = v6376;

    // 0x1814ba67d: mov rbx, qword ptr [rbp - 0x88]
    rbx = v6928;

    // 0x1814ba688: mov rbx, qword ptr [rbp - 0x90]
    rbx = v7128;

    // 0x1814ba69a: mov r10, qword ptr [rbp - 0x68]
    r10 = v6641;

    // 0x1814ba6c1: mov r10, rax
    r10 = v7748;

    // 0x1814ba6c4: setne al
    rax = t179;

    // 0x1814ba6c9: or cl, al
    rcx = t180;

    // 0x1814ba6cb: movzx eax, cl
    rax = t181;

    // 0x1814ba6ce: and eax, r12d
    rax = t182;

    // 0x1814ba6d1: or eax, r15d
    rax = t182;

    // 0x1814ba6d4: mov rcx, r8
    rcx = v7695;

    // 0x1814ba6d7: imul rcx, rax
    rcx = t183;

    // 0x1814ba6db: mov rdx, rdi
    rdx = v7685;

    // 0x1814ba6de: imul rdx, rax
    rdx = t184;

    // 0x1814ba6e2: add rdx, r13
    rdx = t185;

    // 0x1814ba6e5: adc rcx, 0
    rcx = t186;

    // 0x1814ba6f7: mov rdx, qword ptr [rbp - 0x128]
    rdx = v4743;

    // 0x1814ba6fe: mov rcx, qword ptr [rbp - 0x118]
    rcx = v5133;

    // 0x1814ba715: mov rdi, qword ptr [rbp - 0x30]
    rdi = v5058;

    // 0x1814ba71d: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v6264;

    // 0x1814ba727: sub rcx, rax
    rcx = v7969;

    // 0x1814ba72a: mov rsi, rcx
    rsi = v7977;

    // 0x1814ba741: add rdx, rax
    rdx = v7997;

    // 0x1814ba755: add rax, rcx
    rax = v8015;

    // 0x1814ba778: add rax, rcx
    rax = v8052;

    // 0x1814ba77b: imul rax, qword ptr [rbp - 0x20]
    rax = v8054;

    // 0x1814ba794: sub rcx, rdx
    rcx = v8066;

    // 0x1814ba7a9: sub rcx, rsi
    rcx = v8088;

    // 0x1814ba7be: sub rcx, rdi
    rcx = v8110;

    // 0x1814ba7d3: sub rcx, r8
    rcx = v8132;

    // 0x1814ba7ee: add rax, rdx
    rax = v8176;

    // 0x1814ba7f1: add rax, rsi
    rax = v8184;

    // 0x1814ba7f4: add rax, rdi
    rax = v8192;

    // 0x1814ba7f7: add rax, r8
    rax = v8200;

    // 0x1814ba7fa: add rax, r9
    rax = v8208;

    // 0x1814ba80e: mov r12, r10
    r12 = v7857;

    // 0x1814ba818: pop rbp
    rbp = v2057;

    // 0x180398042: mov rsp, r12
    rsp = v8242;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7763;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7776;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7276;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v7800;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7334;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7681;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = t187;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185a9d: mov rsi, rdx
    rsi = v8286;

    // 0x180185aa0: mov rbx, rcx
    rbx = v8284;

    // 0x180185aad: mov rdx, rcx
    rdx = v8284;

    // 0x180185ab0: imul rdx, rax
    rdx = t188;

    // 0x180185ab4: mov r15, rdx
    r15 = v8437;

    // 0x180185ab7: shr r15, 0x20
    r15 = t189;

    // 0x180185abb: mov rcx, rdx
    rcx = v8437;

    // 0x180185abe: shr rcx, 0x3c
    rcx = t190;

    // 0x180185ac2: shr r15, cl
    r15 = t191;

    // 0x180185ac5: xor r15, rdx
    r15 = t192;

    // 0x180185ac8: imul r15, rax
    r15 = t193;

    // 0x180185acc: xor r15, rbx
    r15 = t194;

    // 0x180185ad9: imul rax, r15
    rax = t195;

    // 0x180185ae4: neg rax
    rax = t196;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185af5: imul rax, r15
    rax = t197;

    // 0x180185b00: neg rax
    rax = t198;

    // 0x180185b03: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185b11: imul rax, r15
    rax = t199;

    // 0x180185b1c: neg rax
    rax = t200;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b2d: imul rax, r15
    rax = t201;

    // 0x180185b38: neg rax
    rax = t202;

    // 0x180185b3b: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180185b49: imul rax, r15
    rax = t203;

    // 0x180185b57: xor r8, rbx
    r8 = t204;

    // 0x180185b5a: xor r8, rax
    r8 = t205;

    // 0x180185b67: imul rax, r15
    rax = t206;

    // 0x180185b72: sub r9, rax
    r9 = t207;

    // 0x180185b75: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t208;
    *(uint8_t*)0x7fff001fee4e = t209;
    *(uint8_t*)0x7fff001fee4d = t210;
    *(uint8_t*)0x7fff001fee4c = t211;
    *(uint8_t*)0x7fff001fee4b = t212;
    *(uint8_t*)0x7fff001fee4a = t213;
    *(uint8_t*)0x7fff001fee49 = t214;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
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

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee70 = 0x0;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t215;
    *(uint8_t*)0x7fff001fee7e = t216;
    *(uint8_t*)0x7fff001fee7d = t217;
    *(uint8_t*)0x7fff001fee7c = t218;
    *(uint8_t*)0x7fff001fee7b = t219;
    *(uint8_t*)0x7fff001fee7a = t220;
    *(uint8_t*)0x7fff001fee79 = t221;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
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

    // 0x180390247: push rax
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t222;
    *(uint8_t*)0x7fff001fee26 = t223;
    *(uint8_t*)0x7fff001fee25 = t224;
    *(uint8_t*)0x7fff001fee24 = t225;
    *(uint8_t*)0x7fff001fee23 = t226;
    *(uint8_t*)0x7fff001fee22 = t227;
    *(uint8_t*)0x7fff001fee21 = t228;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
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

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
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

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t229;
    *(uint8_t*)0x7fff001feebe = t230;
    *(uint8_t*)0x7fff001feebd = t231;
    *(uint8_t*)0x7fff001feebc = t232;
    *(uint8_t*)0x7fff001feebb = t233;
    *(uint8_t*)0x7fff001feeba = t234;
    *(uint8_t*)0x7fff001feeb9 = t235;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t236;
    *(uint8_t*)0x7fff001feec6 = t237;
    *(uint8_t*)0x7fff001feec5 = t238;
    *(uint8_t*)0x7fff001feec4 = t239;
    *(uint8_t*)0x7fff001feec3 = t240;
    *(uint8_t*)0x7fff001feec2 = t241;
    *(uint8_t*)0x7fff001feec1 = t242;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed8 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t243;
    *(uint8_t*)0x7fff001feee6 = t244;
    *(uint8_t*)0x7fff001feee5 = t245;
    *(uint8_t*)0x7fff001feee4 = t246;
    *(uint8_t*)0x7fff001feee3 = t247;
    *(uint8_t*)0x7fff001feee2 = t248;
    *(uint8_t*)0x7fff001feee1 = t249;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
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

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t250;
    *(uint8_t*)0x7fff001feefe = t251;
    *(uint8_t*)0x7fff001feefd = t252;
    *(uint8_t*)0x7fff001feefc = t253;
    *(uint8_t*)0x7fff001feefb = t254;
    *(uint8_t*)0x7fff001feefa = t255;
    *(uint8_t*)0x7fff001feef9 = t256;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t257;
    *(uint8_t*)0x7fff001fef0e = t258;
    *(uint8_t*)0x7fff001fef0d = t259;
    *(uint8_t*)0x7fff001fef0c = t260;
    *(uint8_t*)0x7fff001fef0b = t261;
    *(uint8_t*)0x7fff001fef0a = t262;
    *(uint8_t*)0x7fff001fef09 = t263;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef18 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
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

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t264;
    *(uint8_t*)0x7fff001fef36 = t265;
    *(uint8_t*)0x7fff001fef35 = t266;
    *(uint8_t*)0x7fff001fef34 = t267;
    *(uint8_t*)0x7fff001fef33 = t268;
    *(uint8_t*)0x7fff001fef32 = t269;
    *(uint8_t*)0x7fff001fef31 = t270;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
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

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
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

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t271;
    *(uint8_t*)0x7fff001fef66 = t272;
    *(uint8_t*)0x7fff001fef65 = t273;
    *(uint8_t*)0x7fff001fef64 = t274;
    *(uint8_t*)0x7fff001fef63 = t275;
    *(uint8_t*)0x7fff001fef62 = t276;
    *(uint8_t*)0x7fff001fef61 = t277;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef70 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t278;
    *(uint8_t*)0x7fff001fef7e = t279;
    *(uint8_t*)0x7fff001fef7d = t280;
    *(uint8_t*)0x7fff001fef7c = t281;
    *(uint8_t*)0x7fff001fef7b = t282;
    *(uint8_t*)0x7fff001fef7a = t283;
    *(uint8_t*)0x7fff001fef79 = t284;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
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

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t285;
    *(uint8_t*)0x7fff001fefbe = t286;
    *(uint8_t*)0x7fff001fefbd = t287;
    *(uint8_t*)0x7fff001fefbc = t288;
    *(uint8_t*)0x7fff001fefbb = t289;
    *(uint8_t*)0x7fff001fefba = t290;
    *(uint8_t*)0x7fff001fefb9 = t291;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803da030: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181580f61: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181580f72: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1814b9696: push rbp
    *(uint8_t*)0x7fff001fee37 = t285;
    *(uint8_t*)0x7fff001fee36 = t286;
    *(uint8_t*)0x7fff001fee35 = t287;
    *(uint8_t*)0x7fff001fee34 = t288;
    *(uint8_t*)0x7fff001fee33 = t289;
    *(uint8_t*)0x7fff001fee32 = t290;
    *(uint8_t*)0x7fff001fee31 = t291;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1814b96a9: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t292;
    *(uint8_t*)0x7fff001fedf6 = t293;
    *(uint8_t*)0x7fff001fedf5 = t294;
    *(uint8_t*)0x7fff001fedf4 = t295;
    *(uint8_t*)0x7fff001fedf3 = t296;
    *(uint8_t*)0x7fff001fedf2 = t297;
    *(uint8_t*)0x7fff001fedf1 = t298;
    *(uint64_t*)0x7fff001fedf0 = v2792;

    // 0x1814b96d6: cmp r15, rax
    *(bytes<0>*)<sym> = 0x45497dd21681019;

    // 0x1814b96dc: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v2835;

    // 0x1814b96ef: cmp r15, rax
    *(bytes<0>*)<sym> = 0x45497dd2168101a;

    // 0x1814b96ff: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t299;
    *(uint8_t*)0x7fff001fee16 = t300;
    *(uint8_t*)0x7fff001fee15 = t301;
    *(uint8_t*)0x7fff001fee14 = t302;
    *(uint8_t*)0x7fff001fee13 = t303;
    *(uint8_t*)0x7fff001fee12 = t304;
    *(uint8_t*)0x7fff001fee11 = t305;
    *(uint64_t*)0x7fff001fee10 = v2869;

    // 0x1814b97cf: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v2996;

    // 0x1814b97f5: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v2805;

    // 0x1814b982b: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x1ef8009e811d71a;

    // 0x1814b983b: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3262;

    // 0x1814b987f: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x1;
    *(uint8_t*)0x7fff001fecd3 = 0x7f;
    *(uint8_t*)0x7fff001fecd2 = 0xff;
    *(uint8_t*)0x7fff001fecd1 = 0xb6;
    *(uint64_t*)0x7fff001fecd0 = v3326;

    // 0x1814b9899: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xe6abf734f67cb44b;

    // 0x1814b989f: mov dword ptr [rbp - 0xac], edx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint32_t*)0x7fff001fed84 = 0x1;

    // 0x1814b98b1: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xe6abf734f67cb44c;

    // 0x1814b98c4: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x92;
    *(uint8_t*)0x7fff001fed66 = 0x8f;
    *(uint8_t*)0x7fff001fed65 = 0x2;
    *(uint8_t*)0x7fff001fed64 = 0xd1;
    *(uint8_t*)0x7fff001fed63 = 0xcd;
    *(uint8_t*)0x7fff001fed62 = 0x9b;
    *(uint8_t*)0x7fff001fed61 = 0xa7;
    *(uint64_t*)0x7fff001fed60 = v3398;

    // 0x1814b98d0: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t306;
    *(uint8_t*)0x7fff001fedbe = t307;
    *(uint8_t*)0x7fff001fedbd = t308;
    *(uint8_t*)0x7fff001fedbc = t309;
    *(uint8_t*)0x7fff001fedbb = t310;
    *(uint8_t*)0x7fff001fedba = t311;
    *(uint8_t*)0x7fff001fedb9 = t312;
    *(uint64_t*)0x7fff001fedb8 = v3411;

    // 0x1814b98d9: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t313;
    *(uint8_t*)0x7fff001feda6 = t314;
    *(uint8_t*)0x7fff001feda5 = t315;
    *(uint8_t*)0x7fff001feda4 = t316;
    *(uint8_t*)0x7fff001feda3 = t317;
    *(uint8_t*)0x7fff001feda2 = t318;
    *(uint8_t*)0x7fff001feda1 = t319;
    *(uint64_t*)0x7fff001feda0 = v3424;

    // 0x1814b98e8: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t320;
    *(uint8_t*)0x7fff001fedae = t321;
    *(uint8_t*)0x7fff001fedad = t322;
    *(uint8_t*)0x7fff001fedac = t323;
    *(uint8_t*)0x7fff001fedab = t324;
    *(uint8_t*)0x7fff001fedaa = t325;
    *(uint8_t*)0x7fff001feda9 = t326;
    *(uint64_t*)0x7fff001feda8 = v3437;

    // 0x1814b9907: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v3454;

    // 0x1814b9913: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t327;
    *(uint8_t*)0x7fff001fecfe = t328;
    *(uint8_t*)0x7fff001fecfd = t329;
    *(uint8_t*)0x7fff001fecfc = t330;
    *(uint8_t*)0x7fff001fecfb = t331;
    *(uint8_t*)0x7fff001fecfa = t332;
    *(uint8_t*)0x7fff001fecf9 = t333;
    *(uint64_t*)0x7fff001fecf8 = v3467;

    // 0x1814b9922: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3480;

    // 0x1814b9931: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3493;

    // 0x1814b9940: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3506;

    // 0x1814b994c: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3519;

    // 0x1814b9958: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3532;

    // 0x1814b9967: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3545;

    // 0x1814b9978: mov qword ptr [r10 + rdi], r14
    *(uint64_t*)0x7fff001fecc0 = v2805;

    // 0x1814b99b4: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t334;
    *(uint8_t*)0x7fff001fedb6 = t335;
    *(uint8_t*)0x7fff001fedb5 = t336;
    *(uint8_t*)0x7fff001fedb4 = t337;
    *(uint8_t*)0x7fff001fedb3 = t338;
    *(uint8_t*)0x7fff001fedb2 = t339;
    *(uint8_t*)0x7fff001fedb1 = t340;
    *(uint64_t*)0x7fff001fedb0 = v3450;

    // 0x1814b99d9: mov qword ptr [rax + rbx], rdi
    *(uint8_t*)0x47 = t341;
    *(uint8_t*)0x46 = t342;
    *(uint8_t*)0x45 = t343;
    *(uint8_t*)0x44 = t344;
    *(uint8_t*)0x43 = t345;
    *(uint8_t*)0x42 = t346;
    *(uint8_t*)0x41 = t347;
    *(uint64_t*)0x40 = v3673;

    // 0x1814b9a11: mov dword ptr [rdi + rax], r15d
    *(uint32_t*)0x7fff001fecc0 = 0x400;

    // 0x1814b9a70: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v3345;

    // 0x1814b9ad5: cmp r13, rbx
    *(bytes<0>*)<sym> = 0xc4f5cf28c0007821;

    // 0x1814b9adb: mov dword ptr [rbp - 0xa8], ecx
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint8_t*)0x7fff001fed88 = 0x1;
    *(uint32_t*)0x7fff001fed88 = 0x1;

    // 0x1814b9aed: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = 0x73;
    *(uint8_t*)0x7fff001fedfe = 0x1f;
    *(uint8_t*)0x7fff001fedfd = 0x18;
    *(uint8_t*)0x7fff001fedfc = 0xbc;
    *(uint8_t*)0x7fff001fedfb = 0x73;
    *(uint8_t*)0x7fff001fedfa = 0xb6;
    *(uint8_t*)0x7fff001fedf9 = 0x84;
    *(uint64_t*)0x7fff001fedf8 = v3300;

    // 0x1814b9af1: cmp r13, rbx
    *(bytes<0>*)<sym> = 0xc4f5cf28c0007822;

    // 0x1814b9b2e: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t348;
    *(uint8_t*)0x7fff001fede6 = t349;
    *(uint8_t*)0x7fff001fede5 = t350;
    *(uint8_t*)0x7fff001fede4 = t351;
    *(uint8_t*)0x7fff001fede3 = t352;
    *(uint8_t*)0x7fff001fede2 = t353;
    *(uint8_t*)0x7fff001fede1 = t354;
    *(uint64_t*)0x7fff001fede0 = v4105;

    // 0x1814b9b32: lea r8d, [r14 + 0x10]
    *(bytes<0>*)<sym> = t355;

    // 0x1814b9b39: and eax, 0x1fffffff
    *(bytes<0>*)<sym> = t356;

    // 0x1814b9b4a: cmp eax, 0x10
    *(bytes<0>*)<sym> = t357;

    // 0x1814b9b50: add r10d, ebx
    *(bytes<0>*)<sym> = t358;

    // 0x1814b9b64: test r10d, 0x1fffffff
    *(bytes<0>*)<sym> = t359;

    // 0x1814b9b82: movzx eax, bl
    *(bytes<0>*)<sym> = t360;
    *(bytes<0>*)<sym> = t361;

    // 0x1814b9b8c: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = t362;
    *(uint8_t*)0x7fff001fed6e = t363;
    *(uint8_t*)0x7fff001fed6d = t364;
    *(uint8_t*)0x7fff001fed6c = t365;
    *(uint8_t*)0x7fff001fed6b = t366;
    *(uint8_t*)0x7fff001fed6a = t367;
    *(uint8_t*)0x7fff001fed69 = t368;
    *(uint64_t*)0x7fff001fed68 = v4243;

    // 0x1814b9ba4: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3394;

    // 0x1814b9bb9: mov qword ptr [rbp - 0x130], r12
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xee;
    *(uint64_t*)0x7fff001fed00 = v2673;

    // 0x1814b9bcb: mov r10d, ecx
    *(bytes<0>*)<sym> = t369;

    // 0x1814b9bce: and r10d, ebx
    *(bytes<0>*)<sym> = t370;

    // 0x1814b9bd1: and r8d, ebx
    *(bytes<0>*)<sym> = t371;

    // 0x1814b9bde: mov ecx, eax
    *(bytes<0>*)<sym> = t372;

    // 0x1814b9be0: and ecx, ebx
    *(bytes<0>*)<sym> = t373;

    // 0x1814b9be2: cmp r8d, r10d
    *(bytes<0>*)<sym> = t374;

    // 0x1814b9be5: adc eax, 0
    *(bytes<0>*)<sym> = t375;

    // 0x1814b9be8: and ebx, eax
    *(bytes<0>*)<sym> = t376;

    // 0x1814b9bf8: cmp ebx, ecx
    *(bytes<0>*)<sym> = t377;

    // 0x1814b9c0b: movzx eax, ax
    *(bytes<0>*)<sym> = t378;
    *(bytes<0>*)<sym> = t379;

    // 0x1814b9c15: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t380;
    *(uint8_t*)0x7fff001fed16 = t381;
    *(uint8_t*)0x7fff001fed15 = t382;
    *(uint8_t*)0x7fff001fed14 = t383;
    *(uint8_t*)0x7fff001fed13 = t384;
    *(uint8_t*)0x7fff001fed12 = t385;
    *(uint8_t*)0x7fff001fed11 = t386;
    *(uint64_t*)0x7fff001fed10 = v4460;

    // 0x1814b9c40: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4024;

    // 0x1814b9cb8: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t387;
    *(uint8_t*)0x7fff001fee1e = t388;
    *(uint8_t*)0x7fff001fee1d = t389;
    *(uint8_t*)0x7fff001fee1c = t390;
    *(uint8_t*)0x7fff001fee1b = t391;
    *(uint8_t*)0x7fff001fee1a = t392;
    *(uint8_t*)0x7fff001fee19 = t393;
    *(uint64_t*)0x7fff001fee18 = v4648;

    // 0x1814b9cfc: mov qword ptr [rbp - 0x128], r12
    *(uint8_t*)0x7fff001fed0f = 0x39;
    *(uint8_t*)0x7fff001fed0e = 0x2d;
    *(uint8_t*)0x7fff001fed0d = 0x3a;
    *(uint8_t*)0x7fff001fed0c = 0x97;
    *(uint8_t*)0x7fff001fed0b = 0x9;
    *(uint8_t*)0x7fff001fed0a = 0xa3;
    *(uint8_t*)0x7fff001fed09 = 0x9c;
    *(uint64_t*)0x7fff001fed08 = v4743;

    // 0x1814b9db4: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4949;

    // 0x1814b9dff: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x4f48e9cf837bf269;

    // 0x1814b9e13: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5058;

    // 0x1814b9e49: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0x66;
    *(uint8_t*)0x7fff001fed1e = 0x63;
    *(uint8_t*)0x7fff001fed1d = 0x3f;
    *(uint8_t*)0x7fff001fed1c = 0x8f;
    *(uint8_t*)0x7fff001fed1b = 0xb0;
    *(uint8_t*)0x7fff001fed1a = 0x43;
    *(uint8_t*)0x7fff001fed19 = 0xa5;
    *(uint64_t*)0x7fff001fed18 = v5133;

    // 0x1814b9e9f: mov ecx, edx
    *(bytes<0>*)<sym> = t394;

    // 0x1814b9ece: mov ecx, edx
    *(bytes<0>*)<sym> = t395;

    // 0x1814b9ef7: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5345;

    // 0x1814b9f11: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t396;
    *(uint8_t*)0x7fff001fed26 = t397;
    *(uint8_t*)0x7fff001fed25 = t398;
    *(uint8_t*)0x7fff001fed24 = t399;
    *(uint8_t*)0x7fff001fed23 = t400;
    *(uint8_t*)0x7fff001fed22 = t401;
    *(uint8_t*)0x7fff001fed21 = t402;
    *(uint64_t*)0x7fff001fed20 = v5378;

    // 0x1814b9f1e: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5396;

    // 0x1814b9f48: mov ecx, edx
    *(bytes<0>*)<sym> = t403;

    // 0x1814b9f6e: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t404;
    *(uint8_t*)0x7fff001fed2e = t405;
    *(uint8_t*)0x7fff001fed2d = t406;
    *(uint8_t*)0x7fff001fed2c = t407;
    *(uint8_t*)0x7fff001fed2b = t408;
    *(uint8_t*)0x7fff001fed2a = t409;
    *(uint8_t*)0x7fff001fed29 = t410;
    *(uint64_t*)0x7fff001fed28 = v5480;

    // 0x1814b9f7c: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = t411;
    *(uint8_t*)0x7fff001fee2e = t411;

    // 0x1814b9fa2: mov ecx, edx
    *(bytes<0>*)<sym> = t412;

    // 0x1814b9fb5: movdqu xmmword ptr [rcx + rdx], xmm1
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint8_t*)0x7fff001fecc8 = 0x0;
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint128_t*)0x7fff001fecc0 = 0x0;

    // 0x1814b9fc1: mov r8d, edi
    *(bytes<0>*)<sym> = t413;

    // 0x1814b9fdc: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t414;
    *(uint8_t*)0x7fff001fed36 = t415;
    *(uint8_t*)0x7fff001fed35 = t416;
    *(uint8_t*)0x7fff001fed34 = t417;
    *(uint8_t*)0x7fff001fed33 = t418;
    *(uint8_t*)0x7fff001fed32 = t419;
    *(uint8_t*)0x7fff001fed31 = t420;
    *(uint64_t*)0x7fff001fed30 = v5618;

    // 0x1814b9fe6: mov dword ptr [rbp - 0x48], edx
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint32_t*)0x7fff001fede8 = t421;

    // 0x1814ba009: mov ecx, edx
    *(bytes<0>*)<sym> = t422;

    // 0x1814ba01b: mov qword ptr [rbp - 0x68], r13
    *(uint64_t*)0x7fff001fedc8 = v5183;

    // 0x1814ba025: mov qword ptr [rbp - 0x70], r14
    *(uint64_t*)0x7fff001fedc0 = v5358;

    // 0x1814ba0c1: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5899;

    // 0x1814ba0ed: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5952;

    // 0x1814ba102: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xff1cefedb9c4e65d;

    // 0x1814ba109: mov byte ptr [rbp - 1], r12b
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1814ba163: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x7e59a11f0b35263f;

    // 0x1814ba16a: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v6083;

    // 0x1814ba17e: mov qword ptr [rbp - 0xe8], rbx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5996;

    // 0x1814ba1bc: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x9f01e8f8df1801bb;

    // 0x1814ba1c5: mov dword ptr [rbp - 0xa4], edx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint32_t*)0x7fff001fed8c = 0x0;

    // 0x1814ba1fa: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0xef;
    *(uint8_t*)0x7fff001fed46 = 0x8f;
    *(uint8_t*)0x7fff001fed45 = 0xbf;
    *(uint8_t*)0x7fff001fed44 = 0x77;
    *(uint8_t*)0x7fff001fed43 = 0x25;
    *(uint8_t*)0x7fff001fed42 = 0xd6;
    *(uint8_t*)0x7fff001fed41 = 0xb;
    *(uint64_t*)0x7fff001fed40 = v6264;

    // 0x1814ba23d: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6354;

    // 0x1814ba248: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x5d;
    *(uint8_t*)0x7fff001fee0e = 0x2;
    *(uint8_t*)0x7fff001fee0d = 0x1;
    *(uint8_t*)0x7fff001fee0c = 0x17;
    *(uint8_t*)0x7fff001fee0b = 0x1f;
    *(uint8_t*)0x7fff001fee0a = 0x12;
    *(uint8_t*)0x7fff001fee09 = 0xb3;
    *(uint64_t*)0x7fff001fee08 = v6376;

    // 0x1814ba25d: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x7d;
    *(uint8_t*)0x7fff001fedc6 = 0x4a;
    *(uint8_t*)0x7fff001fedc5 = 0x30;
    *(uint8_t*)0x7fff001fedc4 = 0xc0;
    *(uint8_t*)0x7fff001fedc3 = 0xa3;
    *(uint8_t*)0x7fff001fedc2 = 0xb1;
    *(uint8_t*)0x7fff001fedc1 = 0xd9;
    *(uint64_t*)0x7fff001fedc0 = v6399;

    // 0x1814ba275: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t423;
    *(uint8_t*)0x7fff001fedbe = t424;
    *(uint8_t*)0x7fff001fedbd = t425;
    *(uint8_t*)0x7fff001fedbc = t426;
    *(uint8_t*)0x7fff001fedbb = t427;
    *(uint8_t*)0x7fff001fedba = t428;
    *(uint8_t*)0x7fff001fedb9 = t429;
    *(uint64_t*)0x7fff001fedb8 = v6429;

    // 0x1814ba2e0: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6539;

    // 0x1814ba2f8: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6575;

    // 0x1814ba326: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t430;
    *(uint8_t*)0x7fff001fedce = t431;
    *(uint8_t*)0x7fff001fedcd = t432;
    *(uint8_t*)0x7fff001fedcc = t433;
    *(uint8_t*)0x7fff001fedcb = t434;
    *(uint8_t*)0x7fff001fedca = t435;
    *(uint8_t*)0x7fff001fedc9 = t436;
    *(uint64_t*)0x7fff001fedc8 = v6641;

    // 0x1814ba32a: shr edi, cl
    *(bytes<0>*)<sym> = t437;

    // 0x1814ba32c: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t438;
    *(uint8_t*)0x7fff001fed5e = t439;
    *(uint8_t*)0x7fff001fed5d = t440;
    *(uint8_t*)0x7fff001fed5c = t441;
    *(uint8_t*)0x7fff001fed5b = t442;
    *(uint8_t*)0x7fff001fed5a = t443;
    *(uint8_t*)0x7fff001fed59 = t444;
    *(uint64_t*)0x7fff001fed58 = v6661;

    // 0x1814ba33b: imul eax, edx
    *(bytes<0>*)<sym> = t445;

    // 0x1814ba34d: and eax, ecx
    *(bytes<0>*)<sym> = t446;

    // 0x1814ba407: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t447;
    *(uint8_t*)0x7fff001fedae = t448;
    *(uint8_t*)0x7fff001fedad = t449;
    *(uint8_t*)0x7fff001fedac = t450;
    *(uint8_t*)0x7fff001fedab = t451;
    *(uint8_t*)0x7fff001fedaa = t452;
    *(uint8_t*)0x7fff001feda9 = t453;
    *(uint64_t*)0x7fff001feda8 = v6928;

    // 0x1814ba497: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t454;
    *(uint8_t*)0x7fff001feda6 = t455;
    *(uint8_t*)0x7fff001feda5 = t456;
    *(uint8_t*)0x7fff001feda4 = t457;
    *(uint8_t*)0x7fff001feda3 = t458;
    *(uint8_t*)0x7fff001feda2 = t459;
    *(uint8_t*)0x7fff001feda1 = t460;
    *(uint64_t*)0x7fff001feda0 = v7128;

    // 0x1814ba543: mov eax, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t421;

    // 0x1814ba67a: mov qword ptr [rax], rbx
    *(uint8_t*)0x7fff001fee47 = 0x5d;
    *(uint8_t*)0x7fff001fee46 = 0x2;
    *(uint8_t*)0x7fff001fee45 = 0x1;
    *(uint8_t*)0x7fff001fee44 = 0x17;
    *(uint8_t*)0x7fff001fee43 = 0x1f;
    *(uint8_t*)0x7fff001fee42 = 0x12;
    *(uint8_t*)0x7fff001fee41 = 0xb3;
    *(uint64_t*)0x7fff001fee40 = v7750;

    // 0x1814ba684: mov qword ptr [rax + 0x38], rbx
    *(uint8_t*)0x7fff001fee7f = t461;
    *(uint8_t*)0x7fff001fee7e = t462;
    *(uint8_t*)0x7fff001fee7d = t463;
    *(uint8_t*)0x7fff001fee7c = t464;
    *(uint8_t*)0x7fff001fee7b = t465;
    *(uint8_t*)0x7fff001fee7a = t466;
    *(uint8_t*)0x7fff001fee79 = t467;
    *(uint64_t*)0x7fff001fee78 = v7763;

    // 0x1814ba68f: mov qword ptr [rax + 0x78], rbx
    *(uint8_t*)0x7fff001feebf = t468;
    *(uint8_t*)0x7fff001feebe = t469;
    *(uint8_t*)0x7fff001feebd = t470;
    *(uint8_t*)0x7fff001feebc = t471;
    *(uint8_t*)0x7fff001feebb = t472;
    *(uint8_t*)0x7fff001feeba = t473;
    *(uint8_t*)0x7fff001feeb9 = t474;
    *(uint64_t*)0x7fff001feeb8 = v7776;

    // 0x1814ba693: mov qword ptr [rax + 0x80], r10
    *(uint8_t*)0x7fff001feec7 = t475;
    *(uint8_t*)0x7fff001feec6 = t476;
    *(uint8_t*)0x7fff001feec5 = t477;
    *(uint8_t*)0x7fff001feec4 = t478;
    *(uint8_t*)0x7fff001feec3 = t479;
    *(uint8_t*)0x7fff001feec2 = t480;
    *(uint8_t*)0x7fff001feec1 = t481;
    *(uint64_t*)0x7fff001feec0 = v7276;

    // 0x1814ba69e: mov qword ptr [rax + 0xa0], r10
    *(uint8_t*)0x7fff001feee7 = t482;
    *(uint8_t*)0x7fff001feee6 = t483;
    *(uint8_t*)0x7fff001feee5 = t484;
    *(uint8_t*)0x7fff001feee4 = t485;
    *(uint8_t*)0x7fff001feee3 = t486;
    *(uint8_t*)0x7fff001feee2 = t487;
    *(uint8_t*)0x7fff001feee1 = t488;
    *(uint64_t*)0x7fff001feee0 = v7800;

    // 0x1814ba6a5: mov qword ptr [rax + 0xb8], rcx
    *(uint8_t*)0x7fff001feeff = t489;
    *(uint8_t*)0x7fff001feefe = t490;
    *(uint8_t*)0x7fff001feefd = t491;
    *(uint8_t*)0x7fff001feefc = t492;
    *(uint8_t*)0x7fff001feefb = t493;
    *(uint8_t*)0x7fff001feefa = t494;
    *(uint8_t*)0x7fff001feef9 = t495;
    *(uint64_t*)0x7fff001feef8 = v7334;

    // 0x1814ba6ac: mov qword ptr [rax + 0x148], rdx
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v7610;

    // 0x1814ba6b3: mov qword ptr [rax + 0x140], r14
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v7602;

    // 0x1814ba6ba: mov qword ptr [rax + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t496;
    *(uint8_t*)0x7fff001fefb6 = t497;
    *(uint8_t*)0x7fff001fefb5 = t498;
    *(uint8_t*)0x7fff001fefb4 = t499;
    *(uint8_t*)0x7fff001fefb3 = t442;
    *(uint8_t*)0x7fff001fefb2 = t443;
    *(uint8_t*)0x7fff001fefb1 = t444;
    *(uint64_t*)0x7fff001fefb0 = v7681;

    // 0x1814ba6cb: movzx eax, cl
    *(bytes<0>*)<sym> = t500;
    *(bytes<0>*)<sym> = t501;

    // 0x1814ba6ce: and eax, r12d
    *(bytes<0>*)<sym> = t502;

    // 0x1814ba6e9: mov qword ptr [r10 + 0x188], rcx
    *(uint8_t*)0x7fff001fefcf = t503;
    *(uint8_t*)0x7fff001fefce = t504;
    *(uint8_t*)0x7fff001fefcd = t505;
    *(uint8_t*)0x7fff001fefcc = t506;
    *(uint8_t*)0x7fff001fefcb = t507;
    *(uint8_t*)0x7fff001fefca = t508;
    *(uint8_t*)0x7fff001fefc9 = t509;
    *(uint64_t*)0x7fff001fefc8 = v7909;

    // 0x1814ba6f0: mov qword ptr [r10 + 0x180], rdx
    *(uint8_t*)0x7fff001fefc7 = t510;
    *(uint8_t*)0x7fff001fefc6 = t511;
    *(uint8_t*)0x7fff001fefc5 = t512;
    *(uint8_t*)0x7fff001fefc4 = t513;
    *(uint8_t*)0x7fff001fefc3 = t514;
    *(uint8_t*)0x7fff001fefc2 = t515;
    *(uint8_t*)0x7fff001fefc1 = t516;
    *(uint64_t*)0x7fff001fefc0 = v7901;

    // 0x1814ba758: mov qword ptr [r10 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v8027;

    // 0x180398045: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x80;
    *(uint64_t*)0x7fff001fee38 = 0x18039804a;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    *(bytes<0>*)<sym> = t517;

    // 0x180398052: call 0x180185a90
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x80;
    *(uint64_t*)0x7fff001feff8 = 0x180398057;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001feff7 = t518;
    *(uint8_t*)0x7fff001feff6 = t519;
    *(uint8_t*)0x7fff001feff5 = t520;
    *(uint8_t*)0x7fff001feff4 = t521;
    *(uint8_t*)0x7fff001feff3 = t522;
    *(uint8_t*)0x7fff001feff2 = t523;
    *(uint8_t*)0x7fff001feff1 = t524;
    *(uint64_t*)0x7fff001feff0 = v8292;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fefef = t525;
    *(uint8_t*)0x7fff001fefee = t526;
    *(uint8_t*)0x7fff001fefed = t527;
    *(uint8_t*)0x7fff001fefec = t528;
    *(uint8_t*)0x7fff001fefeb = t529;
    *(uint8_t*)0x7fff001fefea = t530;
    *(uint8_t*)0x7fff001fefe9 = t531;
    *(uint64_t*)0x7fff001fefe8 = v8296;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v8306;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fefdf = t532;
    *(uint8_t*)0x7fff001fefde = t533;
    *(uint8_t*)0x7fff001fefdd = t534;
    *(uint8_t*)0x7fff001fefdc = t535;
    *(uint8_t*)0x7fff001fefdb = t536;
    *(uint8_t*)0x7fff001fefda = t537;
    *(uint8_t*)0x7fff001fefd9 = t538;
    *(uint64_t*)0x7fff001fefd8 = v8312;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fefd7 = t539;
    *(uint8_t*)0x7fff001fefd6 = t540;
    *(uint8_t*)0x7fff001fefd5 = t541;
    *(uint8_t*)0x7fff001fefd4 = t542;
    *(uint8_t*)0x7fff001fefd3 = t543;
    *(uint8_t*)0x7fff001fefd2 = t544;
    *(uint8_t*)0x7fff001fefd1 = t545;
    *(uint64_t*)0x7fff001fefd0 = v8270;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fefcf = t546;
    *(uint8_t*)0x7fff001fefce = t547;
    *(uint8_t*)0x7fff001fefcd = t548;
    *(uint8_t*)0x7fff001fefcc = t549;
    *(uint8_t*)0x7fff001fefcb = t550;
    *(uint8_t*)0x7fff001fefca = t551;
    *(uint8_t*)0x7fff001fefc9 = t552;
    *(uint64_t*)0x7fff001fefc8 = v8304;

    // 0x180185b75: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x5b;
    *(uint64_t*)0x7fff001fef98 = 0x180185b78;

    // 0xc81c892fb47dc2da: add byte ptr [rax], al
    *(uint8_t*)0x0 = t553;
    *(uint8_t*)0x0 = t553;

    // 0xc81c892fb47dc2dc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t554;
    *(uint8_t*)0x0 = t554;

    // 0xc81c892fb47dc2de: add byte ptr [rax], al
    *(uint8_t*)0x0 = t555;
    *(uint8_t*)0x0 = t555;

    // 0xc81c892fb47dc2e0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t556;
    *(uint8_t*)0x0 = t556;

    // 0xc81c892fb47dc2e2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t557;
    *(uint8_t*)0x0 = t557;

    // 0xc81c892fb47dc2e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t558;
    *(uint8_t*)0x0 = t558;

    // 0xc81c892fb47dc2e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t559;
    *(uint8_t*)0x0 = t559;

    // 0xc81c892fb47dc2e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t560;
    *(uint8_t*)0x0 = t560;

    // 0xc81c892fb47dc2ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t561;
    *(uint8_t*)0x0 = t561;

    // 0xc81c892fb47dc2ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t562;
    *(uint8_t*)0x0 = t562;

    // 0xc81c892fb47dc2ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t563;
    *(uint8_t*)0x0 = t563;

    // 0xc81c892fb47dc2f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t564;
    *(uint8_t*)0x0 = t564;

    // 0xc81c892fb47dc2f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t565;
    *(uint8_t*)0x0 = t565;

    // 0xc81c892fb47dc2f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t566;
    *(uint8_t*)0x0 = t566;

    // 0xc81c892fb47dc2f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t567;
    *(uint8_t*)0x0 = t567;

    // 0xc81c892fb47dc2f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t568;
    *(uint8_t*)0x0 = t568;

    // 0xc81c892fb47dc2fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t569;
    *(uint8_t*)0x0 = t569;

    // 0xc81c892fb47dc2fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t570;
    *(uint8_t*)0x0 = t570;

    // 0xc81c892fb47dc2fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t571;
    *(uint8_t*)0x0 = t571;

    // 0xc81c892fb47dc300: add byte ptr [rax], al
    *(uint8_t*)0x0 = t572;
    *(uint8_t*)0x0 = t572;

    // 0xc81c892fb47dc302: add byte ptr [rax], al
    *(uint8_t*)0x0 = t573;
    *(uint8_t*)0x0 = t573;

    // 0xc81c892fb47dc304: add byte ptr [rax], al
    *(uint8_t*)0x0 = t574;
    *(uint8_t*)0x0 = t574;

    // 0xc81c892fb47dc306: add byte ptr [rax], al
    *(uint8_t*)0x0 = t575;
    *(uint8_t*)0x0 = t575;

    // 0xc81c892fb47dc308: add byte ptr [rax], al
    *(uint8_t*)0x0 = t576;
    *(uint8_t*)0x0 = t576;

    // 0xc81c892fb47dc30a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t577;
    *(uint8_t*)0x0 = t577;

    // 0xc81c892fb47dc30c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t578;
    *(uint8_t*)0x0 = t578;

    // 0xc81c892fb47dc30e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t579;
    *(uint8_t*)0x0 = t579;

    // 0xc81c892fb47dc310: add byte ptr [rax], al
    *(uint8_t*)0x0 = t580;
    *(uint8_t*)0x0 = t580;

    // 0xc81c892fb47dc312: add byte ptr [rax], al
    *(uint8_t*)0x0 = t581;
    *(uint8_t*)0x0 = t581;

    // 0xc81c892fb47dc314: add byte ptr [rax], al
    *(uint8_t*)0x0 = t582;
    *(uint8_t*)0x0 = t582;

    // 0xc81c892fb47dc316: add byte ptr [rax], al
    *(uint8_t*)0x0 = t583;
    *(uint8_t*)0x0 = t583;

    // 0xc81c892fb47dc318: add byte ptr [rax], al
    *(uint8_t*)0x0 = t584;
    *(uint8_t*)0x0 = t584;

    // 0xc81c892fb47dc31a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t585;
    *(uint8_t*)0x0 = t585;

    // 0xc81c892fb47dc31c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t586;
    *(uint8_t*)0x0 = t586;

    // 0xc81c892fb47dc31e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t587;
    *(uint8_t*)0x0 = t587;

    // 0xc81c892fb47dc320: add byte ptr [rax], al
    *(uint8_t*)0x0 = t588;
    *(uint8_t*)0x0 = t588;

    // 0xc81c892fb47dc322: add byte ptr [rax], al
    *(uint8_t*)0x0 = t589;
    *(uint8_t*)0x0 = t589;

    // 0xc81c892fb47dc324: add byte ptr [rax], al
    *(uint8_t*)0x0 = t590;
    *(uint8_t*)0x0 = t590;

    // 0xc81c892fb47dc326: add byte ptr [rax], al
    *(uint8_t*)0x0 = t591;
    *(uint8_t*)0x0 = t591;

    // 0xc81c892fb47dc328: add byte ptr [rax], al
    *(uint8_t*)0x0 = t592;
    *(uint8_t*)0x0 = t592;

    // 0xc81c892fb47dc32a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t593;
    *(uint8_t*)0x0 = t593;

    // 0xc81c892fb47dc32c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t594;
    *(uint8_t*)0x0 = t594;

    // 0xc81c892fb47dc32e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t595;
    *(uint8_t*)0x0 = t595;
```
