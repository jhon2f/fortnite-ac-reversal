# Devirtualized pseudocode — chain driver_14042158f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14042158f` |
| seed | `0x499dac125a4d48e0` |
| insns_emulated | `3535` |
| expected_insns | `910` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x3f2f58633fec584b` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 867 |
| raw mem_writes | 6170 |
| stmts after lifting | 1995 |
| constant-only writes before fold | 1031 |
| constant-only writes after fold  | 1031 |
| byte-stores coalesced | 100 |
| stmts killed by DCE | 534 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.50 |

## Final register state (meta.final_regs)

```
   rax = 0x3f2f58633fec4445
   rcx = 0x2
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x3f2f58633fec584d
```

## CSE common sub-expressions

```
    t1 = (v4385 ^ v4383)
    t2 = (v4387 * v4383)
    t3 = (v4398 >> 0x3c)
    t4 = (v4407 >> 0x20)
    t5 = (v4409 >> (zext<64>(extract<7:0>(v4400)) & 0x3f))
    t6 = (v4416 ^ v4394)
    t7 = (v4437 * v4383)
    t8 = (v4450 ^ v4448)
    t9 = (v4452 * v4448)
   t10 = (v4463 >> 0x3c)
   t11 = (v4472 >> 0x20)
   t12 = (v4474 >> (zext<64>(extract<7:0>(v4465)) & 0x3f))
   t13 = (v4490 ^ v4488)
   t14 = (v4492 * v4488)
   t15 = (v4503 >> 0x3c)
   t16 = (v4512 >> 0x20)
   t17 = (v4514 >> (zext<64>(extract<7:0>(v4505)) & 0x3f))
   t18 = (v4481 ^ v4459)
   t19 = (v4528 * v4448)
   t20 = (v4521 ^ v4499)
   t21 = (v4539 * v4488)
   t22 = (v4535 ^ v4444)
   t23 = (v4568 + v4550)
   t24 = (v4546 ^ v4444)
   t25 = (v4585 ^ v4578)
   t26 = concat(0x0, ((v4599 == 0) ? 0x1 : 0x0))
   t27 = (v4616 ^ v4614)
   t28 = (v4618 * v4614)
   t29 = (v4629 >> 0x3c)
   t30 = (v4638 >> 0x20)
   t31 = (v4640 >> (zext<64>(extract<7:0>(v4631)) & 0x3f))
   t32 = (v4647 ^ v4625)
   t33 = (v4779 * v4614)
   t34 = (v4786 ^ v4444)
   t35 = (v4797 ^ v4790)
   t36 = concat(0x0, ((v4811 == 0) ? 0x1 : 0x0))
   t37 = (v4806 | v4594)
   t38 = concat(0x0, ((v4838 == 1) ? 0x1 : 0x0))
   t39 = (v4844 ^ v4842)
   t40 = (v4846 * v4842)
   t41 = (v4857 >> 0x3c)
   t42 = (v4866 >> 0x20)
   t43 = (v4868 >> (zext<64>(extract<7:0>(v4859)) & 0x3f))
   t44 = (v4875 ^ v4853)
   t45 = (v4882 * v4842)
   t46 = (v4889 ^ v4444)
   t47 = concat(0x0, ((v4922 == 0) ? 0x1 : 0x0))
   t48 = concat(0x0, ((v4922 == 1) ? 0x1 : 0x0))
   t49 = (v4943 ^ v4941)
   t50 = (v4945 * v4941)
   t51 = (v4956 >> 0x3c)
   t52 = (v4965 >> 0x20)
   t53 = (v4967 >> (zext<64>(extract<7:0>(v4958)) & 0x3f))
   t54 = zext<?>(v4981)
   t55 = (v4974 ^ v4952)
   t56 = (v5000 * v4941)
   t57 = (v5013 ^ v5011)
   t58 = (v5015 * v5011)
   t59 = (v5026 >> 0x3c)
   t60 = (v5035 >> 0x20)
   t61 = (v5037 >> (zext<64>(extract<7:0>(v5028)) & 0x3f))
   t62 = (v5044 ^ v5022)
   t63 = (v5051 * v5011)
   t64 = (v5007 ^ v5058)
   t65 = (v5069 ^ v5062)
   t66 = (v5080 ^ v5078)
   t67 = (v5082 * v5078)
   t68 = (v5093 >> 0x3c)
   t69 = (v5102 >> 0x20)
   t70 = (v5104 >> (zext<64>(extract<7:0>(v5095)) & 0x3f))
   t71 = (v5111 ^ v5089)
   t72 = (v5118 * v5078)
   t73 = (v5125 ^ v5058)
   t74 = (v5138 ^ v5136)
   t75 = (v5140 * v5136)
   t76 = (v5151 >> 0x3c)
   t77 = (v5160 >> 0x20)
   t78 = (v5162 >> (zext<64>(extract<7:0>(v5153)) & 0x3f))
   t79 = (v5176 ^ v5129)
   t80 = (v5178 | v5071)
   t81 = (v5169 ^ v5147)
   t82 = (v5192 * v5136)
   t83 = (v5199 ^ v5058)
   t84 = (v5210 ^ v5203)
   t85 = (v4570 * v4982)
   t86 = (v5247 - v5219)
   t87 = (v5212 | v5185)
   t88 = concat(0x0, ((v5266 == 1) ? 0x1 : 0x0))
   t89 = zext<?>(v5272)
   t90 = (v4381 ^ v5293)
   t91 = (v5295 * v5293)
   t92 = (v5306 >> 0x3c)
   t93 = (v5315 >> 0x20)
   t94 = (v5317 >> (zext<64>(extract<7:0>(v5308)) & 0x3f))
   t95 = (v5324 ^ v5302)
   t96 = (v5331 * v5293)
   t97 = (v5338 ^ v5058)
   t98 = (v5257 + v5219)
   t99 = (v5342 - v5349)
  t100 = (v5365 + v5357)
  t101 = (v5367 * v5280)
  t102 = (v5381 ^ v5379)
  t103 = (v5383 * v5379)
  t104 = (v5394 >> 0x3c)
  t105 = (v5403 >> 0x20)
  t106 = (v5405 >> (zext<64>(extract<7:0>(v5396)) & 0x3f))
  t107 = (v5375 + v5349)
  t108 = (v5412 ^ v5390)
  t109 = (v5427 * v5379)
  t110 = (v5440 ^ v5438)
  t111 = (v5442 * v5438)
  t112 = (v5453 >> 0x3c)
  t113 = (v5462 >> 0x20)
  t114 = (v5464 >> (zext<64>(extract<7:0>(v5455)) & 0x3f))
  t115 = (v5471 ^ v5449)
  t116 = (v5478 * v5438)
  t117 = (v5434 ^ v5485)
  t118 = (v5496 ^ v5489)
  t119 = (v5507 ^ v5505)
  t120 = (v5509 * v5505)
  t121 = (v5520 >> 0x3c)
  t122 = (v5529 >> 0x20)
  t123 = (v5531 >> (zext<64>(extract<7:0>(v5522)) & 0x3f))
  t124 = (v5538 ^ v5516)
  t125 = (v5545 * v5505)
  t126 = (v5552 ^ v5485)
  t127 = (v5565 ^ v5563)
  t128 = (v5578 * v5563)
  t129 = (v5589 >> 0x3c)
  t130 = (v5598 >> 0x20)
  t131 = (v5600 >> (zext<64>(extract<7:0>(v5591)) & 0x3f))
  t132 = (v5614 ^ v5556)
  t133 = (v5616 | v5498)
  t134 = (v5607 ^ v5585)
  t135 = (v5630 * v5563)
  t136 = (v5637 ^ v5485)
  t137 = (v5648 ^ v5641)
  t138 = (v5668 - v5419)
  t139 = (v5650 | v5623)
  t140 = concat(0x0, ((v5707 == 1) ? 0x1 : 0x0))
  t141 = (v5715 ^ v5713)
  t142 = (v5717 * v5713)
  t143 = (v5728 >> 0x3c)
  t144 = (v5737 >> 0x20)
  t145 = (v5739 >> (zext<64>(extract<7:0>(v5730)) & 0x3f))
  t146 = zext<?>(v5753)
  t147 = (v5746 ^ v5724)
  t148 = (v5774 * v5713)
  t149 = (v5781 ^ v5485)
  t150 = (v5803 - v5419)
  t151 = (v5805 - v5691)
  t152 = (v5823 ^ v5821)
  t153 = (v5825 * v5821)
  t154 = (v5836 >> 0x3c)
  t155 = (v5845 >> 0x20)
  t156 = (v5847 >> (zext<64>(extract<7:0>(v5838)) & 0x3f))
  t157 = (v5861 + v5813)
  t158 = (v5854 ^ v5832)
  t159 = (v5871 * v5821)
  t160 = (v5884 ^ v5882)
  t161 = (v5886 * v5882)
  t162 = (v5897 >> 0x3c)
  t163 = (v5906 >> 0x20)
  t164 = (v5908 >> (zext<64>(extract<7:0>(v5899)) & 0x3f))
  t165 = (v5915 ^ v5893)
  t166 = (v5922 * v5882)
  t167 = (v5878 ^ v5929)
  t168 = (v5940 ^ v5933)
  t169 = (v5951 ^ v5949)
  t170 = (v5953 * v5949)
  t171 = (v5964 >> 0x3c)
  t172 = (v5973 >> 0x20)
  t173 = (v5975 >> (zext<64>(extract<7:0>(v5966)) & 0x3f))
  t174 = (v5982 ^ v5960)
  t175 = (v5989 * v5949)
  t176 = (v5996 ^ v5929)
  t177 = (v6007 ^ v6000)
  t178 = (v5863 * v5761)
  t179 = (v5691 + v6016)
  t180 = (v6029 + v5419)
  t181 = (v6039 - v6031)
  t182 = (v6009 | v5942)
  t183 = concat(extract<63:8>(v5942), ((v6071 == 1) ? 0x1 : 0x0))
  t184 = (v6077 ^ v6075)
  t185 = (v6079 * v6075)
  t186 = (v6090 >> 0x3c)
  t187 = (v6099 >> 0x20)
  t188 = (v6101 >> (zext<64>(extract<7:0>(v6092)) & 0x3f))
  t189 = concat(extract<63:8>(v5942), (((v6071 == 1) ? 0x1 : 0x0) & 0x1))
  t190 = (v6108 ^ v6086)
  t191 = (v6122 * v6075)
  t192 = (v6129 ^ v5929)
  t193 = concat(0x0, ((v6155 == 1) ? 0x1 : 0x0))
  t194 = (v4749 ^ v6159)
  t195 = (v6161 * v6159)
  t196 = (v6172 >> 0x3c)
  t197 = (v6181 >> 0x20)
  t198 = (v6183 >> (zext<64>(extract<7:0>(v6174)) & 0x3f))
  t199 = zext<?>(v6198)
  t200 = zext<?>(v6201)
  t201 = (v6190 ^ v6168)
  t202 = (v6209 * v6159)
  t203 = (v6216 ^ v5929)
  t204 = (v6220 - v5419)
  t205 = (v6227 - v5691)
  t206 = (v6235 - v6016)
  t207 = (v6243 - v6062)
  t208 = (v6259 + v6251)
  t209 = (v6031 + v4656)
  t210 = (v6269 + v6062)
  t211 = (v6285 + v6277)
  t212 = (v6261 * v6202)
  t213 = (v6287 + v6295)
  t214 = (v6318 * v4669)
  t215 = (v6320 - v6324)
  t216 = (v6326 * v6334)
  t217 = (v6336 + v6324)
  t218 = (v6348 | v4813)
  t219 = (v6357 | v6350)
  t220 = (v6479 | v6481)
  t221 = (v6490 * v6334)
  t222 = (v6496 + v6492)
  t223 = (v6492 - v6508)
  t224 = (v6531 + v6523)
  t225 = (v6533 * v6481)
  t226 = (v6359 | v6506)
  t227 = (v6558 | v6565)
  t228 = (v6567 | v6483)
  t229 = (v6592 | v6202)
  t230 = (v6599 | v6483)
  t231 = (v6585 | v6202)
  t232 = (v6613 | v6483)
  t233 = (v6483 | v6565)
  t234 = (v6565 | v6477)
  t235 = (v6523 - v6545)
  t236 = (v6660 + v6652)
  t237 = (v6662 * v6634)
  t238 = (v6652 - v6670)
  t239 = (v6682 + v6674)
  t240 = (v6674 - v6692)
  t241 = (v6696 * v6202)
  t242 = (v6202 | v6581)
  t243 = (v6715 - v6340)
  t244 = (v6731 - v6340)
  t245 = (v6370 - v6340)
  t246 = (v6340 + v6727)
  t247 = (v6733 - v6727)
  t248 = (v6741 - v6727)
  t249 = (v6757 * v6627)
  t250 = (v6749 + v6773)
  t251 = (v6765 - v6773)
  t252 = (v6793 + v6785)
  t253 = (v6795 * v6708)
  t254 = (v6803 + v6777)
  t255 = (v6574 | v6708)
  t256 = (v6848 * v6841)
  t257 = (v6854 + v6850)
  t258 = (v6856 * v4682)
  t259 = (v6893 * v6606)
  t260 = (v6903 + v6911)
  t261 = (v6944 * v6952)
  t262 = (v6958 - v6954)
  t263 = (v6968 + v6954)
  t264 = -(v6972)
  t265 = (v6980 - v6942)
  t266 = (v6988 * v6627)
  t267 = (v6972 + v6942)
  t268 = (v7002 - v6972)
  t269 = (v7000 + v6996)
  t270 = (v7004 - v6996)
  t271 = (v7020 * v6708)
  t272 = (v7028 + v7012)
  t273 = (v7051 - v7053)
  t274 = (v7063 + v7055)
  t275 = (v7065 * v6606)
  t276 = (v7079 + v7073)
  t277 = (v7106 * v6952)
  t278 = (v7112 * v7114)
  t279 = (v7120 * v7116)
  t280 = (v7126 * v7116)
  t281 = (v7122 + v7114)
  t282 = (v7140 - v7114)
  t283 = (v7150 + v7142)
  t284 = (v7152 + v7128)
  t285 = (v7132 + v7168)
  t286 = (v7128 - v7168)
  t287 = (v7180 * v6620)
  t288 = (v7188 + v7172)
  t289 = (v7211 + v7213)
  t290 = (v7223 - v7215)
  t291 = (v7235 + v7225)
  t292 = (v7237 * v6634)
  t293 = (v7249 + v7233)
  t294 = (v7251 + v7245)
  t295 = (v7278 + v5785)
  t296 = (v7280 * v5754)
  t297 = (v7304 + v7288)
  t298 = (v7108 + v7292)
  t299 = (v7331 + v6508)
  t300 = (v7339 + v6541)
  t301 = (v7347 + v6670)
  t302 = (v7355 + v6692)
  t303 = (v7363 + v6704)
  t304 = (v7379 + v7371)
  t305 = (v7381 + v6299)
  t306 = extract<63:56>(v2048)
  t307 = extract<55:48>(v2048)
  t308 = extract<47:40>(v2048)
  t309 = extract<39:32>(v2048)
  t310 = extract<31:24>(v2048)
  t311 = extract<23:16>(v2048)
  t312 = extract<15:8>(v2048)
  t313 = extract<63:56>(v2050)
  t314 = extract<55:48>(v2050)
  t315 = extract<47:40>(v2050)
  t316 = extract<39:32>(v2050)
  t317 = extract<31:24>(v2050)
  t318 = extract<23:16>(v2050)
  t319 = extract<15:8>(v2050)
  t320 = extract<63:56>(v2054)
  t321 = extract<55:48>(v2054)
  t322 = extract<47:40>(v2054)
  t323 = extract<39:32>(v2054)
  t324 = extract<31:24>(v2054)
  t325 = extract<23:16>(v2054)
  t326 = extract<15:8>(v2054)
  t327 = extract<63:56>(v2058)
  t328 = extract<55:48>(v2058)
  t329 = extract<47:40>(v2058)
  t330 = extract<39:32>(v2058)
  t331 = extract<31:24>(v2058)
  t332 = extract<23:16>(v2058)
  t333 = extract<15:8>(v2058)
  t334 = extract<63:56>(v2056)
  t335 = extract<55:48>(v2056)
  t336 = extract<47:40>(v2056)
  t337 = extract<39:32>(v2056)
  t338 = extract<31:24>(v2056)
  t339 = extract<23:16>(v2056)
  t340 = extract<15:8>(v2056)
  t341 = extract<63:56>(v2051)
  t342 = extract<55:48>(v2051)
  t343 = extract<47:40>(v2051)
  t344 = extract<39:32>(v2051)
  t345 = extract<31:24>(v2051)
  t346 = extract<23:16>(v2051)
  t347 = extract<15:8>(v2051)
  t348 = extract<63:56>(v2053)
  t349 = extract<55:48>(v2053)
  t350 = extract<47:40>(v2053)
  t351 = extract<39:32>(v2053)
  t352 = extract<31:24>(v2053)
  t353 = extract<23:16>(v2053)
  t354 = extract<15:8>(v2053)
  t355 = extract<63:56>(v2055)
  t356 = extract<55:48>(v2055)
  t357 = extract<47:40>(v2055)
  t358 = extract<39:32>(v2055)
  t359 = extract<31:24>(v2055)
  t360 = extract<23:16>(v2055)
  t361 = extract<15:8>(v2055)
  t362 = extract<63:56>(v2057)
  t363 = extract<55:48>(v2057)
  t364 = extract<47:40>(v2057)
  t365 = extract<39:32>(v2057)
  t366 = extract<31:24>(v2057)
  t367 = extract<23:16>(v2057)
  t368 = extract<15:8>(v2057)
  t369 = extract<63:56>(v2403)
  t370 = extract<55:48>(v2403)
  t371 = extract<47:40>(v2403)
  t372 = extract<39:32>(v2403)
  t373 = extract<31:24>(v2403)
  t374 = extract<23:16>(v2403)
  t375 = extract<15:8>(v2403)
  t376 = extract<63:56>(v2059)
  t377 = extract<55:48>(v2059)
  t378 = extract<47:40>(v2059)
  t379 = extract<39:32>(v2059)
  t380 = extract<31:24>(v2059)
  t381 = extract<23:16>(v2059)
  t382 = extract<15:8>(v2059)
  t383 = extract<63:56>(v2049)
  t384 = extract<55:48>(v2049)
  t385 = extract<47:40>(v2049)
  t386 = extract<39:32>(v2049)
  t387 = extract<31:24>(v2049)
  t388 = extract<23:16>(v2049)
  t389 = extract<15:8>(v2049)
  t390 = extract<63:56>(v4550)
  t391 = extract<55:48>(v4550)
  t392 = extract<47:40>(v4550)
  t393 = extract<39:32>(v4550)
  t394 = extract<31:24>(v4550)
  t395 = extract<23:16>(v4550)
  t396 = extract<15:8>(v4550)
  t397 = extract<63:56>(v4669)
  t398 = extract<55:48>(v4669)
  t399 = extract<47:40>(v4669)
  t400 = extract<39:32>(v4669)
  t401 = extract<31:24>(v4669)
  t402 = extract<23:16>(v4669)
  t403 = extract<15:8>(v4669)
  t404 = extract<63:56>(v4697)
  t405 = extract<55:48>(v4697)
  t406 = extract<47:40>(v4697)
  t407 = extract<39:32>(v4697)
  t408 = extract<31:24>(v4697)
  t409 = extract<23:16>(v4697)
  t410 = extract<15:8>(v4697)
  t411 = extract<63:56>(v4723)
  t412 = extract<55:48>(v4723)
  t413 = extract<47:40>(v4723)
  t414 = extract<39:32>(v4723)
  t415 = extract<31:24>(v4723)
  t416 = extract<23:16>(v4723)
  t417 = extract<15:8>(v4723)
  t418 = extract<63:56>(v4736)
  t419 = extract<55:48>(v4736)
  t420 = extract<47:40>(v4736)
  t421 = extract<39:32>(v4736)
  t422 = extract<31:24>(v4736)
  t423 = extract<23:16>(v4736)
  t424 = extract<15:8>(v4736)
  t425 = extract<63:56>(v4751)
  t426 = extract<55:48>(v4751)
  t427 = extract<47:40>(v4751)
  t428 = extract<39:32>(v4751)
  t429 = extract<31:24>(v4751)
  t430 = extract<23:16>(v4751)
  t431 = extract<15:8>(v4751)
  t432 = (v4893 - v4900)
  t433 = (extract<31:0>(v4939) & extract<31:0>(v4840))
  t434 = extract<63:56>(v4982)
  t435 = extract<55:48>(v4982)
  t436 = extract<47:40>(v4982)
  t437 = extract<39:32>(v4982)
  t438 = extract<31:24>(v4981)
  t439 = extract<23:16>(v4981)
  t440 = extract<15:8>(v4981)
  t441 = (extract<31:0>(v5270) & 0x1)
  t442 = extract<63:56>(v5273)
  t443 = extract<55:48>(v5273)
  t444 = extract<47:40>(v5273)
  t445 = extract<39:32>(v5273)
  t446 = extract<31:24>(v5272)
  t447 = extract<23:16>(v5272)
  t448 = extract<15:8>(v5272)
  t449 = extract<63:56>(v4682)
  t450 = extract<55:48>(v4682)
  t451 = extract<47:40>(v4682)
  t452 = extract<39:32>(v4682)
  t453 = extract<31:24>(v4682)
  t454 = extract<23:16>(v4682)
  t455 = extract<15:8>(v4682)
  t456 = (extract<31:0>(v5711) & 0x1)
  t457 = extract<63:56>(v5754)
  t458 = extract<55:48>(v5754)
  t459 = extract<47:40>(v5754)
  t460 = extract<39:32>(v5754)
  t461 = extract<31:24>(v5753)
  t462 = extract<23:16>(v5753)
  t463 = extract<15:8>(v5753)
  t464 = extract<63:56>(v5785)
  t465 = extract<55:48>(v5785)
  t466 = extract<47:40>(v5785)
  t467 = extract<39:32>(v5785)
  t468 = extract<31:24>(v5785)
  t469 = extract<23:16>(v5785)
  t470 = extract<15:8>(v5785)
  t471 = (v6133 - v6140)
  t472 = (((v6071 == 1) ? 0x1 : 0x0) & 0x1)
  t473 = zext<?>(v6197)
  t474 = (extract<31:0>(v6157) & v6198)
  t475 = extract<63:56>(v6299)
  t476 = extract<55:48>(v6299)
  t477 = extract<47:40>(v6299)
  t478 = extract<39:32>(v6299)
  t479 = extract<31:24>(v6299)
  t480 = extract<23:16>(v6299)
  t481 = extract<15:8>(v6299)
  t482 = extract<63:56>(v6508)
  t483 = extract<55:48>(v6508)
  t484 = extract<47:40>(v6508)
  t485 = extract<39:32>(v6508)
  t486 = extract<31:24>(v6508)
  t487 = extract<23:16>(v6508)
  t488 = extract<15:8>(v6508)
  t489 = extract<63:56>(v6541)
  t490 = extract<55:48>(v6541)
  t491 = extract<47:40>(v6541)
  t492 = extract<39:32>(v6541)
  t493 = extract<31:24>(v6541)
  t494 = extract<23:16>(v6541)
  t495 = extract<15:8>(v6541)
  t496 = extract<63:56>(v6634)
  t497 = extract<55:48>(v6634)
  t498 = extract<47:40>(v6634)
  t499 = extract<39:32>(v6634)
  t500 = extract<31:24>(v6634)
  t501 = extract<23:16>(v6634)
  t502 = extract<15:8>(v6634)
  t503 = extract<63:56>(v6817)
  t504 = extract<55:48>(v6817)
  t505 = extract<47:40>(v6817)
  t506 = extract<39:32>(v6817)
  t507 = extract<31:24>(v6817)
  t508 = extract<23:16>(v6817)
  t509 = extract<15:8>(v6817)
  t510 = extract<63:56>(v6807)
  t511 = extract<55:48>(v6807)
  t512 = extract<47:40>(v6807)
  t513 = extract<39:32>(v6807)
  t514 = extract<31:24>(v6807)
  t515 = extract<23:16>(v6807)
  t516 = extract<15:8>(v6807)
  t517 = extract<63:56>(v6864)
  t518 = extract<55:48>(v6864)
  t519 = extract<47:40>(v6864)
  t520 = extract<39:32>(v6864)
  t521 = extract<31:24>(v6864)
  t522 = extract<23:16>(v6864)
  t523 = extract<15:8>(v6864)
  t524 = extract<63:56>(v6915)
  t525 = extract<55:48>(v6915)
  t526 = extract<47:40>(v6915)
  t527 = extract<39:32>(v6915)
  t528 = extract<31:24>(v6915)
  t529 = extract<23:16>(v6915)
  t530 = extract<15:8>(v6915)
  t531 = extract<63:56>(v7032)
  t532 = extract<55:48>(v7032)
  t533 = extract<47:40>(v7032)
  t534 = extract<39:32>(v7032)
  t535 = extract<31:24>(v7032)
  t536 = extract<23:16>(v7032)
  t537 = extract<15:8>(v7032)
  t538 = extract<63:56>(v7087)
  t539 = extract<55:48>(v7087)
  t540 = extract<47:40>(v7087)
  t541 = extract<39:32>(v7087)
  t542 = extract<31:24>(v7087)
  t543 = extract<23:16>(v7087)
  t544 = extract<15:8>(v7087)
  t545 = extract<63:56>(v7192)
  t546 = extract<55:48>(v7192)
  t547 = extract<47:40>(v7192)
  t548 = extract<39:32>(v7192)
  t549 = extract<31:24>(v7192)
  t550 = extract<23:16>(v7192)
  t551 = extract<15:8>(v7192)
  t552 = extract<63:56>(v7259)
  t553 = extract<55:48>(v7259)
  t554 = extract<47:40>(v7259)
  t555 = extract<39:32>(v7259)
  t556 = extract<31:24>(v7259)
  t557 = extract<23:16>(v7259)
  t558 = extract<15:8>(v7259)
  t559 = extract<63:56>(v7312)
  t560 = extract<55:48>(v7312)
  t561 = extract<47:40>(v7312)
  t562 = extract<39:32>(v7312)
  t563 = extract<31:24>(v7312)
  t564 = extract<23:16>(v7312)
  t565 = extract<15:8>(v7312)
  t566 = extract<7:0>(v7455)
  t567 = (0x2 * extract<7:0>(v7455))
  t568 = (0x3 * extract<7:0>(v7455))
  t569 = (0x4 * extract<7:0>(v7455))
  t570 = (0x5 * extract<7:0>(v7455))
  t571 = (0x6 * extract<7:0>(v7455))
  t572 = (0x7 * extract<7:0>(v7455))
  t573 = (0x8 * extract<7:0>(v7455))
  t574 = (0x9 * extract<7:0>(v7455))
  t575 = (0xa * extract<7:0>(v7455))
  t576 = (0xb * extract<7:0>(v7455))
  t577 = (0xc * extract<7:0>(v7455))
  t578 = (0xd * extract<7:0>(v7455))
  t579 = (0xe * extract<7:0>(v7455))
  t580 = (0xf * extract<7:0>(v7455))
  t581 = (0x10 * extract<7:0>(v7455))
  t582 = (0x11 * extract<7:0>(v7455))
  t583 = (0x12 * extract<7:0>(v7455))
  t584 = (0x13 * extract<7:0>(v7455))
  t585 = (0x14 * extract<7:0>(v7455))
  t586 = (0x15 * extract<7:0>(v7455))
  t587 = (0x16 * extract<7:0>(v7455))
  t588 = (0x17 * extract<7:0>(v7455))
  t589 = (0x18 * extract<7:0>(v7455))
  t590 = (0x19 * extract<7:0>(v7455))
  t591 = (0x1a * extract<7:0>(v7455))
  t592 = (0x1b * extract<7:0>(v7455))
  t593 = (0x1c * extract<7:0>(v7455))
  t594 = (0x1d * extract<7:0>(v7455))
  t595 = (0x1e * extract<7:0>(v7455))
  t596 = (0x1f * extract<7:0>(v7455))
  t597 = (0x20 * extract<7:0>(v7455))
  t598 = (0x21 * extract<7:0>(v7455))
  t599 = (0x22 * extract<7:0>(v7455))
  t600 = (0x23 * extract<7:0>(v7455))
  t601 = (0x24 * extract<7:0>(v7455))
  t602 = (0x25 * extract<7:0>(v7455))
  t603 = (0x26 * extract<7:0>(v7455))
  t604 = (0x27 * extract<7:0>(v7455))
  t605 = (0x28 * extract<7:0>(v7455))
  t606 = (0x29 * extract<7:0>(v7455))
  t607 = (0x2a * extract<7:0>(v7455))
  t608 = (0x2b * extract<7:0>(v7455))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141ed3a74: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14269fed6: mov rbp, rsp
    rbp = v2770;

    // 0x14269fee0: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x14269fee8: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x14269ff2b: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2406;

    // 0x14269ff50: imul r9, rsi
    r9 = v2886;

    // 0x14269ff8c: imul rdx, rsi
    rdx = v2967;

    // 0x14269ffa3: mov r8, rsi
    r8 = v2996;

    // 0x14269ffcd: imul rsi, r8
    rsi = v3038;

    // 0x14269ffeb: mov r12, r13
    r12 = v2865;

    // 0x1426a000a: mov r11, r9
    r11 = v3147;

    // 0x1426a0011: add r11, rcx
    r11 = v3118;

    // 0x1426a001b: mov rcx, r15
    rcx = v3168;

    // 0x1426a0022: add rcx, r11
    rcx = v3160;

    // 0x1426a005f: mov rbx, rcx
    rbx = v3181;

    // 0x1426a00ed: mov r12, qword ptr [rbp - 0x70]
    r12 = v2865;

    // 0x1426a0105: mov r15, rax
    r15 = v3198;

    // 0x1426a01c8: btr rdi, 0x3f
    rdi = v3726;

    // 0x1426a01cd: or rdi, rax
    rdi = v3859;

    // 0x1426a01d0: mov r10, rdi
    r10 = v3861;

    // 0x1426a01d3: mov rax, qword ptr [rbp - 0x70]
    rax = v2865;

    // 0x1426a01da: mov rsi, rax
    rsi = v3870;

    // 0x1426a01dd: mov r8, rax
    r8 = v3870;

    // 0x1426a01ee: mov rax, rsi
    rax = v3883;

    // 0x1426a01f4: mov rdi, rax
    rdi = v3894;

    // 0x1426a0208: mov r9, r8
    r9 = v3881;

    // 0x1426a0215: mov rax, rcx
    rax = v3872;

    // 0x1426a021d: add rax, rdi
    rax = v3899;

    // 0x1426a022a: lea r8, [rax + rcx]
    r8 = v3957;

    // 0x1426a023d: add rcx, rcx
    rcx = v3971;

    // 0x1426a0240: mov rsi, r8
    rsi = v3959;

    // 0x1426a0243: sub r8, rcx
    r8 = v3959;

    // 0x1426a0249: mov r11, rax
    r11 = v3949;

    // 0x1426a025d: mov rcx, rax
    rcx = v3949;

    // 0x1426a028a: mov rcx, r9
    rcx = v3930;

    // 0x1426a029b: mov rax, rcx
    rax = v4107;

    // 0x1426a02a1: mov rsi, rax
    rsi = v4118;

    // 0x1426a02b9: mov rcx, r11
    rcx = v4144;

    // 0x1426a02bc: mov r12, qword ptr [rbp - 0x18]
    r12 = v2852;

    // 0x1426a02c0: imul rcx, r12
    rcx = v4163;

    // 0x1426a02de: add rax, rsi
    rax = v4123;

    // 0x1426a02f0: add rsi, rsi
    rsi = v4205;

    // 0x1426a02fd: lea r11, [rax + r8]
    r11 = v4220;

    // 0x1426a0301: mov r9, r11
    r9 = v4222;

    // 0x1426a0304: sub r11, rsi
    r11 = v4222;

    // 0x1426a0307: mov rsi, rax
    rsi = v4187;

    // 0x1426a0352: mov r15, qword ptr [rbp - 0x78]
    r15 = v2673;

    // 0x1426a0356: mov rax, qword ptr [r15 + 0x88]
    rax = v2058;

    // 0x1426a0367: mov r9, rax
    r9 = v4381;

    // 0x1426a036a: xor r9, r8
    r9 = t1;

    // 0x1426a036d: imul r9, r8
    r9 = t2;

    // 0x1426a0371: mov rcx, r9
    rcx = v4394;

    // 0x1426a0374: shr rcx, 0x3c
    rcx = t3;

    // 0x1426a0378: mov rdi, r9
    rdi = v4394;

    // 0x1426a037b: shr rdi, 0x20
    rdi = t4;

    // 0x1426a037f: shr rdi, cl
    rdi = t5;

    // 0x1426a0382: mov r13, qword ptr [rbp - 0x88]
    r13 = v2996;

    // 0x1426a0389: imul rdx, r13
    rdx = v4369;

    // 0x1426a0390: xor rdi, r9
    rdi = t6;

    // 0x1426a0393: imul rdi, r8
    rdi = t7;

    // 0x1426a03a1: mov r8, rax
    r8 = v4381;

    // 0x1426a03a4: xor r8, rsi
    r8 = t8;

    // 0x1426a03a7: imul r8, rsi
    r8 = t9;

    // 0x1426a03ab: mov rcx, r8
    rcx = v4459;

    // 0x1426a03ae: shr rcx, 0x3c
    rcx = t10;

    // 0x1426a03b2: mov r11, r8
    r11 = v4459;

    // 0x1426a03b5: shr r11, 0x20
    r11 = t11;

    // 0x1426a03b9: shr r11, cl
    r11 = t12;

    // 0x1426a03c6: mov r10, rax
    r10 = v4381;

    // 0x1426a03c9: xor r10, r9
    r10 = t13;

    // 0x1426a03cc: imul r10, r9
    r10 = t14;

    // 0x1426a03d0: mov rcx, r10
    rcx = v4499;

    // 0x1426a03d3: shr rcx, 0x3c
    rcx = t15;

    // 0x1426a03d7: mov rbx, r10
    rbx = v4499;

    // 0x1426a03da: shr rbx, 0x20
    rbx = t16;

    // 0x1426a03de: shr rbx, cl
    rbx = t17;

    // 0x1426a03e1: xor r11, r8
    r11 = t18;

    // 0x1426a03e4: imul r11, rsi
    r11 = t19;

    // 0x1426a03e8: xor rbx, r10
    rbx = t20;

    // 0x1426a03eb: imul rbx, r9
    rbx = t21;

    // 0x1426a03ef: xor r11, rdi
    r11 = t22;

    // 0x1426a0403: add rsi, r11
    rsi = t23;

    // 0x1426a0406: xor rbx, rdi
    rbx = t24;

    // 0x1426a0415: xor r9, rbx
    r9 = t25;

    // 0x1426a0418: setne cl
    rcx = t26;

    // 0x1426a0429: mov rbx, rax
    rbx = v4381;

    // 0x1426a042c: xor rbx, r10
    rbx = t27;

    // 0x1426a042f: imul rbx, r10
    rbx = t28;

    // 0x1426a0433: mov rcx, rbx
    rcx = v4625;

    // 0x1426a0436: shr rcx, 0x3c
    rcx = t29;

    // 0x1426a043a: mov r14, rbx
    r14 = v4625;

    // 0x1426a043d: shr r14, 0x20
    r14 = t30;

    // 0x1426a0441: shr r14, cl
    r14 = t31;

    // 0x1426a0444: mov rcx, r15
    rcx = v4379;

    // 0x1426a0447: mov r8, qword ptr [r15]
    r8 = v2710;

    // 0x1426a044e: mov r8, qword ptr [r15 + 8]
    r8 = v2048;

    // 0x1426a0456: mov r15, qword ptr [r15 + 0x30]
    r15 = v2050;

    // 0x1426a0465: mov r8, qword ptr [rcx + 0x50]
    r8 = v2054;

    // 0x1426a046d: mov r8, qword ptr [rcx + 0xc0]
    r8 = v2390;

    // 0x1426a047b: mov r8, qword ptr [rcx + 0xf8]
    r8 = v2053;

    // 0x1426a0489: mov r8, qword ptr [rcx + 0x100]
    r8 = v2055;

    // 0x1426a0497: mov r8, qword ptr [rcx + 0x158]
    r8 = v2059;

    // 0x1426a049e: mov r11, qword ptr [rcx + 0x170]
    r11 = v2049;

    // 0x1426a04b6: mov r11, qword ptr [rbp - 0x10]
    r11 = v3066;

    // 0x1426a04be: xor r14, rbx
    r14 = t32;

    // 0x1426a04c1: imul r14, r10
    r14 = t33;

    // 0x1426a04c5: xor r14, rdi
    r14 = t34;

    // 0x1426a04d4: xor rcx, r14
    rcx = t35;

    // 0x1426a04d7: setne dl
    rdx = t36;

    // 0x1426a04e0: or rcx, r9
    rcx = t37;

    // 0x1426a04e3: sete dl
    rdx = t38;

    // 0x1426a04f0: mov r10, rax
    r10 = v4381;

    // 0x1426a04f3: xor r10, r9
    r10 = t39;

    // 0x1426a04f6: imul r10, r9
    r10 = t40;

    // 0x1426a04fa: mov rcx, r10
    rcx = v4853;

    // 0x1426a04fd: shr rcx, 0x3c
    rcx = t41;

    // 0x1426a0501: mov rbx, r10
    rbx = v4853;

    // 0x1426a0504: shr rbx, 0x20
    rbx = t42;

    // 0x1426a0508: shr rbx, cl
    rbx = t43;

    // 0x1426a050b: xor rbx, r10
    rbx = t44;

    // 0x1426a050e: imul rbx, r9
    rbx = t45;

    // 0x1426a0512: xor rbx, rdi
    rbx = t46;

    // 0x1426a0527: setne r9b
    r9 = t47;

    // 0x1426a052f: sete dil
    rdi = t48;

    // 0x1426a0533: mov r11, rdi
    r11 = v4937;

    // 0x1426a0540: mov r10, rax
    r10 = v4381;

    // 0x1426a0543: xor r10, rdi
    r10 = t49;

    // 0x1426a0546: imul r10, rdi
    r10 = t50;

    // 0x1426a054a: mov rcx, r10
    rcx = v4952;

    // 0x1426a054d: shr rcx, 0x3c
    rcx = t51;

    // 0x1426a0551: mov r9, r10
    r9 = v4952;

    // 0x1426a0554: shr r9, 0x20
    r9 = t52;

    // 0x1426a0558: shr r9, cl
    r9 = t53;

    // 0x1426a055b: and r11d, edx
    r11 = t54;

    // 0x1426a0562: xor r9, r10
    r9 = t55;

    // 0x1426a0565: imul r9, rdi
    r9 = t56;

    // 0x1426a0573: mov r10, rax
    r10 = v4381;

    // 0x1426a0576: xor r10, rdi
    r10 = t57;

    // 0x1426a0579: imul r10, rdi
    r10 = t58;

    // 0x1426a057d: mov rcx, r10
    rcx = v5022;

    // 0x1426a0580: shr rcx, 0x3c
    rcx = t59;

    // 0x1426a0584: mov rdx, r10
    rdx = v5022;

    // 0x1426a0587: shr rdx, 0x20
    rdx = t60;

    // 0x1426a058b: shr rdx, cl
    rdx = t61;

    // 0x1426a058e: xor rdx, r10
    rdx = t62;

    // 0x1426a0591: imul rdx, rdi
    rdx = t63;

    // 0x1426a0595: xor r9, rdx
    r9 = t64;

    // 0x1426a05a2: xor rdi, r9
    rdi = t65;

    // 0x1426a05af: mov rbx, rax
    rbx = v4381;

    // 0x1426a05b2: xor rbx, r10
    rbx = t66;

    // 0x1426a05b5: imul rbx, r10
    rbx = t67;

    // 0x1426a05b9: mov rcx, rbx
    rcx = v5089;

    // 0x1426a05bc: shr rcx, 0x3c
    rcx = t68;

    // 0x1426a05c0: mov r9, rbx
    r9 = v5089;

    // 0x1426a05c3: shr r9, 0x20
    r9 = t69;

    // 0x1426a05c7: shr r9, cl
    r9 = t70;

    // 0x1426a05ca: xor r9, rbx
    r9 = t71;

    // 0x1426a05cd: imul r9, r10
    r9 = t72;

    // 0x1426a05d1: xor r9, rdx
    r9 = t73;

    // 0x1426a05de: mov rbx, rax
    rbx = v4381;

    // 0x1426a05e1: xor rbx, r10
    rbx = t74;

    // 0x1426a05e4: imul rbx, r10
    rbx = t75;

    // 0x1426a05e8: mov rcx, rbx
    rcx = v5147;

    // 0x1426a05eb: shr rcx, 0x3c
    rcx = t76;

    // 0x1426a05ef: mov r14, rbx
    r14 = v5147;

    // 0x1426a05f2: shr r14, 0x20
    r14 = t77;

    // 0x1426a05f6: shr r14, cl
    r14 = t78;

    // 0x1426a0603: xor rcx, r9
    rcx = t79;

    // 0x1426a0606: or rcx, rdi
    rcx = t80;

    // 0x1426a0609: xor r14, rbx
    r14 = t81;

    // 0x1426a060c: imul r14, r10
    r14 = t82;

    // 0x1426a0610: xor r14, rdx
    r14 = t83;

    // 0x1426a061d: xor r9, r14
    r9 = t84;

    // 0x1426a0620: imul rsi, r11
    rsi = t85;

    // 0x1426a0624: mov r11, qword ptr [rbp - 0x60]
    r11 = v2794;

    // 0x1426a062b: mov r10, r12
    r10 = v4165;

    // 0x1426a063f: sub rdi, rsi
    rdi = t86;

    // 0x1426a0642: imul rdi, rbx
    rdi = v5249;

    // 0x1426a0646: or r9, rcx
    r9 = t87;

    // 0x1426a064e: sete cl
    rcx = t88;

    // 0x1426a0651: and ecx, r10d
    rcx = t89;

    // 0x1426a0654: mov rbx, rcx
    rbx = v5273;

    // 0x1426a0668: xor rax, r9
    rax = t90;

    // 0x1426a066b: imul rax, r9
    rax = t91;

    // 0x1426a066f: mov rcx, rax
    rcx = v5302;

    // 0x1426a0672: shr rcx, 0x3c
    rcx = t92;

    // 0x1426a0676: mov r10, rax
    r10 = v5302;

    // 0x1426a0679: shr r10, 0x20
    r10 = t93;

    // 0x1426a067d: shr r10, cl
    r10 = t94;

    // 0x1426a0680: xor r10, rax
    r10 = t95;

    // 0x1426a0683: imul r10, r9
    r10 = t96;

    // 0x1426a0687: xor r10, rdx
    r10 = t97;

    // 0x1426a068a: add rdi, rsi
    rdi = t98;

    // 0x1426a068d: sub r10, rdi
    r10 = t99;

    // 0x1426a069a: add rax, r10
    rax = t100;

    // 0x1426a069d: imul rax, rbx
    rax = t101;

    // 0x1426a06ab: mov rsi, r15
    rsi = v4682;

    // 0x1426a06ae: xor rsi, rdx
    rsi = t102;

    // 0x1426a06b1: imul rsi, rdx
    rsi = t103;

    // 0x1426a06b5: mov rcx, rsi
    rcx = v5390;

    // 0x1426a06b8: shr rcx, 0x3c
    rcx = t104;

    // 0x1426a06bc: mov r9, rsi
    r9 = v5390;

    // 0x1426a06bf: shr r9, 0x20
    r9 = t105;

    // 0x1426a06c3: shr r9, cl
    r9 = t106;

    // 0x1426a06c6: add rax, rdi
    rax = t107;

    // 0x1426a06c9: xor r9, rsi
    r9 = t108;

    // 0x1426a06cc: imul r9, rdx
    r9 = t109;

    // 0x1426a06da: mov rdi, r15
    rdi = v4682;

    // 0x1426a06dd: xor rdi, rsi
    rdi = t110;

    // 0x1426a06e0: imul rdi, rsi
    rdi = t111;

    // 0x1426a06e4: mov rcx, rdi
    rcx = v5449;

    // 0x1426a06e7: shr rcx, 0x3c
    rcx = t112;

    // 0x1426a06eb: mov rdx, rdi
    rdx = v5449;

    // 0x1426a06ee: shr rdx, 0x20
    rdx = t113;

    // 0x1426a06f2: shr rdx, cl
    rdx = t114;

    // 0x1426a06f5: xor rdx, rdi
    rdx = t115;

    // 0x1426a06f8: imul rdx, rsi
    rdx = t116;

    // 0x1426a06fc: xor r9, rdx
    r9 = t117;

    // 0x1426a0709: xor rsi, r9
    rsi = t118;

    // 0x1426a0716: mov r10, r15
    r10 = v4682;

    // 0x1426a0719: xor r10, r9
    r10 = t119;

    // 0x1426a071c: imul r10, r9
    r10 = t120;

    // 0x1426a0720: mov rcx, r10
    rcx = v5516;

    // 0x1426a0723: shr rcx, 0x3c
    rcx = t121;

    // 0x1426a0727: mov rdi, r10
    rdi = v5516;

    // 0x1426a072a: shr rdi, 0x20
    rdi = t122;

    // 0x1426a072e: shr rdi, cl
    rdi = t123;

    // 0x1426a0731: xor rdi, r10
    rdi = t124;

    // 0x1426a0734: imul rdi, r9
    rdi = t125;

    // 0x1426a0738: xor rdi, rdx
    rdi = t126;

    // 0x1426a0745: mov r10, r15
    r10 = v4682;

    // 0x1426a074f: xor r10, r9
    r10 = t127;

    // 0x1426a0752: imul r10, r9
    r10 = t128;

    // 0x1426a0756: mov rcx, r10
    rcx = v5585;

    // 0x1426a0759: shr rcx, 0x3c
    rcx = t129;

    // 0x1426a075d: mov rbx, r10
    rbx = v5585;

    // 0x1426a0760: shr rbx, 0x20
    rbx = t130;

    // 0x1426a0764: shr rbx, cl
    rbx = t131;

    // 0x1426a0771: xor rcx, rdi
    rcx = t132;

    // 0x1426a0774: or rcx, rsi
    rcx = t133;

    // 0x1426a0777: xor rbx, r10
    rbx = t134;

    // 0x1426a077a: imul rbx, r9
    rbx = t135;

    // 0x1426a077e: xor rbx, rdx
    rbx = t136;

    // 0x1426a078b: xor rsi, rbx
    rsi = t137;

    // 0x1426a078e: mov r9, qword ptr [rbp - 0x28]
    r9 = v2926;

    // 0x1426a07a2: sub r10, rax
    r10 = t138;

    // 0x1426a07ac: imul r10, rdi
    r10 = v5670;

    // 0x1426a07b2: or rsi, rcx
    rsi = t139;

    // 0x1426a07b5: sete dil
    rdi = t140;

    // 0x1426a07b9: mov rbx, rdi
    rbx = v5709;

    // 0x1426a07c6: mov rdi, r15
    rdi = v4682;

    // 0x1426a07c9: xor rdi, rsi
    rdi = t141;

    // 0x1426a07cc: imul rdi, rsi
    rdi = t142;

    // 0x1426a07d0: mov rcx, rdi
    rcx = v5724;

    // 0x1426a07d3: shr rcx, 0x3c
    rcx = t143;

    // 0x1426a07d7: mov r14, rdi
    r14 = v5724;

    // 0x1426a07da: shr r14, 0x20
    r14 = t144;

    // 0x1426a07de: shr r14, cl
    r14 = t145;

    // 0x1426a07e1: and ebx, r9d
    rbx = t146;

    // 0x1426a07e4: mov r15, rbx
    r15 = v5754;

    // 0x1426a07eb: xor r14, rdi
    r14 = t147;

    // 0x1426a07ee: imul r14, rsi
    r14 = t148;

    // 0x1426a07f2: xor r14, rdx
    r14 = t149;

    // 0x1426a07fc: mov rdx, r14
    rdx = v5785;

    // 0x1426a07ff: sub rdx, rax
    rdx = t150;

    // 0x1426a0802: sub rdx, r10
    rdx = t151;

    // 0x1426a080f: mov rbx, r8
    rbx = v4749;

    // 0x1426a0812: xor rbx, r9
    rbx = t152;

    // 0x1426a0815: imul rbx, r9
    rbx = t153;

    // 0x1426a0819: mov rcx, rbx
    rcx = v5832;

    // 0x1426a081c: shr rcx, 0x3c
    rcx = t154;

    // 0x1426a0820: mov rdi, rbx
    rdi = v5832;

    // 0x1426a0823: shr rdi, 0x20
    rdi = t155;

    // 0x1426a0827: shr rdi, cl
    rdi = t156;

    // 0x1426a0834: add rsi, rdx
    rsi = t157;

    // 0x1426a0837: xor rdi, rbx
    rdi = t158;

    // 0x1426a083a: imul rdi, r9
    rdi = t159;

    // 0x1426a0848: mov rbx, r8
    rbx = v4749;

    // 0x1426a084b: xor rbx, r9
    rbx = t160;

    // 0x1426a084e: imul rbx, r9
    rbx = t161;

    // 0x1426a0852: mov rcx, rbx
    rcx = v5893;

    // 0x1426a0855: shr rcx, 0x3c
    rcx = t162;

    // 0x1426a0859: mov rdx, rbx
    rdx = v5893;

    // 0x1426a085c: shr rdx, 0x20
    rdx = t163;

    // 0x1426a0860: shr rdx, cl
    rdx = t164;

    // 0x1426a0863: xor rdx, rbx
    rdx = t165;

    // 0x1426a0866: imul rdx, r9
    rdx = t166;

    // 0x1426a086a: xor rdi, rdx
    rdi = t167;

    // 0x1426a0877: xor r9, rdi
    r9 = t168;

    // 0x1426a0884: mov rbx, r8
    rbx = v4749;

    // 0x1426a0887: xor rbx, rdi
    rbx = t169;

    // 0x1426a088a: imul rbx, rdi
    rbx = t170;

    // 0x1426a088e: mov rcx, rbx
    rcx = v5960;

    // 0x1426a0891: shr rcx, 0x3c
    rcx = t171;

    // 0x1426a0895: mov r14, rbx
    r14 = v5960;

    // 0x1426a0898: shr r14, 0x20
    r14 = t172;

    // 0x1426a089c: shr r14, cl
    r14 = t173;

    // 0x1426a089f: xor r14, rbx
    r14 = t174;

    // 0x1426a08a2: imul r14, rdi
    r14 = t175;

    // 0x1426a08a6: xor r14, rdx
    r14 = t176;

    // 0x1426a08b3: xor rcx, r14
    rcx = t177;

    // 0x1426a08b6: imul rsi, r15
    rsi = t178;

    // 0x1426a08c0: lea rdi, [r10 + rsi]
    rdi = t179;

    // 0x1426a08c4: add rdi, rax
    rdi = t180;

    // 0x1426a08d1: sub r14, rdi
    r14 = t181;

    // 0x1426a08db: imul r14, rbx
    r14 = v6041;

    // 0x1426a08df: or rcx, r9
    rcx = t182;

    // 0x1426a08e2: sete r9b
    r9 = t183;

    // 0x1426a08f0: mov r15, r8
    r15 = v4749;

    // 0x1426a08f3: xor r15, rbx
    r15 = t184;

    // 0x1426a08f6: imul r15, rbx
    r15 = t185;

    // 0x1426a08fa: mov rcx, r15
    rcx = v6086;

    // 0x1426a08fd: shr rcx, 0x3c
    rcx = t186;

    // 0x1426a0901: mov r12, r15
    r12 = v6086;

    // 0x1426a0904: shr r12, 0x20
    r12 = t187;

    // 0x1426a0908: shr r12, cl
    r12 = t188;

    // 0x1426a090b: and r9b, r13b
    r9 = t189;

    // 0x1426a090e: xor r12, r15
    r12 = t190;

    // 0x1426a0911: imul r12, rbx
    r12 = t191;

    // 0x1426a0915: xor r12, rdx
    r12 = t192;

    // 0x1426a0927: sete bl
    rbx = t193;

    // 0x1426a0934: xor r8, r15
    r8 = t194;

    // 0x1426a0937: imul r8, r15
    r8 = t195;

    // 0x1426a093b: mov rcx, r8
    rcx = v6168;

    // 0x1426a093e: shr rcx, 0x3c
    rcx = t196;

    // 0x1426a0942: mov r12, r8
    r12 = v6168;

    // 0x1426a0945: shr r12, 0x20
    r12 = t197;

    // 0x1426a0949: shr r12, cl
    r12 = t198;

    // 0x1426a094c: movzx ecx, r9b
    rcx = t199;

    // 0x1426a0950: and ebx, ecx
    rbx = t200;

    // 0x1426a0952: xor r12, r8
    r12 = t201;

    // 0x1426a0955: imul r12, r15
    r12 = t202;

    // 0x1426a0959: xor r12, rdx
    r12 = t203;

    // 0x1426a095c: sub r12, rax
    r12 = t204;

    // 0x1426a095f: sub r12, r10
    r12 = t205;

    // 0x1426a0962: sub r12, rsi
    r12 = t206;

    // 0x1426a0965: sub r12, r14
    r12 = t207;

    // 0x1426a0972: add rax, r12
    rax = t208;

    // 0x1426a0975: add rdi, qword ptr [rbp - 0x38]
    rdi = t209;

    // 0x1426a0979: add rdi, r14
    rdi = t210;

    // 0x1426a0986: add rcx, rdi
    rcx = t211;

    // 0x1426a0989: imul rax, rbx
    rax = t212;

    // 0x1426a098d: add rcx, rax
    rcx = t213;

    // 0x1426a099e: imul r8, qword ptr [rbp - 0x30]
    r8 = t214;

    // 0x1426a09a3: mov rax, qword ptr [rbp - 0x40]
    rax = v4697;

    // 0x1426a09a7: sub r8, rax
    r8 = t215;

    // 0x1426a09aa: mov rdi, qword ptr [rbp - 0x20]
    rdi = v4982;

    // 0x1426a09ae: imul r8, rdi
    r8 = t216;

    // 0x1426a09b2: add r8, rax
    r8 = t217;

    // 0x1426a09b5: mov rax, qword ptr [rbp - 0x48]
    rax = v4924;

    // 0x1426a09b9: or rax, qword ptr [rbp - 0x50]
    rax = t218;

    // 0x1426a09bd: mov r10, qword ptr [rbp - 0x58]
    r10 = v4601;

    // 0x1426a09c1: or r10, rax
    r10 = t219;

    // 0x1426a09ce: mov rax, r11
    rax = v5223;

    // 0x1426a0a20: mov r11, qword ptr [rbp - 0x68]
    r11 = v2822;

    // 0x1426a0a24: or r11, rax
    r11 = v6461;

    // 0x1426a0a27: mov r9, qword ptr [rbp - 0x18]
    r9 = v5754;

    // 0x1426a0a2b: mov r14, r9
    r14 = v6477;

    // 0x1426a0a2e: mov rsi, qword ptr [rbp - 0x98]
    rsi = v5273;

    // 0x1426a0a35: or r14, rsi
    r14 = t220;

    // 0x1426a0a42: imul rcx, rdi
    rcx = t221;

    // 0x1426a0a50: add rdi, rcx
    rdi = t222;

    // 0x1426a0a53: mov rax, qword ptr [rbp - 8]
    rax = v5229;

    // 0x1426a0a57: imul rdi, rax
    rdi = v6498;

    // 0x1426a0a5f: sub rcx, rdi
    rcx = t223;

    // 0x1426a0a6c: add rdi, rcx
    rdi = t224;

    // 0x1426a0a6f: imul rdi, rsi
    rdi = t225;

    // 0x1426a0a73: mov r15, rdi
    r15 = v6541;

    // 0x1426a0a7a: or r10, rax
    r10 = t226;

    // 0x1426a0a7d: mov rax, qword ptr [rbp - 0x10]
    rax = v5678;

    // 0x1426a0a81: or r10, rax
    r10 = t227;

    // 0x1426a0a84: or r10, r14
    r10 = t228;

    // 0x1426a0a87: mov rdi, qword ptr [rbp - 0x80]
    rdi = v6049;

    // 0x1426a0a8b: mov rsi, rdi
    rsi = v6581;

    // 0x1426a0a91: or r11, rsi
    r11 = v6585;

    // 0x1426a0a94: or r11, rbx
    r11 = t229;

    // 0x1426a0a97: or r11, r14
    r11 = t230;

    // 0x1426a0a9a: or rsi, rbx
    rsi = t231;

    // 0x1426a0a9d: or rsi, r14
    rsi = t232;

    // 0x1426a0aa0: or r14, rax
    r14 = t233;

    // 0x1426a0aa3: or rax, r9
    rax = t234;

    // 0x1426a0aaa: sub rcx, r15
    rcx = t235;

    // 0x1426a0ab7: add r13, rcx
    r13 = t236;

    // 0x1426a0aba: imul r13, rax
    r13 = t237;

    // 0x1426a0abe: sub rcx, r13
    rcx = t238;

    // 0x1426a0acb: add r15, rcx
    r15 = t239;

    // 0x1426a0ace: imul r15, rdi
    r15 = v6684;

    // 0x1426a0ad2: sub rcx, r15
    rcx = t240;

    // 0x1426a0ad5: imul rcx, rbx
    rcx = t241;

    // 0x1426a0ad9: or rbx, rdi
    rbx = t242;

    // 0x1426a0adc: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4736;

    // 0x1426a0ae3: sub rdx, r8
    rdx = t243;

    // 0x1426a0ae6: mov r9, qword ptr [rbp - 8]
    r9 = v5229;

    // 0x1426a0aea: imul rdx, r9
    rdx = v6717;

    // 0x1426a0aee: mov rax, qword ptr [rbp - 0x30]
    rax = v4669;

    // 0x1426a0af2: sub rax, r8
    rax = t244;

    // 0x1426a0af5: sub r12, r8
    r12 = t245;

    // 0x1426a0af8: add r8, rdx
    r8 = t246;

    // 0x1426a0afb: sub rax, rdx
    rax = t247;

    // 0x1426a0afe: sub r12, rdx
    r12 = t248;

    // 0x1426a0b01: imul rax, r14
    rax = t249;

    // 0x1426a0b05: add r8, rax
    r8 = t250;

    // 0x1426a0b08: sub r12, rax
    r12 = t251;

    // 0x1426a0b15: add rax, r12
    rax = t252;

    // 0x1426a0b18: imul rax, rbx
    rax = t253;

    // 0x1426a0b1c: add rax, r8
    rax = t254;

    // 0x1426a0b1f: mov r12, qword ptr [rbp - 0x78]
    r12 = v2673;

    // 0x1426a0b23: mov rdx, qword ptr [rbp - 0x28]
    rdx = v6299;

    // 0x1426a0b30: or r10, rbx
    r10 = t255;

    // 0x1426a0b3d: imul rax, r10
    rax = t256;

    // 0x1426a0b4b: add r8, rax
    r8 = t257;

    // 0x1426a0b4e: imul r8, qword ptr [rbp - 0x90]
    r8 = t258;

    // 0x1426a0b5b: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v4684;

    // 0x1426a0b62: mov rdi, qword ptr [rbp - 0x58]
    rdi = v6379;

    // 0x1426a0b83: imul rax, r11
    rax = t259;

    // 0x1426a0b87: add r8, rax
    r8 = t260;

    // 0x1426a0b99: mov r8, qword ptr [rbp - 0x70]
    r8 = v2865;

    // 0x1426a0ba1: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3868;

    // 0x1426a0bab: mov rdi, qword ptr [rbp - 0x20]
    rdi = v4982;

    // 0x1426a0baf: imul rax, rdi
    rax = t261;

    // 0x1426a0bb3: mov r10, qword ptr [rbp - 0xe8]
    r10 = v4144;

    // 0x1426a0bba: sub r10, rax
    r10 = t262;

    // 0x1426a0bbd: imul r10, r9
    r10 = v6960;

    // 0x1426a0bc1: add r10, rax
    r10 = t263;

    // 0x1426a0bc4: sub r8, r10
    r8 = t264;

    // 0x1426a0bc7: sub r8, rdx
    r8 = t265;

    // 0x1426a0bca: imul r8, r14
    r8 = t266;

    // 0x1426a0bce: lea rax, [r10 + rdx]
    rax = t267;

    // 0x1426a0bd2: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v4350;

    // 0x1426a0bd9: sub rdx, r10
    rdx = t268;

    // 0x1426a0bdc: add rax, r8
    rax = t269;

    // 0x1426a0bdf: sub rdx, r8
    rdx = t270;

    // 0x1426a0be2: imul rdx, rbx
    rdx = t271;

    // 0x1426a0be6: add rdx, rax
    rdx = t272;

    // 0x1426a0bf1: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v4723;

    // 0x1426a0bf8: mov r8, qword ptr [rbp - 0x50]
    r8 = v6399;

    // 0x1426a0bfc: sub rdx, r8
    rdx = t273;

    // 0x1426a0c09: add rax, rdx
    rax = t274;

    // 0x1426a0c0c: imul rax, r11
    rax = t275;

    // 0x1426a0c1d: add rdx, rax
    rdx = t276;

    // 0x1426a0c32: imul rdx, rdi
    rdx = t277;

    // 0x1426a0c36: mov rax, rdi
    rax = v6952;

    // 0x1426a0c39: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v4751;

    // 0x1426a0c40: imul rax, rdi
    rax = t278;

    // 0x1426a0c4e: imul r8, rax
    r8 = t279;

    // 0x1426a0c5c: imul r10, rax
    r10 = t280;

    // 0x1426a0c60: add r8, rdi
    r8 = t281;

    // 0x1426a0c63: mov r9, qword ptr [rbp - 0x48]
    r9 = v6419;

    // 0x1426a0c67: sub r9, rdi
    r9 = t282;

    // 0x1426a0c74: add rax, r9
    rax = t283;

    // 0x1426a0c77: add rax, r10
    rax = t284;

    // 0x1426a0c7a: imul rax, qword ptr [rbp - 8]
    rax = v7160;

    // 0x1426a0c7f: add r8, rax
    r8 = t285;

    // 0x1426a0c82: sub r10, rax
    r10 = t286;

    // 0x1426a0c85: imul r10, rsi
    r10 = t287;

    // 0x1426a0c89: add r10, r8
    r10 = t288;

    // 0x1426a0c94: mov rax, qword ptr [rbp - 0xd0]
    rax = v4550;

    // 0x1426a0c9b: mov r8, qword ptr [rbp - 0x38]
    r8 = v4656;

    // 0x1426a0c9f: add rax, r8
    rax = t289;

    // 0x1426a0ca2: mov rsi, qword ptr [rbp - 0x40]
    rsi = v6439;

    // 0x1426a0ca6: sub rsi, rax
    rsi = t290;

    // 0x1426a0ca9: mov rdi, rax
    rdi = v7215;

    // 0x1426a0cb6: add rax, rsi
    rax = t291;

    // 0x1426a0cb9: imul rax, qword ptr [rbp - 0x10]
    rax = t292;

    // 0x1426a0cc8: add rsi, rdi
    rsi = t293;

    // 0x1426a0ccb: add rsi, rax
    rsi = t294;

    // 0x1426a0ce0: add rax, qword ptr [rbp - 0xa0]
    rax = t295;

    // 0x1426a0ce7: imul rax, qword ptr [rbp - 0x18]
    rax = t296;

    // 0x1426a0cec: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v4710;

    // 0x1426a0d03: add rsi, rax
    rsi = t297;

    // 0x1426a0d0e: add rdx, rdi
    rdx = t298;

    // 0x1426a0d11: add rdx, qword ptr [rbp - 0x68]
    rdx = t299;

    // 0x1426a0d15: add rdx, qword ptr [rbp - 0x60]
    rdx = t300;

    // 0x1426a0d19: add rdx, r13
    rdx = t301;

    // 0x1426a0d1c: add rdx, r15
    rdx = t302;

    // 0x1426a0d1f: add rdx, rcx
    rdx = t303;

    // 0x1426a0d2c: add rax, rdx
    rax = t304;

    // 0x1426a0d2f: add rax, qword ptr [rbp - 0x28]
    rax = t305;

    // 0x1426a0d3a: pop rbp
    rbp = v2057;

    // 0x1403e341c: mov rsp, r12
    rsp = v6815;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6807;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6864;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6915;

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
    rax = v7032;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7087;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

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
    rdx = v7192;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403e342c: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t306;
    *(uint8_t*)0x7fff001fee4e = t307;
    *(uint8_t*)0x7fff001fee4d = t308;
    *(uint8_t*)0x7fff001fee4c = t309;
    *(uint8_t*)0x7fff001fee4b = t310;
    *(uint8_t*)0x7fff001fee4a = t311;
    *(uint8_t*)0x7fff001fee49 = t312;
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
    *(uint8_t*)0x7fff001fee77 = t313;
    *(uint8_t*)0x7fff001fee76 = t314;
    *(uint8_t*)0x7fff001fee75 = t315;
    *(uint8_t*)0x7fff001fee74 = t316;
    *(uint8_t*)0x7fff001fee73 = t317;
    *(uint8_t*)0x7fff001fee72 = t318;
    *(uint8_t*)0x7fff001fee71 = t319;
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
    *(uint8_t*)0x7fff001fee97 = t320;
    *(uint8_t*)0x7fff001fee96 = t321;
    *(uint8_t*)0x7fff001fee95 = t322;
    *(uint8_t*)0x7fff001fee94 = t323;
    *(uint8_t*)0x7fff001fee93 = t324;
    *(uint8_t*)0x7fff001fee92 = t325;
    *(uint8_t*)0x7fff001fee91 = t326;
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
    *(uint8_t*)0x7fff001feecf = t327;
    *(uint8_t*)0x7fff001feece = t328;
    *(uint8_t*)0x7fff001feecd = t329;
    *(uint8_t*)0x7fff001feecc = t330;
    *(uint8_t*)0x7fff001feecb = t331;
    *(uint8_t*)0x7fff001feeca = t332;
    *(uint8_t*)0x7fff001feec9 = t333;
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
    *(uint8_t*)0x7fff001fee27 = t334;
    *(uint8_t*)0x7fff001fee26 = t335;
    *(uint8_t*)0x7fff001fee25 = t336;
    *(uint8_t*)0x7fff001fee24 = t337;
    *(uint8_t*)0x7fff001fee23 = t338;
    *(uint8_t*)0x7fff001fee22 = t339;
    *(uint8_t*)0x7fff001fee21 = t340;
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
    *(uint8_t*)0x7fff001fef2f = t341;
    *(uint8_t*)0x7fff001fef2e = t342;
    *(uint8_t*)0x7fff001fef2d = t343;
    *(uint8_t*)0x7fff001fef2c = t344;
    *(uint8_t*)0x7fff001fef2b = t345;
    *(uint8_t*)0x7fff001fef2a = t346;
    *(uint8_t*)0x7fff001fef29 = t347;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t348;
    *(uint8_t*)0x7fff001fef3e = t349;
    *(uint8_t*)0x7fff001fef3d = t350;
    *(uint8_t*)0x7fff001fef3c = t351;
    *(uint8_t*)0x7fff001fef3b = t352;
    *(uint8_t*)0x7fff001fef3a = t353;
    *(uint8_t*)0x7fff001fef39 = t354;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t355;
    *(uint8_t*)0x7fff001fef46 = t356;
    *(uint8_t*)0x7fff001fef45 = t357;
    *(uint8_t*)0x7fff001fef44 = t358;
    *(uint8_t*)0x7fff001fef43 = t359;
    *(uint8_t*)0x7fff001fef42 = t360;
    *(uint8_t*)0x7fff001fef41 = t361;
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
    *(uint8_t*)0x7fff001fef67 = t362;
    *(uint8_t*)0x7fff001fef66 = t363;
    *(uint8_t*)0x7fff001fef65 = t364;
    *(uint8_t*)0x7fff001fef64 = t365;
    *(uint8_t*)0x7fff001fef63 = t366;
    *(uint8_t*)0x7fff001fef62 = t367;
    *(uint8_t*)0x7fff001fef61 = t368;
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
    *(uint8_t*)0x7fff001fef97 = t369;
    *(uint8_t*)0x7fff001fef96 = t370;
    *(uint8_t*)0x7fff001fef95 = t371;
    *(uint8_t*)0x7fff001fef94 = t372;
    *(uint8_t*)0x7fff001fef93 = t373;
    *(uint8_t*)0x7fff001fef92 = t374;
    *(uint8_t*)0x7fff001fef91 = t375;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t376;
    *(uint8_t*)0x7fff001fef9e = t377;
    *(uint8_t*)0x7fff001fef9d = t378;
    *(uint8_t*)0x7fff001fef9c = t379;
    *(uint8_t*)0x7fff001fef9b = t380;
    *(uint8_t*)0x7fff001fef9a = t381;
    *(uint8_t*)0x7fff001fef99 = t382;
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
    *(uint8_t*)0x7fff001fefb7 = t383;
    *(uint8_t*)0x7fff001fefb6 = t384;
    *(uint8_t*)0x7fff001fefb5 = t385;
    *(uint8_t*)0x7fff001fefb4 = t386;
    *(uint8_t*)0x7fff001fefb3 = t387;
    *(uint8_t*)0x7fff001fefb2 = t388;
    *(uint8_t*)0x7fff001fefb1 = t389;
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

    // 0x1404215a6: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141ed3a85: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141ed3a96: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14269fed5: push rbp
    *(uint8_t*)0x7fff001fee37 = t362;
    *(uint8_t*)0x7fff001fee36 = t363;
    *(uint8_t*)0x7fff001fee35 = t364;
    *(uint8_t*)0x7fff001fee34 = t365;
    *(uint8_t*)0x7fff001fee33 = t366;
    *(uint8_t*)0x7fff001fee32 = t367;
    *(uint8_t*)0x7fff001fee31 = t368;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14269ff09: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0xa680cfffdb5e665d;

    // 0x14269ff10: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v2822;

    // 0x14269ff20: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0xa680cfffdb5e665e;

    // 0x14269ff27: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2852;

    // 0x14269ff60: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x735d0d696e31b344;

    // 0x14269ff63: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v2794;

    // 0x14269ff6b: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v2926;

    // 0x14269ff9c: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x41fd51d39bbcfe30;

    // 0x14269ffa6: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v2996;

    // 0x14269ffda: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v3066;

    // 0x14269ffe3: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x14269ffe7: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v2865;

    // 0x14269fff8: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3118;

    // 0x1426a0072: cmp r10d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426a007a: cmp edi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426a0084: mov dword ptr [rbp - 8], esi
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x1426a008c: mov dword ptr [rbp - 0x30], edx
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x1426a00ad: mov dword ptr [rbp - 0x20], r10d
    *(uint32_t*)0x7fff001fee10 = 0x121210;

    // 0x1426a00b3: test ebx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426a00ca: cmp esi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426a010f: cmp qword ptr [rbp - 0x38], r11
    *(bytes<0>*)<sym> = v3118;

    // 0x1426a0117: cmp rax, r11
    *(bytes<0>*)<sym> = v3198;

    // 0x1426a0150: cmp dword ptr [rbp - 0x20], esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426a018f: test r15d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426a019c: cmp esi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426a01b7: cmp r8d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426a026f: cmp rsi, rcx
    *(bytes<0>*)<sym> = v4030;

    // 0x1426a0279: cmp rsi, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426a02b2: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = 0x7a;
    *(uint8_t*)0x7fff001fed4e = 0x44;
    *(uint8_t*)0x7fff001fed4d = 0xfe;
    *(uint8_t*)0x7fff001fed4c = 0x23;
    *(uint8_t*)0x7fff001fed4b = 0xaf;
    *(uint8_t*)0x7fff001fed4a = 0x82;
    *(uint8_t*)0x7fff001fed49 = 0x3;
    *(uint64_t*)0x7fff001fed48 = v4144;

    // 0x1426a031f: cmp r9, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426a0328: cmp r9, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426a033a: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0x4;
    *(uint8_t*)0x7fff001fed5e = 0x74;
    *(uint8_t*)0x7fff001fed5d = 0x9e;
    *(uint8_t*)0x7fff001fed5c = 0x42;
    *(uint8_t*)0x7fff001fed5b = 0x42;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0x59;
    *(uint64_t*)0x7fff001fed58 = v3868;

    // 0x1426a0344: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x3a;
    *(uint8_t*)0x7fff001fed56 = 0xba;
    *(uint8_t*)0x7fff001fed55 = 0xba;
    *(uint8_t*)0x7fff001fed54 = 0x20;
    *(uint8_t*)0x7fff001fed53 = 0xfd;
    *(uint8_t*)0x7fff001fed52 = 0xcc;
    *(uint8_t*)0x7fff001fed51 = 0xea;
    *(uint64_t*)0x7fff001fed50 = v4350;

    // 0x1426a03f2: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = t390;
    *(uint8_t*)0x7fff001fed66 = t391;
    *(uint8_t*)0x7fff001fed65 = t392;
    *(uint8_t*)0x7fff001fed64 = t393;
    *(uint8_t*)0x7fff001fed63 = t394;
    *(uint8_t*)0x7fff001fed62 = t395;
    *(uint8_t*)0x7fff001fed61 = t396;
    *(uint64_t*)0x7fff001fed60 = v4550;

    // 0x1426a041b: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v4601;

    // 0x1426a044a: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0xd8;
    *(uint8_t*)0x7fff001fedfe = 0x38;
    *(uint8_t*)0x7fff001fedfd = 0xce;
    *(uint8_t*)0x7fff001fedfc = 0xac;
    *(uint8_t*)0x7fff001fedfb = 0xf4;
    *(uint8_t*)0x7fff001fedfa = 0x22;
    *(uint8_t*)0x7fff001fedf9 = 0xba;
    *(uint64_t*)0x7fff001fedf8 = v4656;

    // 0x1426a0452: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t397;
    *(uint8_t*)0x7fff001fee06 = t398;
    *(uint8_t*)0x7fff001fee05 = t399;
    *(uint8_t*)0x7fff001fee04 = t400;
    *(uint8_t*)0x7fff001fee03 = t401;
    *(uint8_t*)0x7fff001fee02 = t402;
    *(uint8_t*)0x7fff001fee01 = t403;
    *(uint64_t*)0x7fff001fee00 = v4669;

    // 0x1426a045e: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x60;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x4;
    *(uint64_t*)0x7fff001fed80 = v4684;

    // 0x1426a0469: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t404;
    *(uint8_t*)0x7fff001fedf6 = t405;
    *(uint8_t*)0x7fff001fedf5 = t406;
    *(uint8_t*)0x7fff001fedf4 = t407;
    *(uint8_t*)0x7fff001fedf3 = t408;
    *(uint8_t*)0x7fff001fedf2 = t409;
    *(uint8_t*)0x7fff001fedf1 = t410;
    *(uint64_t*)0x7fff001fedf0 = v4697;

    // 0x1426a0474: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x3d;
    *(uint64_t*)0x7fff001fed68 = v4710;

    // 0x1426a0482: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = t411;
    *(uint8_t*)0x7fff001fed7e = t412;
    *(uint8_t*)0x7fff001fed7d = t413;
    *(uint8_t*)0x7fff001fed7c = t414;
    *(uint8_t*)0x7fff001fed7b = t415;
    *(uint8_t*)0x7fff001fed7a = t416;
    *(uint8_t*)0x7fff001fed79 = t417;
    *(uint64_t*)0x7fff001fed78 = v4723;

    // 0x1426a0490: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t418;
    *(uint8_t*)0x7fff001fed8e = t419;
    *(uint8_t*)0x7fff001fed8d = t420;
    *(uint8_t*)0x7fff001fed8c = t421;
    *(uint8_t*)0x7fff001fed8b = t422;
    *(uint8_t*)0x7fff001fed8a = t423;
    *(uint8_t*)0x7fff001fed89 = t424;
    *(uint64_t*)0x7fff001fed88 = v4736;

    // 0x1426a04a5: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = t425;
    *(uint8_t*)0x7fff001fed76 = t426;
    *(uint8_t*)0x7fff001fed75 = t427;
    *(uint8_t*)0x7fff001fed74 = t428;
    *(uint8_t*)0x7fff001fed73 = t429;
    *(uint8_t*)0x7fff001fed72 = t430;
    *(uint8_t*)0x7fff001fed71 = t431;
    *(uint64_t*)0x7fff001fed70 = v4751;

    // 0x1426a04ba: mov qword ptr [rcx + r11], rdx
    *(uint8_t*)0x7fff001ff00f = 0x3f;
    *(uint8_t*)0x7fff001ff00e = 0x2f;
    *(uint8_t*)0x7fff001ff00d = 0x58;
    *(uint8_t*)0x7fff001ff00c = 0x63;
    *(uint8_t*)0x7fff001ff00b = 0x3f;
    *(uint8_t*)0x7fff001ff00a = 0xec;
    *(uint8_t*)0x7fff001ff009 = 0x44;
    *(uint64_t*)0x7fff001ff008 = v4429;

    // 0x1426a04da: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v4813;

    // 0x1426a0524: cmp rbx, rcx
    *(bytes<0>*)<sym> = t432;

    // 0x1426a052b: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v4924;

    // 0x1426a055b: and r11d, edx
    *(bytes<0>*)<sym> = t433;

    // 0x1426a055e: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = t434;
    *(uint8_t*)0x7fff001fee16 = t435;
    *(uint8_t*)0x7fff001fee15 = t436;
    *(uint8_t*)0x7fff001fee14 = t437;
    *(uint8_t*)0x7fff001fee13 = t438;
    *(uint8_t*)0x7fff001fee12 = t439;
    *(uint8_t*)0x7fff001fee11 = t440;
    *(uint64_t*)0x7fff001fee10 = v4982;

    // 0x1426a0631: mov qword ptr [rbp - 8], rbx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5229;

    // 0x1426a0651: and ecx, r10d
    *(bytes<0>*)<sym> = t441;

    // 0x1426a0657: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t442;
    *(uint8_t*)0x7fff001fed9e = t443;
    *(uint8_t*)0x7fff001fed9d = t444;
    *(uint8_t*)0x7fff001fed9c = t445;
    *(uint8_t*)0x7fff001fed9b = t446;
    *(uint8_t*)0x7fff001fed9a = t447;
    *(uint8_t*)0x7fff001fed99 = t448;
    *(uint64_t*)0x7fff001fed98 = v5273;

    // 0x1426a0748: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = t449;
    *(uint8_t*)0x7fff001feda6 = t450;
    *(uint8_t*)0x7fff001feda5 = t451;
    *(uint8_t*)0x7fff001feda4 = t452;
    *(uint8_t*)0x7fff001feda3 = t453;
    *(uint8_t*)0x7fff001feda2 = t454;
    *(uint8_t*)0x7fff001feda1 = t455;
    *(uint64_t*)0x7fff001feda0 = v4682;

    // 0x1426a07a8: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v5678;

    // 0x1426a07e1: and ebx, r9d
    *(bytes<0>*)<sym> = t456;

    // 0x1426a07e7: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = t457;
    *(uint8_t*)0x7fff001fee1e = t458;
    *(uint8_t*)0x7fff001fee1d = t459;
    *(uint8_t*)0x7fff001fee1c = t460;
    *(uint8_t*)0x7fff001fee1b = t461;
    *(uint8_t*)0x7fff001fee1a = t462;
    *(uint8_t*)0x7fff001fee19 = t463;
    *(uint64_t*)0x7fff001fee18 = v5754;

    // 0x1426a07f5: mov qword ptr [rbp - 0xa0], r14
    *(uint8_t*)0x7fff001fed97 = t464;
    *(uint8_t*)0x7fff001fed96 = t465;
    *(uint8_t*)0x7fff001fed95 = t466;
    *(uint8_t*)0x7fff001fed94 = t467;
    *(uint8_t*)0x7fff001fed93 = t468;
    *(uint8_t*)0x7fff001fed92 = t469;
    *(uint8_t*)0x7fff001fed91 = t470;
    *(uint64_t*)0x7fff001fed90 = v5785;

    // 0x1426a08d7: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6049;

    // 0x1426a0924: cmp r12, rcx
    *(bytes<0>*)<sym> = t471;

    // 0x1426a094c: movzx ecx, r9b
    *(bytes<0>*)<sym> = t472;
    *(bytes<0>*)<sym> = t473;

    // 0x1426a0950: and ebx, ecx
    *(bytes<0>*)<sym> = t474;

    // 0x1426a0990: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t475;
    *(uint8_t*)0x7fff001fee0e = t476;
    *(uint8_t*)0x7fff001fee0d = t477;
    *(uint8_t*)0x7fff001fee0c = t478;
    *(uint8_t*)0x7fff001fee0b = t479;
    *(uint8_t*)0x7fff001fee0a = t480;
    *(uint8_t*)0x7fff001fee09 = t481;
    *(uint64_t*)0x7fff001fee08 = v6299;

    // 0x1426a09e1: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x7b;
    *(uint8_t*)0x7fff001fedde = 0x92;
    *(uint8_t*)0x7fff001feddd = 0xc5;
    *(uint8_t*)0x7fff001feddc = 0x2;
    *(uint8_t*)0x7fff001feddb = 0x15;
    *(uint8_t*)0x7fff001fedda = 0x22;
    *(uint8_t*)0x7fff001fedd9 = 0xd8;
    *(uint64_t*)0x7fff001fedd8 = v6379;

    // 0x1426a09f2: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x6c;
    *(uint8_t*)0x7fff001fede6 = 0xfd;
    *(uint8_t*)0x7fff001fede5 = 0x87;
    *(uint8_t*)0x7fff001fede4 = 0x9a;
    *(uint8_t*)0x7fff001fede3 = 0x34;
    *(uint8_t*)0x7fff001fede2 = 0xdc;
    *(uint8_t*)0x7fff001fede1 = 0xe4;
    *(uint64_t*)0x7fff001fede0 = v6399;

    // 0x1426a0a03: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0xcc;
    *(uint8_t*)0x7fff001fedee = 0x3c;
    *(uint8_t*)0x7fff001feded = 0xcb;
    *(uint8_t*)0x7fff001fedec = 0x55;
    *(uint8_t*)0x7fff001fedeb = 0xe;
    *(uint8_t*)0x7fff001fedea = 0xf6;
    *(uint8_t*)0x7fff001fede9 = 0x73;
    *(uint64_t*)0x7fff001fede8 = v6419;

    // 0x1426a0a14: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0xc6;
    *(uint8_t*)0x7fff001fedf6 = 0x83;
    *(uint8_t*)0x7fff001fedf5 = 0xd6;
    *(uint8_t*)0x7fff001fedf4 = 0x1d;
    *(uint8_t*)0x7fff001fedf3 = 0x50;
    *(uint8_t*)0x7fff001fedf2 = 0x4f;
    *(uint8_t*)0x7fff001fedf1 = 0x7c;
    *(uint64_t*)0x7fff001fedf0 = v6439;

    // 0x1426a0a5b: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t482;
    *(uint8_t*)0x7fff001fedce = t483;
    *(uint8_t*)0x7fff001fedcd = t484;
    *(uint8_t*)0x7fff001fedcc = t485;
    *(uint8_t*)0x7fff001fedcb = t486;
    *(uint8_t*)0x7fff001fedca = t487;
    *(uint8_t*)0x7fff001fedc9 = t488;
    *(uint64_t*)0x7fff001fedc8 = v6508;

    // 0x1426a0a76: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t489;
    *(uint8_t*)0x7fff001fedd6 = t490;
    *(uint8_t*)0x7fff001fedd5 = t491;
    *(uint8_t*)0x7fff001fedd4 = t492;
    *(uint8_t*)0x7fff001fedd3 = t493;
    *(uint8_t*)0x7fff001fedd2 = t494;
    *(uint8_t*)0x7fff001fedd1 = t495;
    *(uint64_t*)0x7fff001fedd0 = v6541;

    // 0x1426a0aa6: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t496;
    *(uint8_t*)0x7fff001fee26 = t497;
    *(uint8_t*)0x7fff001fee25 = t498;
    *(uint8_t*)0x7fff001fee24 = t499;
    *(uint8_t*)0x7fff001fee23 = t500;
    *(uint8_t*)0x7fff001fee22 = t501;
    *(uint8_t*)0x7fff001fee21 = t502;
    *(uint64_t*)0x7fff001fee20 = v6634;

    // 0x1426a0b27: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = t503;
    *(uint8_t*)0x7fff001fee46 = t504;
    *(uint8_t*)0x7fff001fee45 = t505;
    *(uint8_t*)0x7fff001fee44 = t506;
    *(uint8_t*)0x7fff001fee43 = t507;
    *(uint8_t*)0x7fff001fee42 = t508;
    *(uint8_t*)0x7fff001fee41 = t509;
    *(uint64_t*)0x7fff001fee40 = v6817;

    // 0x1426a0b2b: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t510;
    *(uint8_t*)0x7fff001fee4e = t511;
    *(uint8_t*)0x7fff001fee4d = t512;
    *(uint8_t*)0x7fff001fee4c = t513;
    *(uint8_t*)0x7fff001fee4b = t514;
    *(uint8_t*)0x7fff001fee4a = t515;
    *(uint8_t*)0x7fff001fee49 = t516;
    *(uint64_t*)0x7fff001fee48 = v6807;

    // 0x1426a0b56: mov qword ptr [r12 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t517;
    *(uint8_t*)0x7fff001fee76 = t518;
    *(uint8_t*)0x7fff001fee75 = t519;
    *(uint8_t*)0x7fff001fee74 = t520;
    *(uint8_t*)0x7fff001fee73 = t521;
    *(uint8_t*)0x7fff001fee72 = t522;
    *(uint8_t*)0x7fff001fee71 = t523;
    *(uint64_t*)0x7fff001fee70 = v6864;

    // 0x1426a0b8a: mov qword ptr [r12 + 0x48], r8
    *(uint8_t*)0x7fff001fee8f = t524;
    *(uint8_t*)0x7fff001fee8e = t525;
    *(uint8_t*)0x7fff001fee8d = t526;
    *(uint8_t*)0x7fff001fee8c = t527;
    *(uint8_t*)0x7fff001fee8b = t528;
    *(uint8_t*)0x7fff001fee8a = t529;
    *(uint8_t*)0x7fff001fee89 = t530;
    *(uint64_t*)0x7fff001fee88 = v6915;

    // 0x1426a0be9: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t531;
    *(uint8_t*)0x7fff001fef36 = t532;
    *(uint8_t*)0x7fff001fef35 = t533;
    *(uint8_t*)0x7fff001fef34 = t534;
    *(uint8_t*)0x7fff001fef33 = t535;
    *(uint8_t*)0x7fff001fef32 = t536;
    *(uint8_t*)0x7fff001fef31 = t537;
    *(uint64_t*)0x7fff001fef30 = v7032;

    // 0x1426a0c20: mov qword ptr [r12 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t538;
    *(uint8_t*)0x7fff001fef3e = t539;
    *(uint8_t*)0x7fff001fef3d = t540;
    *(uint8_t*)0x7fff001fef3c = t541;
    *(uint8_t*)0x7fff001fef3b = t542;
    *(uint8_t*)0x7fff001fef3a = t543;
    *(uint8_t*)0x7fff001fef39 = t544;
    *(uint64_t*)0x7fff001fef38 = v7087;

    // 0x1426a0c8c: mov qword ptr [r12 + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = t545;
    *(uint8_t*)0x7fff001fefb6 = t546;
    *(uint8_t*)0x7fff001fefb5 = t547;
    *(uint8_t*)0x7fff001fefb4 = t548;
    *(uint8_t*)0x7fff001fefb3 = t549;
    *(uint8_t*)0x7fff001fefb2 = t550;
    *(uint8_t*)0x7fff001fefb1 = t551;
    *(uint64_t*)0x7fff001fefb0 = v7192;

    // 0x1426a0cce: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t552;
    *(uint8_t*)0x7fff001fefde = t553;
    *(uint8_t*)0x7fff001fefdd = t554;
    *(uint8_t*)0x7fff001fefdc = t555;
    *(uint8_t*)0x7fff001fefdb = t556;
    *(uint8_t*)0x7fff001fefda = t557;
    *(uint8_t*)0x7fff001fefd9 = t558;
    *(uint64_t*)0x7fff001fefd8 = v7259;

    // 0x1426a0d06: mov qword ptr [r12 + 0x1a0], rsi
    *(uint8_t*)0x7fff001fefe7 = t559;
    *(uint8_t*)0x7fff001fefe6 = t560;
    *(uint8_t*)0x7fff001fefe5 = t561;
    *(uint8_t*)0x7fff001fefe4 = t562;
    *(uint8_t*)0x7fff001fefe3 = t563;
    *(uint8_t*)0x7fff001fefe2 = t564;
    *(uint8_t*)0x7fff001fefe1 = t565;
    *(uint64_t*)0x7fff001fefe0 = v7312;

    // 0x1403e341f: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x34;
    *(uint64_t*)0x7fff001fee38 = 0x1403e3424;

    // 0x1403e342c: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x34;
    *(uint64_t*)0x7fff001feff8 = 0x1403e3430;

    // 0x3f2f58633fec4445: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t566;
    *(uint8_t*)0x3f2f58633fec4445 = t566;

    // 0x3f2f58633fec4447: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t567;
    *(uint8_t*)0x3f2f58633fec4445 = t567;

    // 0x3f2f58633fec4449: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t568;
    *(uint8_t*)0x3f2f58633fec4445 = t568;

    // 0x3f2f58633fec444b: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t569;
    *(uint8_t*)0x3f2f58633fec4445 = t569;

    // 0x3f2f58633fec444d: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t570;
    *(uint8_t*)0x3f2f58633fec4445 = t570;

    // 0x3f2f58633fec444f: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t571;
    *(uint8_t*)0x3f2f58633fec4445 = t571;

    // 0x3f2f58633fec4451: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t572;
    *(uint8_t*)0x3f2f58633fec4445 = t572;

    // 0x3f2f58633fec4453: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t573;
    *(uint8_t*)0x3f2f58633fec4445 = t573;

    // 0x3f2f58633fec4455: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t574;
    *(uint8_t*)0x3f2f58633fec4445 = t574;

    // 0x3f2f58633fec4457: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t575;
    *(uint8_t*)0x3f2f58633fec4445 = t575;

    // 0x3f2f58633fec4459: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t576;
    *(uint8_t*)0x3f2f58633fec4445 = t576;

    // 0x3f2f58633fec445b: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t577;
    *(uint8_t*)0x3f2f58633fec4445 = t577;

    // 0x3f2f58633fec445d: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t578;
    *(uint8_t*)0x3f2f58633fec4445 = t578;

    // 0x3f2f58633fec445f: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t579;
    *(uint8_t*)0x3f2f58633fec4445 = t579;

    // 0x3f2f58633fec4461: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t580;
    *(uint8_t*)0x3f2f58633fec4445 = t580;

    // 0x3f2f58633fec4463: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t581;
    *(uint8_t*)0x3f2f58633fec4445 = t581;

    // 0x3f2f58633fec4465: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t582;
    *(uint8_t*)0x3f2f58633fec4445 = t582;

    // 0x3f2f58633fec4467: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t583;
    *(uint8_t*)0x3f2f58633fec4445 = t583;

    // 0x3f2f58633fec4469: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t584;
    *(uint8_t*)0x3f2f58633fec4445 = t584;

    // 0x3f2f58633fec446b: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t585;
    *(uint8_t*)0x3f2f58633fec4445 = t585;

    // 0x3f2f58633fec446d: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t586;
    *(uint8_t*)0x3f2f58633fec4445 = t586;

    // 0x3f2f58633fec446f: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t587;
    *(uint8_t*)0x3f2f58633fec4445 = t587;

    // 0x3f2f58633fec4471: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t588;
    *(uint8_t*)0x3f2f58633fec4445 = t588;

    // 0x3f2f58633fec4473: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t589;
    *(uint8_t*)0x3f2f58633fec4445 = t589;

    // 0x3f2f58633fec4475: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t590;
    *(uint8_t*)0x3f2f58633fec4445 = t590;

    // 0x3f2f58633fec4477: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t591;
    *(uint8_t*)0x3f2f58633fec4445 = t591;

    // 0x3f2f58633fec4479: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t592;
    *(uint8_t*)0x3f2f58633fec4445 = t592;

    // 0x3f2f58633fec447b: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t593;
    *(uint8_t*)0x3f2f58633fec4445 = t593;

    // 0x3f2f58633fec447d: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t594;
    *(uint8_t*)0x3f2f58633fec4445 = t594;

    // 0x3f2f58633fec447f: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t595;
    *(uint8_t*)0x3f2f58633fec4445 = t595;

    // 0x3f2f58633fec4481: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t596;
    *(uint8_t*)0x3f2f58633fec4445 = t596;

    // 0x3f2f58633fec4483: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t597;
    *(uint8_t*)0x3f2f58633fec4445 = t597;

    // 0x3f2f58633fec4485: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t598;
    *(uint8_t*)0x3f2f58633fec4445 = t598;

    // 0x3f2f58633fec4487: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t599;
    *(uint8_t*)0x3f2f58633fec4445 = t599;

    // 0x3f2f58633fec4489: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t600;
    *(uint8_t*)0x3f2f58633fec4445 = t600;

    // 0x3f2f58633fec448b: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t601;
    *(uint8_t*)0x3f2f58633fec4445 = t601;

    // 0x3f2f58633fec448d: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t602;
    *(uint8_t*)0x3f2f58633fec4445 = t602;

    // 0x3f2f58633fec448f: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t603;
    *(uint8_t*)0x3f2f58633fec4445 = t603;

    // 0x3f2f58633fec4491: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t604;
    *(uint8_t*)0x3f2f58633fec4445 = t604;

    // 0x3f2f58633fec4493: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t605;
    *(uint8_t*)0x3f2f58633fec4445 = t605;

    // 0x3f2f58633fec4495: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t606;
    *(uint8_t*)0x3f2f58633fec4445 = t606;

    // 0x3f2f58633fec4497: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t607;
    *(uint8_t*)0x3f2f58633fec4445 = t607;

    // 0x3f2f58633fec4499: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t608;
    *(uint8_t*)0x3f2f58633fec4445 = t608;
```
