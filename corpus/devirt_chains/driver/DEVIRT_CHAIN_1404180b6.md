# Devirtualized pseudocode — chain driver_1404180b6

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404180b6` |
| seed | `0x8cb8fc75d942f3e8` |
| insns_emulated | `3575` |
| expected_insns | `880` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x74fd70b0737a762c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 845 |
| raw mem_writes | 6391 |
| stmts after lifting | 2116 |
| constant-only writes before fold | 1084 |
| constant-only writes after fold  | 1084 |
| byte-stores coalesced | 115 |
| stmts killed by DCE | 561 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.54 |

## Final register state (meta.final_regs)

```
   rax = 0x74fd70b0737a61d8
   rcx = 0x3a9efad0a507831f
   rdx = 0xc9d87022f00c6780
   r12 = 0x600000000400
   r13 = 0x7fff001ff068
   rsp = 0x7fff001fefa8
   rip = 0x74fd70b0737a762e
```

## CSE common sub-expressions

```
    t1 = (v3263 + v3233)
    t2 = (v3284 + v3233)
    t3 = (v4367 + v2056)
    t4 = (v4510 ^ v4506)
    t5 = (v4512 * v4506)
    t6 = (v4523 >> 0x3c)
    t7 = (v4532 >> 0x20)
    t8 = (v4534 >> (zext<64>(extract<7:0>(v4525)) & 0x3f))
    t9 = (v4541 ^ v4519)
   t10 = (v4564 * v4506)
   t11 = (v4577 ^ v4575)
   t12 = (v4581 * v4575)
   t13 = (v4592 >> 0x3c)
   t14 = (v4601 >> 0x20)
   t15 = (v4603 >> (zext<64>(extract<7:0>(v4594)) & 0x3f))
   t16 = (v4610 ^ v4588)
   t17 = (v4617 * v4575)
   t18 = (v4624 ^ v4571)
   t19 = (v4637 ^ v4635)
   t20 = (v4639 * v4635)
   t21 = (v4650 >> 0x3c)
   t22 = (v4659 >> 0x20)
   t23 = (v4661 >> (zext<64>(extract<7:0>(v4652)) & 0x3f))
   t24 = (v4675 + v4628)
   t25 = (v4668 ^ v4646)
   t26 = (v4685 * v4635)
   t27 = (v4692 ^ v4571)
   t28 = (v4705 ^ v4703)
   t29 = (v4707 * v4703)
   t30 = (v4718 >> 0x3c)
   t31 = (v4727 >> 0x20)
   t32 = (v4729 >> (zext<64>(extract<7:0>(v4720)) & 0x3f))
   t33 = (v4743 ^ v4696)
   t34 = (v4736 ^ v4714)
   t35 = (v4752 * v4703)
   t36 = (v4759 ^ v4571)
   t37 = (v4770 ^ v4763)
   t38 = (v4772 | v4745)
   t39 = concat(0x0, ((v4806 == 1) ? 0x1 : 0x0))
   t40 = (v4812 ^ v4810)
   t41 = (v4814 * v4810)
   t42 = (v4825 >> 0x3c)
   t43 = (v4834 >> 0x20)
   t44 = (v4836 >> (zext<64>(extract<7:0>(v4827)) & 0x3f))
   t45 = (v4843 ^ v4821)
   t46 = (v4850 * v4810)
   t47 = (v4857 ^ v4571)
   t48 = concat(0x0, ((v4883 == 1) ? 0x1 : 0x0))
   t49 = zext<?>(v4887)
   t50 = (v4888 * v4677)
   t51 = (v4903 ^ v4899)
   t52 = (v4905 * v4899)
   t53 = (v4916 >> 0x3c)
   t54 = (v4925 >> 0x20)
   t55 = (v4927 >> (zext<64>(extract<7:0>(v4918)) & 0x3f))
   t56 = (v4943 ^ v4941)
   t57 = (v4947 * v4941)
   t58 = (v4958 >> 0x3c)
   t59 = (v4967 >> 0x20)
   t60 = (v4969 >> (zext<64>(extract<7:0>(v4960)) & 0x3f))
   t61 = (v4934 ^ v4912)
   t62 = (v4983 * v4899)
   t63 = (v4976 ^ v4954)
   t64 = (v4994 * v4941)
   t65 = (v5001 ^ v4990)
   t66 = (v5012 ^ v5005)
   t67 = (v5023 ^ v5021)
   t68 = (v5025 * v5021)
   t69 = (v5036 >> 0x3c)
   t70 = (v5045 >> 0x20)
   t71 = (v5047 >> (zext<64>(extract<7:0>(v5038)) & 0x3f))
   t72 = (v5054 ^ v5032)
   t73 = (v5061 * v5021)
   t74 = (v5068 ^ v4990)
   t75 = (v5079 ^ v5072)
   t76 = (v5090 ^ v5088)
   t77 = (v5092 * v5088)
   t78 = (v5103 >> 0x3c)
   t79 = (v5112 >> 0x20)
   t80 = (v5114 >> (zext<64>(extract<7:0>(v5105)) & 0x3f))
   t81 = (v5081 | v5014)
   t82 = (v5121 ^ v5099)
   t83 = (v5135 * v5088)
   t84 = (v5142 ^ v4990)
   t85 = (v5153 ^ v5146)
   t86 = (v5186 - v4895)
   t87 = (v5155 | v5128)
   t88 = concat(0x0, ((v5205 == 1) ? 0x1 : 0x0))
   t89 = zext<?>(v5211)
   t90 = (v5234 ^ v5232)
   t91 = (v5236 * v5232)
   t92 = (v5247 >> 0x3c)
   t93 = (v5256 >> 0x20)
   t94 = (v5258 >> (zext<64>(extract<7:0>(v5249)) & 0x3f))
   t95 = (v5265 ^ v5243)
   t96 = (v5272 * v5232)
   t97 = (v5279 ^ v4990)
   t98 = (v5196 + v4895)
   t99 = (v5309 - v5301)
  t100 = (v5319 + v5311)
  t101 = (v5321 * v5219)
  t102 = (v5335 * v3612)
  t103 = (v5343 ^ v5341)
  t104 = (v5345 * v5341)
  t105 = (v5356 >> 0x3c)
  t106 = (v5365 >> 0x20)
  t107 = (v5367 >> (zext<64>(extract<7:0>(v5358)) & 0x3f))
  t108 = (v5381 - v5301)
  t109 = (v5383 - v5329)
  t110 = (v5374 ^ v5352)
  t111 = (v5399 * v5341)
  t112 = (v5412 ^ v5410)
  t113 = (v5414 * v5410)
  t114 = (v5425 >> 0x3c)
  t115 = (v5434 >> 0x20)
  t116 = (v5436 >> (zext<64>(extract<7:0>(v5427)) & 0x3f))
  t117 = (v5443 ^ v5421)
  t118 = (v5450 * v5410)
  t119 = (v5406 ^ v5457)
  t120 = (v5470 ^ v5468)
  t121 = (v5472 * v5468)
  t122 = (v5483 >> 0x3c)
  t123 = (v5492 >> 0x20)
  t124 = (v5494 >> (zext<64>(extract<7:0>(v5485)) & 0x3f))
  t125 = (v5508 ^ v5461)
  t126 = (v5501 ^ v5479)
  t127 = (v5517 * v5468)
  t128 = (v5524 ^ v5457)
  t129 = (v5535 ^ v5528)
  t130 = (v5537 | v5510)
  t131 = concat(extract<63:8>(v5572), ((v5577 == 1) ? 0x1 : 0x0))
  t132 = (v5583 ^ v5581)
  t133 = (v5585 * v5581)
  t134 = (v5596 >> 0x3c)
  t135 = (v5605 >> 0x20)
  t136 = (v5607 >> (zext<64>(extract<7:0>(v5598)) & 0x3f))
  t137 = concat(extract<63:8>(v5572), 0x0)
  t138 = (v5614 ^ v5592)
  t139 = (v5628 * v5581)
  t140 = (v5635 ^ v5457)
  t141 = concat(0x0, ((v5654 == 1) ? 0x1 : 0x0))
  t142 = (v5684 ^ v5682)
  t143 = (v5686 * v5682)
  t144 = (v5697 >> 0x3c)
  t145 = (v5706 >> 0x20)
  t146 = (v5708 >> (zext<64>(extract<7:0>(v5699)) & 0x3f))
  t147 = (v5715 ^ v5693)
  t148 = (v5722 * v5682)
  t149 = (v5729 ^ v5457)
  t150 = (v5751 - v5301)
  t151 = (v5753 - v5329)
  t152 = (v5777 + v5769)
  t153 = (v5301 + v3508)
  t154 = (v5787 + v5329)
  t155 = (v5811 + v5803)
  t156 = (v6217 * v6219)
  t157 = (v6219 - v6183)
  t158 = (v6225 * v6210)
  t159 = (v6221 - v6183)
  t160 = (v6233 + v6183)
  t161 = (v6237 - v6233)
  t162 = (v6284 & v6280)
  t163 = (v6286 + v6286)
  t164 = (v6280 + v6282)
  t165 = (v6301 - v6293)
  t166 = (v6319 & v6041)
  t167 = (v6309 & v6041)
  t168 = (v6311 & v6041)
  t169 = (v6342 >> 0x26)
  t170 = (v6351 >> 0x25)
  t171 = zext<?>(v6360)
  t172 = concat(0x0, (((~(v6377) & ~(v6381)) == 1) ? 0x1 : 0x0))
  t173 = zext<?>(v6385)
  t174 = zext<?>(v6435)
  t175 = zext<?>(v6444)
  t176 = zext<?>(v6453)
  t177 = (v6454 << 0x26)
  t178 = (v6462 | v6335)
  t179 = (v6476 - v6469)
  t180 = (v6478 * v6493)
  t181 = (v6500 + v6469)
  t182 = (v6525 - v6523)
  t183 = (v6405 - v6558)
  t184 = (v6591 - v6282)
  t185 = (v6655 * v6657)
  t186 = zext<?>(v6686)
  t187 = (v6210 * v3265)
  t188 = (v6736 - v6722)
  t189 = (v6722 + v6728)
  t190 = (v6777 - v6779)
  t191 = (v6807 * v6815)
  t192 = (v6815 | v6799)
  t193 = (v6821 * v6781)
  t194 = (v5337 - v6779)
  t195 = (v6832 - v6828)
  t196 = (v6852 + v6779)
  t197 = (v6881 - v6879)
  t198 = (v6916 - v6914)
  t199 = (v6951 - v6949)
  t200 = (v6493 * v3286)
  t201 = (v6984 + v6728)
  t202 = (v7009 + v7007)
  t203 = (v6409 - v7011)
  t204 = (v7029 + v7019)
  t205 = (v7039 + v7027)
  t206 = (v7102 + v5733)
  t207 = (v6801 - v6817)
  t208 = (v7169 + v7161)
  t209 = (v7183 + v6817)
  t210 = (v7207 + v7199)
  t211 = (v7209 + v5825)
  t212 = (v7393 * v7391)
  t213 = (v7399 >> 0x20)
  t214 = (v7408 >> 0x3c)
  t215 = (v7401 >> (zext<64>(extract<7:0>(v7410)) & 0x3f))
  t216 = (v7417 ^ v7395)
  t217 = (v7424 * v7391)
  t218 = (v7431 ^ v7257)
  t219 = (v7455 * v7435)
  t220 = (v7461 ^ v7257)
  t221 = (v7463 ^ v7457)
  t222 = (v7435 * v7389)
  t223 = (v7481 - v7477)
  t224 = extract<63:56>(v2048)
  t225 = extract<55:48>(v2048)
  t226 = extract<47:40>(v2048)
  t227 = extract<39:32>(v2048)
  t228 = extract<31:24>(v2048)
  t229 = extract<23:16>(v2048)
  t230 = extract<15:8>(v2048)
  t231 = extract<63:56>(v2050)
  t232 = extract<55:48>(v2050)
  t233 = extract<47:40>(v2050)
  t234 = extract<39:32>(v2050)
  t235 = extract<31:24>(v2050)
  t236 = extract<23:16>(v2050)
  t237 = extract<15:8>(v2050)
  t238 = extract<63:56>(v2054)
  t239 = extract<55:48>(v2054)
  t240 = extract<47:40>(v2054)
  t241 = extract<39:32>(v2054)
  t242 = extract<31:24>(v2054)
  t243 = extract<23:16>(v2054)
  t244 = extract<15:8>(v2054)
  t245 = extract<63:56>(v2058)
  t246 = extract<55:48>(v2058)
  t247 = extract<47:40>(v2058)
  t248 = extract<39:32>(v2058)
  t249 = extract<31:24>(v2058)
  t250 = extract<23:16>(v2058)
  t251 = extract<15:8>(v2058)
  t252 = extract<63:56>(v2056)
  t253 = extract<55:48>(v2056)
  t254 = extract<47:40>(v2056)
  t255 = extract<39:32>(v2056)
  t256 = extract<31:24>(v2056)
  t257 = extract<23:16>(v2056)
  t258 = extract<15:8>(v2056)
  t259 = extract<63:56>(v2051)
  t260 = extract<55:48>(v2051)
  t261 = extract<47:40>(v2051)
  t262 = extract<39:32>(v2051)
  t263 = extract<31:24>(v2051)
  t264 = extract<23:16>(v2051)
  t265 = extract<15:8>(v2051)
  t266 = extract<63:56>(v2053)
  t267 = extract<55:48>(v2053)
  t268 = extract<47:40>(v2053)
  t269 = extract<39:32>(v2053)
  t270 = extract<31:24>(v2053)
  t271 = extract<23:16>(v2053)
  t272 = extract<15:8>(v2053)
  t273 = extract<63:56>(v2055)
  t274 = extract<55:48>(v2055)
  t275 = extract<47:40>(v2055)
  t276 = extract<39:32>(v2055)
  t277 = extract<31:24>(v2055)
  t278 = extract<23:16>(v2055)
  t279 = extract<15:8>(v2055)
  t280 = extract<63:56>(v2057)
  t281 = extract<55:48>(v2057)
  t282 = extract<47:40>(v2057)
  t283 = extract<39:32>(v2057)
  t284 = extract<31:24>(v2057)
  t285 = extract<23:16>(v2057)
  t286 = extract<15:8>(v2057)
  t287 = extract<63:56>(v2403)
  t288 = extract<55:48>(v2403)
  t289 = extract<47:40>(v2403)
  t290 = extract<39:32>(v2403)
  t291 = extract<31:24>(v2403)
  t292 = extract<23:16>(v2403)
  t293 = extract<15:8>(v2403)
  t294 = extract<63:56>(v2059)
  t295 = extract<55:48>(v2059)
  t296 = extract<47:40>(v2059)
  t297 = extract<39:32>(v2059)
  t298 = extract<31:24>(v2059)
  t299 = extract<23:16>(v2059)
  t300 = extract<15:8>(v2059)
  t301 = extract<63:56>(v2049)
  t302 = extract<55:48>(v2049)
  t303 = extract<47:40>(v2049)
  t304 = extract<39:32>(v2049)
  t305 = extract<31:24>(v2049)
  t306 = extract<23:16>(v2049)
  t307 = extract<15:8>(v2049)
  t308 = extract<63:56>(v3265)
  t309 = extract<55:48>(v3265)
  t310 = extract<47:40>(v3265)
  t311 = extract<39:32>(v3265)
  t312 = extract<31:24>(v3265)
  t313 = extract<23:16>(v3265)
  t314 = extract<15:8>(v3265)
  t315 = extract<63:56>(v3286)
  t316 = extract<55:48>(v3286)
  t317 = extract<47:40>(v3286)
  t318 = extract<39:32>(v3286)
  t319 = extract<31:24>(v3286)
  t320 = extract<23:16>(v3286)
  t321 = extract<15:8>(v3286)
  t322 = extract<63:56>(v3521)
  t323 = extract<55:48>(v3521)
  t324 = extract<47:40>(v3521)
  t325 = extract<39:32>(v3521)
  t326 = extract<31:24>(v3521)
  t327 = extract<23:16>(v3521)
  t328 = extract<15:8>(v3521)
  t329 = extract<63:56>(v3534)
  t330 = extract<55:48>(v3534)
  t331 = extract<47:40>(v3534)
  t332 = extract<39:32>(v3534)
  t333 = extract<31:24>(v3534)
  t334 = extract<23:16>(v3534)
  t335 = extract<15:8>(v3534)
  t336 = extract<63:56>(v3560)
  t337 = extract<55:48>(v3560)
  t338 = extract<47:40>(v3560)
  t339 = extract<39:32>(v3560)
  t340 = extract<31:24>(v3560)
  t341 = extract<23:16>(v3560)
  t342 = extract<15:8>(v3560)
  t343 = extract<63:56>(v3573)
  t344 = extract<55:48>(v3573)
  t345 = extract<47:40>(v3573)
  t346 = extract<39:32>(v3573)
  t347 = extract<31:24>(v3573)
  t348 = extract<23:16>(v3573)
  t349 = extract<15:8>(v3573)
  t350 = extract<63:56>(v3586)
  t351 = extract<55:48>(v3586)
  t352 = extract<47:40>(v3586)
  t353 = extract<39:32>(v3586)
  t354 = extract<31:24>(v3586)
  t355 = extract<23:16>(v3586)
  t356 = extract<15:8>(v3586)
  t357 = extract<63:56>(v3612)
  t358 = extract<55:48>(v3612)
  t359 = extract<47:40>(v3612)
  t360 = extract<39:32>(v3612)
  t361 = extract<31:24>(v3612)
  t362 = extract<23:16>(v3612)
  t363 = extract<15:8>(v3612)
  t364 = extract<63:56>(v3625)
  t365 = extract<55:48>(v3625)
  t366 = extract<47:40>(v3625)
  t367 = extract<39:32>(v3625)
  t368 = extract<31:24>(v3625)
  t369 = extract<23:16>(v3625)
  t370 = extract<15:8>(v3625)
  t371 = extract<63:56>(v3638)
  t372 = extract<55:48>(v3638)
  t373 = extract<47:40>(v3638)
  t374 = extract<39:32>(v3638)
  t375 = extract<31:24>(v3638)
  t376 = extract<23:16>(v3638)
  t377 = extract<15:8>(v3638)
  t378 = extract<63:56>(v3651)
  t379 = extract<55:48>(v3651)
  t380 = extract<47:40>(v3651)
  t381 = extract<39:32>(v3651)
  t382 = extract<31:24>(v3651)
  t383 = extract<23:16>(v3651)
  t384 = extract<15:8>(v3651)
  t385 = extract<63:56>(v4302)
  t386 = extract<55:48>(v4302)
  t387 = extract<47:40>(v4302)
  t388 = extract<39:32>(v4302)
  t389 = extract<31:24>(v4302)
  t390 = extract<23:16>(v4302)
  t391 = extract<15:8>(v4302)
  t392 = extract<63:56>(v4315)
  t393 = extract<55:48>(v4315)
  t394 = extract<47:40>(v4315)
  t395 = extract<39:32>(v4315)
  t396 = extract<31:24>(v4315)
  t397 = extract<23:16>(v4315)
  t398 = extract<15:8>(v4315)
  t399 = extract<63:56>(v4328)
  t400 = extract<55:48>(v4328)
  t401 = extract<47:40>(v4328)
  t402 = extract<39:32>(v4328)
  t403 = extract<31:24>(v4328)
  t404 = extract<23:16>(v4328)
  t405 = extract<15:8>(v4328)
  t406 = extract<63:56>(v4341)
  t407 = extract<55:48>(v4341)
  t408 = extract<47:40>(v4341)
  t409 = extract<39:32>(v4341)
  t410 = extract<31:24>(v4341)
  t411 = extract<23:16>(v4341)
  t412 = extract<15:8>(v4341)
  t413 = extract<63:56>(v4354)
  t414 = extract<55:48>(v4354)
  t415 = extract<47:40>(v4354)
  t416 = extract<39:32>(v4354)
  t417 = extract<31:24>(v4354)
  t418 = extract<23:16>(v4354)
  t419 = extract<15:8>(v4354)
  t420 = extract<63:56>(v4369)
  t421 = extract<55:48>(v4369)
  t422 = extract<47:40>(v4369)
  t423 = extract<39:32>(v4369)
  t424 = extract<31:24>(v4369)
  t425 = extract<23:16>(v4369)
  t426 = extract<15:8>(v4369)
  t427 = (v4861 - v4868)
  t428 = (extract<31:0>(v4885) & extract<31:0>(v4808))
  t429 = (extract<31:0>(v5209) & 0x1)
  t430 = extract<63:56>(v5212)
  t431 = extract<55:48>(v5212)
  t432 = extract<47:40>(v5212)
  t433 = extract<39:32>(v5212)
  t434 = extract<31:24>(v5211)
  t435 = extract<23:16>(v5211)
  t436 = extract<15:8>(v5211)
  t437 = extract<63:56>(v5283)
  t438 = extract<55:48>(v5283)
  t439 = extract<47:40>(v5283)
  t440 = extract<39:32>(v5283)
  t441 = extract<31:24>(v5283)
  t442 = extract<23:16>(v5283)
  t443 = extract<15:8>(v5283)
  t444 = (v5639 - v5646)
  t445 = extract<63:56>(v5733)
  t446 = extract<55:48>(v5733)
  t447 = extract<47:40>(v5733)
  t448 = extract<39:32>(v5733)
  t449 = extract<31:24>(v5733)
  t450 = extract<23:16>(v5733)
  t451 = extract<15:8>(v5733)
  t452 = extract<63:56>(v5825)
  t453 = extract<55:48>(v5825)
  t454 = extract<47:40>(v5825)
  t455 = extract<39:32>(v5825)
  t456 = extract<31:24>(v5825)
  t457 = extract<23:16>(v5825)
  t458 = extract<15:8>(v5825)
  t459 = (extract<31:0>(v6353) & 0x169bde0)
  t460 = (v6335 - v6328)
  t461 = (extract<31:0>(v6383) | v6360)
  t462 = (v6328 - v6321)
  t463 = extract<63:56>(v6411)
  t464 = extract<55:48>(v6411)
  t465 = extract<47:40>(v6411)
  t466 = extract<39:32>(v6411)
  t467 = extract<31:24>(v6411)
  t468 = extract<23:16>(v6411)
  t469 = extract<15:8>(v6411)
  t470 = extract<63:56>(v6272)
  t471 = extract<55:48>(v6272)
  t472 = extract<47:40>(v6272)
  t473 = extract<39:32>(v6272)
  t474 = extract<31:24>(v6272)
  t475 = extract<23:16>(v6272)
  t476 = extract<15:8>(v6272)
  t477 = (extract<31:0>(v6344) + zext<?>(v6395))
  t478 = (v6435 - v6385)
  t479 = (v6444 + 0x2b4def0)
  t480 = extract<63:56>(v6504)
  t481 = extract<55:48>(v6504)
  t482 = extract<47:40>(v6504)
  t483 = extract<39:32>(v6504)
  t484 = extract<31:24>(v6504)
  t485 = extract<23:16>(v6504)
  t486 = extract<15:8>(v6504)
  t487 = extract<63:56>(v6572)
  t488 = extract<55:48>(v6572)
  t489 = extract<47:40>(v6572)
  t490 = extract<39:32>(v6572)
  t491 = extract<31:24>(v6572)
  t492 = extract<23:16>(v6572)
  t493 = extract<15:8>(v6572)
  t494 = extract<63:56>(v6605)
  t495 = extract<55:48>(v6605)
  t496 = extract<47:40>(v6605)
  t497 = extract<39:32>(v6605)
  t498 = extract<31:24>(v6605)
  t499 = extract<23:16>(v6605)
  t500 = extract<15:8>(v6605)
  t501 = extract<63:56>(v6667)
  t502 = extract<55:48>(v6667)
  t503 = extract<47:40>(v6667)
  t504 = extract<39:32>(v6667)
  t505 = extract<31:24>(v6667)
  t506 = extract<23:16>(v6667)
  t507 = extract<15:8>(v6667)
  t508 = extract<31:0>(v5337)
  t509 = extract<63:56>(v6758)
  t510 = extract<55:48>(v6758)
  t511 = extract<47:40>(v6758)
  t512 = extract<39:32>(v6758)
  t513 = extract<31:24>(v6758)
  t514 = extract<23:16>(v6758)
  t515 = extract<15:8>(v6758)
  t516 = extract<63:56>(v6860)
  t517 = extract<55:48>(v6860)
  t518 = extract<47:40>(v6860)
  t519 = extract<39:32>(v6860)
  t520 = extract<31:24>(v6860)
  t521 = extract<23:16>(v6860)
  t522 = extract<15:8>(v6860)
  t523 = extract<63:56>(v6895)
  t524 = extract<55:48>(v6895)
  t525 = extract<47:40>(v6895)
  t526 = extract<39:32>(v6895)
  t527 = extract<31:24>(v6895)
  t528 = extract<23:16>(v6895)
  t529 = extract<15:8>(v6895)
  t530 = extract<63:56>(v6930)
  t531 = extract<55:48>(v6930)
  t532 = extract<47:40>(v6930)
  t533 = extract<39:32>(v6930)
  t534 = extract<31:24>(v6930)
  t535 = extract<23:16>(v6930)
  t536 = extract<15:8>(v6930)
  t537 = extract<63:56>(v6965)
  t538 = extract<55:48>(v6965)
  t539 = extract<47:40>(v6965)
  t540 = extract<39:32>(v6965)
  t541 = extract<31:24>(v6965)
  t542 = extract<23:16>(v6965)
  t543 = extract<15:8>(v6965)
  t544 = extract<63:56>(v6988)
  t545 = extract<55:48>(v6988)
  t546 = extract<47:40>(v6988)
  t547 = extract<39:32>(v6988)
  t548 = extract<31:24>(v6988)
  t549 = extract<23:16>(v6988)
  t550 = extract<15:8>(v6988)
  t551 = extract<63:56>(v7053)
  t552 = extract<55:48>(v7053)
  t553 = extract<47:40>(v7053)
  t554 = extract<39:32>(v7053)
  t555 = extract<31:24>(v7053)
  t556 = extract<23:16>(v7053)
  t557 = extract<15:8>(v7053)
  t558 = extract<63:56>(v7263)
  t559 = extract<55:48>(v7263)
  t560 = extract<47:40>(v7263)
  t561 = extract<39:32>(v7263)
  t562 = extract<31:24>(v7263)
  t563 = extract<23:16>(v7263)
  t564 = extract<15:8>(v7263)
  t565 = extract<63:56>(v7271)
  t566 = extract<55:48>(v7271)
  t567 = extract<47:40>(v7271)
  t568 = extract<39:32>(v7271)
  t569 = extract<31:24>(v7271)
  t570 = extract<23:16>(v7271)
  t571 = extract<15:8>(v7271)
  t572 = extract<63:56>(v7303)
  t573 = extract<55:48>(v7303)
  t574 = extract<47:40>(v7303)
  t575 = extract<39:32>(v7303)
  t576 = extract<31:24>(v7303)
  t577 = extract<23:16>(v7303)
  t578 = extract<15:8>(v7303)
  t579 = extract<63:56>(v7301)
  t580 = extract<55:48>(v7301)
  t581 = extract<47:40>(v7301)
  t582 = extract<39:32>(v7301)
  t583 = extract<31:24>(v7301)
  t584 = extract<23:16>(v7301)
  t585 = extract<15:8>(v7301)
  t586 = extract<63:56>(v7387)
  t587 = extract<55:48>(v7387)
  t588 = extract<47:40>(v7387)
  t589 = extract<39:32>(v7387)
  t590 = extract<31:24>(v7387)
  t591 = extract<23:16>(v7387)
  t592 = extract<15:8>(v7387)
  t593 = extract<7:0>(v7483)
  t594 = (0x2 * extract<7:0>(v7483))
  t595 = (0x3 * extract<7:0>(v7483))
  t596 = (0x4 * extract<7:0>(v7483))
  t597 = (0x5 * extract<7:0>(v7483))
  t598 = (0x6 * extract<7:0>(v7483))
  t599 = (0x7 * extract<7:0>(v7483))
  t600 = (0x8 * extract<7:0>(v7483))
  t601 = (0x9 * extract<7:0>(v7483))
  t602 = (0xa * extract<7:0>(v7483))
  t603 = (0xb * extract<7:0>(v7483))
  t604 = (0xc * extract<7:0>(v7483))
  t605 = (0xd * extract<7:0>(v7483))
  t606 = (0xe * extract<7:0>(v7483))
  t607 = (0xf * extract<7:0>(v7483))
  t608 = (0x10 * extract<7:0>(v7483))
  t609 = (0x11 * extract<7:0>(v7483))
  t610 = (0x12 * extract<7:0>(v7483))
  t611 = (0x13 * extract<7:0>(v7483))
  t612 = (0x14 * extract<7:0>(v7483))
  t613 = (0x15 * extract<7:0>(v7483))
  t614 = (0x16 * extract<7:0>(v7483))
  t615 = (0x17 * extract<7:0>(v7483))
  t616 = (0x18 * extract<7:0>(v7483))
  t617 = (0x19 * extract<7:0>(v7483))
  t618 = (0x1a * extract<7:0>(v7483))
  t619 = (0x1b * extract<7:0>(v7483))
  t620 = (0x1c * extract<7:0>(v7483))
  t621 = (0x1d * extract<7:0>(v7483))
  t622 = (0x1e * extract<7:0>(v7483))
  t623 = (0x1f * extract<7:0>(v7483))
  t624 = (0x20 * extract<7:0>(v7483))
  t625 = (0x21 * extract<7:0>(v7483))
  t626 = (0x22 * extract<7:0>(v7483))
  t627 = (0x23 * extract<7:0>(v7483))
  t628 = (0x24 * extract<7:0>(v7483))
  t629 = (0x25 * extract<7:0>(v7483))
  t630 = (0x26 * extract<7:0>(v7483))
  t631 = (0x27 * extract<7:0>(v7483))
  t632 = (0x28 * extract<7:0>(v7483))
  t633 = (0x29 * extract<7:0>(v7483))
  t634 = (0x2a * extract<7:0>(v7483))
  t635 = (0x2b * extract<7:0>(v7483))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400f280a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1422dbb29: mov rbp, rsp
    rbp = v2783;

    // 0x1422dbb33: mov rbx, r12
    rbx = v2673;

    // 0x1422dbb36: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x1422dbb3e: mov r13, qword ptr [r12 + 0x1a0]
    r13 = v2744;

    // 0x1422dbb69: mov rsi, rcx
    rsi = v2842;

    // 0x1422dbb81: mov rcx, rdx
    rcx = v2807;

    // 0x1422dbb9b: imul r12, rsi
    r12 = v2899;

    // 0x1422dbbdb: mov r15, rdi
    r15 = v2934;

    // 0x1422dbbf7: mov rsi, rax
    rsi = v3009;

    // 0x1422dbc01: mov rsi, rdi
    rsi = v2934;

    // 0x1422dbc53: mov rcx, qword ptr [rbx + 0xc0]
    rcx = v2390;

    // 0x1422dbc85: add r8, r14
    r8 = v3171;

    // 0x1422dbcbc: mov rax, qword ptr [rbx + 0xf8]
    rax = v2053;

    // 0x1422dbcc3: add rax, rcx
    rax = t1;

    // 0x1422dbccd: mov rax, qword ptr [rbx + 0x170]
    rax = v2049;

    // 0x1422dbcd4: add rax, rcx
    rax = t2;

    // 0x1422dbd35: mov r10, r9
    r10 = v2928;

    // 0x1422dbd67: mov rdi, rsi
    rdi = v3029;

    // 0x1422dbd6f: mov r12, qword ptr [rbp - 0x50]
    r12 = v2805;

    // 0x1422dbd73: mov r9, qword ptr [r12]
    r9 = v2710;

    // 0x1422dbd7b: mov r9, qword ptr [r12 + 8]
    r9 = v2048;

    // 0x1422dbd87: mov r9, qword ptr [r12 + 0x30]
    r9 = v2050;

    // 0x1422dbd9f: mov r9, qword ptr [r12 + 0x50]
    r9 = v2054;

    // 0x1422dbda8: mov r9, qword ptr [r12 + 0x88]
    r9 = v2058;

    // 0x1422dbdb7: mov r9, qword ptr [r12 + 0xe8]
    r9 = v2051;

    // 0x1422dbdc6: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x1422dbdd2: mov r9, qword ptr [r12 + 0x100]
    r9 = v2055;

    // 0x1422dbdde: mov r9, qword ptr [r12 + 0x120]
    r9 = v2057;

    // 0x1422dbdea: mov r9, qword ptr [r12 + 0x150]
    r9 = v2403;

    // 0x1422dbdf9: mov r9, qword ptr [r12 + 0x158]
    r9 = v2059;

    // 0x1422dbe08: mov r9, qword ptr [r12 + 0x198]
    r9 = v2729;

    // 0x1422dbe2f: mov r9, rbx
    r9 = v3406;

    // 0x1422dbe3e: mov r8, qword ptr [rbp - 0x38]
    r8 = v2934;

    // 0x1422dbe5a: mov rdx, rax
    rdx = v3758;

    // 0x1422dbe70: mov r12, rdi
    r12 = v3494;

    // 0x1422dbe9d: mov r9, rax
    r9 = v3871;

    // 0x1422dbf46: mov rdi, r12
    rdi = v3799;

    // 0x1422dbf8a: mov rbx, rcx
    rbx = v4219;

    // 0x1422dbfb5: mov r10, rsi
    r10 = v4292;

    // 0x1422dbfb8: mov rsi, qword ptr [r11 + rcx]
    rsi = v2056;

    // 0x1422dbfc3: mov rsi, qword ptr [r14 + rcx]
    rsi = v2056;

    // 0x1422dbfce: mov rsi, qword ptr [r13 + rcx]
    rsi = v2056;

    // 0x1422dbfda: mov rdx, qword ptr [rdx + rcx]
    rdx = v2056;

    // 0x1422dbfe5: mov rdx, qword ptr [r9 + rcx]
    rdx = v2056;

    // 0x1422dbff0: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3233;

    // 0x1422dbff4: add rdx, qword ptr [rax + rcx]
    rdx = t3;

    // 0x1422dbffc: mov r9, rcx
    r9 = v4282;

    // 0x1422dc010: mov r14, qword ptr [rbp - 0x28]
    r14 = v3428;

    // 0x1422dc027: mov rax, r15
    rax = v4437;

    // 0x1422dc052: mov r8, qword ptr [rbp - 0x68]
    r8 = v3625;

    // 0x1422dc056: mov rdi, r8
    rdi = v4508;

    // 0x1422dc059: xor rdi, rsi
    rdi = t4;

    // 0x1422dc05c: imul rdi, rsi
    rdi = t5;

    // 0x1422dc060: mov rcx, rdi
    rcx = v4519;

    // 0x1422dc063: shr rcx, 0x3c
    rcx = t6;

    // 0x1422dc067: mov rax, rdi
    rax = v4519;

    // 0x1422dc06a: shr rax, 0x20
    rax = t7;

    // 0x1422dc06e: shr rax, cl
    rax = t8;

    // 0x1422dc077: xor rax, rdi
    rax = t9;

    // 0x1422dc07a: imul rax, rsi
    rax = t10;

    // 0x1422dc088: mov rsi, r8
    rsi = v4508;

    // 0x1422dc08b: mov r10, r8
    r10 = v4508;

    // 0x1422dc08e: xor rsi, rdx
    rsi = t11;

    // 0x1422dc091: imul rsi, rdx
    rsi = t12;

    // 0x1422dc095: mov rcx, rsi
    rcx = v4588;

    // 0x1422dc098: shr rcx, 0x3c
    rcx = t13;

    // 0x1422dc09c: mov rdi, rsi
    rdi = v4588;

    // 0x1422dc09f: shr rdi, 0x20
    rdi = t14;

    // 0x1422dc0a3: shr rdi, cl
    rdi = t15;

    // 0x1422dc0a6: xor rdi, rsi
    rdi = t16;

    // 0x1422dc0a9: imul rdi, rdx
    rdi = t17;

    // 0x1422dc0ad: xor rdi, rax
    rdi = t18;

    // 0x1422dc0ba: mov r9, r10
    r9 = v4579;

    // 0x1422dc0bd: xor r9, r8
    r9 = t19;

    // 0x1422dc0c0: imul r9, r8
    r9 = t20;

    // 0x1422dc0c4: mov rcx, r9
    rcx = v4646;

    // 0x1422dc0c7: shr rcx, 0x3c
    rcx = t21;

    // 0x1422dc0cb: mov rsi, r9
    rsi = v4646;

    // 0x1422dc0ce: shr rsi, 0x20
    rsi = t22;

    // 0x1422dc0d2: shr rsi, cl
    rsi = t23;

    // 0x1422dc0df: add rdx, rdi
    rdx = t24;

    // 0x1422dc0e2: xor rsi, r9
    rsi = t25;

    // 0x1422dc0e5: imul rsi, r8
    rsi = t26;

    // 0x1422dc0e9: xor rsi, rax
    rsi = t27;

    // 0x1422dc0f6: mov r8, r10
    r8 = v4579;

    // 0x1422dc0f9: xor r8, rdi
    r8 = t28;

    // 0x1422dc0fc: imul r8, rdi
    r8 = t29;

    // 0x1422dc100: mov rcx, r8
    rcx = v4714;

    // 0x1422dc103: shr rcx, 0x3c
    rcx = t30;

    // 0x1422dc107: mov r9, r8
    r9 = v4714;

    // 0x1422dc10a: shr r9, 0x20
    r9 = t31;

    // 0x1422dc10e: shr r9, cl
    r9 = t32;

    // 0x1422dc11b: xor rcx, rsi
    rcx = t33;

    // 0x1422dc11e: xor r9, r8
    r9 = t34;

    // 0x1422dc121: imul r9, rdi
    r9 = t35;

    // 0x1422dc125: xor r9, rax
    r9 = t36;

    // 0x1422dc132: xor rdi, r9
    rdi = t37;

    // 0x1422dc142: or rdi, rcx
    rdi = t38;

    // 0x1422dc145: sete sil
    rsi = t39;

    // 0x1422dc153: mov r8, r10
    r8 = v4579;

    // 0x1422dc156: xor r8, rdi
    r8 = t40;

    // 0x1422dc159: imul r8, rdi
    r8 = t41;

    // 0x1422dc15d: mov rcx, r8
    rcx = v4821;

    // 0x1422dc160: shr rcx, 0x3c
    rcx = t42;

    // 0x1422dc164: mov r9, r8
    r9 = v4821;

    // 0x1422dc167: shr r9, 0x20
    r9 = t43;

    // 0x1422dc16b: shr r9, cl
    r9 = t44;

    // 0x1422dc16e: xor r9, r8
    r9 = t45;

    // 0x1422dc171: imul r9, rdi
    r9 = t46;

    // 0x1422dc175: xor r9, rax
    r9 = t47;

    // 0x1422dc187: sete al
    rax = t48;

    // 0x1422dc18a: and eax, esi
    rax = t49;

    // 0x1422dc18c: imul rax, rdx
    rax = t50;

    // 0x1422dc19a: mov r10, qword ptr [rbp - 0x58]
    r10 = v3560;

    // 0x1422dc19e: mov rdi, r10
    rdi = v4901;

    // 0x1422dc1a1: xor rdi, rsi
    rdi = t51;

    // 0x1422dc1a4: imul rdi, rsi
    rdi = t52;

    // 0x1422dc1a8: mov rcx, rdi
    rcx = v4912;

    // 0x1422dc1ab: shr rcx, 0x3c
    rcx = t53;

    // 0x1422dc1af: mov rdx, rdi
    rdx = v4912;

    // 0x1422dc1b2: shr rdx, 0x20
    rdx = t54;

    // 0x1422dc1b6: shr rdx, cl
    rdx = t55;

    // 0x1422dc1c3: mov r9, r10
    r9 = v4901;

    // 0x1422dc1c6: mov r11, r10
    r11 = v4901;

    // 0x1422dc1c9: xor r9, r8
    r9 = t56;

    // 0x1422dc1cc: imul r9, r8
    r9 = t57;

    // 0x1422dc1d0: mov rcx, r9
    rcx = v4954;

    // 0x1422dc1d3: shr rcx, 0x3c
    rcx = t58;

    // 0x1422dc1d7: mov r10, r9
    r10 = v4954;

    // 0x1422dc1da: shr r10, 0x20
    r10 = t59;

    // 0x1422dc1de: shr r10, cl
    r10 = t60;

    // 0x1422dc1e1: xor rdx, rdi
    rdx = t61;

    // 0x1422dc1e4: imul rdx, rsi
    rdx = t62;

    // 0x1422dc1e8: xor r10, r9
    r10 = t63;

    // 0x1422dc1eb: imul r10, r8
    r10 = t64;

    // 0x1422dc1ef: xor r10, rdx
    r10 = t65;

    // 0x1422dc1fc: xor rsi, r10
    rsi = t66;

    // 0x1422dc209: mov r8, r11
    r8 = v4945;

    // 0x1422dc20c: xor r8, rdi
    r8 = t67;

    // 0x1422dc20f: imul r8, rdi
    r8 = t68;

    // 0x1422dc213: mov rcx, r8
    rcx = v5032;

    // 0x1422dc216: shr rcx, 0x3c
    rcx = t69;

    // 0x1422dc21a: mov r9, r8
    r9 = v5032;

    // 0x1422dc21d: shr r9, 0x20
    r9 = t70;

    // 0x1422dc221: shr r9, cl
    r9 = t71;

    // 0x1422dc224: xor r9, r8
    r9 = t72;

    // 0x1422dc227: imul r9, rdi
    r9 = t73;

    // 0x1422dc22b: xor r9, rdx
    r9 = t74;

    // 0x1422dc238: xor rdi, r9
    rdi = t75;

    // 0x1422dc245: mov r9, r11
    r9 = v4945;

    // 0x1422dc248: xor r9, r8
    r9 = t76;

    // 0x1422dc24b: imul r9, r8
    r9 = t77;

    // 0x1422dc24f: mov rcx, r9
    rcx = v5099;

    // 0x1422dc252: shr rcx, 0x3c
    rcx = t78;

    // 0x1422dc256: mov r10, r9
    r10 = v5099;

    // 0x1422dc259: shr r10, 0x20
    r10 = t79;

    // 0x1422dc25d: shr r10, cl
    r10 = t80;

    // 0x1422dc260: or rdi, rsi
    rdi = t81;

    // 0x1422dc263: xor r10, r9
    r10 = t82;

    // 0x1422dc266: imul r10, r8
    r10 = t83;

    // 0x1422dc26a: xor r10, rdx
    r10 = t84;

    // 0x1422dc277: xor rcx, r10
    rcx = t85;

    // 0x1422dc27a: mov rbx, qword ptr [rbp - 0x40]
    rbx = v2809;

    // 0x1422dc281: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2842;

    // 0x1422dc299: sub r10, rax
    r10 = t86;

    // 0x1422dc29c: imul r10, r8
    r10 = v5188;

    // 0x1422dc2a0: or rcx, rdi
    rcx = t87;

    // 0x1422dc2a8: sete cl
    rcx = t88;

    // 0x1422dc2ab: and ecx, esi
    rcx = t89;

    // 0x1422dc2ad: mov r8, rcx
    r8 = v5212;

    // 0x1422dc2be: mov rdi, r11
    rdi = v4945;

    // 0x1422dc2c1: xor rdi, rsi
    rdi = t90;

    // 0x1422dc2c4: imul rdi, rsi
    rdi = t91;

    // 0x1422dc2c8: mov rcx, rdi
    rcx = v5243;

    // 0x1422dc2cb: shr rcx, 0x3c
    rcx = t92;

    // 0x1422dc2cf: mov r9, rdi
    r9 = v5243;

    // 0x1422dc2d2: shr r9, 0x20
    r9 = t93;

    // 0x1422dc2d6: shr r9, cl
    r9 = t94;

    // 0x1422dc2d9: xor r9, rdi
    r9 = t95;

    // 0x1422dc2dc: imul r9, rsi
    r9 = t96;

    // 0x1422dc2e0: xor r9, rdx
    r9 = t97;

    // 0x1422dc2e7: add r10, rax
    r10 = t98;

    // 0x1422dc2ea: mov rax, r9
    rax = v5283;

    // 0x1422dc2ed: sub rax, r10
    rax = t99;

    // 0x1422dc2fa: add rsi, rax
    rsi = t100;

    // 0x1422dc2fd: imul rsi, r8
    rsi = t101;

    // 0x1422dc301: mov r12, qword ptr [rbp - 0x50]
    r12 = v2805;

    // 0x1422dc30f: imul r13, qword ptr [rbp - 0x70]
    r13 = t102;

    // 0x1422dc31e: mov r8, r13
    r8 = v5337;

    // 0x1422dc321: xor r8, rax
    r8 = t103;

    // 0x1422dc324: imul r8, rax
    r8 = t104;

    // 0x1422dc328: mov rcx, r8
    rcx = v5352;

    // 0x1422dc32b: shr rcx, 0x3c
    rcx = t105;

    // 0x1422dc32f: mov rdi, r8
    rdi = v5352;

    // 0x1422dc332: shr rdi, 0x20
    rdi = t106;

    // 0x1422dc336: shr rdi, cl
    rdi = t107;

    // 0x1422dc343: sub rdx, r10
    rdx = t108;

    // 0x1422dc346: sub rdx, rsi
    rdx = t109;

    // 0x1422dc349: xor rdi, r8
    rdi = t110;

    // 0x1422dc34c: imul rdi, rax
    rdi = t111;

    // 0x1422dc35a: mov r9, r13
    r9 = v5337;

    // 0x1422dc35d: xor r9, r8
    r9 = t112;

    // 0x1422dc360: imul r9, r8
    r9 = t113;

    // 0x1422dc364: mov rcx, r9
    rcx = v5421;

    // 0x1422dc367: shr rcx, 0x3c
    rcx = t114;

    // 0x1422dc36b: mov rax, r9
    rax = v5421;

    // 0x1422dc36e: shr rax, 0x20
    rax = t115;

    // 0x1422dc372: shr rax, cl
    rax = t116;

    // 0x1422dc375: xor rax, r9
    rax = t117;

    // 0x1422dc378: imul rax, r8
    rax = t118;

    // 0x1422dc37c: xor rdi, rax
    rdi = t119;

    // 0x1422dc389: mov r9, r13
    r9 = v5337;

    // 0x1422dc38c: xor r9, r8
    r9 = t120;

    // 0x1422dc38f: imul r9, r8
    r9 = t121;

    // 0x1422dc393: mov rcx, r9
    rcx = v5479;

    // 0x1422dc396: shr rcx, 0x3c
    rcx = t122;

    // 0x1422dc39a: mov r11, r9
    r11 = v5479;

    // 0x1422dc39d: shr r11, 0x20
    r11 = t123;

    // 0x1422dc3a1: shr r11, cl
    r11 = t124;

    // 0x1422dc3ae: xor rcx, rdi
    rcx = t125;

    // 0x1422dc3b1: xor r11, r9
    r11 = t126;

    // 0x1422dc3b4: imul r11, r8
    r11 = t127;

    // 0x1422dc3b8: xor r11, rax
    r11 = t128;

    // 0x1422dc3c5: xor rdi, r11
    rdi = t129;

    // 0x1422dc3cb: mov rbx, r14
    rbx = v4403;

    // 0x1422dc3e0: or rdi, rcx
    rdi = t130;

    // 0x1422dc3e3: sete dil
    rdi = t131;

    // 0x1422dc3f1: mov r9, r13
    r9 = v5337;

    // 0x1422dc3f4: xor r9, r8
    r9 = t132;

    // 0x1422dc3f7: imul r9, r8
    r9 = t133;

    // 0x1422dc3fb: mov rcx, r9
    rcx = v5592;

    // 0x1422dc3fe: shr rcx, 0x3c
    rcx = t134;

    // 0x1422dc402: mov r11, r9
    r11 = v5592;

    // 0x1422dc405: shr r11, 0x20
    r11 = t135;

    // 0x1422dc409: shr r11, cl
    r11 = t136;

    // 0x1422dc40c: and dil, bl
    rdi = t137;

    // 0x1422dc40f: xor r11, r9
    r11 = t138;

    // 0x1422dc412: imul r11, r8
    r11 = t139;

    // 0x1422dc416: xor r11, rax
    r11 = t140;

    // 0x1422dc42c: sete r8b
    r8 = t141;

    // 0x1422dc437: mov r9, r8
    r9 = v5662;

    // 0x1422dc44b: mov r8, r13
    r8 = v5337;

    // 0x1422dc44e: xor r8, rdi
    r8 = t142;

    // 0x1422dc451: imul r8, rdi
    r8 = t143;

    // 0x1422dc455: mov rcx, r8
    rcx = v5693;

    // 0x1422dc458: shr rcx, 0x3c
    rcx = t144;

    // 0x1422dc45c: mov r11, r8
    r11 = v5693;

    // 0x1422dc45f: shr r11, 0x20
    r11 = t145;

    // 0x1422dc463: shr r11, cl
    r11 = t146;

    // 0x1422dc466: xor r11, r8
    r11 = t147;

    // 0x1422dc469: imul r11, rdi
    r11 = t148;

    // 0x1422dc46d: xor r11, rax
    r11 = t149;

    // 0x1422dc474: mov rax, r11
    rax = v5733;

    // 0x1422dc477: sub rax, r10
    rax = t150;

    // 0x1422dc47a: sub rax, rsi
    rax = t151;

    // 0x1422dc47d: sub rax, rdx
    rax = v5761;

    // 0x1422dc48a: add rcx, rax
    rcx = t152;

    // 0x1422dc48d: add r10, qword ptr [rbp - 0x80]
    r10 = t153;

    // 0x1422dc491: add r10, rsi
    r10 = t154;

    // 0x1422dc494: add r10, rdx
    r10 = v5795;

    // 0x1422dc4a1: add rax, r10
    rax = t155;

    // 0x1422dc4a8: add rax, rcx
    rax = v5813;

    // 0x1422dc4b4: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3599;

    // 0x1422dc4b8: mov rcx, rdx
    rcx = v5846;

    // 0x1422dc4be: mov r10, rdx
    r10 = v5846;

    // 0x1422dc4c1: mov r14, rdx
    r14 = v5846;

    // 0x1422dc4d2: mov rdi, r9
    rdi = v5875;

    // 0x1422dc4e0: add rdi, rbx
    rdi = v5888;

    // 0x1422dc4ea: mov r8, rdx
    r8 = v5900;

    // 0x1422dc4f1: add r8, rdi
    r8 = v5892;

    // 0x1422dc511: add rax, rax
    rax = v5939;

    // 0x1422dc51e: add r8, r15
    r8 = v5954;

    // 0x1422dc521: mov r11, r8
    r11 = v5956;

    // 0x1422dc524: sub r8, rax
    r8 = v5956;

    // 0x1422dc52d: mov rcx, r14
    rcx = v5859;

    // 0x1422dc560: mov r10, rsi
    r10 = v5930;

    // 0x1422dc5a5: mov rax, qword ptr [rbp - 0x40]
    rax = v2809;

    // 0x1422dc5b4: or rax, qword ptr [rbp - 0x20]
    rax = v5212;

    // 0x1422dc5c2: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3521;

    // 0x1422dc5c9: imul rcx, rdx
    rcx = t156;

    // 0x1422dc5cd: sub rdx, r10
    rdx = t157;

    // 0x1422dc5d0: imul rdx, rax
    rdx = t158;

    // 0x1422dc5d4: sub rcx, r10
    rcx = t159;

    // 0x1422dc5d7: lea rsi, [rdx + r10]
    rsi = t160;

    // 0x1422dc5db: sub rcx, rdx
    rcx = t161;

    // 0x1422dc5de: mov r14, qword ptr [rbp - 0x90]
    r14 = v5662;

    // 0x1422dc5e5: mov r10, r14
    r10 = v6255;

    // 0x1422dc5e8: mov r15, qword ptr [rbp - 0x88]
    r15 = v5555;

    // 0x1422dc5ef: or r10, r15
    r10 = v6259;

    // 0x1422dc5f6: add rcx, rsi
    rcx = v6245;

    // 0x1422dc603: mov r11, qword ptr [rbp - 0xc0]
    r11 = v3573;

    // 0x1422dc60a: mov rdi, r11
    rdi = v6282;

    // 0x1422dc60d: and rdi, rsi
    rdi = t162;

    // 0x1422dc610: add rdi, rdi
    rdi = t163;

    // 0x1422dc613: add rsi, r11
    rsi = t164;

    // 0x1422dc616: mov rdx, rsi
    rdx = v6301;

    // 0x1422dc619: sub rsi, rdi
    rsi = t165;

    // 0x1422dc61c: mov rdi, r11
    rdi = v6282;

    // 0x1422dc61f: and rdi, r9
    rdi = t166;

    // 0x1422dc622: and rdx, r9
    rdx = t167;

    // 0x1422dc625: and rsi, r9
    rsi = t168;

    // 0x1422dc628: mov r8, r11
    r8 = v6282;

    // 0x1422dc62b: shr r8, 0x26
    r8 = t169;

    // 0x1422dc62f: mov r9, r11
    r9 = v6282;

    // 0x1422dc632: shr r9, 0x25
    r9 = t170;

    // 0x1422dc636: and r9d, 0x169bde0
    r9 = t171;

    // 0x1422dc642: seta bl
    rbx = t172;

    // 0x1422dc645: or ebx, r9d
    rbx = t173;

    // 0x1422dc64f: mov rdi, qword ptr [rbp - 0x38]
    rdi = v4405;

    // 0x1422dc653: mov rdi, qword ptr [rdi + rdx]
    rdi = v2056;

    // 0x1422dc657: mov r9, qword ptr [rbp - 0x98]
    r9 = v4779;

    // 0x1422dc65e: mov rdx, qword ptr [r9 + rdx]
    rdx = v2056;

    // 0x1422dc662: mov r9, qword ptr [rbp - 0x18]
    r9 = v5825;

    // 0x1422dc66f: adc r8d, 0
    r8 = t174;

    // 0x1422dc673: sub r8d, ebx
    r8 = t175;

    // 0x1422dc676: add r8d, 0x2b4def0
    r8 = t176;

    // 0x1422dc67d: shl r8, 0x26
    r8 = t177;

    // 0x1422dc681: or r8, rsi
    r8 = t178;

    // 0x1422dc684: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3534;

    // 0x1422dc68b: sub rcx, r8
    rcx = t179;

    // 0x1422dc68e: or r15, rax
    r15 = v6210;

    // 0x1422dc691: or r15, r14
    r15 = v6486;

    // 0x1422dc694: imul rcx, r15
    rcx = t180;

    // 0x1422dc698: add rcx, r8
    rcx = t181;

    // 0x1422dc6a0: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3547;

    // 0x1422dc6a7: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v4354;

    // 0x1422dc6ae: sub rsi, rcx
    rsi = t182;

    // 0x1422dc6b5: add rsi, rcx
    rsi = v6523;

    // 0x1422dc6bd: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3560;

    // 0x1422dc6c1: sub rdi, rcx
    rdi = t183;

    // 0x1422dc6c8: add rdi, rcx
    rdi = v6558;

    // 0x1422dc6d0: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4341;

    // 0x1422dc6d7: sub rcx, r11
    rcx = t184;

    // 0x1422dc6de: add rcx, r11
    rcx = v6282;

    // 0x1422dc6e9: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2807;

    // 0x1422dc6ff: add rsi, rcx
    rsi = v6624;

    // 0x1422dc714: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v3586;

    // 0x1422dc71b: imul rcx, rsi
    rcx = t185;

    // 0x1422dc723: add rcx, rsi
    rcx = v6657;

    // 0x1422dc72e: mov ecx, r13d
    rcx = t186;

    // 0x1422dc731: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3599;

    // 0x1422dc735: sub rcx, rsi
    rcx = v6687;

    // 0x1422dc73c: add rcx, rsi
    rcx = v6689;

    // 0x1422dc747: imul rax, qword ptr [rbp - 0x100]
    rax = t187;

    // 0x1422dc760: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4369;

    // 0x1422dc764: sub rcx, rax
    rcx = t188;

    // 0x1422dc76b: add rax, r9
    rax = t189;

    // 0x1422dc76e: add rax, rcx
    rax = v6750;

    // 0x1422dc779: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3612;

    // 0x1422dc77d: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v3664;

    // 0x1422dc784: sub rsi, rdi
    rsi = t190;

    // 0x1422dc798: mov r11, qword ptr [rbp - 0xa0]
    r11 = v5168;

    // 0x1422dc79f: imul r8, r11
    r8 = v6791;

    // 0x1422dc7b0: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5212;

    // 0x1422dc7b4: imul rax, rcx
    rax = t191;

    // 0x1422dc7b8: or rcx, r11
    rcx = t192;

    // 0x1422dc7bb: imul rcx, rsi
    rcx = t193;

    // 0x1422dc7bf: sub r13, rdi
    r13 = t194;

    // 0x1422dc7c2: sub r13, rcx
    r13 = t195;

    // 0x1422dc7c9: add r13, rcx
    r13 = v6828;

    // 0x1422dc7cc: add r13, rdi
    r13 = t196;

    // 0x1422dc7d7: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3625;

    // 0x1422dc7db: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v4315;

    // 0x1422dc7e2: sub rsi, rcx
    rsi = t197;

    // 0x1422dc7e9: add rsi, rcx
    rsi = v6879;

    // 0x1422dc7f4: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3638;

    // 0x1422dc7fb: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v4302;

    // 0x1422dc802: sub rsi, rcx
    rsi = t198;

    // 0x1422dc809: add rsi, rcx
    rsi = v6914;

    // 0x1422dc814: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3651;

    // 0x1422dc81b: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v4328;

    // 0x1422dc822: sub rsi, rcx
    rsi = t199;

    // 0x1422dc829: add rsi, rcx
    rsi = v6949;

    // 0x1422dc834: imul r15, qword ptr [rbp - 0x120]
    r15 = t200;

    // 0x1422dc83c: add r15, r9
    r15 = t201;

    // 0x1422dc847: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3508;

    // 0x1422dc84b: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5283;

    // 0x1422dc84f: add rcx, rdi
    rcx = t202;

    // 0x1422dc852: sub rdx, rcx
    rdx = t203;

    // 0x1422dc855: mov rsi, rcx
    rsi = v7011;

    // 0x1422dc862: add rcx, rdx
    rcx = t204;

    // 0x1422dc86f: add rdx, rsi
    rdx = t205;

    // 0x1422dc876: add rdx, rcx
    rdx = v7041;

    // 0x1422dc8ae: add rcx, qword ptr [rbp - 0x28]
    rcx = t206;

    // 0x1422dc8b6: mov rsi, qword ptr [rbp - 0x128]
    rsi = v3130;

    // 0x1422dc8cd: add rdx, rcx
    rdx = v7128;

    // 0x1422dc8e2: imul rcx, r11
    rcx = v7155;

    // 0x1422dc8e6: sub r8, rax
    r8 = t207;

    // 0x1422dc8f3: add rdx, r8
    rdx = t208;

    // 0x1422dc8fd: add rcx, rax
    rcx = t209;

    // 0x1422dc900: add rcx, rdx
    rcx = v7191;

    // 0x1422dc90d: add rax, rcx
    rax = t210;

    // 0x1422dc910: add rax, qword ptr [rbp - 0x18]
    rax = t211;

    // 0x1422dc91b: pop rbp
    rbp = v2057;

    // 0x1403ee51c: mov rsp, r12
    rsp = v5333;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6272;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6504;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6539;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6572;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6605;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6667;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6703;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6758;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6860;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6895;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v6930;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6965;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6988;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14005582b: mov rsi, rdx
    rsi = v7307;

    // 0x14005582e: mov rax, rcx
    rax = v7251;

    // 0x140055831: movabs rdx, 0xc9d87022f00c6780
    rdx = 0xc9d87022f00c6780;

    // 0x14005583b: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x140055845: mov r10, r8
    r10 = v7257;

    // 0x140055848: imul r10, r9
    r10 = t212;

    // 0x14005584c: mov rbx, r10
    rbx = v7395;

    // 0x14005584f: shr rbx, 0x20
    rbx = t213;

    // 0x140055853: mov rcx, r10
    rcx = v7395;

    // 0x140055856: shr rcx, 0x3c
    rcx = t214;

    // 0x14005585a: shr rbx, cl
    rbx = t215;

    // 0x14005585d: xor rbx, r10
    rbx = t216;

    // 0x140055860: imul rbx, r9
    rbx = t217;

    // 0x140055864: xor rbx, r8
    rbx = t218;

    // 0x14005586a: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x14005587d: imul rax, rbx
    rax = t219;

    // 0x14005588b: xor rdi, r8
    rdi = t220;

    // 0x14005588e: xor rdi, rax
    rdi = t221;

    // 0x140055891: imul rbx, rdx
    rbx = t222;

    // 0x14005589c: sub rax, rbx
    rax = t223;

    // 0x14005589f: mov rcx, rdi
    rcx = v7470;

    // 0x1400558a2: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t224;
    *(uint8_t*)0x7fff001fee4e = t225;
    *(uint8_t*)0x7fff001fee4d = t226;
    *(uint8_t*)0x7fff001fee4c = t227;
    *(uint8_t*)0x7fff001fee4b = t228;
    *(uint8_t*)0x7fff001fee4a = t229;
    *(uint8_t*)0x7fff001fee49 = t230;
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
    *(uint8_t*)0x7fff001fee77 = t231;
    *(uint8_t*)0x7fff001fee76 = t232;
    *(uint8_t*)0x7fff001fee75 = t233;
    *(uint8_t*)0x7fff001fee74 = t234;
    *(uint8_t*)0x7fff001fee73 = t235;
    *(uint8_t*)0x7fff001fee72 = t236;
    *(uint8_t*)0x7fff001fee71 = t237;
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
    *(uint8_t*)0x7fff001fee97 = t238;
    *(uint8_t*)0x7fff001fee96 = t239;
    *(uint8_t*)0x7fff001fee95 = t240;
    *(uint8_t*)0x7fff001fee94 = t241;
    *(uint8_t*)0x7fff001fee93 = t242;
    *(uint8_t*)0x7fff001fee92 = t243;
    *(uint8_t*)0x7fff001fee91 = t244;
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
    *(uint8_t*)0x7fff001feecf = t245;
    *(uint8_t*)0x7fff001feece = t246;
    *(uint8_t*)0x7fff001feecd = t247;
    *(uint8_t*)0x7fff001feecc = t248;
    *(uint8_t*)0x7fff001feecb = t249;
    *(uint8_t*)0x7fff001feeca = t250;
    *(uint8_t*)0x7fff001feec9 = t251;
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
    *(uint8_t*)0x7fff001fee27 = t252;
    *(uint8_t*)0x7fff001fee26 = t253;
    *(uint8_t*)0x7fff001fee25 = t254;
    *(uint8_t*)0x7fff001fee24 = t255;
    *(uint8_t*)0x7fff001fee23 = t256;
    *(uint8_t*)0x7fff001fee22 = t257;
    *(uint8_t*)0x7fff001fee21 = t258;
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
    *(uint8_t*)0x7fff001fef2f = t259;
    *(uint8_t*)0x7fff001fef2e = t260;
    *(uint8_t*)0x7fff001fef2d = t261;
    *(uint8_t*)0x7fff001fef2c = t262;
    *(uint8_t*)0x7fff001fef2b = t263;
    *(uint8_t*)0x7fff001fef2a = t264;
    *(uint8_t*)0x7fff001fef29 = t265;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t266;
    *(uint8_t*)0x7fff001fef3e = t267;
    *(uint8_t*)0x7fff001fef3d = t268;
    *(uint8_t*)0x7fff001fef3c = t269;
    *(uint8_t*)0x7fff001fef3b = t270;
    *(uint8_t*)0x7fff001fef3a = t271;
    *(uint8_t*)0x7fff001fef39 = t272;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t273;
    *(uint8_t*)0x7fff001fef46 = t274;
    *(uint8_t*)0x7fff001fef45 = t275;
    *(uint8_t*)0x7fff001fef44 = t276;
    *(uint8_t*)0x7fff001fef43 = t277;
    *(uint8_t*)0x7fff001fef42 = t278;
    *(uint8_t*)0x7fff001fef41 = t279;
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
    *(uint8_t*)0x7fff001fef67 = t280;
    *(uint8_t*)0x7fff001fef66 = t281;
    *(uint8_t*)0x7fff001fef65 = t282;
    *(uint8_t*)0x7fff001fef64 = t283;
    *(uint8_t*)0x7fff001fef63 = t284;
    *(uint8_t*)0x7fff001fef62 = t285;
    *(uint8_t*)0x7fff001fef61 = t286;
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
    *(uint8_t*)0x7fff001fef97 = t287;
    *(uint8_t*)0x7fff001fef96 = t288;
    *(uint8_t*)0x7fff001fef95 = t289;
    *(uint8_t*)0x7fff001fef94 = t290;
    *(uint8_t*)0x7fff001fef93 = t291;
    *(uint8_t*)0x7fff001fef92 = t292;
    *(uint8_t*)0x7fff001fef91 = t293;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t294;
    *(uint8_t*)0x7fff001fef9e = t295;
    *(uint8_t*)0x7fff001fef9d = t296;
    *(uint8_t*)0x7fff001fef9c = t297;
    *(uint8_t*)0x7fff001fef9b = t298;
    *(uint8_t*)0x7fff001fef9a = t299;
    *(uint8_t*)0x7fff001fef99 = t300;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t301;
    *(uint8_t*)0x7fff001fefb6 = t302;
    *(uint8_t*)0x7fff001fefb5 = t303;
    *(uint8_t*)0x7fff001fefb4 = t304;
    *(uint8_t*)0x7fff001fefb3 = t305;
    *(uint8_t*)0x7fff001fefb2 = t306;
    *(uint8_t*)0x7fff001fefb1 = t307;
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

    // 0x1404180cd: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400f281b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400f2829: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1400f283e: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1422dbb28: push rbp
    *(uint8_t*)0x7fff001fee37 = t280;
    *(uint8_t*)0x7fff001fee36 = t281;
    *(uint8_t*)0x7fff001fee35 = t282;
    *(uint8_t*)0x7fff001fee34 = t283;
    *(uint8_t*)0x7fff001fee33 = t284;
    *(uint8_t*)0x7fff001fee32 = t285;
    *(uint8_t*)0x7fff001fee31 = t286;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1422dbb50: cmp r13, rax
    *(bytes<0>*)<sym> = 0x11d54feeb9b658cf;

    // 0x1422dbb53: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1422dbb63: cmp r13, rax
    *(bytes<0>*)<sym> = 0x11d54feeb9b658d0;

    // 0x1422dbb6c: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v2842;

    // 0x1422dbb84: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xf0;
    *(uint64_t*)0x7fff001fedb8 = v2807;

    // 0x1422dbbac: cmp r13, rax
    *(bytes<0>*)<sym> = 0xf0546f81d4b5ff74;

    // 0x1422dbbce: mov dword ptr [rbp - 0x20], eax
    *(uint32_t*)0x7fff001fee10 = 0x2d000;

    // 0x1422dbbe7: mov dword ptr [rbp - 0x18], esi
    *(uint32_t*)0x7fff001fee18 = 0x2ad0e5;

    // 0x1422dbbed: cmp edx, eax
    *(bytes<0>*)<sym> = 0x2d000;

    // 0x1422dbc0b: test eax, 0x3fffff
    *(bytes<0>*)<sym> = 0x2ad0e5;

    // 0x1422dbc4f: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = 0x95;
    *(uint8_t*)0x7fff001fedf6 = 0x85;
    *(uint8_t*)0x7fff001fedf5 = 0xaf;
    *(uint8_t*)0x7fff001fedf4 = 0x25;
    *(uint8_t*)0x7fff001fedf3 = 0xd2;
    *(uint8_t*)0x7fff001fedf2 = 0xcc;
    *(uint8_t*)0x7fff001fedf1 = 0xcf;
    *(uint64_t*)0x7fff001fedf0 = v2809;

    // 0x1422dbc5a: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x40;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x3d;
    *(uint64_t*)0x7fff001fed08 = v3130;

    // 0x1422dbca0: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0xab;
    *(uint8_t*)0x7fff001fed2e = 0xf;
    *(uint8_t*)0x7fff001fed2d = 0xa;
    *(uint8_t*)0x7fff001fed2c = 0xc9;
    *(uint8_t*)0x7fff001fed2b = 0xdb;
    *(uint8_t*)0x7fff001fed2a = 0xdd;
    *(uint8_t*)0x7fff001fed29 = 0x5b;
    *(uint64_t*)0x7fff001fed28 = v3212;

    // 0x1422dbcb4: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3233;

    // 0x1422dbcb8: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xee;
    *(uint64_t*)0x7fff001fede0 = v2805;

    // 0x1422dbcc6: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t308;
    *(uint8_t*)0x7fff001fed36 = t309;
    *(uint8_t*)0x7fff001fed35 = t310;
    *(uint8_t*)0x7fff001fed34 = t311;
    *(uint8_t*)0x7fff001fed33 = t312;
    *(uint8_t*)0x7fff001fed32 = t313;
    *(uint8_t*)0x7fff001fed31 = t314;
    *(uint64_t*)0x7fff001fed30 = v3265;

    // 0x1422dbcd7: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t315;
    *(uint8_t*)0x7fff001fed16 = t316;
    *(uint8_t*)0x7fff001fed15 = t317;
    *(uint8_t*)0x7fff001fed14 = t318;
    *(uint8_t*)0x7fff001fed13 = t319;
    *(uint8_t*)0x7fff001fed12 = t320;
    *(uint8_t*)0x7fff001fed11 = t321;
    *(uint64_t*)0x7fff001fed10 = v3286;

    // 0x1422dbcde: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v2934;

    // 0x1422dbcf4: cmp r11d, ecx
    *(bytes<0>*)<sym> = 0xa8;

    // 0x1422dbd0e: cmp r14d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422dbd4c: cmp r14d, ecx
    *(bytes<0>*)<sym> = 0xb0;

    // 0x1422dbd60: cmp ecx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422dbd77: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0x22;
    *(uint8_t*)0x7fff001fedb6 = 0xa4;
    *(uint8_t*)0x7fff001fedb5 = 0x82;
    *(uint8_t*)0x7fff001fedb4 = 0x2f;
    *(uint8_t*)0x7fff001fedb3 = 0x88;
    *(uint8_t*)0x7fff001fedb2 = 0x2f;
    *(uint8_t*)0x7fff001fedb1 = 0xbb;
    *(uint64_t*)0x7fff001fedb0 = v3508;

    // 0x1422dbd80: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = t322;
    *(uint8_t*)0x7fff001fed7e = t323;
    *(uint8_t*)0x7fff001fed7d = t324;
    *(uint8_t*)0x7fff001fed7c = t325;
    *(uint8_t*)0x7fff001fed7b = t326;
    *(uint8_t*)0x7fff001fed7a = t327;
    *(uint8_t*)0x7fff001fed79 = t328;
    *(uint64_t*)0x7fff001fed78 = v3521;

    // 0x1422dbd8c: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = t329;
    *(uint8_t*)0x7fff001fed56 = t330;
    *(uint8_t*)0x7fff001fed55 = t331;
    *(uint8_t*)0x7fff001fed54 = t332;
    *(uint8_t*)0x7fff001fed53 = t333;
    *(uint8_t*)0x7fff001fed52 = t334;
    *(uint8_t*)0x7fff001fed51 = t335;
    *(uint64_t*)0x7fff001fed50 = v3534;

    // 0x1422dbd98: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x60;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x4;
    *(uint64_t*)0x7fff001fed48 = v3547;

    // 0x1422dbda4: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = t336;
    *(uint8_t*)0x7fff001fedde = t337;
    *(uint8_t*)0x7fff001feddd = t338;
    *(uint8_t*)0x7fff001feddc = t339;
    *(uint8_t*)0x7fff001feddb = t340;
    *(uint8_t*)0x7fff001fedda = t341;
    *(uint8_t*)0x7fff001fedd9 = t342;
    *(uint64_t*)0x7fff001fedd8 = v3560;

    // 0x1422dbdb0: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = t343;
    *(uint8_t*)0x7fff001fed76 = t344;
    *(uint8_t*)0x7fff001fed75 = t345;
    *(uint8_t*)0x7fff001fed74 = t346;
    *(uint8_t*)0x7fff001fed73 = t347;
    *(uint8_t*)0x7fff001fed72 = t348;
    *(uint8_t*)0x7fff001fed71 = t349;
    *(uint64_t*)0x7fff001fed70 = v3573;

    // 0x1422dbdbf: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = t350;
    *(uint8_t*)0x7fff001fed46 = t351;
    *(uint8_t*)0x7fff001fed45 = t352;
    *(uint8_t*)0x7fff001fed44 = t353;
    *(uint8_t*)0x7fff001fed43 = t354;
    *(uint8_t*)0x7fff001fed42 = t355;
    *(uint8_t*)0x7fff001fed41 = t356;
    *(uint64_t*)0x7fff001fed40 = v3586;

    // 0x1422dbdce: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3599;

    // 0x1422dbdda: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = t357;
    *(uint8_t*)0x7fff001fedc6 = t358;
    *(uint8_t*)0x7fff001fedc5 = t359;
    *(uint8_t*)0x7fff001fedc4 = t360;
    *(uint8_t*)0x7fff001fedc3 = t361;
    *(uint8_t*)0x7fff001fedc2 = t362;
    *(uint8_t*)0x7fff001fedc1 = t363;
    *(uint64_t*)0x7fff001fedc0 = v3612;

    // 0x1422dbde6: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = t364;
    *(uint8_t*)0x7fff001fedce = t365;
    *(uint8_t*)0x7fff001fedcd = t366;
    *(uint8_t*)0x7fff001fedcc = t367;
    *(uint8_t*)0x7fff001fedcb = t368;
    *(uint8_t*)0x7fff001fedca = t369;
    *(uint8_t*)0x7fff001fedc9 = t370;
    *(uint64_t*)0x7fff001fedc8 = v3625;

    // 0x1422dbdf2: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = t371;
    *(uint8_t*)0x7fff001fed26 = t372;
    *(uint8_t*)0x7fff001fed25 = t373;
    *(uint8_t*)0x7fff001fed24 = t374;
    *(uint8_t*)0x7fff001fed23 = t375;
    *(uint8_t*)0x7fff001fed22 = t376;
    *(uint8_t*)0x7fff001fed21 = t377;
    *(uint64_t*)0x7fff001fed20 = v3638;

    // 0x1422dbe01: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = t378;
    *(uint8_t*)0x7fff001fed1e = t379;
    *(uint8_t*)0x7fff001fed1d = t380;
    *(uint8_t*)0x7fff001fed1c = t381;
    *(uint8_t*)0x7fff001fed1b = t382;
    *(uint8_t*)0x7fff001fed1a = t383;
    *(uint8_t*)0x7fff001fed19 = t384;
    *(uint64_t*)0x7fff001fed18 = v3651;

    // 0x1422dbe10: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = 0x32;
    *(uint8_t*)0x7fff001fed3e = 0x9d;
    *(uint8_t*)0x7fff001fed3d = 0x4d;
    *(uint8_t*)0x7fff001fed3c = 0xe4;
    *(uint8_t*)0x7fff001fed3b = 0xf7;
    *(uint8_t*)0x7fff001fed3a = 0xc6;
    *(uint8_t*)0x7fff001fed39 = 0x91;
    *(uint64_t*)0x7fff001fed38 = v3664;

    // 0x1422dbe17: mov qword ptr [rdx + rax], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x5;
    *(uint8_t*)0x7fff001ff009 = 0x58;
    *(uint64_t*)0x7fff001ff008 = v3183;

    // 0x1422dbe50: cmp r13d, eax
    *(bytes<0>*)<sym> = 0x2d000;

    // 0x1422dbe66: test eax, 0x3fffff
    *(bytes<0>*)<sym> = 0x2ad0e5;

    // 0x1422dbe94: cmp edx, eax
    *(bytes<0>*)<sym> = 0x2d000;

    // 0x1422dbeaa: test eax, 0x3fffff
    *(bytes<0>*)<sym> = 0x2ad0e5;

    // 0x1422dbee0: cmp r9d, esi
    *(bytes<0>*)<sym> = 0xc8;

    // 0x1422dbef7: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422dbf1a: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v3428;

    // 0x1422dbf2c: cmp eax, esi
    *(bytes<0>*)<sym> = 0xd0;

    // 0x1422dbf44: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422dbf80: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x2d000;

    // 0x1422dbf96: test ecx, 0x3fffff
    *(bytes<0>*)<sym> = 0x2ad0e5;

    // 0x1422dbfbc: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t385;
    *(uint8_t*)0x7fff001fed66 = t386;
    *(uint8_t*)0x7fff001fed65 = t387;
    *(uint8_t*)0x7fff001fed64 = t388;
    *(uint8_t*)0x7fff001fed63 = t389;
    *(uint8_t*)0x7fff001fed62 = t390;
    *(uint8_t*)0x7fff001fed61 = t391;
    *(uint64_t*)0x7fff001fed60 = v4302;

    // 0x1422dbfc7: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t392;
    *(uint8_t*)0x7fff001fed6e = t393;
    *(uint8_t*)0x7fff001fed6d = t394;
    *(uint8_t*)0x7fff001fed6c = t395;
    *(uint8_t*)0x7fff001fed6b = t396;
    *(uint8_t*)0x7fff001fed6a = t397;
    *(uint8_t*)0x7fff001fed69 = t398;
    *(uint64_t*)0x7fff001fed68 = v4315;

    // 0x1422dbfd3: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t399;
    *(uint8_t*)0x7fff001fed5e = t400;
    *(uint8_t*)0x7fff001fed5d = t401;
    *(uint8_t*)0x7fff001fed5c = t402;
    *(uint8_t*)0x7fff001fed5b = t403;
    *(uint8_t*)0x7fff001fed5a = t404;
    *(uint8_t*)0x7fff001fed59 = t405;
    *(uint64_t*)0x7fff001fed58 = v4328;

    // 0x1422dbfde: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t406;
    *(uint8_t*)0x7fff001fed86 = t407;
    *(uint8_t*)0x7fff001fed85 = t408;
    *(uint8_t*)0x7fff001fed84 = t409;
    *(uint8_t*)0x7fff001fed83 = t410;
    *(uint8_t*)0x7fff001fed82 = t411;
    *(uint8_t*)0x7fff001fed81 = t412;
    *(uint64_t*)0x7fff001fed80 = v4341;

    // 0x1422dbfe9: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t413;
    *(uint8_t*)0x7fff001fed8e = t414;
    *(uint8_t*)0x7fff001fed8d = t415;
    *(uint8_t*)0x7fff001fed8c = t416;
    *(uint8_t*)0x7fff001fed8b = t417;
    *(uint8_t*)0x7fff001fed8a = t418;
    *(uint8_t*)0x7fff001fed89 = t419;
    *(uint64_t*)0x7fff001fed88 = v4354;

    // 0x1422dbff8: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t420;
    *(uint8_t*)0x7fff001fedee = t421;
    *(uint8_t*)0x7fff001feded = t422;
    *(uint8_t*)0x7fff001fedec = t423;
    *(uint8_t*)0x7fff001fedeb = t424;
    *(uint8_t*)0x7fff001fedea = t425;
    *(uint8_t*)0x7fff001fede9 = t426;
    *(uint64_t*)0x7fff001fede8 = v4369;

    // 0x1422dc018: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4405;

    // 0x1422dc01e: cmp r11d, eax
    *(bytes<0>*)<sym> = 0x2d000;

    // 0x1422dc033: test r15d, 0x3fffff
    *(bytes<0>*)<sym> = 0x2ad0e5;

    // 0x1422dc139: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4779;

    // 0x1422dc184: cmp r9, rcx
    *(bytes<0>*)<sym> = t427;

    // 0x1422dc18a: and eax, esi
    *(bytes<0>*)<sym> = t428;

    // 0x1422dc288: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5168;

    // 0x1422dc2ab: and ecx, esi
    *(bytes<0>*)<sym> = t429;

    // 0x1422dc2b0: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t430;
    *(uint8_t*)0x7fff001fee16 = t431;
    *(uint8_t*)0x7fff001fee15 = t432;
    *(uint8_t*)0x7fff001fee14 = t433;
    *(uint8_t*)0x7fff001fee13 = t434;
    *(uint8_t*)0x7fff001fee12 = t435;
    *(uint8_t*)0x7fff001fee11 = t436;
    *(uint64_t*)0x7fff001fee10 = v5212;

    // 0x1422dc2e3: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = t437;
    *(uint8_t*)0x7fff001fee06 = t438;
    *(uint8_t*)0x7fff001fee05 = t439;
    *(uint8_t*)0x7fff001fee04 = t440;
    *(uint8_t*)0x7fff001fee03 = t441;
    *(uint8_t*)0x7fff001fee02 = t442;
    *(uint8_t*)0x7fff001fee01 = t443;
    *(uint64_t*)0x7fff001fee00 = v5283;

    // 0x1422dc3d5: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5555;

    // 0x1422dc423: cmp r11, rcx
    *(bytes<0>*)<sym> = t444;

    // 0x1422dc43a: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5662;

    // 0x1422dc470: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = t445;
    *(uint8_t*)0x7fff001fee0e = t446;
    *(uint8_t*)0x7fff001fee0d = t447;
    *(uint8_t*)0x7fff001fee0c = t448;
    *(uint8_t*)0x7fff001fee0b = t449;
    *(uint8_t*)0x7fff001fee0a = t450;
    *(uint8_t*)0x7fff001fee09 = t451;
    *(uint64_t*)0x7fff001fee08 = v5733;

    // 0x1422dc4ab: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t452;
    *(uint8_t*)0x7fff001fee1e = t453;
    *(uint8_t*)0x7fff001fee1d = t454;
    *(uint8_t*)0x7fff001fee1c = t455;
    *(uint8_t*)0x7fff001fee1b = t456;
    *(uint8_t*)0x7fff001fee1a = t457;
    *(uint8_t*)0x7fff001fee19 = t458;
    *(uint64_t*)0x7fff001fee18 = v5825;

    // 0x1422dc569: cmp rbx, rdi
    *(bytes<0>*)<sym> = v5888;

    // 0x1422dc56f: cmp rsi, rdi
    *(bytes<0>*)<sym> = v5930;

    // 0x1422dc588: cmp r11, r15
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422dc591: cmp r11, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422dc636: and r9d, 0x169bde0
    *(bytes<0>*)<sym> = t459;

    // 0x1422dc63f: cmp rsi, rdx
    *(bytes<0>*)<sym> = t460;

    // 0x1422dc645: or ebx, r9d
    *(bytes<0>*)<sym> = t461;

    // 0x1422dc648: cmp rdx, rdi
    *(bytes<0>*)<sym> = t462;

    // 0x1422dc666: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = t463;
    *(uint8_t*)0x7fff001fee46 = t464;
    *(uint8_t*)0x7fff001fee45 = t465;
    *(uint8_t*)0x7fff001fee44 = t466;
    *(uint8_t*)0x7fff001fee43 = t467;
    *(uint8_t*)0x7fff001fee42 = t468;
    *(uint8_t*)0x7fff001fee41 = t469;
    *(uint64_t*)0x7fff001fee40 = v6411;

    // 0x1422dc66a: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t470;
    *(uint8_t*)0x7fff001fee4e = t471;
    *(uint8_t*)0x7fff001fee4d = t472;
    *(uint8_t*)0x7fff001fee4c = t473;
    *(uint8_t*)0x7fff001fee4b = t474;
    *(uint8_t*)0x7fff001fee4a = t475;
    *(uint8_t*)0x7fff001fee49 = t476;
    *(uint64_t*)0x7fff001fee48 = v6272;

    // 0x1422dc66f: adc r8d, 0
    *(bytes<0>*)<sym> = t477;

    // 0x1422dc673: sub r8d, ebx
    *(bytes<0>*)<sym> = t478;

    // 0x1422dc676: add r8d, 0x2b4def0
    *(bytes<0>*)<sym> = t479;

    // 0x1422dc69b: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t480;
    *(uint8_t*)0x7fff001fee76 = t481;
    *(uint8_t*)0x7fff001fee75 = t482;
    *(uint8_t*)0x7fff001fee74 = t483;
    *(uint8_t*)0x7fff001fee73 = t484;
    *(uint8_t*)0x7fff001fee72 = t485;
    *(uint8_t*)0x7fff001fee71 = t486;
    *(uint64_t*)0x7fff001fee70 = v6504;

    // 0x1422dc6b8: mov qword ptr [r12 + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v6539;

    // 0x1422dc6cb: mov qword ptr [r12 + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = t487;
    *(uint8_t*)0x7fff001fee96 = t488;
    *(uint8_t*)0x7fff001fee95 = t489;
    *(uint8_t*)0x7fff001fee94 = t490;
    *(uint8_t*)0x7fff001fee93 = t491;
    *(uint8_t*)0x7fff001fee92 = t492;
    *(uint8_t*)0x7fff001fee91 = t493;
    *(uint64_t*)0x7fff001fee90 = v6572;

    // 0x1422dc6e1: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t494;
    *(uint8_t*)0x7fff001feece = t495;
    *(uint8_t*)0x7fff001feecd = t496;
    *(uint8_t*)0x7fff001feecc = t497;
    *(uint8_t*)0x7fff001feecb = t498;
    *(uint8_t*)0x7fff001feeca = t499;
    *(uint8_t*)0x7fff001feec9 = t500;
    *(uint64_t*)0x7fff001feec8 = v6605;

    // 0x1422dc702: mov qword ptr [r12 + 0xa8], rsi
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v6636;

    // 0x1422dc726: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t501;
    *(uint8_t*)0x7fff001fef2e = t502;
    *(uint8_t*)0x7fff001fef2d = t503;
    *(uint8_t*)0x7fff001fef2c = t504;
    *(uint8_t*)0x7fff001fef2b = t505;
    *(uint8_t*)0x7fff001fef2a = t506;
    *(uint8_t*)0x7fff001fef29 = t507;
    *(uint64_t*)0x7fff001fef28 = v6667;

    // 0x1422dc72e: mov ecx, r13d
    *(bytes<0>*)<sym> = t508;

    // 0x1422dc73f: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6703;

    // 0x1422dc771: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t509;
    *(uint8_t*)0x7fff001fef3e = t510;
    *(uint8_t*)0x7fff001fef3d = t511;
    *(uint8_t*)0x7fff001fef3c = t512;
    *(uint8_t*)0x7fff001fef3b = t513;
    *(uint8_t*)0x7fff001fef3a = t514;
    *(uint8_t*)0x7fff001fef39 = t515;
    *(uint64_t*)0x7fff001fef38 = v6758;

    // 0x1422dc7cf: mov qword ptr [r12 + 0x100], r13
    *(uint8_t*)0x7fff001fef47 = t516;
    *(uint8_t*)0x7fff001fef46 = t517;
    *(uint8_t*)0x7fff001fef45 = t518;
    *(uint8_t*)0x7fff001fef44 = t519;
    *(uint8_t*)0x7fff001fef43 = t520;
    *(uint8_t*)0x7fff001fef42 = t521;
    *(uint8_t*)0x7fff001fef41 = t522;
    *(uint64_t*)0x7fff001fef40 = v6860;

    // 0x1422dc7ec: mov qword ptr [r12 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t523;
    *(uint8_t*)0x7fff001fef66 = t524;
    *(uint8_t*)0x7fff001fef65 = t525;
    *(uint8_t*)0x7fff001fef64 = t526;
    *(uint8_t*)0x7fff001fef63 = t527;
    *(uint8_t*)0x7fff001fef62 = t528;
    *(uint8_t*)0x7fff001fef61 = t529;
    *(uint64_t*)0x7fff001fef60 = v6895;

    // 0x1422dc80c: mov qword ptr [r12 + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t530;
    *(uint8_t*)0x7fff001fef96 = t531;
    *(uint8_t*)0x7fff001fef95 = t532;
    *(uint8_t*)0x7fff001fef94 = t533;
    *(uint8_t*)0x7fff001fef93 = t534;
    *(uint8_t*)0x7fff001fef92 = t535;
    *(uint8_t*)0x7fff001fef91 = t536;
    *(uint64_t*)0x7fff001fef90 = v6930;

    // 0x1422dc82c: mov qword ptr [r12 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t537;
    *(uint8_t*)0x7fff001fef9e = t538;
    *(uint8_t*)0x7fff001fef9d = t539;
    *(uint8_t*)0x7fff001fef9c = t540;
    *(uint8_t*)0x7fff001fef9b = t541;
    *(uint8_t*)0x7fff001fef9a = t542;
    *(uint8_t*)0x7fff001fef99 = t543;
    *(uint64_t*)0x7fff001fef98 = v6965;

    // 0x1422dc83f: mov qword ptr [r12 + 0x170], r15
    *(uint8_t*)0x7fff001fefb7 = t544;
    *(uint8_t*)0x7fff001fefb6 = t545;
    *(uint8_t*)0x7fff001fefb5 = t546;
    *(uint8_t*)0x7fff001fefb4 = t547;
    *(uint8_t*)0x7fff001fefb3 = t548;
    *(uint8_t*)0x7fff001fefb2 = t549;
    *(uint8_t*)0x7fff001fefb1 = t550;
    *(uint64_t*)0x7fff001fefb0 = v6988;

    // 0x1422dc879: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t551;
    *(uint8_t*)0x7fff001fefde = t552;
    *(uint8_t*)0x7fff001fefdd = t553;
    *(uint8_t*)0x7fff001fefdc = t554;
    *(uint8_t*)0x7fff001fefdb = t555;
    *(uint8_t*)0x7fff001fefda = t556;
    *(uint8_t*)0x7fff001fefd9 = t557;
    *(uint64_t*)0x7fff001fefd8 = v7053;

    // 0x1422dc89c: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v7083;

    // 0x1422dc8d0: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v7136;

    // 0x1403ee51f: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xe5;
    *(uint64_t*)0x7fff001fee38 = 0x1403ee524;

    // 0x1403ee52c: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xe5;
    *(uint64_t*)0x7fff001feff8 = 0x1403ee530;

    // 0x140055822: push r14
    *(uint8_t*)0x7fff001feff7 = t558;
    *(uint8_t*)0x7fff001feff6 = t559;
    *(uint8_t*)0x7fff001feff5 = t560;
    *(uint8_t*)0x7fff001feff4 = t561;
    *(uint8_t*)0x7fff001feff3 = t562;
    *(uint8_t*)0x7fff001feff2 = t563;
    *(uint8_t*)0x7fff001feff1 = t564;
    *(uint64_t*)0x7fff001feff0 = v7263;

    // 0x140055824: push rsi
    *(uint8_t*)0x7fff001fefef = t565;
    *(uint8_t*)0x7fff001fefee = t566;
    *(uint8_t*)0x7fff001fefed = t567;
    *(uint8_t*)0x7fff001fefec = t568;
    *(uint8_t*)0x7fff001fefeb = t569;
    *(uint8_t*)0x7fff001fefea = t570;
    *(uint8_t*)0x7fff001fefe9 = t571;
    *(uint64_t*)0x7fff001fefe8 = v7271;

    // 0x140055825: push rdi
    *(uint8_t*)0x7fff001fefe7 = t572;
    *(uint8_t*)0x7fff001fefe6 = t573;
    *(uint8_t*)0x7fff001fefe5 = t574;
    *(uint8_t*)0x7fff001fefe4 = t575;
    *(uint8_t*)0x7fff001fefe3 = t576;
    *(uint8_t*)0x7fff001fefe2 = t577;
    *(uint8_t*)0x7fff001fefe1 = t578;
    *(uint64_t*)0x7fff001fefe0 = v7303;

    // 0x140055826: push rbx
    *(uint8_t*)0x7fff001fefdf = t579;
    *(uint8_t*)0x7fff001fefde = t580;
    *(uint8_t*)0x7fff001fefdd = t581;
    *(uint8_t*)0x7fff001fefdc = t582;
    *(uint8_t*)0x7fff001fefdb = t583;
    *(uint8_t*)0x7fff001fefda = t584;
    *(uint8_t*)0x7fff001fefd9 = t585;
    *(uint64_t*)0x7fff001fefd8 = v7301;

    // 0x140055867: mov qword ptr [rsi], rax
    *(uint8_t*)0x7fff001ff06f = t586;
    *(uint8_t*)0x7fff001ff06e = t587;
    *(uint8_t*)0x7fff001ff06d = t588;
    *(uint8_t*)0x7fff001ff06c = t589;
    *(uint8_t*)0x7fff001ff06b = t590;
    *(uint8_t*)0x7fff001ff06a = t591;
    *(uint8_t*)0x7fff001ff069 = t592;
    *(uint64_t*)0x7fff001ff068 = v7387;

    // 0x1400558a2: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x5;
    *(uint8_t*)0x7fff001fefa9 = 0x58;
    *(uint64_t*)0x7fff001fefa8 = 0x1400558a4;

    // 0x74fd70b0737a61d8: add byte ptr [rax], al
    *(uint8_t*)0x74fd70b0737a61d8 = t593;
    *(uint8_t*)0x74fd70b0737a61d8 = t593;

    // 0x74fd70b0737a61da: add byte ptr [rax], al
    *(uint8_t*)0x74fd70b0737a61d8 = t594;
    *(uint8_t*)0x74fd70b0737a61d8 = t594;

    // 0x74fd70b0737a61dc: add byte ptr [rax], al
    *(uint8_t*)0x74fd70b0737a61d8 = t595;
    *(uint8_t*)0x74fd70b0737a61d8 = t595;

    // 0x74fd70b0737a61de: add byte ptr [rax], al
    *(uint8_t*)0x74fd70b0737a61d8 = t596;
    *(uint8_t*)0x74fd70b0737a61d8 = t596;

    // 0x74fd70b0737a61e0: add byte ptr [rax], al
    *(uint8_t*)0x74fd70b0737a61d8 = t597;
    *(uint8_t*)0x74fd70b0737a61d8 = t597;

    // 0x74fd70b0737a61e2: add byte ptr [rax], al
    *(uint8_t*)0x74fd70b0737a61d8 = t598;
    *(uint8_t*)0x74fd70b0737a61d8 = t598;

    // 0x74fd70b0737a61e4: add byte ptr [rax], al
    *(uint8_t*)0x74fd70b0737a61d8 = t599;
    *(uint8_t*)0x74fd70b0737a61d8 = t599;

    // 0x74fd70b0737a61e6: add byte ptr [rax], al
    *(uint8_t*)0x74fd70b0737a61d8 = t600;
    *(uint8_t*)0x74fd70b0737a61d8 = t600;

    // 0x74fd70b0737a61e8: add byte ptr [rax], al
    *(uint8_t*)0x74fd70b0737a61d8 = t601;
    *(uint8_t*)0x74fd70b0737a61d8 = t601;

    // 0x74fd70b0737a61ea: add byte ptr [rax], al
    *(uint8_t*)0x74fd70b0737a61d8 = t602;
    *(uint8_t*)0x74fd70b0737a61d8 = t602;

    // 0x74fd70b0737a61ec: add byte ptr [rax], al
    *(uint8_t*)0x74fd70b0737a61d8 = t603;
    *(uint8_t*)0x74fd70b0737a61d8 = t603;

    // 0x74fd70b0737a61ee: add byte ptr [rax], al
    *(uint8_t*)0x74fd70b0737a61d8 = t604;
    *(uint8_t*)0x74fd70b0737a61d8 = t604;

    // 0x74fd70b0737a61f0: add byte ptr [rax], al
    *(uint8_t*)0x74fd70b0737a61d8 = t605;
    *(uint8_t*)0x74fd70b0737a61d8 = t605;

    // 0x74fd70b0737a61f2: add byte ptr [rax], al
    *(uint8_t*)0x74fd70b0737a61d8 = t606;
    *(uint8_t*)0x74fd70b0737a61d8 = t606;

    // 0x74fd70b0737a61f4: add byte ptr [rax], al
    *(uint8_t*)0x74fd70b0737a61d8 = t607;
    *(uint8_t*)0x74fd70b0737a61d8 = t607;

    // 0x74fd70b0737a61f6: add byte ptr [rax], al
    *(uint8_t*)0x74fd70b0737a61d8 = t608;
    *(uint8_t*)0x74fd70b0737a61d8 = t608;

    // 0x74fd70b0737a61f8: add byte ptr [rax], al
    *(uint8_t*)0x74fd70b0737a61d8 = t609;
    *(uint8_t*)0x74fd70b0737a61d8 = t609;

    // 0x74fd70b0737a61fa: add byte ptr [rax], al
    *(uint8_t*)0x74fd70b0737a61d8 = t610;
    *(uint8_t*)0x74fd70b0737a61d8 = t610;

    // 0x74fd70b0737a61fc: add byte ptr [rax], al
    *(uint8_t*)0x74fd70b0737a61d8 = t611;
    *(uint8_t*)0x74fd70b0737a61d8 = t611;

    // 0x74fd70b0737a61fe: add byte ptr [rax], al
    *(uint8_t*)0x74fd70b0737a61d8 = t612;
    *(uint8_t*)0x74fd70b0737a61d8 = t612;

    // 0x74fd70b0737a6200: add byte ptr [rax], al
    *(uint8_t*)0x74fd70b0737a61d8 = t613;
    *(uint8_t*)0x74fd70b0737a61d8 = t613;

    // 0x74fd70b0737a6202: add byte ptr [rax], al
    *(uint8_t*)0x74fd70b0737a61d8 = t614;
    *(uint8_t*)0x74fd70b0737a61d8 = t614;

    // 0x74fd70b0737a6204: add byte ptr [rax], al
    *(uint8_t*)0x74fd70b0737a61d8 = t615;
    *(uint8_t*)0x74fd70b0737a61d8 = t615;

    // 0x74fd70b0737a6206: add byte ptr [rax], al
    *(uint8_t*)0x74fd70b0737a61d8 = t616;
    *(uint8_t*)0x74fd70b0737a61d8 = t616;

    // 0x74fd70b0737a6208: add byte ptr [rax], al
    *(uint8_t*)0x74fd70b0737a61d8 = t617;
    *(uint8_t*)0x74fd70b0737a61d8 = t617;

    // 0x74fd70b0737a620a: add byte ptr [rax], al
    *(uint8_t*)0x74fd70b0737a61d8 = t618;
    *(uint8_t*)0x74fd70b0737a61d8 = t618;

    // 0x74fd70b0737a620c: add byte ptr [rax], al
    *(uint8_t*)0x74fd70b0737a61d8 = t619;
    *(uint8_t*)0x74fd70b0737a61d8 = t619;

    // 0x74fd70b0737a620e: add byte ptr [rax], al
    *(uint8_t*)0x74fd70b0737a61d8 = t620;
    *(uint8_t*)0x74fd70b0737a61d8 = t620;

    // 0x74fd70b0737a6210: add byte ptr [rax], al
    *(uint8_t*)0x74fd70b0737a61d8 = t621;
    *(uint8_t*)0x74fd70b0737a61d8 = t621;

    // 0x74fd70b0737a6212: add byte ptr [rax], al
    *(uint8_t*)0x74fd70b0737a61d8 = t622;
    *(uint8_t*)0x74fd70b0737a61d8 = t622;

    // 0x74fd70b0737a6214: add byte ptr [rax], al
    *(uint8_t*)0x74fd70b0737a61d8 = t623;
    *(uint8_t*)0x74fd70b0737a61d8 = t623;

    // 0x74fd70b0737a6216: add byte ptr [rax], al
    *(uint8_t*)0x74fd70b0737a61d8 = t624;
    *(uint8_t*)0x74fd70b0737a61d8 = t624;

    // 0x74fd70b0737a6218: add byte ptr [rax], al
    *(uint8_t*)0x74fd70b0737a61d8 = t625;
    *(uint8_t*)0x74fd70b0737a61d8 = t625;

    // 0x74fd70b0737a621a: add byte ptr [rax], al
    *(uint8_t*)0x74fd70b0737a61d8 = t626;
    *(uint8_t*)0x74fd70b0737a61d8 = t626;

    // 0x74fd70b0737a621c: add byte ptr [rax], al
    *(uint8_t*)0x74fd70b0737a61d8 = t627;
    *(uint8_t*)0x74fd70b0737a61d8 = t627;

    // 0x74fd70b0737a621e: add byte ptr [rax], al
    *(uint8_t*)0x74fd70b0737a61d8 = t628;
    *(uint8_t*)0x74fd70b0737a61d8 = t628;

    // 0x74fd70b0737a6220: add byte ptr [rax], al
    *(uint8_t*)0x74fd70b0737a61d8 = t629;
    *(uint8_t*)0x74fd70b0737a61d8 = t629;

    // 0x74fd70b0737a6222: add byte ptr [rax], al
    *(uint8_t*)0x74fd70b0737a61d8 = t630;
    *(uint8_t*)0x74fd70b0737a61d8 = t630;

    // 0x74fd70b0737a6224: add byte ptr [rax], al
    *(uint8_t*)0x74fd70b0737a61d8 = t631;
    *(uint8_t*)0x74fd70b0737a61d8 = t631;

    // 0x74fd70b0737a6226: add byte ptr [rax], al
    *(uint8_t*)0x74fd70b0737a61d8 = t632;
    *(uint8_t*)0x74fd70b0737a61d8 = t632;

    // 0x74fd70b0737a6228: add byte ptr [rax], al
    *(uint8_t*)0x74fd70b0737a61d8 = t633;
    *(uint8_t*)0x74fd70b0737a61d8 = t633;

    // 0x74fd70b0737a622a: add byte ptr [rax], al
    *(uint8_t*)0x74fd70b0737a61d8 = t634;
    *(uint8_t*)0x74fd70b0737a61d8 = t634;

    // 0x74fd70b0737a622c: add byte ptr [rax], al
    *(uint8_t*)0x74fd70b0737a61d8 = t635;
    *(uint8_t*)0x74fd70b0737a61d8 = t635;
```
