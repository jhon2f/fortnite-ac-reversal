# Devirtualized pseudocode — chain bdll_1803c9ef9

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c9ef9` |
| seed | `0x13b2932ed0060c8b` |
| insns_emulated | `891` |
| expected_insns | `799` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 784 |
| raw mem_writes | 1095 |
| stmts after lifting | 1879 |
| constant-only writes before fold | 1038 |
| constant-only writes after fold  | 1038 |
| byte-stores coalesced | 101 |
| stmts killed by DCE | 476 |
| CSE duplicate RHS avoided | 13 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0x415490b3bbfec27a
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18014a1f0
```

## CSE common sub-expressions

```
    t1 = (v2861 - v2865)
    t2 = (v2846 - v2865)
    t3 = (v2963 - v3649)
    t4 = (v3766 + v3739)
    t5 = (v3821 + v3773)
    t6 = (v4258 ^ v4254)
    t7 = (v4260 * v4254)
    t8 = (v4271 >> 0x3c)
    t9 = (v4280 >> 0x20)
   t10 = (v4282 >> (zext<64>(extract<7:0>(v4273)) & 0x3f))
   t11 = (v4289 ^ v4267)
   t12 = (v4326 * v4254)
   t13 = (v4339 ^ v4337)
   t14 = (v4343 * v4337)
   t15 = (v4354 >> 0x3c)
   t16 = (v4363 >> 0x20)
   t17 = (v4365 >> (zext<64>(extract<7:0>(v4356)) & 0x3f))
   t18 = (v4372 ^ v4350)
   t19 = (v4379 * v4337)
   t20 = (v4333 ^ v4386)
   t21 = (v4399 ^ v4397)
   t22 = (v4401 * v4397)
   t23 = (v4412 >> 0x3c)
   t24 = (v4421 >> 0x20)
   t25 = (v4423 >> (zext<64>(extract<7:0>(v4414)) & 0x3f))
   t26 = (v4437 ^ v4390)
   t27 = (v4430 ^ v4408)
   t28 = (v4446 * v4397)
   t29 = (v4453 ^ v4386)
   t30 = (v4464 ^ v4457)
   t31 = (v4466 | v4439)
   t32 = (v4482 ^ v4480)
   t33 = (v4484 * v4480)
   t34 = (v4495 >> 0x3c)
   t35 = (v4504 >> 0x20)
   t36 = (v4506 >> (zext<64>(extract<7:0>(v4497)) & 0x3f))
   t37 = (v4513 ^ v4491)
   t38 = (v4520 * v4480)
   t39 = (v4527 ^ v4386)
   t40 = (v4538 ^ v4531)
   t41 = (v4540 | v4473)
   t42 = concat(0x0, ((v4634 == 1) ? 0x1 : 0x0))
   t43 = (v4661 ^ v4659)
   t44 = (v4663 * v4659)
   t45 = (v4674 >> 0x3c)
   t46 = (v4683 >> 0x20)
   t47 = (v4685 >> (zext<64>(extract<7:0>(v4676)) & 0x3f))
   t48 = zext<?>(v4714)
   t49 = (v4692 ^ v4670)
   t50 = (v4733 * v4659)
   t51 = (v4740 ^ v4386)
   t52 = (v4770 - v4762)
   t53 = (v4780 + v4772)
   t54 = (v4782 * v4715)
   t55 = (v4790 + v4762)
   t56 = (v4806 ^ v4804)
   t57 = (v4808 * v4804)
   t58 = (v4819 >> 0x3c)
   t59 = (v4828 >> 0x20)
   t60 = (v4830 >> (zext<64>(extract<7:0>(v4821)) & 0x3f))
   t61 = (v4846 ^ v4844)
   t62 = (v4848 * v4844)
   t63 = (v4859 >> 0x3c)
   t64 = (v4868 >> 0x20)
   t65 = (v4870 >> (zext<64>(extract<7:0>(v4861)) & 0x3f))
   t66 = (v4837 ^ v4815)
   t67 = (v4884 * v4804)
   t68 = (v4877 ^ v4855)
   t69 = (v4895 * v4844)
   t70 = (v4891 ^ v4902)
   t71 = (v4913 ^ v4906)
   t72 = (v4937 ^ v4935)
   t73 = (v4939 * v4935)
   t74 = (v4950 >> 0x3c)
   t75 = (v4959 >> 0x20)
   t76 = (v4961 >> (zext<64>(extract<7:0>(v4952)) & 0x3f))
   t77 = (v4968 ^ v4946)
   t78 = (v4975 * v4935)
   t79 = (v4982 ^ v4902)
   t80 = (v4993 ^ v4986)
   t81 = (v5017 ^ v5015)
   t82 = (v5019 * v5015)
   t83 = (v5030 >> 0x3c)
   t84 = (v5039 >> 0x20)
   t85 = (v5041 >> (zext<64>(extract<7:0>(v5032)) & 0x3f))
   t86 = (v5048 ^ v5026)
   t87 = (v5055 * v5015)
   t88 = (v5062 ^ v4902)
   t89 = (v5073 ^ v5066)
   t90 = (v5108 - v4802)
   t91 = (v5135 | v4922)
   t92 = (v5137 | v5082)
   t93 = concat(0x0, ((v5156 == 1) ? 0x1 : 0x0))
   t94 = (v5164 ^ v5162)
   t95 = (v5166 * v5162)
   t96 = (v5177 >> 0x3c)
   t97 = (v5186 >> 0x20)
   t98 = (v5188 >> (zext<64>(extract<7:0>(v5179)) & 0x3f))
   t99 = zext<?>(v5202)
  t100 = (v5195 ^ v5173)
  t101 = (v5223 * v5162)
  t102 = (v5230 ^ v4902)
  t103 = (v5252 - v4802)
  t104 = (v5254 - v5131)
  t105 = (v5314 + v5264)
  t106 = (v5316 * v5210)
  t107 = (v5131 + v5469)
  t108 = (v5484 + v5262)
  t109 = (v5496 - v5486)
  t110 = (v5701 - v5494)
  t111 = (v5708 - v5131)
  t112 = (v5716 - v5469)
  t113 = (v5724 - v5519)
  t114 = (v5740 + v5732)
  t115 = (v5486 + v2792)
  t116 = (v5750 + v5519)
  t117 = (v5766 + v5758)
  t118 = concat(extract<63:8>(v5793), 0x14)
  t119 = zext<?>(v5816)
  t120 = concat(extract<63:8>(v5817), 0x14)
  t121 = zext<?>(v5864)
  t122 = (v5872 - v5874)
  t123 = zext<?>(v5884)
  t124 = (v5876 * v5885)
  t125 = -(v5874)
  t126 = (v5874 + v5892)
  t127 = (v5896 - v5892)
  t128 = (v5927 + v5904)
  t129 = (v5941 | v4915)
  t130 = (v5952 - v5950)
  t131 = (v5943 | v4995)
  t132 = concat(extract<63:8>(v5962), ((v5967 == 0) ? 0x1 : 0x0))
  t133 = concat(0x0, ((v4634 == 0) ? 0x1 : 0x0))
  t134 = zext<?>(v6034)
  t135 = zext<?>(v6037)
  t136 = zext<?>(v6054)
  t137 = zext<?>(v6063)
  t138 = zext<?>(v6066)
  t139 = (v6067 | v5931)
  t140 = (v6085 * v5954)
  t141 = (v6092 + v5950)
  t142 = (v6117 * v5885)
  t143 = (v6131 - v6125)
  t144 = (v6147 + v6125)
  t145 = (v6180 - v6178)
  t146 = (v6210 - v6208)
  t147 = (v6238 - v6234)
  t148 = (v6254 * v5853)
  t149 = (v6212 - v6234)
  t150 = (v6262 - v6256)
  t151 = (v6246 - v6256)
  t152 = (v6282 - v6278)
  t153 = (v6208 + v6234)
  t154 = (v6306 - v6298)
  t155 = (v6234 + v6178)
  t156 = (v6308 - v6278)
  t157 = (v6332 - v6256)
  t158 = (v6324 + v6256)
  t159 = (v6348 + v6278)
  t160 = (v6364 * v6366)
  t161 = (v6340 - v6368)
  t162 = (v6356 + v6368)
  t163 = (v6380 + v6390)
  t164 = (v6469 - v6467)
  t165 = (v6479 + v6471)
  t166 = (v6467 + v2792)
  t167 = (v6497 + v6489)
  t168 = (v6481 * v6366)
  t169 = (v6499 + v6507)
  t170 = (v6540 * v6260)
  t171 = (v6530 - v6548)
  t172 = (v6560 + v6552)
  t173 = (v6552 - v6570)
  t174 = (v6582 + v6574)
  t175 = (v6584 * v6366)
  t176 = (v6574 - v6592)
  t177 = (v6604 + v6596)
  t178 = (v6596 - v6614)
  t179 = (v6626 + v6618)
  t180 = (v6648 + v6548)
  t181 = (v6656 + v6570)
  t182 = (v6664 + v6592)
  t183 = (v6672 + v6614)
  t184 = (v6696 + v6688)
  t185 = (v6698 + v5793)
  t186 = (v6860 * v6858)
  t187 = (v6866 >> 0x20)
  t188 = (v6875 >> 0x3c)
  t189 = (v6868 >> (zext<64>(extract<7:0>(v6877)) & 0x3f))
  t190 = (v6884 ^ v6862)
  t191 = (v6891 * v6858)
  t192 = (v6898 ^ v6856)
  t193 = (v6909 * v6902)
  t194 = (v6915 ^ v6911)
  t195 = (v6902 * v6932)
  t196 = (v6938 ^ v6934)
  t197 = (v6957 * v6854)
  t198 = extract<127:64>((zext<?>(v6957) * zext<?>(v6854)))
  t199 = extract<63:0>(bvudiv(concat(v6960, v6959), zext<?>(v6746)))
  t200 = extract<63:0>(bvurem(concat(v6960, v6959), zext<?>(v6746)))
  t201 = extract<63:56>(v2059)
  t202 = extract<55:48>(v2059)
  t203 = extract<47:40>(v2059)
  t204 = extract<39:32>(v2059)
  t205 = extract<31:24>(v2059)
  t206 = extract<23:16>(v2059)
  t207 = extract<15:8>(v2059)
  t208 = extract<63:56>(v2050)
  t209 = extract<55:48>(v2050)
  t210 = extract<47:40>(v2050)
  t211 = extract<39:32>(v2050)
  t212 = extract<31:24>(v2050)
  t213 = extract<23:16>(v2050)
  t214 = extract<15:8>(v2050)
  t215 = extract<63:56>(v2056)
  t216 = extract<55:48>(v2056)
  t217 = extract<47:40>(v2056)
  t218 = extract<39:32>(v2056)
  t219 = extract<31:24>(v2056)
  t220 = extract<23:16>(v2056)
  t221 = extract<15:8>(v2056)
  t222 = extract<63:56>(v2048)
  t223 = extract<55:48>(v2048)
  t224 = extract<47:40>(v2048)
  t225 = extract<39:32>(v2048)
  t226 = extract<31:24>(v2048)
  t227 = extract<23:16>(v2048)
  t228 = extract<15:8>(v2048)
  t229 = extract<63:56>(v2049)
  t230 = extract<55:48>(v2049)
  t231 = extract<47:40>(v2049)
  t232 = extract<39:32>(v2049)
  t233 = extract<31:24>(v2049)
  t234 = extract<23:16>(v2049)
  t235 = extract<15:8>(v2049)
  t236 = extract<63:56>(v2055)
  t237 = extract<55:48>(v2055)
  t238 = extract<47:40>(v2055)
  t239 = extract<39:32>(v2055)
  t240 = extract<31:24>(v2055)
  t241 = extract<23:16>(v2055)
  t242 = extract<15:8>(v2055)
  t243 = extract<63:56>(v2054)
  t244 = extract<55:48>(v2054)
  t245 = extract<47:40>(v2054)
  t246 = extract<39:32>(v2054)
  t247 = extract<31:24>(v2054)
  t248 = extract<23:16>(v2054)
  t249 = extract<15:8>(v2054)
  t250 = extract<63:56>(v2051)
  t251 = extract<55:48>(v2051)
  t252 = extract<47:40>(v2051)
  t253 = extract<39:32>(v2051)
  t254 = extract<31:24>(v2051)
  t255 = extract<23:16>(v2051)
  t256 = extract<15:8>(v2051)
  t257 = extract<63:56>(v2247)
  t258 = extract<55:48>(v2247)
  t259 = extract<47:40>(v2247)
  t260 = extract<39:32>(v2247)
  t261 = extract<31:24>(v2247)
  t262 = extract<23:16>(v2247)
  t263 = extract<15:8>(v2247)
  t264 = extract<63:56>(v2058)
  t265 = extract<55:48>(v2058)
  t266 = extract<47:40>(v2058)
  t267 = extract<39:32>(v2058)
  t268 = extract<31:24>(v2058)
  t269 = extract<23:16>(v2058)
  t270 = extract<15:8>(v2058)
  t271 = extract<63:56>(v2053)
  t272 = extract<55:48>(v2053)
  t273 = extract<47:40>(v2053)
  t274 = extract<39:32>(v2053)
  t275 = extract<31:24>(v2053)
  t276 = extract<23:16>(v2053)
  t277 = extract<15:8>(v2053)
  t278 = extract<63:56>(v2057)
  t279 = extract<55:48>(v2057)
  t280 = extract<47:40>(v2057)
  t281 = extract<39:32>(v2057)
  t282 = extract<31:24>(v2057)
  t283 = extract<23:16>(v2057)
  t284 = extract<15:8>(v2057)
  t285 = extract<63:56>(v2805)
  t286 = extract<55:48>(v2805)
  t287 = extract<47:40>(v2805)
  t288 = extract<39:32>(v2805)
  t289 = extract<31:24>(v2805)
  t290 = extract<23:16>(v2805)
  t291 = extract<15:8>(v2805)
  t292 = extract<63:56>(v2820)
  t293 = extract<55:48>(v2820)
  t294 = extract<47:40>(v2820)
  t295 = extract<39:32>(v2820)
  t296 = extract<31:24>(v2820)
  t297 = extract<23:16>(v2820)
  t298 = extract<15:8>(v2820)
  t299 = extract<63:56>(v2833)
  t300 = extract<55:48>(v2833)
  t301 = extract<47:40>(v2833)
  t302 = extract<39:32>(v2833)
  t303 = extract<31:24>(v2833)
  t304 = extract<23:16>(v2833)
  t305 = extract<15:8>(v2833)
  t306 = extract<63:56>(v2848)
  t307 = extract<55:48>(v2848)
  t308 = extract<47:40>(v2848)
  t309 = extract<39:32>(v2848)
  t310 = extract<31:24>(v2848)
  t311 = extract<23:16>(v2848)
  t312 = extract<15:8>(v2848)
  t313 = extract<63:56>(v2892)
  t314 = extract<55:48>(v2892)
  t315 = extract<47:40>(v2892)
  t316 = extract<39:32>(v2892)
  t317 = extract<31:24>(v2892)
  t318 = extract<23:16>(v2892)
  t319 = extract<15:8>(v2892)
  t320 = extract<63:56>(v2924)
  t321 = extract<55:48>(v2924)
  t322 = extract<47:40>(v2924)
  t323 = extract<39:32>(v2924)
  t324 = extract<31:24>(v2924)
  t325 = extract<23:16>(v2924)
  t326 = extract<15:8>(v2924)
  t327 = extract<63:56>(v2937)
  t328 = extract<55:48>(v2937)
  t329 = extract<47:40>(v2937)
  t330 = extract<39:32>(v2937)
  t331 = extract<31:24>(v2937)
  t332 = extract<23:16>(v2937)
  t333 = extract<15:8>(v2937)
  t334 = extract<63:56>(v3260)
  t335 = extract<55:48>(v3260)
  t336 = extract<47:40>(v3260)
  t337 = extract<39:32>(v3260)
  t338 = extract<31:24>(v3260)
  t339 = extract<23:16>(v3260)
  t340 = extract<15:8>(v3260)
  t341 = extract<63:56>(v3749)
  t342 = extract<55:48>(v3749)
  t343 = extract<47:40>(v3749)
  t344 = extract<39:32>(v3749)
  t345 = extract<31:24>(v3749)
  t346 = extract<23:16>(v3749)
  t347 = extract<15:8>(v3749)
  t348 = extract<63:56>(v3995)
  t349 = extract<55:48>(v3995)
  t350 = extract<47:40>(v3995)
  t351 = extract<39:32>(v3995)
  t352 = extract<31:24>(v3995)
  t353 = extract<23:16>(v3995)
  t354 = extract<15:8>(v3995)
  t355 = ((v4634 == 0) ? 0x1 : 0x0)
  t356 = (extract<31:0>(v4712) & 0x1)
  t357 = extract<63:56>(v4715)
  t358 = extract<55:48>(v4715)
  t359 = extract<47:40>(v4715)
  t360 = extract<39:32>(v4715)
  t361 = extract<31:24>(v4714)
  t362 = extract<23:16>(v4714)
  t363 = extract<15:8>(v4714)
  t364 = extract<63:56>(v4744)
  t365 = extract<55:48>(v4744)
  t366 = extract<47:40>(v4744)
  t367 = extract<39:32>(v4744)
  t368 = extract<31:24>(v4744)
  t369 = extract<23:16>(v4744)
  t370 = extract<15:8>(v4744)
  t371 = extract<63:56>(v4915)
  t372 = extract<55:48>(v4915)
  t373 = extract<47:40>(v4915)
  t374 = extract<39:32>(v4915)
  t375 = extract<31:24>(v4915)
  t376 = extract<23:16>(v4915)
  t377 = extract<15:8>(v4915)
  t378 = extract<63:56>(v4995)
  t379 = extract<55:48>(v4995)
  t380 = extract<47:40>(v4995)
  t381 = extract<39:32>(v4995)
  t382 = extract<31:24>(v4995)
  t383 = extract<23:16>(v4995)
  t384 = extract<15:8>(v4995)
  t385 = extract<63:56>(v5075)
  t386 = extract<55:48>(v5075)
  t387 = extract<47:40>(v5075)
  t388 = extract<39:32>(v5075)
  t389 = extract<31:24>(v5075)
  t390 = extract<23:16>(v5075)
  t391 = extract<15:8>(v5075)
  t392 = (extract<31:0>(v5160) & 0x1)
  t393 = extract<63:56>(v5203)
  t394 = extract<55:48>(v5203)
  t395 = extract<47:40>(v5203)
  t396 = extract<39:32>(v5203)
  t397 = extract<31:24>(v5202)
  t398 = extract<23:16>(v5202)
  t399 = extract<15:8>(v5202)
  t400 = extract<63:56>(v5234)
  t401 = extract<55:48>(v5234)
  t402 = extract<47:40>(v5234)
  t403 = extract<39:32>(v5234)
  t404 = extract<31:24>(v5234)
  t405 = extract<23:16>(v5234)
  t406 = extract<15:8>(v5234)
  t407 = extract<63:56>(v5793)
  t408 = extract<55:48>(v5793)
  t409 = extract<47:40>(v5793)
  t410 = extract<39:32>(v5793)
  t411 = extract<31:24>(v5793)
  t412 = extract<23:16>(v5793)
  t413 = extract<15:8>(v5793)
  t414 = extract<31:0>(v5814)
  t415 = (v4714 & 0x14)
  t416 = (v5864 | v5202)
  t417 = extract<63:56>(v5801)
  t418 = extract<55:48>(v5801)
  t419 = extract<47:40>(v5801)
  t420 = extract<39:32>(v5801)
  t421 = extract<31:24>(v5801)
  t422 = extract<23:16>(v5801)
  t423 = extract<15:8>(v5801)
  t424 = extract<63:56>(v5933)
  t425 = extract<55:48>(v5933)
  t426 = extract<47:40>(v5933)
  t427 = extract<39:32>(v5933)
  t428 = extract<31:24>(v5933)
  t429 = extract<23:16>(v5933)
  t430 = extract<15:8>(v5933)
  t431 = zext<?>(v6033)
  t432 = (v6034 & 0x1)
  t433 = (v6037 | 0x1)
  t434 = ((v5967 == 0) ? 0x1 : 0x0)
  t435 = zext<?>(v6062)
  t436 = (v6063 & v6054)
  t437 = extract<63:56>(v6096)
  t438 = extract<55:48>(v6096)
  t439 = extract<47:40>(v6096)
  t440 = extract<39:32>(v6096)
  t441 = extract<31:24>(v6096)
  t442 = extract<23:16>(v6096)
  t443 = extract<15:8>(v6096)
  t444 = extract<63:56>(v6159)
  t445 = extract<55:48>(v6159)
  t446 = extract<47:40>(v6159)
  t447 = extract<39:32>(v6159)
  t448 = extract<31:24>(v6159)
  t449 = extract<23:16>(v6159)
  t450 = extract<15:8>(v6159)
  t451 = extract<63:56>(v6394)
  t452 = extract<55:48>(v6394)
  t453 = extract<47:40>(v6394)
  t454 = extract<39:32>(v6394)
  t455 = extract<31:24>(v6394)
  t456 = extract<23:16>(v6394)
  t457 = extract<15:8>(v6394)
  t458 = extract<63:56>(v6511)
  t459 = extract<55:48>(v6511)
  t460 = extract<47:40>(v6511)
  t461 = extract<39:32>(v6511)
  t462 = extract<31:24>(v6511)
  t463 = extract<23:16>(v6511)
  t464 = extract<15:8>(v6511)
  t465 = extract<63:56>(v6782)
  t466 = extract<55:48>(v6782)
  t467 = extract<47:40>(v6782)
  t468 = extract<39:32>(v6782)
  t469 = extract<31:24>(v6782)
  t470 = extract<23:16>(v6782)
  t471 = extract<15:8>(v6782)
  t472 = extract<63:56>(v6740)
  t473 = extract<55:48>(v6740)
  t474 = extract<47:40>(v6740)
  t475 = extract<39:32>(v6740)
  t476 = extract<31:24>(v6740)
  t477 = extract<23:16>(v6740)
  t478 = extract<15:8>(v6740)
  t479 = extract<63:56>(v6774)
  t480 = extract<55:48>(v6774)
  t481 = extract<47:40>(v6774)
  t482 = extract<39:32>(v6774)
  t483 = extract<31:24>(v6774)
  t484 = extract<23:16>(v6774)
  t485 = extract<15:8>(v6774)
  t486 = (v6768 & v6917)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181762f73: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180752cc0: mov rbp, rsp
    rbp = v2770;

    // 0x180752cca: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180752cd5: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180752ce1: mov rbx, qword ptr [r12 + 0x50]
    rbx = v2234;

    // 0x180752ce6: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180752cf2: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x180752d01: mov r13, qword ptr [r12 + 0xa0]
    r13 = v2055;

    // 0x180752d09: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x180752d15: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x180752d1d: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x180752d29: sub rax, r15
    rax = t1;

    // 0x180752d3c: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x180752d4f: imul rax, r10
    rax = v2867;

    // 0x180752d62: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x180752d71: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x180752d80: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x180752d8f: mov r8, qword ptr [r12 + 0x178]
    r8 = v2057;

    // 0x180752da3: mov rdx, rsi
    rdx = v2965;

    // 0x180752da6: mov r9, rsi
    r9 = v2965;

    // 0x180752dbc: mov rdi, rdx
    rdi = v3015;

    // 0x180752dc3: or rax, rdi
    rax = v2969;

    // 0x180752dc6: mov rdi, r9
    rdi = v2978;

    // 0x180752df4: add r14, r9
    r14 = v3095;

    // 0x180752e43: mov rdx, rbx
    rdx = v2818;

    // 0x180752e59: mov rcx, rax
    rcx = v3208;

    // 0x180752e7d: imul r14, r10
    r14 = v3103;

    // 0x180752e81: sub r13, r15
    r13 = t2;

    // 0x180752e84: imul r13, r10
    r13 = v3252;

    // 0x180752e8c: imul rcx, r10
    rcx = v3216;

    // 0x180752e94: mov r13, r10
    r13 = v2905;

    // 0x180752ee4: imul r9, rcx
    r9 = v3353;

    // 0x180752ee8: mov r15, rcx
    r15 = v3332;

    // 0x180752f32: imul rdi, rcx
    rdi = v3438;

    // 0x180752f60: imul r10, r13
    r10 = v3488;

    // 0x180752f74: mov rsi, qword ptr [rbp - 0x90]
    rsi = v2950;

    // 0x180752f7b: sub rdx, rsi
    rdx = v3526;

    // 0x180752f95: mov rax, r11
    rax = v2863;

    // 0x180752fa8: mov rdx, rax
    rdx = v3555;

    // 0x180752fbb: imul rax, r15
    rax = v3585;

    // 0x180752fcf: mov r15, rdx
    r15 = v3573;

    // 0x180752fe6: imul r11, rcx
    r11 = v3637;

    // 0x180752fee: mov r10, rcx
    r10 = v3649;

    // 0x180752ff4: mov rdx, rbx
    rdx = v2818;

    // 0x180753017: imul rbx, r13
    rbx = v3692;

    // 0x180753022: sub r8, rcx
    r8 = t3;

    // 0x180753025: mov rax, r13
    rax = v3290;

    // 0x180753028: imul rax, r8
    rax = v3739;

    // 0x18075303d: add r10, r8
    r10 = t4;

    // 0x18075304a: mov r15, rsi
    r15 = v3533;

    // 0x18075304d: xor r15, r11
    r15 = v3781;

    // 0x180753054: mov rcx, r15
    rcx = v3792;

    // 0x18075305b: mov rbx, r15
    rbx = v3792;

    // 0x18075306f: add rax, r10
    rax = t5;

    // 0x180753083: mov r15, rsi
    r15 = v3533;

    // 0x180753086: xor r15, r11
    r15 = v3842;

    // 0x18075308d: mov rcx, r15
    rcx = v3853;

    // 0x180753094: mov r10, r15
    r10 = v3853;

    // 0x1807530bf: mov r15, rsi
    r15 = v3533;

    // 0x1807530c2: xor r15, rbx
    r15 = v3910;

    // 0x1807530c9: mov rcx, r15
    rcx = v3921;

    // 0x1807530d7: mov r12, r15
    r12 = v3921;

    // 0x1807530ef: imul rdi, r13
    rdi = v3545;

    // 0x1807530f3: add rdi, rsi
    rdi = v3983;

    // 0x1807530f6: imul rax, r13
    rax = v3823;

    // 0x180753128: mov r12, rsi
    r12 = v3533;

    // 0x18075312b: xor r12, r15
    r12 = v4052;

    // 0x180753132: mov rcx, r12
    rcx = v4063;

    // 0x180753139: mov r13, r12
    r13 = v4063;

    // 0x18075317c: xor rsi, rbx
    rsi = v4156;

    // 0x180753183: mov rcx, rsi
    rcx = v4165;

    // 0x18075318a: mov r12, rsi
    r12 = v4165;

    // 0x1807531c5: mov rax, qword ptr [rbp - 0x20]
    rax = v2848;

    // 0x1807531c9: mov r15, rax
    r15 = v4256;

    // 0x1807531cc: xor r15, rbx
    r15 = t6;

    // 0x1807531cf: imul r15, rbx
    r15 = t7;

    // 0x1807531d3: mov rcx, r15
    rcx = v4267;

    // 0x1807531d6: shr rcx, 0x3c
    rcx = t8;

    // 0x1807531da: mov r10, r15
    r10 = v4267;

    // 0x1807531dd: shr r10, 0x20
    r10 = t9;

    // 0x1807531e1: shr r10, cl
    r10 = t10;

    // 0x1807531e8: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3130;

    // 0x1807531f0: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3160;

    // 0x1807531f4: mov r8, qword ptr [rbp - 0x40]
    r8 = v3260;

    // 0x1807531fc: xor r10, r15
    r10 = t11;

    // 0x1807531ff: imul r10, rbx
    r10 = t12;

    // 0x18075320d: mov rbx, rax
    rbx = v4256;

    // 0x180753210: mov r15, rax
    r15 = v4256;

    // 0x180753213: xor rbx, r8
    rbx = t13;

    // 0x180753216: imul rbx, r8
    rbx = t14;

    // 0x18075321a: mov rcx, rbx
    rcx = v4350;

    // 0x18075321d: shr rcx, 0x3c
    rcx = t15;

    // 0x180753221: mov rsi, rbx
    rsi = v4350;

    // 0x180753224: shr rsi, 0x20
    rsi = t16;

    // 0x180753228: shr rsi, cl
    rsi = t17;

    // 0x18075322b: xor rsi, rbx
    rsi = t18;

    // 0x18075322e: imul rsi, r8
    rsi = t19;

    // 0x180753232: xor r10, rsi
    r10 = t20;

    // 0x18075323f: mov rbx, rax
    rbx = v4256;

    // 0x180753242: xor rbx, r8
    rbx = t21;

    // 0x180753245: imul rbx, r8
    rbx = t22;

    // 0x180753249: mov rcx, rbx
    rcx = v4408;

    // 0x18075324c: shr rcx, 0x3c
    rcx = t23;

    // 0x180753250: mov r14, rbx
    r14 = v4408;

    // 0x180753253: shr r14, 0x20
    r14 = t24;

    // 0x180753257: shr r14, cl
    r14 = t25;

    // 0x180753264: xor rcx, r10
    rcx = t26;

    // 0x180753267: xor r14, rbx
    r14 = t27;

    // 0x18075326a: imul r14, r8
    r14 = t28;

    // 0x18075326e: xor r14, rsi
    r14 = t29;

    // 0x18075327b: xor r10, r14
    r10 = t30;

    // 0x18075327e: or r10, rcx
    r10 = t31;

    // 0x18075328b: mov rbx, rax
    rbx = v4256;

    // 0x18075328e: xor rbx, r8
    rbx = t32;

    // 0x180753291: imul rbx, r8
    rbx = t33;

    // 0x180753295: mov rcx, rbx
    rcx = v4491;

    // 0x180753298: shr rcx, 0x3c
    rcx = t34;

    // 0x18075329c: mov r14, rbx
    r14 = v4491;

    // 0x18075329f: shr r14, 0x20
    r14 = t35;

    // 0x1807532a3: shr r14, cl
    r14 = t36;

    // 0x1807532a6: xor r14, rbx
    r14 = t37;

    // 0x1807532a9: imul r14, r8
    r14 = t38;

    // 0x1807532ad: xor r14, rsi
    r14 = t39;

    // 0x1807532ba: xor rcx, r14
    rcx = t40;

    // 0x1807532ca: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3573;

    // 0x1807532d7: mov r12, qword ptr [rbp - 0x30]
    r12 = v3332;

    // 0x1807532ec: sub r8, r11
    r8 = v4608;

    // 0x1807532ef: imul r8, rax
    r8 = v4610;

    // 0x1807532f5: or rcx, r10
    rcx = t41;

    // 0x1807532f8: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3229;

    // 0x1807532ff: mov r10, qword ptr [rbp - 0x10]
    r10 = v3275;

    // 0x18075330b: sete al
    rax = t42;

    // 0x18075331c: mov rbx, r15
    rbx = v4341;

    // 0x18075331f: xor rbx, r10
    rbx = t43;

    // 0x180753322: imul rbx, r10
    rbx = t44;

    // 0x180753326: mov rcx, rbx
    rcx = v4670;

    // 0x180753329: shr rcx, 0x3c
    rcx = t45;

    // 0x18075332d: mov r14, rbx
    r14 = v4670;

    // 0x180753330: shr r14, 0x20
    r14 = t46;

    // 0x180753334: shr r14, cl
    r14 = t47;

    // 0x180753345: mov rcx, rax
    rcx = v4653;

    // 0x180753348: and ecx, r12d
    rcx = t48;

    // 0x180753352: xor r14, rbx
    r14 = t49;

    // 0x180753355: imul r14, r10
    r14 = t50;

    // 0x180753359: xor r14, rsi
    r14 = t51;

    // 0x180753360: add r8, r11
    r8 = v4618;

    // 0x180753363: mov rax, r14
    rax = v4744;

    // 0x180753366: sub rax, r8
    rax = t52;

    // 0x180753373: add rsi, rax
    rsi = t53;

    // 0x180753376: imul rsi, rcx
    rsi = t54;

    // 0x18075337a: add rsi, r8
    rsi = t55;

    // 0x18075337d: mov rbx, rsi
    rbx = v4794;

    // 0x18075338a: mov r8, r15
    r8 = v4341;

    // 0x18075338d: xor r8, rdi
    r8 = t56;

    // 0x180753390: imul r8, rdi
    r8 = t57;

    // 0x180753394: mov rcx, r8
    rcx = v4815;

    // 0x180753397: shr rcx, 0x3c
    rcx = t58;

    // 0x18075339b: mov rsi, r8
    rsi = v4815;

    // 0x18075339e: shr rsi, 0x20
    rsi = t59;

    // 0x1807533a2: shr rsi, cl
    rsi = t60;

    // 0x1807533af: mov r11, r15
    r11 = v4341;

    // 0x1807533b2: xor r11, r9
    r11 = t61;

    // 0x1807533b5: imul r11, r9
    r11 = t62;

    // 0x1807533b9: mov rcx, r11
    rcx = v4855;

    // 0x1807533bc: shr rcx, 0x3c
    rcx = t63;

    // 0x1807533c0: mov rax, r11
    rax = v4855;

    // 0x1807533c3: shr rax, 0x20
    rax = t64;

    // 0x1807533c7: shr rax, cl
    rax = t65;

    // 0x1807533ca: xor rsi, r8
    rsi = t66;

    // 0x1807533cd: imul rsi, rdi
    rsi = t67;

    // 0x1807533d1: xor rax, r11
    rax = t68;

    // 0x1807533d4: imul rax, r9
    rax = t69;

    // 0x1807533d8: xor rsi, rax
    rsi = t70;

    // 0x1807533e5: xor rcx, rsi
    rcx = t71;

    // 0x1807533e8: mov r10, rcx
    r10 = v4915;

    // 0x1807533fc: mov rdi, r15
    rdi = v4341;

    // 0x1807533ff: xor rdi, rsi
    rdi = t72;

    // 0x180753402: imul rdi, rsi
    rdi = t73;

    // 0x180753406: mov rcx, rdi
    rcx = v4946;

    // 0x180753409: shr rcx, 0x3c
    rcx = t74;

    // 0x18075340d: mov r8, rdi
    r8 = v4946;

    // 0x180753410: shr r8, 0x20
    r8 = t75;

    // 0x180753414: shr r8, cl
    r8 = t76;

    // 0x180753417: xor r8, rdi
    r8 = t77;

    // 0x18075341a: imul r8, rsi
    r8 = t78;

    // 0x18075341e: xor r8, rax
    r8 = t79;

    // 0x18075342b: xor rcx, r8
    rcx = t80;

    // 0x18075342e: mov r11, rcx
    r11 = v4995;

    // 0x180753442: mov rdi, r15
    rdi = v4341;

    // 0x180753445: xor rdi, rsi
    rdi = t81;

    // 0x180753448: imul rdi, rsi
    rdi = t82;

    // 0x18075344c: mov rcx, rdi
    rcx = v5026;

    // 0x18075344f: shr rcx, 0x3c
    rcx = t83;

    // 0x180753453: mov r8, rdi
    r8 = v5026;

    // 0x180753456: shr r8, 0x20
    r8 = t84;

    // 0x18075345a: shr r8, cl
    r8 = t85;

    // 0x18075345d: xor r8, rdi
    r8 = t86;

    // 0x180753460: imul r8, rsi
    r8 = t87;

    // 0x180753464: xor r8, rax
    r8 = t88;

    // 0x180753471: xor rcx, r8
    rcx = t89;

    // 0x180753474: mov rsi, rcx
    rsi = v5075;

    // 0x18075347e: mov r9, qword ptr [rbp - 0x18]
    r9 = v3409;

    // 0x180753485: mov r8, rdx
    r8 = v4571;

    // 0x180753495: sub r14, rbx
    r14 = t90;

    // 0x1807534a2: imul r14, rcx
    r14 = v5110;

    // 0x1807534a6: mov rcx, r11
    rcx = v5002;

    // 0x1807534a9: or rcx, r10
    rcx = t91;

    // 0x1807534ae: or rcx, rsi
    rcx = t92;

    // 0x1807534b1: sete dl
    rdx = t93;

    // 0x1807534b4: mov r10, rdx
    r10 = v5158;

    // 0x1807534c1: mov rdi, r15
    rdi = v4341;

    // 0x1807534c4: xor rdi, rsi
    rdi = t94;

    // 0x1807534c7: imul rdi, rsi
    rdi = t95;

    // 0x1807534cb: mov rcx, rdi
    rcx = v5173;

    // 0x1807534ce: shr rcx, 0x3c
    rcx = t96;

    // 0x1807534d2: mov rdx, rdi
    rdx = v5173;

    // 0x1807534d5: shr rdx, 0x20
    rdx = t97;

    // 0x1807534d9: shr rdx, cl
    rdx = t98;

    // 0x1807534dc: and r10d, r9d
    r10 = t99;

    // 0x1807534df: mov r15, r10
    r15 = v5203;

    // 0x1807534e6: xor rdx, rdi
    rdx = t100;

    // 0x1807534e9: imul rdx, rsi
    rdx = t101;

    // 0x1807534ed: xor rdx, rax
    rdx = t102;

    // 0x1807534f4: mov rax, rdx
    rax = v5234;

    // 0x1807534f7: sub rax, rbx
    rax = t103;

    // 0x1807534fa: mov r11, rbx
    r11 = v4802;

    // 0x1807534fd: sub rax, r14
    rax = t104;

    // 0x18075350a: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2965;

    // 0x18075350e: mov r9, rdx
    r9 = v5274;

    // 0x180753511: xor r9, rsi
    r9 = v5272;

    // 0x180753518: mov rcx, r9
    rcx = v5285;

    // 0x18075351f: mov r13, r9
    r13 = v5285;

    // 0x180753526: shr r13, cl
    r13 = v5300;

    // 0x180753533: add r10, rax
    r10 = t105;

    // 0x180753547: mov rsi, rdx
    rsi = v5274;

    // 0x18075354a: xor rsi, rax
    rsi = v5335;

    // 0x180753551: mov rcx, rsi
    rcx = v5346;

    // 0x180753558: mov rbx, rsi
    rbx = v5346;

    // 0x180753583: mov rsi, rdx
    rsi = v5274;

    // 0x180753586: xor rsi, rax
    rsi = v5402;

    // 0x18075358d: mov rcx, rsi
    rcx = v5413;

    // 0x180753594: mov rbx, rsi
    rbx = v5413;

    // 0x1807535b5: imul r10, r15
    r10 = t106;

    // 0x1807535bc: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v3290;

    // 0x1807535c6: lea rsi, [r14 + r10]
    rsi = t107;

    // 0x1807535ca: add rsi, r11
    rsi = t108;

    // 0x1807535cd: mov r15, r11
    r15 = v5262;

    // 0x1807535da: sub r8, rsi
    r8 = t109;

    // 0x1807535e4: imul r8, rax
    r8 = v5498;

    // 0x1807535f8: mov rax, rdx
    rax = v5274;

    // 0x1807535fb: xor rax, r9
    rax = v5532;

    // 0x180753602: mov rcx, rax
    rcx = v5543;

    // 0x180753609: mov r12, rax
    r12 = v5543;

    // 0x18075363a: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3720;

    // 0x180753642: mov rax, qword ptr [rbp - 0x50]
    rax = v3749;

    // 0x18075364a: mov rax, qword ptr [rax + rcx]
    rax = v4311;

    // 0x180753652: mov rax, qword ptr [rbp - 0xd8]
    rax = v3995;

    // 0x18075366b: xor rdx, r11
    rdx = v5643;

    // 0x180753672: mov rcx, rdx
    rcx = v5652;

    // 0x180753679: mov rax, rdx
    rax = v5652;

    // 0x180753693: sub rax, r15
    rax = t110;

    // 0x180753696: sub rax, r14
    rax = t111;

    // 0x180753699: sub rax, r10
    rax = t112;

    // 0x18075369c: sub rax, r8
    rax = t113;

    // 0x1807536a9: add rcx, rax
    rcx = t114;

    // 0x1807536ac: add rsi, qword ptr [rbp - 0xa0]
    rsi = t115;

    // 0x1807536b3: add rsi, r8
    rsi = t116;

    // 0x1807536c0: add rax, rsi
    rax = t117;

    // 0x1807536c3: mov rsi, r9
    rsi = v5683;

    // 0x1807536ce: add rax, rcx
    rax = v5768;

    // 0x1807536d1: mov r11, rax
    r11 = v5793;

    // 0x1807536d8: mov al, byte ptr [rbp - 1]
    rax = t118;

    // 0x1807536db: mov ecx, eax
    rcx = t119;

    // 0x1807536e0: or al, bl
    rax = t118;

    // 0x1807536ef: or cl, r9b
    rcx = t120;

    // 0x1807536f2: mov r10, qword ptr [rbp - 0xc8]
    r10 = v4715;

    // 0x1807536f9: or eax, r10d
    rax = t48;

    // 0x1807536ff: and eax, ecx
    rax = t121;

    // 0x180753701: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v2805;

    // 0x180753708: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2848;

    // 0x18075370c: sub rcx, rdx
    rcx = t122;

    // 0x18075370f: or eax, dword ptr [rbp - 0x10]
    rax = t123;

    // 0x180753712: imul rcx, rax
    rcx = t124;

    // 0x180753716: sub rdi, rdx
    rdi = t125;

    // 0x180753719: add rdx, rcx
    rdx = t126;

    // 0x18075371c: sub rdi, rcx
    rdi = t127;

    // 0x18075371f: or rsi, qword ptr [rbp - 0x18]
    rsi = v5506;

    // 0x180753723: imul rdi, rsi
    rdi = v5912;

    // 0x180753727: mov r14, rsi
    r14 = v5920;

    // 0x18075372a: add rdi, rdx
    rdi = t128;

    // 0x18075372d: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v5075;

    // 0x180753734: or rdx, qword ptr [rbp - 0xb0]
    rdx = t129;

    // 0x18075373b: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v2820;

    // 0x180753742: mov r8, qword ptr [rbp - 0xe0]
    r8 = v2937;

    // 0x180753749: sub r8, rcx
    r8 = t130;

    // 0x18075374c: or rdx, qword ptr [rbp - 0xb8]
    rdx = t131;

    // 0x180753753: mov r13, qword ptr [rbp - 0x88]
    r13 = v2673;

    // 0x180753762: setne dl
    rdx = t132;

    // 0x18075376b: mov r11, qword ptr [rbp - 0x38]
    r11 = v4590;

    // 0x180753779: mov sil, byte ptr [rbp - 2]
    rsi = t133;

    // 0x18075377d: or sil, bl
    rsi = t133;

    // 0x180753780: movzx esi, sil
    rsi = t134;

    // 0x180753784: and esi, edi
    rsi = t135;

    // 0x180753786: or dl, r9b
    rdx = t132;

    // 0x180753789: mov r15, qword ptr [rbp - 0xc0]
    r15 = v5118;

    // 0x180753790: or esi, r15d
    rsi = t136;

    // 0x180753793: movzx edx, dl
    rdx = t137;

    // 0x180753796: and edx, esi
    rdx = t138;

    // 0x18075379c: or rdx, r14
    rdx = t139;

    // 0x18075379f: imul rdx, r8
    rdx = t140;

    // 0x1807537a3: add rdx, rcx
    rdx = t141;

    // 0x1807537aa: mov rcx, qword ptr [rbp - 0x110]
    rcx = v2833;

    // 0x1807537b1: sub rcx, r12
    rcx = v6115;

    // 0x1807537b4: imul rcx, rax
    rcx = t142;

    // 0x1807537b8: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3229;

    // 0x1807537bf: sub rdx, r12
    rdx = v6129;

    // 0x1807537c2: sub rdx, rcx
    rdx = t143;

    // 0x1807537c5: imul rdx, r14
    rdx = v6139;

    // 0x1807537c9: add rdx, rcx
    rdx = t144;

    // 0x1807537cc: add rdx, r12
    rdx = v6151;

    // 0x1807537d6: mov rcx, qword ptr [rbp - 0x100]
    rcx = v2924;

    // 0x1807537dd: mov r12, qword ptr [rbp - 0x108]
    r12 = v2892;

    // 0x1807537e4: sub r12, rcx
    r12 = t145;

    // 0x1807537f1: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4549;

    // 0x18075380b: lea rdi, [rcx + rsi]
    rdi = v6178;

    // 0x18075380f: mov rax, qword ptr [rbp - 0x118]
    rax = v2911;

    // 0x180753816: sub rax, rdi
    rax = t146;

    // 0x180753823: add r9, rdx
    r9 = v6220;

    // 0x180753826: imul r9, r11
    r9 = v6222;

    // 0x18075382a: imul r11, rax
    r11 = v6212;

    // 0x18075382e: sub r12, rsi
    r12 = v6182;

    // 0x180753831: sub r12, r11
    r12 = t147;

    // 0x180753834: mov rbx, r12
    rbx = v6246;

    // 0x180753837: imul rbx, r10
    rbx = t148;

    // 0x18075383b: mov r13, r10
    r13 = v5853;

    // 0x18075383e: sub rax, r11
    rax = t149;

    // 0x180753841: sub rax, rbx
    rax = t150;

    // 0x180753844: imul rax, r15
    rax = v6270;

    // 0x180753848: sub r12, rbx
    r12 = t151;

    // 0x18075384b: sub r12, rax
    r12 = t152;

    // 0x18075384e: add rdi, r11
    rdi = t153;

    // 0x180753851: mov r10, qword ptr [rbp - 0x58]
    r10 = v5624;

    // 0x180753855: sub r10, rdi
    r10 = t154;

    // 0x180753858: add r11, rcx
    r11 = t155;

    // 0x18075385b: add r11, rsi
    r11 = v6316;

    // 0x18075385e: sub r10, rax
    r10 = t156;

    // 0x180753861: sub r10, rbx
    r10 = t157;

    // 0x180753864: add r11, rbx
    r11 = t158;

    // 0x180753867: add r11, rax
    r11 = t159;

    // 0x18075386a: mov rsi, r12
    rsi = v6290;

    // 0x18075386d: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5203;

    // 0x180753871: imul rsi, rbx
    rsi = t160;

    // 0x180753875: sub r10, rsi
    r10 = t161;

    // 0x180753878: add r11, rsi
    r11 = t162;

    // 0x18075387b: mov rax, qword ptr [rbp - 0x20]
    rax = v5931;

    // 0x18075387f: imul r10, rax
    r10 = v6372;

    // 0x180753883: add r11, r10
    r11 = t163;

    // 0x180753886: mov r12, qword ptr [rbp - 0x88]
    r12 = v2673;

    // 0x1807538a3: mov r10, qword ptr [rbp - 0x90]
    r10 = v2950;

    // 0x1807538aa: sub rsi, r10
    rsi = v6417;

    // 0x1807538ba: imul rdi, rax
    rdi = v6436;

    // 0x1807538be: add rdi, r10
    rdi = v6444;

    // 0x1807538c9: mov rax, qword ptr [rbp - 0x48]
    rax = v4744;

    // 0x1807538cd: mov rsi, qword ptr [rbp - 0x30]
    rsi = v5234;

    // 0x1807538d1: sub rsi, rax
    rsi = t164;

    // 0x1807538de: add rcx, rsi
    rcx = t165;

    // 0x1807538e1: add rax, qword ptr [rbp - 0xa0]
    rax = t166;

    // 0x1807538f2: add rsi, rax
    rsi = t167;

    // 0x1807538f5: imul rcx, rbx
    rcx = t168;

    // 0x1807538f9: add rsi, rcx
    rsi = t169;

    // 0x180753914: imul rcx, r13
    rcx = t170;

    // 0x180753918: sub rdx, rcx
    rdx = t171;

    // 0x180753925: add rdi, rdx
    rdi = t172;

    // 0x180753928: imul rdi, r15
    rdi = v6562;

    // 0x18075392c: sub rdx, rdi
    rdx = t173;

    // 0x180753939: add rsi, rdx
    rsi = t174;

    // 0x18075393c: imul rsi, rbx
    rsi = t175;

    // 0x180753940: sub rdx, rsi
    rdx = t176;

    // 0x18075394d: add r10, rdx
    r10 = t177;

    // 0x180753950: imul r10, qword ptr [rbp - 0x18]
    r10 = v6606;

    // 0x180753955: sub rdx, r10
    rdx = t178;

    // 0x180753962: add r11, rdx
    r11 = t179;

    // 0x18075396a: add r8, qword ptr [rbp - 0xf0]
    r8 = v2818;

    // 0x180753974: add r8, rcx
    r8 = t180;

    // 0x180753977: add r8, rdi
    r8 = t181;

    // 0x18075397a: add r8, rsi
    r8 = t182;

    // 0x18075397d: add r8, r10
    r8 = t183;

    // 0x180753980: add r8, r11
    r8 = v6680;

    // 0x18075398d: add rax, r8
    rax = t184;

    // 0x180753990: add rax, qword ptr [rbp - 0x60]
    rax = t185;

    // 0x18075399b: pop rbp
    rbp = v2057;

    // 0x1803bc1f2: mov rsp, r12
    rsp = v6402;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5933;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6096;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6159;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6394;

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
    rax = v6448;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v6756;

    // 0x18014a178: mov rax, rcx
    rax = v6754;

    // 0x18014a185: mov rsi, rcx
    rsi = v6754;

    // 0x18014a188: imul rsi, r11
    rsi = t186;

    // 0x18014a18c: mov rdx, rsi
    rdx = v6862;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t187;

    // 0x18014a193: mov rcx, rsi
    rcx = v6862;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t188;

    // 0x18014a19a: shr rdx, cl
    rdx = t189;

    // 0x18014a19d: xor rdx, rsi
    rdx = t190;

    // 0x18014a1a0: imul rdx, r11
    rdx = t191;

    // 0x18014a1a4: xor rdx, rax
    rdx = t192;

    // 0x18014a1b1: imul rax, rdx
    rax = t193;

    // 0x18014a1bf: xor rcx, rax
    rcx = t194;

    // 0x18014a1d1: imul rdx, rax
    rdx = t195;

    // 0x18014a1df: xor rsi, rdx
    rsi = t196;

    // 0x18014a1e2: mov r11, rcx
    r11 = v6917;

    // 0x18014a1ea: mov rax, r11
    rax = v6947;

    // 0x18014a1ed: mul r10
    rax = t197;
    rdx = t198;

    // 0x18014a1f0: div r8
    rax = t199;
    rdx = t200;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t201;
    *(uint8_t*)0x7fff001fee4e = t202;
    *(uint8_t*)0x7fff001fee4d = t203;
    *(uint8_t*)0x7fff001fee4c = t204;
    *(uint8_t*)0x7fff001fee4b = t205;
    *(uint8_t*)0x7fff001fee4a = t206;
    *(uint8_t*)0x7fff001fee49 = t207;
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
    *(uint8_t*)0x7fff001fee7f = t208;
    *(uint8_t*)0x7fff001fee7e = t209;
    *(uint8_t*)0x7fff001fee7d = t210;
    *(uint8_t*)0x7fff001fee7c = t211;
    *(uint8_t*)0x7fff001fee7b = t212;
    *(uint8_t*)0x7fff001fee7a = t213;
    *(uint8_t*)0x7fff001fee79 = t214;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t215;
    *(uint8_t*)0x7fff001fee26 = t216;
    *(uint8_t*)0x7fff001fee25 = t217;
    *(uint8_t*)0x7fff001fee24 = t218;
    *(uint8_t*)0x7fff001fee23 = t219;
    *(uint8_t*)0x7fff001fee22 = t220;
    *(uint8_t*)0x7fff001fee21 = t221;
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
    *(uint8_t*)0x7fff001feebf = t222;
    *(uint8_t*)0x7fff001feebe = t223;
    *(uint8_t*)0x7fff001feebd = t224;
    *(uint8_t*)0x7fff001feebc = t225;
    *(uint8_t*)0x7fff001feebb = t226;
    *(uint8_t*)0x7fff001feeba = t227;
    *(uint8_t*)0x7fff001feeb9 = t228;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t229;
    *(uint8_t*)0x7fff001feec6 = t230;
    *(uint8_t*)0x7fff001feec5 = t231;
    *(uint8_t*)0x7fff001feec4 = t232;
    *(uint8_t*)0x7fff001feec3 = t233;
    *(uint8_t*)0x7fff001feec2 = t234;
    *(uint8_t*)0x7fff001feec1 = t235;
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
    *(uint8_t*)0x7fff001feee7 = t236;
    *(uint8_t*)0x7fff001feee6 = t237;
    *(uint8_t*)0x7fff001feee5 = t238;
    *(uint8_t*)0x7fff001feee4 = t239;
    *(uint8_t*)0x7fff001feee3 = t240;
    *(uint8_t*)0x7fff001feee2 = t241;
    *(uint8_t*)0x7fff001feee1 = t242;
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
    *(uint8_t*)0x7fff001feeff = t243;
    *(uint8_t*)0x7fff001feefe = t244;
    *(uint8_t*)0x7fff001feefd = t245;
    *(uint8_t*)0x7fff001feefc = t246;
    *(uint8_t*)0x7fff001feefb = t247;
    *(uint8_t*)0x7fff001feefa = t248;
    *(uint8_t*)0x7fff001feef9 = t249;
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
    *(uint8_t*)0x7fff001fef0f = t250;
    *(uint8_t*)0x7fff001fef0e = t251;
    *(uint8_t*)0x7fff001fef0d = t252;
    *(uint8_t*)0x7fff001fef0c = t253;
    *(uint8_t*)0x7fff001fef0b = t254;
    *(uint8_t*)0x7fff001fef0a = t255;
    *(uint8_t*)0x7fff001fef09 = t256;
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
    *(uint8_t*)0x7fff001fef37 = t257;
    *(uint8_t*)0x7fff001fef36 = t258;
    *(uint8_t*)0x7fff001fef35 = t259;
    *(uint8_t*)0x7fff001fef34 = t260;
    *(uint8_t*)0x7fff001fef33 = t261;
    *(uint8_t*)0x7fff001fef32 = t262;
    *(uint8_t*)0x7fff001fef31 = t263;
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
    *(uint8_t*)0x7fff001fef67 = t264;
    *(uint8_t*)0x7fff001fef66 = t265;
    *(uint8_t*)0x7fff001fef65 = t266;
    *(uint8_t*)0x7fff001fef64 = t267;
    *(uint8_t*)0x7fff001fef63 = t268;
    *(uint8_t*)0x7fff001fef62 = t269;
    *(uint8_t*)0x7fff001fef61 = t270;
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
    *(uint8_t*)0x7fff001fef7f = t271;
    *(uint8_t*)0x7fff001fef7e = t272;
    *(uint8_t*)0x7fff001fef7d = t273;
    *(uint8_t*)0x7fff001fef7c = t274;
    *(uint8_t*)0x7fff001fef7b = t275;
    *(uint8_t*)0x7fff001fef7a = t276;
    *(uint8_t*)0x7fff001fef79 = t277;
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
    *(uint8_t*)0x7fff001fefbf = t278;
    *(uint8_t*)0x7fff001fefbe = t279;
    *(uint8_t*)0x7fff001fefbd = t280;
    *(uint8_t*)0x7fff001fefbc = t281;
    *(uint8_t*)0x7fff001fefbb = t282;
    *(uint8_t*)0x7fff001fefba = t283;
    *(uint8_t*)0x7fff001fefb9 = t284;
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

    // 0x1803c9f10: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181762f84: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181762f95: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180752cbf: push rbp
    *(uint8_t*)0x7fff001fee37 = t278;
    *(uint8_t*)0x7fff001fee36 = t279;
    *(uint8_t*)0x7fff001fee35 = t280;
    *(uint8_t*)0x7fff001fee34 = t281;
    *(uint8_t*)0x7fff001fee33 = t282;
    *(uint8_t*)0x7fff001fee32 = t283;
    *(uint8_t*)0x7fff001fee31 = t284;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180752cce: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0xe8;
    *(uint8_t*)0x7fff001fed96 = 0xc8;
    *(uint8_t*)0x7fff001fed95 = 0x2e;
    *(uint8_t*)0x7fff001fed94 = 0xce;
    *(uint8_t*)0x7fff001fed93 = 0xa4;
    *(uint8_t*)0x7fff001fed92 = 0x4f;
    *(uint8_t*)0x7fff001fed91 = 0x39;
    *(uint64_t*)0x7fff001fed90 = v2792;

    // 0x180752cda: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t285;
    *(uint8_t*)0x7fff001fed4e = t286;
    *(uint8_t*)0x7fff001fed4d = t287;
    *(uint8_t*)0x7fff001fed4c = t288;
    *(uint8_t*)0x7fff001fed4b = t289;
    *(uint8_t*)0x7fff001fed4a = t290;
    *(uint8_t*)0x7fff001fed49 = t291;
    *(uint64_t*)0x7fff001fed48 = v2805;

    // 0x180752ceb: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t292;
    *(uint8_t*)0x7fff001fed3e = t293;
    *(uint8_t*)0x7fff001fed3d = t294;
    *(uint8_t*)0x7fff001fed3c = t295;
    *(uint8_t*)0x7fff001fed3b = t296;
    *(uint8_t*)0x7fff001fed3a = t297;
    *(uint8_t*)0x7fff001fed39 = t298;
    *(uint64_t*)0x7fff001fed38 = v2820;

    // 0x180752cfa: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t299;
    *(uint8_t*)0x7fff001fed26 = t300;
    *(uint8_t*)0x7fff001fed25 = t301;
    *(uint8_t*)0x7fff001fed24 = t302;
    *(uint8_t*)0x7fff001fed23 = t303;
    *(uint8_t*)0x7fff001fed22 = t304;
    *(uint8_t*)0x7fff001fed21 = t305;
    *(uint64_t*)0x7fff001fed20 = v2833;

    // 0x180752d11: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t306;
    *(uint8_t*)0x7fff001fee16 = t307;
    *(uint8_t*)0x7fff001fee15 = t308;
    *(uint8_t*)0x7fff001fee14 = t309;
    *(uint8_t*)0x7fff001fee13 = t310;
    *(uint8_t*)0x7fff001fee12 = t311;
    *(uint8_t*)0x7fff001fee11 = t312;
    *(uint64_t*)0x7fff001fee10 = v2848;

    // 0x180752d39: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x3ec4bf647e8b9142;

    // 0x180752d44: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t313;
    *(uint8_t*)0x7fff001fed2e = t314;
    *(uint8_t*)0x7fff001fed2d = t315;
    *(uint8_t*)0x7fff001fed2c = t316;
    *(uint8_t*)0x7fff001fed2b = t317;
    *(uint8_t*)0x7fff001fed2a = t318;
    *(uint8_t*)0x7fff001fed29 = t319;
    *(uint64_t*)0x7fff001fed28 = v2892;

    // 0x180752d5b: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x60;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x4;
    *(uint64_t*)0x7fff001fed18 = v2911;

    // 0x180752d6a: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t320;
    *(uint8_t*)0x7fff001fed36 = t321;
    *(uint8_t*)0x7fff001fed35 = t322;
    *(uint8_t*)0x7fff001fed34 = t323;
    *(uint8_t*)0x7fff001fed33 = t324;
    *(uint8_t*)0x7fff001fed32 = t325;
    *(uint8_t*)0x7fff001fed31 = t326;
    *(uint64_t*)0x7fff001fed30 = v2924;

    // 0x180752d79: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t327;
    *(uint8_t*)0x7fff001fed56 = t328;
    *(uint8_t*)0x7fff001fed55 = t329;
    *(uint8_t*)0x7fff001fed54 = t330;
    *(uint8_t*)0x7fff001fed53 = t331;
    *(uint8_t*)0x7fff001fed52 = t332;
    *(uint8_t*)0x7fff001fed51 = t333;
    *(uint64_t*)0x7fff001fed50 = v2937;

    // 0x180752d88: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v2950;

    // 0x180752da9: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v2965;

    // 0x180752db3: cmp eax, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x180752dd0: test edx, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180752e14: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3130;

    // 0x180752e32: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3160;

    // 0x180752e76: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x92;
    *(uint8_t*)0x7fff001fed9a = 0x25;
    *(uint8_t*)0x7fff001fed99 = 0x58;
    *(uint64_t*)0x7fff001fed98 = v3229;

    // 0x180752e88: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = t334;
    *(uint8_t*)0x7fff001fedf6 = t335;
    *(uint8_t*)0x7fff001fedf5 = t336;
    *(uint8_t*)0x7fff001fedf4 = t337;
    *(uint8_t*)0x7fff001fedf3 = t338;
    *(uint8_t*)0x7fff001fedf2 = t339;
    *(uint8_t*)0x7fff001fedf1 = t340;
    *(uint64_t*)0x7fff001fedf0 = v3260;

    // 0x180752e90: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3275;

    // 0x180752eae: cmp r11, rax
    *(bytes<0>*)<sym> = 0xb53370aefa555a67;

    // 0x180752eb1: setb byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x180752ec1: cmp r11, rax
    *(bytes<0>*)<sym> = 0xb53370aefa555a68;

    // 0x180752eeb: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3332;

    // 0x180752ef9: cmp r11, rdi
    *(bytes<0>*)<sym> = 0x47ad91e3f14f0b25;

    // 0x180752efc: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x180752f0c: cmp r11, rdi
    *(bytes<0>*)<sym> = 0x47ad91e3f14f0b26;

    // 0x180752f36: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3409;

    // 0x180752fd2: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0xee;
    *(uint8_t*)0x7fff001fedb6 = 0x87;
    *(uint8_t*)0x7fff001fedb5 = 0x8c;
    *(uint8_t*)0x7fff001fedb4 = 0x43;
    *(uint8_t*)0x7fff001fedb3 = 0xee;
    *(uint8_t*)0x7fff001fedb2 = 0x22;
    *(uint8_t*)0x7fff001fedb1 = 0x67;
    *(uint64_t*)0x7fff001fedb0 = v3573;

    // 0x180752ff7: mov qword ptr [rbp - 0xf0], rbx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x7f;
    *(uint8_t*)0x7fff001fed42 = 0xff;
    *(uint8_t*)0x7fff001fed41 = 0xb6;
    *(uint64_t*)0x7fff001fed40 = v2818;

    // 0x18075301e: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3720;

    // 0x18075302c: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t341;
    *(uint8_t*)0x7fff001fede6 = t342;
    *(uint8_t*)0x7fff001fede5 = t343;
    *(uint8_t*)0x7fff001fede4 = t344;
    *(uint8_t*)0x7fff001fede3 = t345;
    *(uint8_t*)0x7fff001fede2 = t346;
    *(uint8_t*)0x7fff001fede1 = t347;
    *(uint64_t*)0x7fff001fede0 = v3749;

    // 0x1807530d0: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v2673;

    // 0x1807530e8: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3290;

    // 0x1807530fa: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t348;
    *(uint8_t*)0x7fff001fed5e = t349;
    *(uint8_t*)0x7fff001fed5d = t350;
    *(uint8_t*)0x7fff001fed5c = t351;
    *(uint8_t*)0x7fff001fed5b = t352;
    *(uint8_t*)0x7fff001fed5a = t353;
    *(uint8_t*)0x7fff001fed59 = t354;
    *(uint64_t*)0x7fff001fed58 = v3995;

    // 0x180753112: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xb7ac853f6e87b0d1;

    // 0x180753118: mov dword ptr [rbp - 0x74], eax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint32_t*)0x7fff001fedbc = 0x1;

    // 0x180753159: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x99ccca8fda791169;

    // 0x18075315f: mov dword ptr [rbp - 0x70], eax
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint8_t*)0x7fff001fedc0 = 0x1;
    *(uint32_t*)0x7fff001fedc0 = 0x1;

    // 0x18075316f: mov dword ptr [rbp - 0x68], eax
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint8_t*)0x7fff001fedc8 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x1807531ac: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x2038f50ba8ed39e1;

    // 0x1807531b2: mov dword ptr [rbp - 0x6c], eax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint32_t*)0x7fff001fedc4 = 0x1;

    // 0x1807531b8: mov dword ptr [rbp - 0x64], edx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint32_t*)0x7fff001fedcc = 0x0;

    // 0x1807531ec: mov qword ptr [r14 + rcx], rsi
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x80;
    *(uint8_t*)0x1a = 0x32;
    *(uint8_t*)0x19 = 0xb;
    *(uint64_t*)0x18 = v4298;

    // 0x1807531f8: mov qword ptr [r8 + rcx], rsi
    *(uint8_t*)0x7 = 0xa3;
    *(uint8_t*)0x6 = 0xda;
    *(uint8_t*)0x5 = 0xc5;
    *(uint8_t*)0x4 = 0x5b;
    *(uint8_t*)0x3 = 0x90;
    *(uint8_t*)0x2 = 0x17;
    *(uint8_t*)0x1 = 0x91;
    *(uint64_t*)0x0 = v4311;

    // 0x1807532c2: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4549;

    // 0x1807532d2: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x14;

    // 0x1807532de: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4590;

    // 0x180753307: mov qword ptr [r10 + rbx], rcx
    *(uint8_t*)0x180320b2f = 0x0;
    *(uint8_t*)0x180320b2e = 0x0;
    *(uint8_t*)0x180320b2d = 0x0;
    *(uint8_t*)0x180320b2c = 0x0;
    *(uint8_t*)0x180320b2b = 0x92;
    *(uint8_t*)0x180320b2a = 0x25;
    *(uint8_t*)0x180320b29 = 0x58;
    *(uint64_t*)0x180320b28 = v4636;

    // 0x18075330e: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = t355;
    *(uint8_t*)0x7fff001fee2e = t355;

    // 0x180753341: mov qword ptr [rcx + r9], rdi
    *(uint8_t*)0x180320b37 = 0x0;
    *(uint8_t*)0x180320b36 = 0x0;
    *(uint8_t*)0x180320b35 = 0x0;
    *(uint8_t*)0x180320b34 = 0x0;
    *(uint8_t*)0x180320b33 = 0x2a;
    *(uint8_t*)0x180320b32 = 0x97;
    *(uint8_t*)0x180320b31 = 0x53;
    *(uint64_t*)0x180320b30 = v3987;

    // 0x180753348: and ecx, r12d
    *(bytes<0>*)<sym> = t356;

    // 0x18075334b: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t357;
    *(uint8_t*)0x7fff001fed6e = t358;
    *(uint8_t*)0x7fff001fed6d = t359;
    *(uint8_t*)0x7fff001fed6c = t360;
    *(uint8_t*)0x7fff001fed6b = t361;
    *(uint8_t*)0x7fff001fed6a = t362;
    *(uint8_t*)0x7fff001fed69 = t363;
    *(uint64_t*)0x7fff001fed68 = v4715;

    // 0x18075335c: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = t364;
    *(uint8_t*)0x7fff001fedee = t365;
    *(uint8_t*)0x7fff001feded = t366;
    *(uint8_t*)0x7fff001fedec = t367;
    *(uint8_t*)0x7fff001fedeb = t368;
    *(uint8_t*)0x7fff001fedea = t369;
    *(uint8_t*)0x7fff001fede9 = t370;
    *(uint64_t*)0x7fff001fede8 = v4744;

    // 0x1807533eb: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t371;
    *(uint8_t*)0x7fff001fed86 = t372;
    *(uint8_t*)0x7fff001fed85 = t373;
    *(uint8_t*)0x7fff001fed84 = t374;
    *(uint8_t*)0x7fff001fed83 = t375;
    *(uint8_t*)0x7fff001fed82 = t376;
    *(uint8_t*)0x7fff001fed81 = t377;
    *(uint64_t*)0x7fff001fed80 = v4915;

    // 0x180753431: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t378;
    *(uint8_t*)0x7fff001fed7e = t379;
    *(uint8_t*)0x7fff001fed7d = t380;
    *(uint8_t*)0x7fff001fed7c = t381;
    *(uint8_t*)0x7fff001fed7b = t382;
    *(uint8_t*)0x7fff001fed7a = t383;
    *(uint8_t*)0x7fff001fed79 = t384;
    *(uint64_t*)0x7fff001fed78 = v4995;

    // 0x180753477: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t385;
    *(uint8_t*)0x7fff001fed8e = t386;
    *(uint8_t*)0x7fff001fed8d = t387;
    *(uint8_t*)0x7fff001fed8c = t388;
    *(uint8_t*)0x7fff001fed8b = t389;
    *(uint8_t*)0x7fff001fed8a = t390;
    *(uint8_t*)0x7fff001fed89 = t391;
    *(uint64_t*)0x7fff001fed88 = v5075;

    // 0x18075349b: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5118;

    // 0x1807534dc: and r10d, r9d
    *(bytes<0>*)<sym> = t392;

    // 0x1807534e2: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = t393;
    *(uint8_t*)0x7fff001fee26 = t394;
    *(uint8_t*)0x7fff001fee25 = t395;
    *(uint8_t*)0x7fff001fee24 = t396;
    *(uint8_t*)0x7fff001fee23 = t397;
    *(uint8_t*)0x7fff001fee22 = t398;
    *(uint8_t*)0x7fff001fee21 = t399;
    *(uint64_t*)0x7fff001fee20 = v5203;

    // 0x1807534f0: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t400;
    *(uint8_t*)0x7fff001fee06 = t401;
    *(uint8_t*)0x7fff001fee05 = t402;
    *(uint8_t*)0x7fff001fee04 = t403;
    *(uint8_t*)0x7fff001fee03 = t404;
    *(uint8_t*)0x7fff001fee02 = t405;
    *(uint8_t*)0x7fff001fee01 = t406;
    *(uint64_t*)0x7fff001fee00 = v5234;

    // 0x1807535e0: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5506;

    // 0x18075362d: cmp r12, rax
    *(bytes<0>*)<sym> = 0x9cc62643f11ad19e;

    // 0x18075364e: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0xa3;
    *(uint8_t*)0x7fff001fedde = 0xda;
    *(uint8_t*)0x7fff001feddd = 0xc5;
    *(uint8_t*)0x7fff001feddc = 0x5b;
    *(uint8_t*)0x7fff001feddb = 0x90;
    *(uint8_t*)0x7fff001fedda = 0x17;
    *(uint8_t*)0x7fff001fedd9 = 0x91;
    *(uint64_t*)0x7fff001fedd8 = v5624;

    // 0x1807536c6: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5683;

    // 0x1807536d4: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t407;
    *(uint8_t*)0x7fff001fedd6 = t408;
    *(uint8_t*)0x7fff001fedd5 = t409;
    *(uint8_t*)0x7fff001fedd4 = t410;
    *(uint8_t*)0x7fff001fedd3 = t411;
    *(uint8_t*)0x7fff001fedd2 = t412;
    *(uint8_t*)0x7fff001fedd1 = t413;
    *(uint64_t*)0x7fff001fedd0 = v5793;

    // 0x1807536db: mov ecx, eax
    *(bytes<0>*)<sym> = t414;

    // 0x1807536ff: and eax, ecx
    *(bytes<0>*)<sym> = t415;

    // 0x18075370f: or eax, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t416;

    // 0x18075375a: mov qword ptr [r13], r11
    *(uint8_t*)0x7fff001fee47 = t417;
    *(uint8_t*)0x7fff001fee46 = t418;
    *(uint8_t*)0x7fff001fee45 = t419;
    *(uint8_t*)0x7fff001fee44 = t420;
    *(uint8_t*)0x7fff001fee43 = t421;
    *(uint8_t*)0x7fff001fee42 = t422;
    *(uint8_t*)0x7fff001fee41 = t423;
    *(uint64_t*)0x7fff001fee40 = v5801;

    // 0x18075375e: mov qword ptr [r13 + 0x38], rdi
    *(uint8_t*)0x7fff001fee7f = t424;
    *(uint8_t*)0x7fff001fee7e = t425;
    *(uint8_t*)0x7fff001fee7d = t426;
    *(uint8_t*)0x7fff001fee7c = t427;
    *(uint8_t*)0x7fff001fee7b = t428;
    *(uint8_t*)0x7fff001fee7a = t429;
    *(uint8_t*)0x7fff001fee79 = t430;
    *(uint64_t*)0x7fff001fee78 = v5933;

    // 0x180753780: movzx esi, sil
    *(bytes<0>*)<sym> = t355;
    *(bytes<0>*)<sym> = t431;

    // 0x180753784: and esi, edi
    *(bytes<0>*)<sym> = t432;

    // 0x180753790: or esi, r15d
    *(bytes<0>*)<sym> = t433;

    // 0x180753793: movzx edx, dl
    *(bytes<0>*)<sym> = t434;
    *(bytes<0>*)<sym> = t435;

    // 0x180753796: and edx, esi
    *(bytes<0>*)<sym> = t436;

    // 0x180753798: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5931;

    // 0x1807537a6: mov qword ptr [r13 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t437;
    *(uint8_t*)0x7fff001feebe = t438;
    *(uint8_t*)0x7fff001feebd = t439;
    *(uint8_t*)0x7fff001feebc = t440;
    *(uint8_t*)0x7fff001feebb = t441;
    *(uint8_t*)0x7fff001feeba = t442;
    *(uint8_t*)0x7fff001feeb9 = t443;
    *(uint64_t*)0x7fff001feeb8 = v6096;

    // 0x1807537cf: mov qword ptr [r13 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t444;
    *(uint8_t*)0x7fff001feec6 = t445;
    *(uint8_t*)0x7fff001feec5 = t446;
    *(uint8_t*)0x7fff001feec4 = t447;
    *(uint8_t*)0x7fff001feec3 = t448;
    *(uint8_t*)0x7fff001feec2 = t449;
    *(uint8_t*)0x7fff001feec1 = t450;
    *(uint64_t*)0x7fff001feec0 = v6159;

    // 0x18075388d: mov qword ptr [r12 + 0xc8], r11
    *(uint8_t*)0x7fff001fef0f = t451;
    *(uint8_t*)0x7fff001fef0e = t452;
    *(uint8_t*)0x7fff001fef0d = t453;
    *(uint8_t*)0x7fff001fef0c = t454;
    *(uint8_t*)0x7fff001fef0b = t455;
    *(uint8_t*)0x7fff001fef0a = t456;
    *(uint8_t*)0x7fff001fef09 = t457;
    *(uint64_t*)0x7fff001fef08 = v6394;

    // 0x1807538c1: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x80;
    *(uint8_t*)0x7fff001fefb2 = 0xb6;
    *(uint8_t*)0x7fff001fefb1 = 0x46;
    *(uint64_t*)0x7fff001fefb0 = v6448;

    // 0x1807538fc: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t458;
    *(uint8_t*)0x7fff001fefde = t459;
    *(uint8_t*)0x7fff001fefdd = t460;
    *(uint8_t*)0x7fff001fefdc = t461;
    *(uint8_t*)0x7fff001fefdb = t462;
    *(uint8_t*)0x7fff001fefda = t463;
    *(uint8_t*)0x7fff001fefd9 = t464;
    *(uint64_t*)0x7fff001fefd8 = v6511;

    // 0x1803bc1f5: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xc1;
    *(uint64_t*)0x7fff001fee38 = 0x1803bc1fa;

    // 0x1803bc202: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xc2;
    *(uint64_t*)0x7fff001feff8 = 0x1803bc207;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t465;
    *(uint8_t*)0x7fff001feff6 = t466;
    *(uint8_t*)0x7fff001feff5 = t467;
    *(uint8_t*)0x7fff001feff4 = t468;
    *(uint8_t*)0x7fff001feff3 = t469;
    *(uint8_t*)0x7fff001feff2 = t470;
    *(uint8_t*)0x7fff001feff1 = t471;
    *(uint64_t*)0x7fff001feff0 = v6782;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t472;
    *(uint8_t*)0x7fff001fefee = t473;
    *(uint8_t*)0x7fff001fefed = t474;
    *(uint8_t*)0x7fff001fefec = t475;
    *(uint8_t*)0x7fff001fefeb = t476;
    *(uint8_t*)0x7fff001fefea = t477;
    *(uint8_t*)0x7fff001fefe9 = t478;
    *(uint64_t*)0x7fff001fefe8 = v6740;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t479;
    *(uint8_t*)0x7fff001fefe6 = t480;
    *(uint8_t*)0x7fff001fefe5 = t481;
    *(uint8_t*)0x7fff001fefe4 = t482;
    *(uint8_t*)0x7fff001fefe3 = t483;
    *(uint8_t*)0x7fff001fefe2 = t484;
    *(uint8_t*)0x7fff001fefe1 = t485;
    *(uint64_t*)0x7fff001fefe0 = v6774;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v6768;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t486;
```
