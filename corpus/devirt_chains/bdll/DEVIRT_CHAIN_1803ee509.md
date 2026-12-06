# Devirtualized pseudocode — chain bdll_1803ee509

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803ee509` |
| seed | `0x5b5c3f90a0ae8fea` |
| insns_emulated | `3691` |
| expected_insns | `995` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1494` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 939 |
| raw mem_writes | 6438 |
| stmts after lifting | 2217 |
| constant-only writes before fold | 1081 |
| constant-only writes after fold  | 1081 |
| byte-stores coalesced | 115 |
| stmts killed by DCE | 508 |
| CSE duplicate RHS avoided | 64 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.64 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0xc7056d7d4112bcfe
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1496
```

## CSE common sub-expressions

```
    t1 = (v2980 + v2796)
    t2 = (v2987 - v2971)
    t3 = (v3003 + v2995)
    t4 = (v3015 + v3036)
    t5 = (v3840 - v2794)
    t6 = (v3842 + v3699)
    t7 = (v3850 - v3813)
    t8 = (v3864 - v3860)
    t9 = (v3880 + v3872)
   t10 = (v3976 - v3974)
   t11 = (v3978 - v3967)
   t12 = (v3994 + v3986)
   t13 = (v3967 + v3974)
   t14 = (v4156 + v3974)
   t15 = (v4156 + v3124)
   t16 = (v4166 - v4192)
   t17 = (v4174 - v4192)
   t18 = (v4182 + v4192)
   t19 = (v4621 ^ v4617)
   t20 = (v4623 * v4617)
   t21 = (v4634 >> 0x3c)
   t22 = (v4643 >> 0x20)
   t23 = (v4645 >> (zext<64>(extract<7:0>(v4636)) & 0x3f))
   t24 = (v4652 ^ v4630)
   t25 = (v4670 * v4617)
   t26 = (v4683 ^ v4681)
   t27 = (v4685 * v4681)
   t28 = (v4696 >> 0x3c)
   t29 = (v4705 >> 0x20)
   t30 = (v4707 >> (zext<64>(extract<7:0>(v4698)) & 0x3f))
   t31 = (v4714 ^ v4692)
   t32 = (v4721 * v4681)
   t33 = (v4677 ^ v4728)
   t34 = (v4741 ^ v4739)
   t35 = (v4743 * v4739)
   t36 = (v4754 >> 0x3c)
   t37 = (v4763 >> 0x20)
   t38 = (v4765 >> (zext<64>(extract<7:0>(v4756)) & 0x3f))
   t39 = (v4779 ^ v4732)
   t40 = (v4772 ^ v4750)
   t41 = (v4788 * v4739)
   t42 = (v4795 ^ v4728)
   t43 = (v4806 ^ v4799)
   t44 = (v4808 | v4781)
   t45 = (v4824 ^ v4822)
   t46 = (v4826 * v4822)
   t47 = (v4837 >> 0x3c)
   t48 = (v4846 >> 0x20)
   t49 = (v4848 >> (zext<64>(extract<7:0>(v4839)) & 0x3f))
   t50 = (v4855 ^ v4833)
   t51 = (v4862 * v4822)
   t52 = (v4869 ^ v4728)
   t53 = (v4880 ^ v4873)
   t54 = (v4882 | v4815)
   t55 = concat(0x0, ((v4951 == 1) ? 0x1 : 0x0))
   t56 = zext<?>(v4957)
   t57 = (v4980 ^ v4978)
   t58 = (v4982 * v4978)
   t59 = (v4993 >> 0x3c)
   t60 = (v5002 >> 0x20)
   t61 = (v5004 >> (zext<64>(extract<7:0>(v4995)) & 0x3f))
   t62 = (v5011 ^ v4989)
   t63 = (v5018 * v4978)
   t64 = (v5025 ^ v4728)
   t65 = (v5055 - v5047)
   t66 = (v5065 + v5057)
   t67 = (v5067 * v4965)
   t68 = (v5083 ^ v5081)
   t69 = (v5085 * v5081)
   t70 = (v5096 >> 0x3c)
   t71 = (v5105 >> 0x20)
   t72 = (v5107 >> (zext<64>(extract<7:0>(v5098)) & 0x3f))
   t73 = (v5079 + v5047)
   t74 = (v5114 ^ v5092)
   t75 = (v5129 * v5081)
   t76 = (v5142 ^ v5140)
   t77 = (v5144 * v5140)
   t78 = (v5155 >> 0x3c)
   t79 = (v5164 >> 0x20)
   t80 = (v5166 >> (zext<64>(extract<7:0>(v5157)) & 0x3f))
   t81 = (v5173 ^ v5151)
   t82 = (v5180 * v5140)
   t83 = (v5187 ^ v5136)
   t84 = (v5198 ^ v5191)
   t85 = (v5209 ^ v5207)
   t86 = (v5211 * v5207)
   t87 = (v5222 >> 0x3c)
   t88 = (v5231 >> 0x20)
   t89 = (v5233 >> (zext<64>(extract<7:0>(v5224)) & 0x3f))
   t90 = (v5240 ^ v5218)
   t91 = (v5247 * v5207)
   t92 = (v5254 ^ v5136)
   t93 = (v5267 ^ v5265)
   t94 = (v5271 * v5265)
   t95 = (v5282 >> 0x3c)
   t96 = (v5291 >> 0x20)
   t97 = (v5293 >> (zext<64>(extract<7:0>(v5284)) & 0x3f))
   t98 = (v5307 ^ v5258)
   t99 = (v5309 | v5200)
  t100 = (v5300 ^ v5278)
  t101 = (v5323 * v5265)
  t102 = (v5330 ^ v5136)
  t103 = (v5341 ^ v5334)
  t104 = (v5374 - v5121)
  t105 = (v5343 | v5316)
  t106 = concat(0x0, ((v5415 == 1) ? 0x1 : 0x0))
  t107 = (v5421 ^ v5419)
  t108 = (v5423 * v5419)
  t109 = (v5434 >> 0x3c)
  t110 = (v5443 >> 0x20)
  t111 = (v5445 >> (zext<64>(extract<7:0>(v5436)) & 0x3f))
  t112 = (v5452 ^ v5430)
  t113 = (v5479 * v5419)
  t114 = (v5486 ^ v5136)
  t115 = (v5508 - v5376)
  t116 = (v5543 ^ v5539)
  t117 = (v5545 * v5539)
  t118 = (v5556 >> 0x3c)
  t119 = (v5565 >> 0x20)
  t120 = (v5567 >> (zext<64>(extract<7:0>(v5558)) & 0x3f))
  t121 = (v5581 + v5531)
  t122 = (v5574 ^ v5552)
  t123 = (v5591 * v5539)
  t124 = (v5604 ^ v5602)
  t125 = (v5606 * v5602)
  t126 = (v5617 >> 0x3c)
  t127 = (v5626 >> 0x20)
  t128 = (v5628 >> (zext<64>(extract<7:0>(v5619)) & 0x3f))
  t129 = (v5635 ^ v5613)
  t130 = (v5642 * v5602)
  t131 = (v5598 ^ v5649)
  t132 = (v5660 ^ v5653)
  t133 = (v5671 ^ v5669)
  t134 = (v5673 * v5669)
  t135 = (v5684 >> 0x3c)
  t136 = (v5693 >> 0x20)
  t137 = (v5695 >> (zext<64>(extract<7:0>(v5686)) & 0x3f))
  t138 = (v5702 ^ v5680)
  t139 = (v5709 * v5669)
  t140 = (v5716 ^ v5649)
  t141 = (v5727 ^ v5720)
  t142 = (v5761 - v5753)
  t143 = (v5729 | v5662)
  t144 = concat(extract<63:8>(v5662), ((v5793 == 1) ? 0x1 : 0x0))
  t145 = (v5799 ^ v5797)
  t146 = (v5801 * v5797)
  t147 = (v5812 >> 0x3c)
  t148 = (v5821 >> 0x20)
  t149 = (v5823 >> (zext<64>(extract<7:0>(v5814)) & 0x3f))
  t150 = concat(extract<63:8>(v5662), 0x0)
  t151 = (v5830 ^ v5808)
  t152 = (v5857 * v5797)
  t153 = (v5864 ^ v5649)
  t154 = concat(0x0, ((v5883 == 1) ? 0x1 : 0x0))
  t155 = (v5541 ^ v5906)
  t156 = (v5908 * v5906)
  t157 = (v5919 >> 0x3c)
  t158 = (v5928 >> 0x20)
  t159 = (v5930 >> (zext<64>(extract<7:0>(v5921)) & 0x3f))
  t160 = (v5937 ^ v5915)
  t161 = (v5944 * v5906)
  t162 = (v5951 ^ v5649)
  t163 = (v5973 - v5376)
  t164 = (v6007 + v5999)
  t165 = (v5753 + v3023)
  t166 = (v6033 + v6025)
  t167 = (v6111 * v6148)
  t168 = zext<?>(v6223)
  t169 = (v6226 - v6224)
  t170 = (v6252 * v6228)
  t171 = (v6202 ^ v3165)
  t172 = (v6258 - v6224)
  t173 = (v6224 + v6254)
  t174 = (v6265 - v6254)
  t175 = (v6228 - v6254)
  t176 = (v6362 - v6360)
  t177 = (v6372 * v6364)
  t178 = (v6378 - v6360)
  t179 = (v6380 - v6374)
  t180 = (v6396 - v6374)
  t181 = (v6374 + v6360)
  t182 = (v6477 - v6459)
  t183 = (v6479 + v6487)
  t184 = (v6245 * v6489)
  t185 = (v6883 + v6497)
  t186 = (v6640 - v6885)
  t187 = (v6893 + v6901)
  t188 = (v6489 - v6497)
  t189 = (v6956 + v6948)
  t190 = (v7007 | v7005)
  t191 = (v6997 * v7009)
  t192 = (v7043 * v7009)
  t193 = (v7078 * v7009)
  t194 = (v7113 * v7009)
  t195 = (v7150 * v7009)
  t196 = zext<?>(v7181)
  t197 = -(v7182)
  t198 = (v7196 + v7182)
  t199 = -(v7200)
  t200 = (v7237 * v7227)
  t201 = (v7200 + v7239)
  t202 = -(v7268)
  t203 = (v7227 - v7239)
  t204 = (v7347 * v7009)
  t205 = (v7378 + v5029)
  t206 = (v7380 + v7392)
  t207 = (v7392 + v5490)
  t208 = (v7400 * v7235)
  t209 = (v7408 - v7416)
  t210 = (v7428 + v7420)
  t211 = (v7469 + v5955)
  t212 = (v7509 + v7501)
  t213 = (v7541 - v7416)
  t214 = (v7581 + v7573)
  t215 = (v7686 * v7235)
  t216 = (v7680 - v7688)
  t217 = (v7700 + v7692)
  t218 = (v7684 + v7714)
  t219 = (v7744 + v7742)
  t220 = (v7758 + v7688)
  t221 = (v7798 + v7790)
  t222 = (v7800 + v6058)
  t223 = extract<63:56>(v2059)
  t224 = extract<55:48>(v2059)
  t225 = extract<47:40>(v2059)
  t226 = extract<39:32>(v2059)
  t227 = extract<31:24>(v2059)
  t228 = extract<23:16>(v2059)
  t229 = extract<15:8>(v2059)
  t230 = extract<63:56>(v2050)
  t231 = extract<55:48>(v2050)
  t232 = extract<47:40>(v2050)
  t233 = extract<39:32>(v2050)
  t234 = extract<31:24>(v2050)
  t235 = extract<23:16>(v2050)
  t236 = extract<15:8>(v2050)
  t237 = extract<63:56>(v2056)
  t238 = extract<55:48>(v2056)
  t239 = extract<47:40>(v2056)
  t240 = extract<39:32>(v2056)
  t241 = extract<31:24>(v2056)
  t242 = extract<23:16>(v2056)
  t243 = extract<15:8>(v2056)
  t244 = extract<63:56>(v2048)
  t245 = extract<55:48>(v2048)
  t246 = extract<47:40>(v2048)
  t247 = extract<39:32>(v2048)
  t248 = extract<31:24>(v2048)
  t249 = extract<23:16>(v2048)
  t250 = extract<15:8>(v2048)
  t251 = extract<63:56>(v2049)
  t252 = extract<55:48>(v2049)
  t253 = extract<47:40>(v2049)
  t254 = extract<39:32>(v2049)
  t255 = extract<31:24>(v2049)
  t256 = extract<23:16>(v2049)
  t257 = extract<15:8>(v2049)
  t258 = extract<63:56>(v2055)
  t259 = extract<55:48>(v2055)
  t260 = extract<47:40>(v2055)
  t261 = extract<39:32>(v2055)
  t262 = extract<31:24>(v2055)
  t263 = extract<23:16>(v2055)
  t264 = extract<15:8>(v2055)
  t265 = extract<63:56>(v2054)
  t266 = extract<55:48>(v2054)
  t267 = extract<47:40>(v2054)
  t268 = extract<39:32>(v2054)
  t269 = extract<31:24>(v2054)
  t270 = extract<23:16>(v2054)
  t271 = extract<15:8>(v2054)
  t272 = extract<63:56>(v2051)
  t273 = extract<55:48>(v2051)
  t274 = extract<47:40>(v2051)
  t275 = extract<39:32>(v2051)
  t276 = extract<31:24>(v2051)
  t277 = extract<23:16>(v2051)
  t278 = extract<15:8>(v2051)
  t279 = extract<63:56>(v2247)
  t280 = extract<55:48>(v2247)
  t281 = extract<47:40>(v2247)
  t282 = extract<39:32>(v2247)
  t283 = extract<31:24>(v2247)
  t284 = extract<23:16>(v2247)
  t285 = extract<15:8>(v2247)
  t286 = extract<63:56>(v2058)
  t287 = extract<55:48>(v2058)
  t288 = extract<47:40>(v2058)
  t289 = extract<39:32>(v2058)
  t290 = extract<31:24>(v2058)
  t291 = extract<23:16>(v2058)
  t292 = extract<15:8>(v2058)
  t293 = extract<63:56>(v2053)
  t294 = extract<55:48>(v2053)
  t295 = extract<47:40>(v2053)
  t296 = extract<39:32>(v2053)
  t297 = extract<31:24>(v2053)
  t298 = extract<23:16>(v2053)
  t299 = extract<15:8>(v2053)
  t300 = extract<63:56>(v2057)
  t301 = extract<55:48>(v2057)
  t302 = extract<47:40>(v2057)
  t303 = extract<39:32>(v2057)
  t304 = extract<31:24>(v2057)
  t305 = extract<23:16>(v2057)
  t306 = extract<15:8>(v2057)
  t307 = extract<63:56>(v2796)
  t308 = extract<55:48>(v2796)
  t309 = extract<47:40>(v2796)
  t310 = extract<39:32>(v2796)
  t311 = extract<31:24>(v2796)
  t312 = extract<23:16>(v2796)
  t313 = extract<15:8>(v2796)
  t314 = extract<63:56>(v3048)
  t315 = extract<55:48>(v3048)
  t316 = extract<47:40>(v3048)
  t317 = extract<39:32>(v3048)
  t318 = extract<31:24>(v3048)
  t319 = extract<23:16>(v3048)
  t320 = extract<15:8>(v3048)
  t321 = extract<63:56>(v3061)
  t322 = extract<55:48>(v3061)
  t323 = extract<47:40>(v3061)
  t324 = extract<39:32>(v3061)
  t325 = extract<31:24>(v3061)
  t326 = extract<23:16>(v3061)
  t327 = extract<15:8>(v3061)
  t328 = extract<63:56>(v3098)
  t329 = extract<55:48>(v3098)
  t330 = extract<47:40>(v3098)
  t331 = extract<39:32>(v3098)
  t332 = extract<31:24>(v3098)
  t333 = extract<23:16>(v3098)
  t334 = extract<15:8>(v3098)
  t335 = extract<63:56>(v3111)
  t336 = extract<55:48>(v3111)
  t337 = extract<47:40>(v3111)
  t338 = extract<39:32>(v3111)
  t339 = extract<31:24>(v3111)
  t340 = extract<23:16>(v3111)
  t341 = extract<15:8>(v3111)
  t342 = extract<63:56>(v3126)
  t343 = extract<55:48>(v3126)
  t344 = extract<47:40>(v3126)
  t345 = extract<39:32>(v3126)
  t346 = extract<31:24>(v3126)
  t347 = extract<23:16>(v3126)
  t348 = extract<15:8>(v3126)
  t349 = extract<63:56>(v3139)
  t350 = extract<55:48>(v3139)
  t351 = extract<47:40>(v3139)
  t352 = extract<39:32>(v3139)
  t353 = extract<31:24>(v3139)
  t354 = extract<23:16>(v3139)
  t355 = extract<15:8>(v3139)
  t356 = extract<63:56>(v3165)
  t357 = extract<55:48>(v3165)
  t358 = extract<47:40>(v3165)
  t359 = extract<39:32>(v3165)
  t360 = extract<31:24>(v3165)
  t361 = extract<23:16>(v3165)
  t362 = extract<15:8>(v3165)
  t363 = extract<63:56>(v3178)
  t364 = extract<55:48>(v3178)
  t365 = extract<47:40>(v3178)
  t366 = extract<39:32>(v3178)
  t367 = extract<31:24>(v3178)
  t368 = extract<23:16>(v3178)
  t369 = extract<15:8>(v3178)
  t370 = extract<63:56>(v3204)
  t371 = extract<55:48>(v3204)
  t372 = extract<47:40>(v3204)
  t373 = extract<39:32>(v3204)
  t374 = extract<31:24>(v3204)
  t375 = extract<23:16>(v3204)
  t376 = extract<15:8>(v3204)
  t377 = extract<63:56>(v3040)
  t378 = extract<55:48>(v3040)
  t379 = extract<47:40>(v3040)
  t380 = extract<39:32>(v3040)
  t381 = extract<31:24>(v3040)
  t382 = extract<23:16>(v3040)
  t383 = extract<15:8>(v3040)
  t384 = extract<63:56>(v4029)
  t385 = extract<55:48>(v4029)
  t386 = extract<47:40>(v4029)
  t387 = extract<39:32>(v4029)
  t388 = extract<31:24>(v4029)
  t389 = extract<23:16>(v4029)
  t390 = extract<15:8>(v4029)
  t391 = extract<63:56>(v4248)
  t392 = extract<55:48>(v4248)
  t393 = extract<47:40>(v4248)
  t394 = extract<39:32>(v4248)
  t395 = extract<31:24>(v4248)
  t396 = extract<23:16>(v4248)
  t397 = extract<15:8>(v4248)
  t398 = (extract<31:0>(v4955) & 0x1)
  t399 = extract<63:56>(v4958)
  t400 = extract<55:48>(v4958)
  t401 = extract<47:40>(v4958)
  t402 = extract<39:32>(v4958)
  t403 = extract<31:24>(v4957)
  t404 = extract<23:16>(v4957)
  t405 = extract<15:8>(v4957)
  t406 = extract<63:56>(v5029)
  t407 = extract<55:48>(v5029)
  t408 = extract<47:40>(v5029)
  t409 = extract<39:32>(v5029)
  t410 = extract<31:24>(v5029)
  t411 = extract<23:16>(v5029)
  t412 = extract<15:8>(v5029)
  t413 = extract<63:56>(v5490)
  t414 = extract<55:48>(v5490)
  t415 = extract<47:40>(v5490)
  t416 = extract<39:32>(v5490)
  t417 = extract<31:24>(v5490)
  t418 = extract<23:16>(v5490)
  t419 = extract<15:8>(v5490)
  t420 = extract<63:56>(v5376)
  t421 = extract<55:48>(v5376)
  t422 = extract<47:40>(v5376)
  t423 = extract<39:32>(v5376)
  t424 = extract<31:24>(v5376)
  t425 = extract<23:16>(v5376)
  t426 = extract<15:8>(v5376)
  t427 = (v5868 - v5875)
  t428 = extract<63:56>(v5955)
  t429 = extract<55:48>(v5955)
  t430 = extract<47:40>(v5955)
  t431 = extract<39:32>(v5955)
  t432 = extract<31:24>(v5955)
  t433 = extract<23:16>(v5955)
  t434 = extract<15:8>(v5955)
  t435 = extract<63:56>(v6058)
  t436 = extract<55:48>(v6058)
  t437 = extract<47:40>(v6058)
  t438 = extract<39:32>(v6058)
  t439 = extract<31:24>(v6058)
  t440 = extract<23:16>(v6058)
  t441 = extract<15:8>(v6058)
  t442 = extract<63:56>(v6148)
  t443 = extract<55:48>(v6148)
  t444 = extract<47:40>(v6148)
  t445 = extract<39:32>(v6148)
  t446 = extract<63:56>(v6170)
  t447 = extract<55:48>(v6170)
  t448 = extract<47:40>(v6170)
  t449 = extract<39:32>(v6170)
  t450 = extract<31:24>(v6170)
  t451 = extract<23:16>(v6170)
  t452 = extract<15:8>(v6170)
  t453 = extract<31:0>(v3204)
  t454 = extract<63:56>(v6341)
  t455 = extract<55:48>(v6341)
  t456 = extract<47:40>(v6341)
  t457 = extract<39:32>(v6341)
  t458 = extract<31:24>(v6341)
  t459 = extract<23:16>(v6341)
  t460 = extract<15:8>(v6341)
  t461 = extract<63:56>(v6438)
  t462 = extract<55:48>(v6438)
  t463 = extract<47:40>(v6438)
  t464 = extract<39:32>(v6438)
  t465 = extract<31:24>(v6438)
  t466 = extract<23:16>(v6438)
  t467 = extract<15:8>(v6438)
  t468 = extract<63:56>(v6783)
  t469 = extract<55:48>(v6783)
  t470 = extract<47:40>(v6783)
  t471 = extract<39:32>(v6783)
  t472 = extract<31:24>(v6783)
  t473 = extract<23:16>(v6783)
  t474 = extract<15:8>(v6783)
  t475 = extract<63:56>(v6796)
  t476 = extract<55:48>(v6796)
  t477 = extract<47:40>(v6796)
  t478 = extract<39:32>(v6796)
  t479 = extract<31:24>(v6796)
  t480 = extract<23:16>(v6796)
  t481 = extract<15:8>(v6796)
  t482 = extract<63:56>(v6809)
  t483 = extract<55:48>(v6809)
  t484 = extract<47:40>(v6809)
  t485 = extract<39:32>(v6809)
  t486 = extract<31:24>(v6809)
  t487 = extract<23:16>(v6809)
  t488 = extract<15:8>(v6809)
  t489 = extract<63:56>(v6822)
  t490 = extract<55:48>(v6822)
  t491 = extract<47:40>(v6822)
  t492 = extract<39:32>(v6822)
  t493 = extract<31:24>(v6822)
  t494 = extract<23:16>(v6822)
  t495 = extract<15:8>(v6822)
  t496 = extract<63:56>(v6972)
  t497 = extract<55:48>(v6972)
  t498 = extract<47:40>(v6972)
  t499 = extract<39:32>(v6972)
  t500 = extract<31:24>(v6972)
  t501 = extract<23:16>(v6972)
  t502 = extract<15:8>(v6972)
  t503 = extract<63:56>(v7020)
  t504 = extract<55:48>(v7020)
  t505 = extract<47:40>(v7020)
  t506 = extract<39:32>(v7020)
  t507 = extract<31:24>(v7020)
  t508 = extract<23:16>(v7020)
  t509 = extract<15:8>(v7020)
  t510 = extract<63:56>(v7055)
  t511 = extract<55:48>(v7055)
  t512 = extract<47:40>(v7055)
  t513 = extract<39:32>(v7055)
  t514 = extract<31:24>(v7055)
  t515 = extract<23:16>(v7055)
  t516 = extract<15:8>(v7055)
  t517 = extract<63:56>(v7090)
  t518 = extract<55:48>(v7090)
  t519 = extract<47:40>(v7090)
  t520 = extract<39:32>(v7090)
  t521 = extract<31:24>(v7090)
  t522 = extract<23:16>(v7090)
  t523 = extract<15:8>(v7090)
  t524 = extract<63:56>(v7125)
  t525 = extract<55:48>(v7125)
  t526 = extract<47:40>(v7125)
  t527 = extract<39:32>(v7125)
  t528 = extract<31:24>(v7125)
  t529 = extract<23:16>(v7125)
  t530 = extract<15:8>(v7125)
  t531 = extract<63:56>(v7162)
  t532 = extract<55:48>(v7162)
  t533 = extract<47:40>(v7162)
  t534 = extract<39:32>(v7162)
  t535 = extract<31:24>(v7162)
  t536 = extract<23:16>(v7162)
  t537 = extract<15:8>(v7162)
  t538 = extract<31:0>(v7144)
  t539 = extract<63:56>(v7324)
  t540 = extract<55:48>(v7324)
  t541 = extract<47:40>(v7324)
  t542 = extract<39:32>(v7324)
  t543 = extract<31:24>(v7324)
  t544 = extract<23:16>(v7324)
  t545 = extract<15:8>(v7324)
  t546 = extract<63:56>(v7359)
  t547 = extract<55:48>(v7359)
  t548 = extract<47:40>(v7359)
  t549 = extract<39:32>(v7359)
  t550 = extract<31:24>(v7359)
  t551 = extract<23:16>(v7359)
  t552 = extract<15:8>(v7359)
  t553 = extract<63:56>(v7595)
  t554 = extract<55:48>(v7595)
  t555 = extract<47:40>(v7595)
  t556 = extract<39:32>(v7595)
  t557 = extract<31:24>(v7595)
  t558 = extract<23:16>(v7595)
  t559 = extract<15:8>(v7595)
  t560 = extract<7:0>(v7896)
  t561 = (0x2 * extract<7:0>(v7896))
  t562 = (0x3 * extract<7:0>(v7896))
  t563 = (0x4 * extract<7:0>(v7896))
  t564 = (0x5 * extract<7:0>(v7896))
  t565 = (0x6 * extract<7:0>(v7896))
  t566 = (0x7 * extract<7:0>(v7896))
  t567 = (0x8 * extract<7:0>(v7896))
  t568 = (0x9 * extract<7:0>(v7896))
  t569 = (0xa * extract<7:0>(v7896))
  t570 = (0xb * extract<7:0>(v7896))
  t571 = (0xc * extract<7:0>(v7896))
  t572 = extract<31:24>((concat(0x0, 0x0, 0x0, v8031) + extract<31:0>(v7896)))
  t573 = extract<23:16>((concat(0x0, 0x0, 0x0, v8031) + extract<31:0>(v7896)))
  t574 = extract<15:8>((concat(0x0, 0x0, 0x0, v8031) + extract<31:0>(v7896)))
  t575 = extract<7:0>((concat(0x0, 0x0, 0x0, v8031) + extract<31:0>(v7896)))
  t576 = (concat(0x0, 0x0, 0x0, v8031) + extract<31:0>(v7896))
  t577 = (v8044 + extract<7:0>(v7896))
  t578 = ((v8044 + extract<7:0>(v7896)) + extract<7:0>(v7896))
  t579 = (((v8044 + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896))
  t580 = ((((v8044 + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896))
  t581 = (((((v8044 + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896))
  t582 = ((((((v8044 + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896))
  t583 = (((((((v8044 + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896))
  t584 = ((((((((v8044 + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896))
  t585 = (((((((((v8044 + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896))
  t586 = ((((((((((v8044 + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896))
  t587 = (((((((((((v8044 + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896))
  t588 = ((((((((((((v8044 + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896))
  t589 = (((((((((((((v8044 + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896))
  t590 = ((((((((((((((v8044 + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896))
  t591 = (((((((((((((((v8044 + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896))
  t592 = ((((((((((((((((v8044 + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896))
  t593 = (((((((((((((((((v8044 + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896))
  t594 = ((((((((((((((((((v8044 + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896))
  t595 = (((((((((((((((((((v8044 + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896))
  t596 = ((((((((((((((((((((v8044 + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896))
  t597 = (((((((((((((((((((((v8044 + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896))
  t598 = ((((((((((((((((((((((v8044 + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896))
  t599 = (((((((((((((((((((((((v8044 + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896))
  t600 = ((((((((((((((((((((((((v8044 + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896))
  t601 = (((((((((((((((((((((((((v8044 + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896))
  t602 = ((((((((((((((((((((((((((v8044 + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896))
  t603 = (((((((((((((((((((((((((((v8044 + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896))
  t604 = ((((((((((((((((((((((((((((v8044 + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896))
  t605 = (((((((((((((((((((((((((((((v8044 + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896))
  t606 = ((((((((((((((((((((((((((((((v8044 + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896))
  t607 = (((((((((((((((((((((((((((((((v8044 + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896))
  t608 = ((((((((((((((((((((((((((((((((v8044 + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896))
  t609 = (((((((((((((((((((((((((((((((((v8044 + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896))
  t610 = ((((((((((((((((((((((((((((((((((v8044 + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896))
  t611 = (((((((((((((((((((((((((((((((((((v8044 + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896))
  t612 = ((((((((((((((((((((((((((((((((((((v8044 + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896))
  t613 = (((((((((((((((((((((((((((((((((((((v8044 + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896))
  t614 = ((((((((((((((((((((((((((((((((((((((v8044 + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896))
  t615 = (((((((((((((((((((((((((((((((((((((((v8044 + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896))
  t616 = ((((((((((((((((((((((((((((((((((((((((v8044 + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896))
  t617 = (((((((((((((((((((((((((((((((((((((((((v8044 + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896))
  t618 = ((((((((((((((((((((((((((((((((((((((((((v8044 + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896)) + extract<7:0>(v7896))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1800e1e75: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1806521f7: mov rbp, rsp
    rbp = v2770;

    // 0x180652201: mov rbx, r12
    rbx = v2673;

    // 0x180652204: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2398;

    // 0x18065220c: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2247;

    // 0x180652218: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x18065226f: imul rdx, r14
    rdx = v2872;

    // 0x180652291: mov r9, r13
    r9 = v2905;

    // 0x1806522b1: add r8, r10
    r8 = v2953;

    // 0x1806522ce: add r9, rsi
    r9 = t1;

    // 0x1806522d1: sub r9, rdx
    r9 = t2;

    // 0x1806522de: add r10, r9
    r10 = t3;

    // 0x1806522ee: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x1806522f9: imul r10, r14
    r10 = v3005;

    // 0x1806522fd: add r9, r10
    r9 = t4;

    // 0x180652300: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180652309: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180652319: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2234;

    // 0x180652325: mov rdx, qword ptr [r12 + 0x78]
    rdx = v2048;

    // 0x18065232e: mov rdx, qword ptr [r12 + 0x80]
    rdx = v2049;

    // 0x18065233a: mov r12, qword ptr [r12 + 0xa0]
    r12 = v2055;

    // 0x180652342: mov rax, qword ptr [rbx + 0xb8]
    rax = v2054;

    // 0x180652350: mov rax, qword ptr [rbx + 0xc8]
    rax = v2051;

    // 0x180652369: mov r10, qword ptr [rbx + 0x120]
    r10 = v2058;

    // 0x180652377: mov r10, qword ptr [rbx + 0x138]
    r10 = v2053;

    // 0x180652385: mov rax, qword ptr [rbx + 0x170]
    rax = v2411;

    // 0x180652393: mov r10, qword ptr [rbx + 0x178]
    r10 = v2057;

    // 0x1806523bc: mov r9, r13
    r9 = v2905;

    // 0x1806523cf: mov rcx, r14
    rcx = v2851;

    // 0x1806523d2: imul r10, r14
    r10 = v3251;

    // 0x1806523fe: mov r9, r13
    r9 = v2905;

    // 0x180652411: imul r10, r14
    r10 = v3317;

    // 0x18065243d: mov r9, r13
    r9 = v2905;

    // 0x180652450: imul r10, r14
    r10 = v3381;

    // 0x180652479: mov r9, r13
    r9 = v2905;

    // 0x18065248c: imul r10, r14
    r10 = v3445;

    // 0x1806524b8: mov r10, r13
    r10 = v2905;

    // 0x1806524cb: mov rbx, r10
    rbx = v3509;

    // 0x1806524ce: imul rbx, r14
    rbx = v3517;

    // 0x1806524d2: mov r8, rdx
    r8 = v3152;

    // 0x1806524d8: mov r14, r8
    r14 = v3525;

    // 0x180652504: sub r10, r14
    r10 = v3582;

    // 0x180652507: add r9, r14
    r9 = v3598;

    // 0x18065250e: add r9, r10
    r9 = v3614;

    // 0x180652530: mov rdx, r11
    rdx = v2809;

    // 0x180652536: mov r9, r13
    r9 = v2905;

    // 0x180652549: mov rbx, r11
    rbx = v3672;

    // 0x18065254c: imul rbx, rcx
    rbx = v3680;

    // 0x180652584: sub r11, r14
    r11 = v3740;

    // 0x180652587: add r10, r14
    r10 = v3756;

    // 0x18065258e: add r10, r11
    r10 = v3776;

    // 0x1806525b3: mov r11, r13
    r11 = v2905;

    // 0x1806525c6: mov r11, r12
    r11 = v3124;

    // 0x1806525c9: sub r11, rdi
    r11 = t5;

    // 0x1806525cc: add r11, r9
    r11 = t6;

    // 0x1806525cf: mov r9, r10
    r9 = v3832;

    // 0x1806525d2: imul r9, rcx
    r9 = v3858;

    // 0x1806525d6: sub r11, r8
    r11 = t7;

    // 0x1806525d9: sub r11, r9
    r11 = t8;

    // 0x1806525e6: add rbx, r11
    rbx = t9;

    // 0x1806525f2: mov r11, r15
    r11 = v2901;

    // 0x1806525f9: sub r10, rbx
    r10 = v3890;

    // 0x1806525fc: add r8, rbx
    r8 = v3906;

    // 0x180652603: mov r14, rsi
    r14 = v3580;

    // 0x180652606: add r8, r10
    r8 = v3928;

    // 0x18065262b: mov r15, qword ptr [rbp - 0x60]
    r15 = v2796;

    // 0x180652636: sub rcx, r15
    rcx = t10;

    // 0x180652639: sub rcx, rax
    rcx = t11;

    // 0x180652646: add r8, rcx
    r8 = t12;

    // 0x18065264f: mov rcx, r11
    rcx = v3914;

    // 0x180652659: add rax, r15
    rax = t13;

    // 0x18065265c: add rax, rsi
    rax = v4021;

    // 0x1806526ae: mov r11, rdx
    r11 = v3651;

    // 0x1806526be: mov r9, r8
    r9 = v4146;

    // 0x1806526c4: lea r10, [r9 + r15]
    r10 = t14;

    // 0x1806526c8: add r9, r12
    r9 = t15;

    // 0x1806526d1: mov r12, qword ptr [rbp - 0x18]
    r12 = v3259;

    // 0x1806526d5: imul r10, r12
    r10 = v4164;

    // 0x1806526d9: sub r9, r10
    r9 = t16;

    // 0x1806526dc: sub r8, r10
    r8 = t17;

    // 0x1806526df: add rax, r10
    rax = t18;

    // 0x1806526e6: mov r15, rcx
    r15 = v4013;

    // 0x1806526e9: sub r8, r9
    r8 = v4204;

    // 0x1806526ec: add rax, r9
    rax = v4212;

    // 0x1806526f3: mov rbx, r14
    rbx = v3940;

    // 0x1806526f6: add rax, r8
    rax = v4234;

    // 0x180652707: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3191;

    // 0x18065270e: mov r9, rdx
    r9 = v4269;

    // 0x180652711: xor r9, rax
    r9 = v4267;

    // 0x180652718: mov rcx, r9
    rcx = v4280;

    // 0x18065271f: mov r8, r9
    r8 = v4280;

    // 0x180652733: mov r14, rdx
    r14 = v4269;

    // 0x180652736: mov rdi, rdx
    rdi = v4269;

    // 0x180652739: xor r14, r10
    r14 = v4309;

    // 0x180652740: mov rcx, r14
    rcx = v4322;

    // 0x180652747: mov rdx, r14
    rdx = v4322;

    // 0x180652779: mov r9, rdi
    r9 = v4313;

    // 0x18065277c: xor r9, r8
    r9 = v4390;

    // 0x180652783: mov rcx, r9
    rcx = v4401;

    // 0x18065278a: mov r10, r9
    r10 = v4401;

    // 0x1806527b5: mov r10, rdi
    r10 = v4313;

    // 0x1806527b8: xor r10, r8
    r10 = v4457;

    // 0x1806527bf: mov rcx, r10
    rcx = v4468;

    // 0x1806527c6: mov r14, r10
    r14 = v4468;

    // 0x1806527fb: mov r10, rdi
    r10 = v4313;

    // 0x1806527fe: xor r10, r9
    r10 = v4540;

    // 0x180652805: mov rcx, r10
    rcx = v4551;

    // 0x18065280c: mov r14, r10
    r14 = v4551;

    // 0x18065283d: mov r14, qword ptr [rbp - 0xa0]
    r14 = v3126;

    // 0x180652844: mov r10, r14
    r10 = v4619;

    // 0x180652847: xor r10, r9
    r10 = t19;

    // 0x18065284a: imul r10, r9
    r10 = t20;

    // 0x18065284e: mov rcx, r10
    rcx = v4630;

    // 0x180652851: shr rcx, 0x3c
    rcx = t21;

    // 0x180652855: mov rdx, r10
    rdx = v4630;

    // 0x180652858: shr rdx, 0x20
    rdx = t22;

    // 0x18065285c: shr rdx, cl
    rdx = t23;

    // 0x180652866: xor rdx, r10
    rdx = t24;

    // 0x180652869: imul rdx, r9
    rdx = t25;

    // 0x180652877: mov r9, r14
    r9 = v4619;

    // 0x18065287a: xor r9, r8
    r9 = t26;

    // 0x18065287d: imul r9, r8
    r9 = t27;

    // 0x180652881: mov rcx, r9
    rcx = v4692;

    // 0x180652884: shr rcx, 0x3c
    rcx = t28;

    // 0x180652888: mov rax, r9
    rax = v4692;

    // 0x18065288b: shr rax, 0x20
    rax = t29;

    // 0x18065288f: shr rax, cl
    rax = t30;

    // 0x180652892: xor rax, r9
    rax = t31;

    // 0x180652895: imul rax, r8
    rax = t32;

    // 0x180652899: xor rdx, rax
    rdx = t33;

    // 0x1806528a6: mov r9, r14
    r9 = v4619;

    // 0x1806528a9: xor r9, r8
    r9 = t34;

    // 0x1806528ac: imul r9, r8
    r9 = t35;

    // 0x1806528b0: mov rcx, r9
    rcx = v4750;

    // 0x1806528b3: shr rcx, 0x3c
    rcx = t36;

    // 0x1806528b7: mov r10, r9
    r10 = v4750;

    // 0x1806528ba: shr r10, 0x20
    r10 = t37;

    // 0x1806528be: shr r10, cl
    r10 = t38;

    // 0x1806528cb: xor rcx, rdx
    rcx = t39;

    // 0x1806528ce: xor r10, r9
    r10 = t40;

    // 0x1806528d1: imul r10, r8
    r10 = t41;

    // 0x1806528d5: xor r10, rax
    r10 = t42;

    // 0x1806528e2: xor rdx, r10
    rdx = t43;

    // 0x1806528e5: or rdx, rcx
    rdx = t44;

    // 0x1806528f2: mov r9, r14
    r9 = v4619;

    // 0x1806528f5: xor r9, r8
    r9 = t45;

    // 0x1806528f8: imul r9, r8
    r9 = t46;

    // 0x1806528fc: mov rcx, r9
    rcx = v4833;

    // 0x1806528ff: shr rcx, 0x3c
    rcx = t47;

    // 0x180652903: mov r10, r9
    r10 = v4833;

    // 0x180652906: shr r10, 0x20
    r10 = t48;

    // 0x18065290a: shr r10, cl
    r10 = t49;

    // 0x18065290d: xor r10, r9
    r10 = t50;

    // 0x180652910: imul r10, r8
    r10 = t51;

    // 0x180652914: xor r10, rax
    r10 = t52;

    // 0x180652921: xor rcx, r10
    rcx = t53;

    // 0x180652927: mov r10, r12
    r10 = v4190;

    // 0x18065293b: mov r9, rdi
    r9 = v4666;

    // 0x180652945: sub r8, rdi
    r8 = v4911;

    // 0x18065294f: imul r8, rsi
    r8 = v4934;

    // 0x180652953: or rcx, rdx
    rcx = t54;

    // 0x18065295b: sete cl
    rcx = t55;

    // 0x18065295e: and ecx, r10d
    rcx = t56;

    // 0x180652961: mov rsi, rcx
    rsi = v4958;

    // 0x180652975: mov rdi, r14
    rdi = v4619;

    // 0x180652978: xor rdi, rdx
    rdi = t57;

    // 0x18065297b: imul rdi, rdx
    rdi = t58;

    // 0x18065297f: mov rcx, rdi
    rcx = v4989;

    // 0x180652982: shr rcx, 0x3c
    rcx = t59;

    // 0x180652986: mov r10, rdi
    r10 = v4989;

    // 0x180652989: shr r10, 0x20
    r10 = t60;

    // 0x18065298d: shr r10, cl
    r10 = t61;

    // 0x180652990: xor r10, rdi
    r10 = t62;

    // 0x180652993: imul r10, rdx
    r10 = t63;

    // 0x180652997: xor r10, rax
    r10 = t64;

    // 0x1806529a1: add r8, r9
    r8 = v4942;

    // 0x1806529a4: mov rax, r10
    rax = v5029;

    // 0x1806529a7: sub rax, r8
    rax = t65;

    // 0x1806529b4: add rcx, rax
    rcx = t66;

    // 0x1806529b7: imul rcx, rsi
    rcx = t67;

    // 0x1806529bb: mov rdx, rcx
    rdx = v5075;

    // 0x1806529c8: mov r9, r14
    r9 = v4619;

    // 0x1806529cb: xor r9, rax
    r9 = t68;

    // 0x1806529ce: imul r9, rax
    r9 = t69;

    // 0x1806529d2: mov rcx, r9
    rcx = v5092;

    // 0x1806529d5: shr rcx, 0x3c
    rcx = t70;

    // 0x1806529d9: mov rdi, r9
    rdi = v5092;

    // 0x1806529dc: shr rdi, 0x20
    rdi = t71;

    // 0x1806529e0: shr rdi, cl
    rdi = t72;

    // 0x1806529e3: add rdx, r8
    rdx = t73;

    // 0x1806529e6: xor rdi, r9
    rdi = t74;

    // 0x1806529e9: imul rdi, rax
    rdi = t75;

    // 0x1806529f7: mov r8, r14
    r8 = v4619;

    // 0x1806529fa: xor r8, rax
    r8 = t76;

    // 0x1806529fd: imul r8, rax
    r8 = t77;

    // 0x180652a01: mov rcx, r8
    rcx = v5151;

    // 0x180652a04: shr rcx, 0x3c
    rcx = t78;

    // 0x180652a08: mov r9, r8
    r9 = v5151;

    // 0x180652a0b: shr r9, 0x20
    r9 = t79;

    // 0x180652a0f: shr r9, cl
    r9 = t80;

    // 0x180652a12: xor r9, r8
    r9 = t81;

    // 0x180652a15: imul r9, rax
    r9 = t82;

    // 0x180652a19: xor r9, rdi
    r9 = t83;

    // 0x180652a26: xor rax, r9
    rax = t84;

    // 0x180652a33: mov r10, r14
    r10 = v4619;

    // 0x180652a36: xor r10, r9
    r10 = t85;

    // 0x180652a39: imul r10, r9
    r10 = t86;

    // 0x180652a3d: mov rcx, r10
    rcx = v5218;

    // 0x180652a40: shr rcx, 0x3c
    rcx = t87;

    // 0x180652a44: mov r8, r10
    r8 = v5218;

    // 0x180652a47: shr r8, 0x20
    r8 = t88;

    // 0x180652a4b: shr r8, cl
    r8 = t89;

    // 0x180652a4e: xor r8, r10
    r8 = t90;

    // 0x180652a51: imul r8, r9
    r8 = t91;

    // 0x180652a55: xor r8, rdi
    r8 = t92;

    // 0x180652a62: mov r10, r14
    r10 = v4619;

    // 0x180652a65: mov rsi, r14
    rsi = v4619;

    // 0x180652a68: xor r10, r9
    r10 = t93;

    // 0x180652a6b: imul r10, r9
    r10 = t94;

    // 0x180652a6f: mov rcx, r10
    rcx = v5278;

    // 0x180652a72: shr rcx, 0x3c
    rcx = t95;

    // 0x180652a76: mov r14, r10
    r14 = v5278;

    // 0x180652a79: shr r14, 0x20
    r14 = t96;

    // 0x180652a7d: shr r14, cl
    r14 = t97;

    // 0x180652a8a: xor rcx, r8
    rcx = t98;

    // 0x180652a8d: or rcx, rax
    rcx = t99;

    // 0x180652a90: xor r14, r10
    r14 = t100;

    // 0x180652a93: imul r14, r9
    r14 = t101;

    // 0x180652a97: xor r14, rdi
    r14 = t102;

    // 0x180652aa4: xor r8, r14
    r8 = t103;

    // 0x180652aa7: mov r12, r11
    r12 = v4142;

    // 0x180652ab4: mov rax, r15
    rax = v4224;

    // 0x180652ac4: mov r10, rdx
    r10 = v5121;

    // 0x180652ac7: sub r11, rdx
    r11 = t104;

    // 0x180652ad8: or r8, rcx
    r8 = t105;

    // 0x180652adb: sete dl
    rdx = t106;

    // 0x180652ae8: mov r9, rsi
    r9 = v5269;

    // 0x180652aeb: xor r9, r8
    r9 = t107;

    // 0x180652aee: imul r9, r8
    r9 = t108;

    // 0x180652af2: mov rcx, r9
    rcx = v5430;

    // 0x180652af5: shr rcx, 0x3c
    rcx = t109;

    // 0x180652af9: mov rsi, r9
    rsi = v5430;

    // 0x180652afc: shr rsi, 0x20
    rsi = t110;

    // 0x180652b00: shr rsi, cl
    rsi = t111;

    // 0x180652b05: mov rax, rdx
    rax = v5459;

    // 0x180652b0c: xor rsi, r9
    rsi = t112;

    // 0x180652b0f: imul rsi, r8
    rsi = t113;

    // 0x180652b13: xor rsi, rdi
    rsi = t114;

    // 0x180652b1d: mov r8, rsi
    r8 = v5490;

    // 0x180652b20: sub r8, r10
    r8 = t115;

    // 0x180652b23: mov rsi, r10
    rsi = v5376;

    // 0x180652b2a: sub r8, r11
    r8 = v5510;

    // 0x180652b37: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3139;

    // 0x180652b3b: mov r14, rdx
    r14 = v5541;

    // 0x180652b3e: xor r14, r9
    r14 = t116;

    // 0x180652b41: imul r14, r9
    r14 = t117;

    // 0x180652b45: mov rcx, r14
    rcx = v5552;

    // 0x180652b48: shr rcx, 0x3c
    rcx = t118;

    // 0x180652b4c: mov r10, r14
    r10 = v5552;

    // 0x180652b4f: shr r10, 0x20
    r10 = t119;

    // 0x180652b53: shr r10, cl
    r10 = t120;

    // 0x180652b60: add rdi, r8
    rdi = t121;

    // 0x180652b63: xor r10, r14
    r10 = t122;

    // 0x180652b66: imul r10, r9
    r10 = t123;

    // 0x180652b74: mov r14, rdx
    r14 = v5541;

    // 0x180652b77: xor r14, r8
    r14 = t124;

    // 0x180652b7a: imul r14, r8
    r14 = t125;

    // 0x180652b7e: mov rcx, r14
    rcx = v5613;

    // 0x180652b81: shr rcx, 0x3c
    rcx = t126;

    // 0x180652b85: mov r9, r14
    r9 = v5613;

    // 0x180652b88: shr r9, 0x20
    r9 = t127;

    // 0x180652b8c: shr r9, cl
    r9 = t128;

    // 0x180652b8f: xor r9, r14
    r9 = t129;

    // 0x180652b92: imul r9, r8
    r9 = t130;

    // 0x180652b96: xor r10, r9
    r10 = t131;

    // 0x180652ba3: xor r8, r10
    r8 = t132;

    // 0x180652bb0: mov r14, rdx
    r14 = v5541;

    // 0x180652bb3: xor r14, r10
    r14 = t133;

    // 0x180652bb6: imul r14, r10
    r14 = t134;

    // 0x180652bba: mov rcx, r14
    rcx = v5680;

    // 0x180652bbd: shr rcx, 0x3c
    rcx = t135;

    // 0x180652bc1: mov r15, r14
    r15 = v5680;

    // 0x180652bc4: shr r15, 0x20
    r15 = t136;

    // 0x180652bc8: shr r15, cl
    r15 = t137;

    // 0x180652bcb: xor r15, r14
    r15 = t138;

    // 0x180652bce: imul r15, r10
    r15 = t139;

    // 0x180652bd2: xor r15, r9
    r15 = t140;

    // 0x180652bdf: xor rcx, r15
    rcx = t141;

    // 0x180652be9: mov rax, rbx
    rax = v4246;

    // 0x180652bf3: add r15, rsi
    r15 = v5518;

    // 0x180652c00: sub r13, r15
    r13 = t142;

    // 0x180652c12: or rcx, r8
    rcx = t143;

    // 0x180652c15: sete r8b
    r8 = t144;

    // 0x180652c23: mov r14, rdx
    r14 = v5541;

    // 0x180652c26: xor r14, r10
    r14 = t145;

    // 0x180652c29: imul r14, r10
    r14 = t146;

    // 0x180652c2d: mov rcx, r14
    rcx = v5808;

    // 0x180652c30: shr rcx, 0x3c
    rcx = t147;

    // 0x180652c34: mov r12, r14
    r12 = v5808;

    // 0x180652c37: shr r12, 0x20
    r12 = t148;

    // 0x180652c3b: shr r12, cl
    r12 = t149;

    // 0x180652c3e: mov rcx, qword ptr [rbp - 8]
    rcx = v4029;

    // 0x180652c52: and r8b, al
    r8 = t150;

    // 0x180652c55: xor r12, r14
    r12 = t151;

    // 0x180652c58: imul r12, r10
    r12 = t152;

    // 0x180652c5c: xor r12, r9
    r12 = t153;

    // 0x180652c76: mov rax, qword ptr [rbp - 0x30]
    rax = v4248;

    // 0x180652c83: sete al
    rax = t154;

    // 0x180652c8c: mov rbx, rax
    rbx = v5897;

    // 0x180652c99: xor rdx, rsi
    rdx = t155;

    // 0x180652c9c: imul rdx, rsi
    rdx = t156;

    // 0x180652ca0: mov rcx, rdx
    rcx = v5915;

    // 0x180652ca3: shr rcx, 0x3c
    rcx = t157;

    // 0x180652ca7: mov rax, rdx
    rax = v5915;

    // 0x180652caa: shr rax, 0x20
    rax = t158;

    // 0x180652cae: shr rax, cl
    rax = t159;

    // 0x180652cb1: xor rax, rdx
    rax = t160;

    // 0x180652cb4: imul rax, rsi
    rax = t161;

    // 0x180652cb8: xor rax, r9
    rax = t162;

    // 0x180652cbf: mov rcx, rax
    rcx = v5955;

    // 0x180652cc2: sub rcx, qword ptr [rbp - 0x28]
    rcx = t163;

    // 0x180652cc6: sub rcx, r11
    rcx = v5975;

    // 0x180652cc9: sub rcx, rdi
    rcx = v5983;

    // 0x180652ccc: sub rcx, r13
    rcx = v5991;

    // 0x180652cd9: add rax, rcx
    rax = t164;

    // 0x180652cdc: add r15, qword ptr [rbp - 0xe0]
    r15 = t165;

    // 0x180652ce3: add r15, r13
    r15 = v6017;

    // 0x180652cf0: add rcx, r15
    rcx = t166;

    // 0x180652cfb: add rcx, rax
    rcx = v6035;

    // 0x180652d02: mov rax, qword ptr [rbp - 0x48]
    rax = v3411;

    // 0x180652d06: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4050;

    // 0x180652d0a: sub rdx, rax
    rdx = v6079;

    // 0x180652d12: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3048;

    // 0x180652d16: sub rcx, rax
    rcx = v6093;

    // 0x180652d19: add rax, rdx
    rax = v6089;

    // 0x180652d1c: sub rcx, rdx
    rcx = v6095;

    // 0x180652d1f: mov r8, qword ptr [rbp - 0x90]
    r8 = v5771;

    // 0x180652d26: mov rdx, r8
    rdx = v6119;

    // 0x180652d29: mov r11, qword ptr [rbp - 0x80]
    r11 = v5386;

    // 0x180652d2d: or rdx, r11
    rdx = v6123;

    // 0x180652d30: or rbx, qword ptr [rbp - 0x18]
    rbx = v5459;

    // 0x180652d34: mov rdi, qword ptr [rbp - 0x98]
    rdi = v4958;

    // 0x180652d3b: or rdx, rdi
    rdx = v6139;

    // 0x180652d3e: or rdx, rbx
    rdx = v6141;

    // 0x180652d45: imul rcx, rdx
    rcx = t167;

    // 0x180652d49: add rcx, rax
    rcx = v6166;

    // 0x180652d5a: mov rdx, qword ptr [rbp - 0x88]
    rdx = v4142;

    // 0x180652d73: mov r9, rdx
    r9 = v6191;

    // 0x180652d7b: mov edx, dword ptr [rbp - 0xd8]
    rdx = t168;

    // 0x180652d81: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3061;

    // 0x180652d85: sub rsi, rdx
    rsi = t169;

    // 0x180652d90: or r13, rdi
    r13 = v6139;

    // 0x180652d93: mov rcx, r13
    rcx = v6245;

    // 0x180652d96: imul rcx, rsi
    rcx = t170;

    // 0x180652d9a: xor rax, qword ptr [rbp - 0xd0]
    rax = t171;

    // 0x180652da1: sub rax, rdx
    rax = t172;

    // 0x180652da4: add rdx, rcx
    rdx = t173;

    // 0x180652da7: sub rax, rcx
    rax = t174;

    // 0x180652daa: sub rsi, rcx
    rsi = t175;

    // 0x180652db1: add rdx, rax
    rdx = v6273;

    // 0x180652db4: mov rcx, rsi
    rcx = v6289;

    // 0x180652db7: sub rcx, rax
    rcx = v6309;

    // 0x180652dba: or rbx, r8
    rbx = v6119;

    // 0x180652dc5: add rcx, rdx
    rcx = v6301;

    // 0x180652dcc: mov r8, qword ptr [rbp - 0x60]
    r8 = v2796;

    // 0x180652dd0: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3098;

    // 0x180652dd4: sub rsi, r8
    rsi = t176;

    // 0x180652dd7: mov rax, r13
    rax = v6245;

    // 0x180652dda: imul rax, rsi
    rax = t177;

    // 0x180652dde: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3152;

    // 0x180652de5: sub rcx, r8
    rcx = t178;

    // 0x180652de8: sub rcx, rax
    rcx = t179;

    // 0x180652deb: mov rdx, rsi
    rdx = v6364;

    // 0x180652dee: sub rdx, rax
    rdx = t180;

    // 0x180652df1: add rax, r8
    rax = t181;

    // 0x180652df8: add rax, rcx
    rax = v6406;

    // 0x180652dfb: sub rdx, rcx
    rdx = v6398;

    // 0x180652e02: add rdx, rax
    rdx = v6418;

    // 0x180652e1d: mov r12, qword ptr [rbp - 0x50]
    r12 = v3111;

    // 0x180652e21: sub r12, rax
    r12 = t182;

    // 0x180652e2e: add r12, rax
    r12 = t183;

    // 0x180652e31: imul r13, r12
    r13 = t184;

    // 0x180652e3f: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3798;

    // 0x180652e46: mov r14, rcx
    r14 = v6503;

    // 0x180652e4c: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3952;

    // 0x180652e57: mov r8, rcx
    r8 = v6503;

    // 0x180652e5a: mov r15, rax
    r15 = v6516;

    // 0x180652e64: mov rdx, r10
    rdx = v5889;

    // 0x180652e6e: mov rbx, r10
    rbx = v5889;

    // 0x180652e77: sub rax, r10
    rax = v6516;

    // 0x180652e7a: mov r9, rax
    r9 = v6577;

    // 0x180652e80: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3636;

    // 0x180652e87: mov rdx, rcx
    rdx = v6594;

    // 0x180652e90: sub rax, rcx
    rax = v6577;

    // 0x180652e93: mov r11, rcx
    r11 = v6594;

    // 0x180652e96: mov r10, rax
    r10 = v6613;

    // 0x180652ea3: mov rdi, r8
    rdi = v6518;

    // 0x180652eaa: mov rcx, rsi
    rcx = v6514;

    // 0x180652eb1: mov r8, r11
    r8 = v6621;

    // 0x180652ebc: mov r11, qword ptr [rbp - 8]
    r11 = v5889;

    // 0x180652eed: mov rdi, qword ptr [rbp - 0x108]
    rdi = v2673;

    // 0x180652ef4: mov r8, qword ptr [rbp - 0x10]
    r8 = v6058;

    // 0x180652efb: mov r8, qword ptr [rbp - 0x68]
    r8 = v6170;

    // 0x180652f03: mov r8, qword ptr [rbp - 0x70]
    r8 = v6341;

    // 0x180652f0b: mov r8, qword ptr [rbp - 0x78]
    r8 = v6438;

    // 0x180652f24: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v6459;

    // 0x180652f2b: add rdx, r13
    rdx = t185;

    // 0x180652f2e: sub rax, rdx
    rax = t186;

    // 0x180652f3b: add rax, rsi
    rax = t187;

    // 0x180652f42: add rax, rcx
    rax = v6903;

    // 0x180652f45: sub r12, r13
    r12 = t188;

    // 0x180652f48: mov r13, qword ptr [rbp - 0x80]
    r13 = v5386;

    // 0x180652f50: sub r12, rax
    r12 = v6926;

    // 0x180652f53: add rax, rdx
    rax = v6885;

    // 0x180652f60: add rcx, rax
    rcx = t189;

    // 0x180652f63: mov r10, qword ptr [rbp - 0x40]
    r10 = v6319;

    // 0x180652f6b: add rcx, r12
    rcx = v6958;

    // 0x180652f6e: mov r12, rdi
    r12 = v6781;

    // 0x180652f78: mov rax, qword ptr [rbp - 0xa0]
    rax = v3126;

    // 0x180652f7f: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3952;

    // 0x180652f86: sub rax, rcx
    rax = v6993;

    // 0x180652f89: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4893;

    // 0x180652f8d: mov r9, qword ptr [rbp - 0x48]
    r9 = v6148;

    // 0x180652f91: or r9, rdx
    r9 = t190;

    // 0x180652f94: imul rax, r9
    rax = t191;

    // 0x180652f98: add rax, rcx
    rax = v7016;

    // 0x180652fa2: mov rax, qword ptr [rbp - 0x60]
    rax = v2796;

    // 0x180652fa6: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3283;

    // 0x180652fad: sub rax, rcx
    rax = v7039;

    // 0x180652fb0: imul rax, r9
    rax = t192;

    // 0x180652fb4: add rax, rcx
    rax = v7051;

    // 0x180652fbe: mov rax, qword ptr [rbp - 0xc8]
    rax = v3152;

    // 0x180652fc5: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3636;

    // 0x180652fcc: sub rax, rsi
    rax = v7074;

    // 0x180652fcf: imul rax, r9
    rax = t193;

    // 0x180652fd3: add rax, rsi
    rax = v7086;

    // 0x180652fdd: mov rax, qword ptr [rbp - 0xd0]
    rax = v3165;

    // 0x180652fe4: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3475;

    // 0x180652feb: sub rax, rcx
    rax = v7109;

    // 0x180652fee: imul rax, r9
    rax = t194;

    // 0x180652ff2: add rax, rcx
    rax = v7121;

    // 0x180652ffc: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3178;

    // 0x180653003: mov rax, rcx
    rax = v7144;

    // 0x180653006: mov r11, qword ptr [rbp - 0xb8]
    r11 = v3798;

    // 0x18065300d: sub rax, r11
    rax = v7146;

    // 0x180653010: imul rax, r9
    rax = t195;

    // 0x180653014: add rax, r11
    rax = v7158;

    // 0x18065301e: mov ecx, ecx
    rcx = t196;

    // 0x180653020: mov r15, qword ptr [rbp - 8]
    r15 = v5889;

    // 0x180653024: mov rax, r15
    rax = v7184;

    // 0x180653027: sub rax, rcx
    rax = t197;

    // 0x18065302a: imul rax, rdx
    rax = v7188;

    // 0x18065302e: add rax, rcx
    rax = t198;

    // 0x180653031: add rsi, r15
    rsi = v7184;

    // 0x180653041: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3191;

    // 0x180653048: sub rdx, rax
    rdx = t199;

    // 0x18065304b: mov r14, qword ptr [rbp - 0x98]
    r14 = v4958;

    // 0x180653052: mov rcx, r14
    rcx = v7235;

    // 0x180653055: imul rcx, rdx
    rcx = t200;

    // 0x18065305d: mov r11, qword ptr [rbp - 0x28]
    r11 = v6687;

    // 0x180653069: add rax, rcx
    rax = t201;

    // 0x18065306c: sub rsi, rax
    rsi = t202;

    // 0x18065306f: add rsi, r11
    rsi = v7276;

    // 0x180653072: sub rdx, rcx
    rdx = t203;

    // 0x180653079: sub rdx, rsi
    rdx = v7292;

    // 0x180653080: add rsi, rax
    rsi = v7268;

    // 0x180653083: add rsi, rdx
    rsi = v7316;

    // 0x18065308d: mov rax, qword ptr [rbp - 0xd8]
    rax = v3204;

    // 0x180653094: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3347;

    // 0x18065309b: sub rax, rcx
    rax = v7343;

    // 0x18065309e: imul rax, r9
    rax = t204;

    // 0x1806530a2: add rax, rcx
    rax = v7355;

    // 0x1806530b6: add rax, qword ptr [rbp - 0xf8]
    rax = t205;

    // 0x1806530bd: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v3023;

    // 0x1806530c4: mov rdx, rsi
    rdx = v7388;

    // 0x1806530c7: sub rdx, r15
    rdx = v7390;

    // 0x1806530ca: add rax, rdx
    rax = t206;

    // 0x1806530cd: add rdx, qword ptr [rbp - 0xf0]
    rdx = t207;

    // 0x1806530d4: imul rax, r14
    rax = t208;

    // 0x1806530d8: sub rdx, rax
    rdx = t209;

    // 0x1806530e5: add rcx, rdx
    rcx = t210;

    // 0x1806530f2: mov r11, qword ptr [rbp - 0x88]
    r11 = v4142;

    // 0x1806530fc: mov rbx, qword ptr [rbp - 0x130]
    rbx = v3085;

    // 0x180653123: add rsi, qword ptr [rbp - 0x38]
    rsi = t211;

    // 0x180653127: mov r10, qword ptr [rbp - 0x90]
    r10 = v5771;

    // 0x180653132: sub rsi, r8
    rsi = v7487;

    // 0x18065313f: add r9, rsi
    r9 = t212;

    // 0x180653142: mov rsi, qword ptr [rbp - 0x30]
    rsi = v5904;

    // 0x18065314a: or rsi, r10
    rsi = v7495;

    // 0x18065315a: sub r10, r15
    r10 = v7534;

    // 0x18065315d: lea r11, [rax + r15]
    r11 = v7416;

    // 0x180653161: sub r10, rax
    r10 = t213;

    // 0x180653164: mov r15, qword ptr [rbp - 0x18]
    r15 = v5459;

    // 0x18065316c: add r11, rcx
    r11 = v7549;

    // 0x18065316f: sub r10, rcx
    r10 = v7551;

    // 0x18065317c: add rax, r10
    rax = t214;

    // 0x180653183: add rax, r11
    rax = v7565;

    // 0x18065318e: add r8, rdx
    r8 = v7442;

    // 0x18065319e: add rax, r9
    rax = v7624;

    // 0x1806531a9: add rdi, qword ptr [rbp - 0x100]
    rdi = v7461;

    // 0x1806531c2: mov r8, qword ptr [rbp - 0x58]
    r8 = v4893;

    // 0x1806531c6: imul rax, r8
    rax = v7670;

    // 0x1806531d4: imul r8, rcx
    r8 = v7678;

    // 0x1806531e6: imul rdx, r14
    rdx = t215;

    // 0x1806531ea: sub r8, rdx
    r8 = t216;

    // 0x1806531f7: add rdi, r8
    rdi = t217;

    // 0x1806531fe: sub r8, rdi
    r8 = v7692;

    // 0x180653201: add rcx, r8
    rcx = t218;

    // 0x180653208: sub r8, rcx
    r8 = v7714;

    // 0x18065320b: mov r9, r8
    r9 = v7734;

    // 0x180653218: add r8, r9
    r8 = t219;

    // 0x180653222: add rax, rdx
    rax = t220;

    // 0x180653225: add rax, rdi
    rax = v7766;

    // 0x180653228: add rax, rcx
    rax = v7774;

    // 0x18065322b: add rax, r8
    rax = v7782;

    // 0x180653238: add rcx, rax
    rcx = t221;

    // 0x18065323b: add rcx, qword ptr [rbp - 0x10]
    rcx = t222;

    // 0x180653246: pop rbp
    rbp = v2057;

    // 0x180394cfd: mov rsp, r12
    rsp = v6980;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6796;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6809;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6822;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6972;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7020;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7055;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v7090;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7125;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v7162;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7324;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v7359;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180394d0d: call qword ptr [rax + 0x80]
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t223;
    *(uint8_t*)0x7fff001fee4e = t224;
    *(uint8_t*)0x7fff001fee4d = t225;
    *(uint8_t*)0x7fff001fee4c = t226;
    *(uint8_t*)0x7fff001fee4b = t227;
    *(uint8_t*)0x7fff001fee4a = t228;
    *(uint8_t*)0x7fff001fee49 = t229;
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
    *(uint8_t*)0x7fff001fee7f = t230;
    *(uint8_t*)0x7fff001fee7e = t231;
    *(uint8_t*)0x7fff001fee7d = t232;
    *(uint8_t*)0x7fff001fee7c = t233;
    *(uint8_t*)0x7fff001fee7b = t234;
    *(uint8_t*)0x7fff001fee7a = t235;
    *(uint8_t*)0x7fff001fee79 = t236;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t237;
    *(uint8_t*)0x7fff001fee26 = t238;
    *(uint8_t*)0x7fff001fee25 = t239;
    *(uint8_t*)0x7fff001fee24 = t240;
    *(uint8_t*)0x7fff001fee23 = t241;
    *(uint8_t*)0x7fff001fee22 = t242;
    *(uint8_t*)0x7fff001fee21 = t243;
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
    *(uint8_t*)0x7fff001feebf = t244;
    *(uint8_t*)0x7fff001feebe = t245;
    *(uint8_t*)0x7fff001feebd = t246;
    *(uint8_t*)0x7fff001feebc = t247;
    *(uint8_t*)0x7fff001feebb = t248;
    *(uint8_t*)0x7fff001feeba = t249;
    *(uint8_t*)0x7fff001feeb9 = t250;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t251;
    *(uint8_t*)0x7fff001feec6 = t252;
    *(uint8_t*)0x7fff001feec5 = t253;
    *(uint8_t*)0x7fff001feec4 = t254;
    *(uint8_t*)0x7fff001feec3 = t255;
    *(uint8_t*)0x7fff001feec2 = t256;
    *(uint8_t*)0x7fff001feec1 = t257;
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
    *(uint8_t*)0x7fff001feee7 = t258;
    *(uint8_t*)0x7fff001feee6 = t259;
    *(uint8_t*)0x7fff001feee5 = t260;
    *(uint8_t*)0x7fff001feee4 = t261;
    *(uint8_t*)0x7fff001feee3 = t262;
    *(uint8_t*)0x7fff001feee2 = t263;
    *(uint8_t*)0x7fff001feee1 = t264;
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
    *(uint8_t*)0x7fff001feeff = t265;
    *(uint8_t*)0x7fff001feefe = t266;
    *(uint8_t*)0x7fff001feefd = t267;
    *(uint8_t*)0x7fff001feefc = t268;
    *(uint8_t*)0x7fff001feefb = t269;
    *(uint8_t*)0x7fff001feefa = t270;
    *(uint8_t*)0x7fff001feef9 = t271;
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
    *(uint8_t*)0x7fff001fef0f = t272;
    *(uint8_t*)0x7fff001fef0e = t273;
    *(uint8_t*)0x7fff001fef0d = t274;
    *(uint8_t*)0x7fff001fef0c = t275;
    *(uint8_t*)0x7fff001fef0b = t276;
    *(uint8_t*)0x7fff001fef0a = t277;
    *(uint8_t*)0x7fff001fef09 = t278;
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
    *(uint8_t*)0x7fff001fef37 = t279;
    *(uint8_t*)0x7fff001fef36 = t280;
    *(uint8_t*)0x7fff001fef35 = t281;
    *(uint8_t*)0x7fff001fef34 = t282;
    *(uint8_t*)0x7fff001fef33 = t283;
    *(uint8_t*)0x7fff001fef32 = t284;
    *(uint8_t*)0x7fff001fef31 = t285;
    *(uint64_t*)0x7fff001fef30 = v2247;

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
    *(uint8_t*)0x7fff001fef67 = t286;
    *(uint8_t*)0x7fff001fef66 = t287;
    *(uint8_t*)0x7fff001fef65 = t288;
    *(uint8_t*)0x7fff001fef64 = t289;
    *(uint8_t*)0x7fff001fef63 = t290;
    *(uint8_t*)0x7fff001fef62 = t291;
    *(uint8_t*)0x7fff001fef61 = t292;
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
    *(uint8_t*)0x7fff001fef7f = t293;
    *(uint8_t*)0x7fff001fef7e = t294;
    *(uint8_t*)0x7fff001fef7d = t295;
    *(uint8_t*)0x7fff001fef7c = t296;
    *(uint8_t*)0x7fff001fef7b = t297;
    *(uint8_t*)0x7fff001fef7a = t298;
    *(uint8_t*)0x7fff001fef79 = t299;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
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
    *(uint8_t*)0x7fff001fefbf = t300;
    *(uint8_t*)0x7fff001fefbe = t301;
    *(uint8_t*)0x7fff001fefbd = t302;
    *(uint8_t*)0x7fff001fefbc = t303;
    *(uint8_t*)0x7fff001fefbb = t304;
    *(uint8_t*)0x7fff001fefba = t305;
    *(uint8_t*)0x7fff001fefb9 = t306;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803ee520: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1800e1e86: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1800e1e97: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1806521f6: push rbp
    *(uint8_t*)0x7fff001fee37 = t300;
    *(uint8_t*)0x7fff001fee36 = t301;
    *(uint8_t*)0x7fff001fee35 = t302;
    *(uint8_t*)0x7fff001fee34 = t303;
    *(uint8_t*)0x7fff001fee33 = t304;
    *(uint8_t*)0x7fff001fee32 = t305;
    *(uint8_t*)0x7fff001fee31 = t306;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180652214: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t307;
    *(uint8_t*)0x7fff001fedd6 = t308;
    *(uint8_t*)0x7fff001fedd5 = t309;
    *(uint8_t*)0x7fff001fedd4 = t310;
    *(uint8_t*)0x7fff001fedd3 = t311;
    *(uint8_t*)0x7fff001fedd2 = t312;
    *(uint8_t*)0x7fff001fedd1 = t313;
    *(uint64_t*)0x7fff001fedd0 = v2796;

    // 0x180652237: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x19f6d192ce03ade1;

    // 0x18065224b: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x19f6d192ce03ade2;

    // 0x180652280: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xfa9d11a0f3735774;

    // 0x1806522f2: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0xd3;
    *(uint8_t*)0x7fff001fed56 = 0x53;
    *(uint8_t*)0x7fff001fed55 = 0x47;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x31;
    *(uint8_t*)0x7fff001fed52 = 0x4c;
    *(uint8_t*)0x7fff001fed51 = 0x1e;
    *(uint64_t*)0x7fff001fed50 = v3023;

    // 0x180652305: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t314;
    *(uint8_t*)0x7fff001fedce = t315;
    *(uint8_t*)0x7fff001fedcd = t316;
    *(uint8_t*)0x7fff001fedcc = t317;
    *(uint8_t*)0x7fff001fedcb = t318;
    *(uint8_t*)0x7fff001fedca = t319;
    *(uint8_t*)0x7fff001fedc9 = t320;
    *(uint64_t*)0x7fff001fedc8 = v3048;

    // 0x18065230e: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t321;
    *(uint8_t*)0x7fff001fedc6 = t322;
    *(uint8_t*)0x7fff001fedc5 = t323;
    *(uint8_t*)0x7fff001fedc4 = t324;
    *(uint8_t*)0x7fff001fedc3 = t325;
    *(uint8_t*)0x7fff001fedc2 = t326;
    *(uint8_t*)0x7fff001fedc1 = t327;
    *(uint64_t*)0x7fff001fedc0 = v3061;

    // 0x180652312: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xee;
    *(uint64_t*)0x7fff001fed28 = v2673;

    // 0x18065231e: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint8_t*)0x7fff001fed03 = 0x7f;
    *(uint8_t*)0x7fff001fed02 = 0xff;
    *(uint8_t*)0x7fff001fed01 = 0xb6;
    *(uint64_t*)0x7fff001fed00 = v3085;

    // 0x18065232a: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t328;
    *(uint8_t*)0x7fff001fedbe = t329;
    *(uint8_t*)0x7fff001fedbd = t330;
    *(uint8_t*)0x7fff001fedbc = t331;
    *(uint8_t*)0x7fff001fedbb = t332;
    *(uint8_t*)0x7fff001fedba = t333;
    *(uint8_t*)0x7fff001fedb9 = t334;
    *(uint64_t*)0x7fff001fedb8 = v3098;

    // 0x180652336: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t335;
    *(uint8_t*)0x7fff001fede6 = t336;
    *(uint8_t*)0x7fff001fede5 = t337;
    *(uint8_t*)0x7fff001fede4 = t338;
    *(uint8_t*)0x7fff001fede3 = t339;
    *(uint8_t*)0x7fff001fede2 = t340;
    *(uint8_t*)0x7fff001fede1 = t341;
    *(uint64_t*)0x7fff001fede0 = v3111;

    // 0x180652349: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t342;
    *(uint8_t*)0x7fff001fed96 = t343;
    *(uint8_t*)0x7fff001fed95 = t344;
    *(uint8_t*)0x7fff001fed94 = t345;
    *(uint8_t*)0x7fff001fed93 = t346;
    *(uint8_t*)0x7fff001fed92 = t347;
    *(uint8_t*)0x7fff001fed91 = t348;
    *(uint64_t*)0x7fff001fed90 = v3126;

    // 0x180652357: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t349;
    *(uint8_t*)0x7fff001fee26 = t350;
    *(uint8_t*)0x7fff001fee25 = t351;
    *(uint8_t*)0x7fff001fee24 = t352;
    *(uint8_t*)0x7fff001fee23 = t353;
    *(uint8_t*)0x7fff001fee22 = t354;
    *(uint8_t*)0x7fff001fee21 = t355;
    *(uint64_t*)0x7fff001fee20 = v3139;

    // 0x180652362: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x60;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x4;
    *(uint64_t*)0x7fff001fed68 = v3152;

    // 0x180652370: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = t356;
    *(uint8_t*)0x7fff001fed66 = t357;
    *(uint8_t*)0x7fff001fed65 = t358;
    *(uint8_t*)0x7fff001fed64 = t359;
    *(uint8_t*)0x7fff001fed63 = t360;
    *(uint8_t*)0x7fff001fed62 = t361;
    *(uint8_t*)0x7fff001fed61 = t362;
    *(uint64_t*)0x7fff001fed60 = v3165;

    // 0x18065237e: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = t363;
    *(uint8_t*)0x7fff001fed16 = t364;
    *(uint8_t*)0x7fff001fed15 = t365;
    *(uint8_t*)0x7fff001fed14 = t366;
    *(uint8_t*)0x7fff001fed13 = t367;
    *(uint8_t*)0x7fff001fed12 = t368;
    *(uint8_t*)0x7fff001fed11 = t369;
    *(uint64_t*)0x7fff001fed10 = v3178;

    // 0x18065238c: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3191;

    // 0x18065239a: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = t370;
    *(uint8_t*)0x7fff001fed5e = t371;
    *(uint8_t*)0x7fff001fed5d = t372;
    *(uint8_t*)0x7fff001fed5c = t373;
    *(uint8_t*)0x7fff001fed5b = t374;
    *(uint8_t*)0x7fff001fed5a = t375;
    *(uint8_t*)0x7fff001fed59 = t376;
    *(uint64_t*)0x7fff001fed58 = v3204;

    // 0x1806523ab: mov qword ptr [r10 + r8], r9
    *(uint8_t*)0x7fff001ff047 = t377;
    *(uint8_t*)0x7fff001ff046 = t378;
    *(uint8_t*)0x7fff001ff045 = t379;
    *(uint8_t*)0x7fff001ff044 = t380;
    *(uint8_t*)0x7fff001ff043 = t381;
    *(uint8_t*)0x7fff001ff042 = t382;
    *(uint8_t*)0x7fff001ff041 = t383;
    *(uint64_t*)0x7fff001ff040 = v3040;

    // 0x1806523ea: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3283;

    // 0x180652429: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3347;

    // 0x180652468: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3411;

    // 0x1806524a4: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3475;

    // 0x1806524f4: cmp r11, rax
    *(bytes<0>*)<sym> = 0xd8037212d85febd4;

    // 0x18065251f: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3636;

    // 0x180652550: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3259;

    // 0x18065259f: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3798;

    // 0x180652617: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3952;

    // 0x18065265f: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t384;
    *(uint8_t*)0x7fff001fee2e = t385;
    *(uint8_t*)0x7fff001fee2d = t386;
    *(uint8_t*)0x7fff001fee2c = t387;
    *(uint8_t*)0x7fff001fee2b = t388;
    *(uint8_t*)0x7fff001fee2a = t389;
    *(uint8_t*)0x7fff001fee29 = t390;
    *(uint64_t*)0x7fff001fee28 = v4029;

    // 0x180652670: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4050;

    // 0x18065268b: cmp r8d, r9d
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x18065269e: mov dword ptr [rbp - 0x38], eax
    *(uint32_t*)0x7fff001fedf8 = 0x1;

    // 0x1806526f9: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t391;
    *(uint8_t*)0x7fff001fee06 = t392;
    *(uint8_t*)0x7fff001fee05 = t393;
    *(uint8_t*)0x7fff001fee04 = t394;
    *(uint8_t*)0x7fff001fee03 = t395;
    *(uint8_t*)0x7fff001fee02 = t396;
    *(uint8_t*)0x7fff001fee01 = t397;
    *(uint64_t*)0x7fff001fee00 = v4248;

    // 0x18065282c: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xcd59fcd6ef09d3ef;

    // 0x18065292d: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4893;

    // 0x18065293e: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4666;

    // 0x18065295e: and ecx, r10d
    *(bytes<0>*)<sym> = t398;

    // 0x180652964: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t399;
    *(uint8_t*)0x7fff001fed9e = t400;
    *(uint8_t*)0x7fff001fed9d = t401;
    *(uint8_t*)0x7fff001fed9c = t402;
    *(uint8_t*)0x7fff001fed9b = t403;
    *(uint8_t*)0x7fff001fed9a = t404;
    *(uint8_t*)0x7fff001fed99 = t405;
    *(uint64_t*)0x7fff001fed98 = v4958;

    // 0x18065299a: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = t406;
    *(uint8_t*)0x7fff001fed3e = t407;
    *(uint8_t*)0x7fff001fed3d = t408;
    *(uint8_t*)0x7fff001fed3c = t409;
    *(uint8_t*)0x7fff001fed3b = t410;
    *(uint8_t*)0x7fff001fed3a = t411;
    *(uint8_t*)0x7fff001fed39 = t412;
    *(uint64_t*)0x7fff001fed38 = v5029;

    // 0x180652aaa: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = 0xb3;
    *(uint8_t*)0x7fff001fedae = 0x75;
    *(uint8_t*)0x7fff001fedad = 0xe1;
    *(uint8_t*)0x7fff001fedac = 0xa5;
    *(uint8_t*)0x7fff001fedab = 0x83;
    *(uint8_t*)0x7fff001fedaa = 0x9f;
    *(uint8_t*)0x7fff001feda9 = 0xd6;
    *(uint64_t*)0x7fff001feda8 = v4142;

    // 0x180652ace: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5386;

    // 0x180652b08: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5459;

    // 0x180652b16: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t413;
    *(uint8_t*)0x7fff001fed46 = t414;
    *(uint8_t*)0x7fff001fed45 = t415;
    *(uint8_t*)0x7fff001fed44 = t416;
    *(uint8_t*)0x7fff001fed43 = t417;
    *(uint8_t*)0x7fff001fed42 = t418;
    *(uint8_t*)0x7fff001fed41 = t419;
    *(uint64_t*)0x7fff001fed40 = v5490;

    // 0x180652b26: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = t420;
    *(uint8_t*)0x7fff001fee0e = t421;
    *(uint8_t*)0x7fff001fee0d = t422;
    *(uint8_t*)0x7fff001fee0c = t423;
    *(uint8_t*)0x7fff001fee0b = t424;
    *(uint8_t*)0x7fff001fee0a = t425;
    *(uint8_t*)0x7fff001fee09 = t426;
    *(uint64_t*)0x7fff001fee08 = v5376;

    // 0x180652c07: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5771;

    // 0x180652c4f: mov dword ptr [rsi + rcx], ebx
    *(uint8_t*)0x1b = 0x0;
    *(uint8_t*)0x1a = 0x0;
    *(uint8_t*)0x19 = 0x0;
    *(uint8_t*)0x18 = 0x1;
    *(uint32_t*)0x18 = 0x1;

    // 0x180652c69: cmp r12, rcx
    *(bytes<0>*)<sym> = t427;

    // 0x180652cbb: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t428;
    *(uint8_t*)0x7fff001fedfe = t429;
    *(uint8_t*)0x7fff001fedfd = t430;
    *(uint8_t*)0x7fff001fedfc = t431;
    *(uint8_t*)0x7fff001fedfb = t432;
    *(uint8_t*)0x7fff001fedfa = t433;
    *(uint8_t*)0x7fff001fedf9 = t434;
    *(uint64_t*)0x7fff001fedf8 = v5955;

    // 0x180652cf3: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5904;

    // 0x180652cfe: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t435;
    *(uint8_t*)0x7fff001fee26 = t436;
    *(uint8_t*)0x7fff001fee25 = t437;
    *(uint8_t*)0x7fff001fee24 = t438;
    *(uint8_t*)0x7fff001fee23 = t439;
    *(uint8_t*)0x7fff001fee22 = t440;
    *(uint8_t*)0x7fff001fee21 = t441;
    *(uint64_t*)0x7fff001fee20 = v6058;

    // 0x180652d41: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t442;
    *(uint8_t*)0x7fff001fedee = t443;
    *(uint8_t*)0x7fff001feded = t444;
    *(uint8_t*)0x7fff001fedec = t445;
    *(uint8_t*)0x7fff001fedeb = t403;
    *(uint8_t*)0x7fff001fedea = t404;
    *(uint8_t*)0x7fff001fede9 = t405;
    *(uint64_t*)0x7fff001fede8 = v6148;

    // 0x180652d4c: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t446;
    *(uint8_t*)0x7fff001fedce = t447;
    *(uint8_t*)0x7fff001fedcd = t448;
    *(uint8_t*)0x7fff001fedcc = t449;
    *(uint8_t*)0x7fff001fedcb = t450;
    *(uint8_t*)0x7fff001fedca = t451;
    *(uint8_t*)0x7fff001fedc9 = t452;
    *(uint64_t*)0x7fff001fedc8 = v6170;

    // 0x180652d7b: mov edx, dword ptr [rbp - 0xd8]
    *(bytes<0>*)<sym> = t453;

    // 0x180652dc1: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6319;

    // 0x180652dc8: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t454;
    *(uint8_t*)0x7fff001fedc6 = t455;
    *(uint8_t*)0x7fff001fedc5 = t456;
    *(uint8_t*)0x7fff001fedc4 = t457;
    *(uint8_t*)0x7fff001fedc3 = t458;
    *(uint8_t*)0x7fff001fedc2 = t459;
    *(uint8_t*)0x7fff001fedc1 = t460;
    *(uint64_t*)0x7fff001fedc0 = v6341;

    // 0x180652e05: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t461;
    *(uint8_t*)0x7fff001fedbe = t462;
    *(uint8_t*)0x7fff001fedbd = t463;
    *(uint8_t*)0x7fff001fedbc = t464;
    *(uint8_t*)0x7fff001fedbb = t465;
    *(uint8_t*)0x7fff001fedba = t466;
    *(uint8_t*)0x7fff001fedb9 = t467;
    *(uint64_t*)0x7fff001fedb8 = v6438;

    // 0x180652e16: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0xcb;
    *(uint8_t*)0x7fff001fed4e = 0xd5;
    *(uint8_t*)0x7fff001fed4d = 0x1;
    *(uint8_t*)0x7fff001fed4c = 0x6c;
    *(uint8_t*)0x7fff001fed4b = 0x3e;
    *(uint8_t*)0x7fff001fed4a = 0xb8;
    *(uint8_t*)0x7fff001fed49 = 0xa;
    *(uint64_t*)0x7fff001fed48 = v6459;

    // 0x180652e60: mov qword ptr [rbp - 8], r10
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5889;

    // 0x180652e6a: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6542;

    // 0x180652eb8: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6667;

    // 0x180652ec4: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6687;

    // 0x180652eca: cmp r14, r15
    *(bytes<0>*)<sym> = v6507;

    // 0x180652ed4: cmp r9, r10
    *(bytes<0>*)<sym> = v6587;

    // 0x180652edb: cmp rdx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180652eea: cmp r9, r15
    *(bytes<0>*)<sym> = v6587;

    // 0x180652ef8: mov qword ptr [rdi], r8
    *(uint8_t*)0x7fff001fee47 = t468;
    *(uint8_t*)0x7fff001fee46 = t469;
    *(uint8_t*)0x7fff001fee45 = t470;
    *(uint8_t*)0x7fff001fee44 = t471;
    *(uint8_t*)0x7fff001fee43 = t472;
    *(uint8_t*)0x7fff001fee42 = t473;
    *(uint8_t*)0x7fff001fee41 = t474;
    *(uint64_t*)0x7fff001fee40 = v6783;

    // 0x180652eff: mov qword ptr [rdi + 8], r8
    *(uint8_t*)0x7fff001fee4f = t475;
    *(uint8_t*)0x7fff001fee4e = t476;
    *(uint8_t*)0x7fff001fee4d = t477;
    *(uint8_t*)0x7fff001fee4c = t478;
    *(uint8_t*)0x7fff001fee4b = t479;
    *(uint8_t*)0x7fff001fee4a = t480;
    *(uint8_t*)0x7fff001fee49 = t481;
    *(uint64_t*)0x7fff001fee48 = v6796;

    // 0x180652f07: mov qword ptr [rdi + 0x38], r8
    *(uint8_t*)0x7fff001fee7f = t482;
    *(uint8_t*)0x7fff001fee7e = t483;
    *(uint8_t*)0x7fff001fee7d = t484;
    *(uint8_t*)0x7fff001fee7c = t485;
    *(uint8_t*)0x7fff001fee7b = t486;
    *(uint8_t*)0x7fff001fee7a = t487;
    *(uint8_t*)0x7fff001fee79 = t488;
    *(uint64_t*)0x7fff001fee78 = v6809;

    // 0x180652f0f: mov qword ptr [rdi + 0x78], r8
    *(uint8_t*)0x7fff001feebf = t489;
    *(uint8_t*)0x7fff001feebe = t490;
    *(uint8_t*)0x7fff001feebd = t491;
    *(uint8_t*)0x7fff001feebc = t492;
    *(uint8_t*)0x7fff001feebb = t493;
    *(uint8_t*)0x7fff001feeba = t494;
    *(uint8_t*)0x7fff001feeb9 = t495;
    *(uint64_t*)0x7fff001feeb8 = v6822;

    // 0x180652f15: cmp rax, r10
    *(bytes<0>*)<sym> = v6640;

    // 0x180652f1b: cmp rbx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180652f71: mov qword ptr [rdi + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t496;
    *(uint8_t*)0x7fff001feec6 = t497;
    *(uint8_t*)0x7fff001feec5 = t498;
    *(uint8_t*)0x7fff001feec4 = t499;
    *(uint8_t*)0x7fff001feec3 = t500;
    *(uint8_t*)0x7fff001feec2 = t501;
    *(uint8_t*)0x7fff001feec1 = t502;
    *(uint64_t*)0x7fff001feec0 = v6972;

    // 0x180652f9b: mov qword ptr [rdi + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = t503;
    *(uint8_t*)0x7fff001feefe = t504;
    *(uint8_t*)0x7fff001feefd = t505;
    *(uint8_t*)0x7fff001feefc = t506;
    *(uint8_t*)0x7fff001feefb = t507;
    *(uint8_t*)0x7fff001feefa = t508;
    *(uint8_t*)0x7fff001feef9 = t509;
    *(uint64_t*)0x7fff001feef8 = v7020;

    // 0x180652fb7: mov qword ptr [rdi + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t510;
    *(uint8_t*)0x7fff001fef36 = t511;
    *(uint8_t*)0x7fff001fef35 = t512;
    *(uint8_t*)0x7fff001fef34 = t513;
    *(uint8_t*)0x7fff001fef33 = t514;
    *(uint8_t*)0x7fff001fef32 = t515;
    *(uint8_t*)0x7fff001fef31 = t516;
    *(uint64_t*)0x7fff001fef30 = v7055;

    // 0x180652fd6: mov qword ptr [rdi + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t517;
    *(uint8_t*)0x7fff001fef3e = t518;
    *(uint8_t*)0x7fff001fef3d = t519;
    *(uint8_t*)0x7fff001fef3c = t520;
    *(uint8_t*)0x7fff001fef3b = t521;
    *(uint8_t*)0x7fff001fef3a = t522;
    *(uint8_t*)0x7fff001fef39 = t523;
    *(uint64_t*)0x7fff001fef38 = v7090;

    // 0x180652ff5: mov qword ptr [rdi + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t524;
    *(uint8_t*)0x7fff001fef66 = t525;
    *(uint8_t*)0x7fff001fef65 = t526;
    *(uint8_t*)0x7fff001fef64 = t527;
    *(uint8_t*)0x7fff001fef63 = t528;
    *(uint8_t*)0x7fff001fef62 = t529;
    *(uint8_t*)0x7fff001fef61 = t530;
    *(uint64_t*)0x7fff001fef60 = v7125;

    // 0x180653017: mov qword ptr [rdi + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t531;
    *(uint8_t*)0x7fff001fef7e = t532;
    *(uint8_t*)0x7fff001fef7d = t533;
    *(uint8_t*)0x7fff001fef7c = t534;
    *(uint8_t*)0x7fff001fef7b = t535;
    *(uint8_t*)0x7fff001fef7a = t536;
    *(uint8_t*)0x7fff001fef79 = t537;
    *(uint64_t*)0x7fff001fef78 = v7162;

    // 0x18065301e: mov ecx, ecx
    *(bytes<0>*)<sym> = t538;

    // 0x180653059: cmp rsi, qword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = v7218;

    // 0x180653086: mov qword ptr [rdi + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t539;
    *(uint8_t*)0x7fff001fefb6 = t540;
    *(uint8_t*)0x7fff001fefb5 = t541;
    *(uint8_t*)0x7fff001fefb4 = t542;
    *(uint8_t*)0x7fff001fefb3 = t543;
    *(uint8_t*)0x7fff001fefb2 = t544;
    *(uint8_t*)0x7fff001fefb1 = t545;
    *(uint64_t*)0x7fff001fefb0 = v7324;

    // 0x1806530a5: mov qword ptr [rdi + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t546;
    *(uint8_t*)0x7fff001fefbe = t547;
    *(uint8_t*)0x7fff001fefbd = t548;
    *(uint8_t*)0x7fff001fefbc = t549;
    *(uint8_t*)0x7fff001fefbb = t550;
    *(uint8_t*)0x7fff001fefba = t551;
    *(uint8_t*)0x7fff001fefb9 = t552;
    *(uint64_t*)0x7fff001fefb8 = v7359;

    // 0x180653186: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t553;
    *(uint8_t*)0x7fff001fefde = t554;
    *(uint8_t*)0x7fff001fefdd = t555;
    *(uint8_t*)0x7fff001fefdc = t556;
    *(uint8_t*)0x7fff001fefdb = t557;
    *(uint8_t*)0x7fff001fefda = t558;
    *(uint8_t*)0x7fff001fefd9 = t559;
    *(uint64_t*)0x7fff001fefd8 = v7595;

    // 0x1806531a1: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x85;
    *(uint8_t*)0x7fff001fefe6 = 0xc;
    *(uint8_t*)0x7fff001fefe5 = 0xaa;
    *(uint8_t*)0x7fff001fefe4 = 0x5;
    *(uint8_t*)0x7fff001fefe3 = 0xee;
    *(uint8_t*)0x7fff001fefe2 = 0x56;
    *(uint8_t*)0x7fff001fefe1 = 0xcf;
    *(uint64_t*)0x7fff001fefe0 = v7632;

    // 0x1806531b0: mov qword ptr [r12 + 0x1a8], rdi
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x80;
    *(uint8_t*)0x7fff001fefea = 0x3a;
    *(uint8_t*)0x7fff001fefe9 = 0xf6;
    *(uint64_t*)0x7fff001fefe8 = v7651;

    // 0x180394d00: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x4d;
    *(uint64_t*)0x7fff001fee38 = 0x180394d05;

    // 0x180394d0d: call qword ptr [rax + 0x80]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x4d;
    *(uint64_t*)0x7fff001feff8 = 0x180394d13;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t560;
    *(uint8_t*)0x0 = t560;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t561;
    *(uint8_t*)0x0 = t561;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t562;
    *(uint8_t*)0x0 = t562;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t563;
    *(uint8_t*)0x0 = t563;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t564;
    *(uint8_t*)0x0 = t564;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t565;
    *(uint8_t*)0x0 = t565;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t566;
    *(uint8_t*)0x0 = t566;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t567;
    *(uint8_t*)0x0 = t567;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t568;
    *(uint8_t*)0x0 = t568;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t569;
    *(uint8_t*)0x0 = t569;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t570;
    *(uint8_t*)0x0 = t570;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t571;
    *(uint8_t*)0x0 = t571;

    // 0x18: add dword ptr [rax], eax
    *(uint8_t*)0x3 = t572;
    *(uint8_t*)0x2 = t573;
    *(uint8_t*)0x1 = t574;
    *(uint8_t*)0x0 = t575;
    *(uint32_t*)0x0 = t576;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t577;
    *(uint8_t*)0x0 = t577;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t578;
    *(uint8_t*)0x0 = t578;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t579;
    *(uint8_t*)0x0 = t579;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t580;
    *(uint8_t*)0x0 = t580;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t581;
    *(uint8_t*)0x0 = t581;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t582;
    *(uint8_t*)0x0 = t582;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t583;
    *(uint8_t*)0x0 = t583;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t584;
    *(uint8_t*)0x0 = t584;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t585;
    *(uint8_t*)0x0 = t585;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t586;
    *(uint8_t*)0x0 = t586;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t587;
    *(uint8_t*)0x0 = t587;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t588;
    *(uint8_t*)0x0 = t588;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t589;
    *(uint8_t*)0x0 = t589;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t590;
    *(uint8_t*)0x0 = t590;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t591;
    *(uint8_t*)0x0 = t591;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t592;
    *(uint8_t*)0x0 = t592;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t593;
    *(uint8_t*)0x0 = t593;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t594;
    *(uint8_t*)0x0 = t594;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t595;
    *(uint8_t*)0x0 = t595;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t596;
    *(uint8_t*)0x0 = t596;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t597;
    *(uint8_t*)0x0 = t597;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t598;
    *(uint8_t*)0x0 = t598;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t599;
    *(uint8_t*)0x0 = t599;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t600;
    *(uint8_t*)0x0 = t600;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t601;
    *(uint8_t*)0x0 = t601;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t602;
    *(uint8_t*)0x0 = t602;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t603;
    *(uint8_t*)0x0 = t603;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t604;
    *(uint8_t*)0x0 = t604;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t605;
    *(uint8_t*)0x0 = t605;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t606;
    *(uint8_t*)0x0 = t606;

    // 0x56: add byte ptr [rax], al
    *(uint8_t*)0x0 = t607;
    *(uint8_t*)0x0 = t607;

    // 0x58: add byte ptr [rax], al
    *(uint8_t*)0x0 = t608;
    *(uint8_t*)0x0 = t608;

    // 0x5a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t609;
    *(uint8_t*)0x0 = t609;

    // 0x5c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t610;
    *(uint8_t*)0x0 = t610;

    // 0x5e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t611;
    *(uint8_t*)0x0 = t611;

    // 0x60: add byte ptr [rax], al
    *(uint8_t*)0x0 = t612;
    *(uint8_t*)0x0 = t612;

    // 0x62: add byte ptr [rax], al
    *(uint8_t*)0x0 = t613;
    *(uint8_t*)0x0 = t613;

    // 0x64: add byte ptr [rax], al
    *(uint8_t*)0x0 = t614;
    *(uint8_t*)0x0 = t614;

    // 0x66: add byte ptr [rax], al
    *(uint8_t*)0x0 = t615;
    *(uint8_t*)0x0 = t615;

    // 0x68: add byte ptr [rax], al
    *(uint8_t*)0x0 = t616;
    *(uint8_t*)0x0 = t616;

    // 0x6a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t617;
    *(uint8_t*)0x0 = t617;

    // 0x6c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t618;
    *(uint8_t*)0x0 = t618;
```
