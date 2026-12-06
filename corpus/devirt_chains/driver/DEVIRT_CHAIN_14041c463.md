# Devirtualized pseudocode — chain driver_14041c463

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14041c463` |
| seed | `0x8997a810039eef55` |
| insns_emulated | `3728` |
| expected_insns | `1069` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x4650545b62922fc8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 995 |
| raw mem_writes | 6449 |
| stmts after lifting | 2334 |
| constant-only writes before fold | 1205 |
| constant-only writes after fold  | 1205 |
| byte-stores coalesced | 121 |
| stmts killed by DCE | 647 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.49 |

## Final register state (meta.final_regs)

```
   rax = 0x4650545b62921b7e
   rcx = 0x140218cbe
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x4650545b62922fca
```

## CSE common sub-expressions

```
    t1 = (v3456 - v3382)
    t2 = (v3469 - v3401)
    t3 = (v3477 + v3493)
    t4 = -(v3493)
    t5 = (v4204 ^ v4202)
    t6 = (v4206 * v4202)
    t7 = (v4217 >> 0x3c)
    t8 = (v4226 >> 0x20)
    t9 = (v4228 >> (zext<64>(extract<7:0>(v4219)) & 0x3f))
   t10 = (v4235 ^ v4213)
   t11 = (v4261 * v4202)
   t12 = (v4274 ^ v4272)
   t13 = (v4276 * v4272)
   t14 = (v4287 >> 0x3c)
   t15 = (v4296 >> 0x20)
   t16 = (v4298 >> (zext<64>(extract<7:0>(v4289)) & 0x3f))
   t17 = (v4305 ^ v4283)
   t18 = (v4312 * v4272)
   t19 = (v4268 ^ v4319)
   t20 = (v4330 + v4323)
   t21 = (v4342 ^ v4340)
   t22 = (v4344 * v4340)
   t23 = (v4355 >> 0x3c)
   t24 = (v4364 >> 0x20)
   t25 = (v4366 >> (zext<64>(extract<7:0>(v4357)) & 0x3f))
   t26 = (v4373 ^ v4351)
   t27 = (v4380 * v4340)
   t28 = (v4387 ^ v4319)
   t29 = (v4400 ^ v4398)
   t30 = (v4402 * v4398)
   t31 = (v4413 >> 0x3c)
   t32 = (v4422 >> 0x20)
   t33 = (v4424 >> (zext<64>(extract<7:0>(v4415)) & 0x3f))
   t34 = (v4438 ^ v4391)
   t35 = (v4431 ^ v4409)
   t36 = (v4447 * v4398)
   t37 = (v4454 ^ v4319)
   t38 = (v4465 ^ v4458)
   t39 = (v4467 | v4440)
   t40 = concat(0x0, ((v4486 == 1) ? 0x1 : 0x0))
   t41 = (v4198 ^ v4490)
   t42 = (v4492 * v4490)
   t43 = (v4503 >> 0x3c)
   t44 = (v4512 >> 0x20)
   t45 = (v4514 >> (zext<64>(extract<7:0>(v4505)) & 0x3f))
   t46 = (v4521 ^ v4499)
   t47 = (v4636 * v4490)
   t48 = (v4643 ^ v4319)
   t49 = concat(0x0, ((v4669 == 1) ? 0x1 : 0x0))
   t50 = (v4675 ^ v4673)
   t51 = (v4677 * v4673)
   t52 = (v4688 >> 0x3c)
   t53 = (v4697 >> 0x20)
   t54 = (v4699 >> (zext<64>(extract<7:0>(v4690)) & 0x3f))
   t55 = zext<?>(v4713)
   t56 = (v4714 * v4332)
   t57 = (v4706 ^ v4684)
   t58 = (v4727 * v4673)
   t59 = (v4740 ^ v4738)
   t60 = (v4742 * v4738)
   t61 = (v4753 >> 0x3c)
   t62 = (v4762 >> 0x20)
   t63 = (v4764 >> (zext<64>(extract<7:0>(v4755)) & 0x3f))
   t64 = (v4771 ^ v4749)
   t65 = (v4778 * v4738)
   t66 = (v4734 ^ v4785)
   t67 = (v4798 ^ v4796)
   t68 = (v4800 * v4796)
   t69 = (v4811 >> 0x3c)
   t70 = (v4820 >> 0x20)
   t71 = (v4822 >> (zext<64>(extract<7:0>(v4813)) & 0x3f))
   t72 = (v4836 ^ v4789)
   t73 = (v4829 ^ v4807)
   t74 = (v4845 * v4796)
   t75 = (v4852 ^ v4785)
   t76 = (v4863 ^ v4856)
   t77 = (v4865 | v4838)
   t78 = (v4881 ^ v4879)
   t79 = (v4883 * v4879)
   t80 = (v4894 >> 0x3c)
   t81 = (v4903 >> 0x20)
   t82 = (v4905 >> (zext<64>(extract<7:0>(v4896)) & 0x3f))
   t83 = (v4912 ^ v4890)
   t84 = (v4919 * v4879)
   t85 = (v4926 ^ v4785)
   t86 = (v4937 ^ v4930)
   t87 = (v4968 - v4725)
   t88 = (v4939 | v4872)
   t89 = concat(0x0, ((v4998 == 1) ? 0x1 : 0x0))
   t90 = zext<?>(v5093)
   t91 = (v5103 ^ v5101)
   t92 = (v5105 * v5101)
   t93 = (v5116 >> 0x3c)
   t94 = (v5125 >> 0x20)
   t95 = (v5127 >> (zext<64>(extract<7:0>(v5118)) & 0x3f))
   t96 = (v5134 ^ v5112)
   t97 = (v5141 * v5101)
   t98 = (v5148 ^ v4785)
   t99 = (v4989 + v4725)
  t100 = (v5178 - v5170)
  t101 = (v5188 + v5180)
  t102 = (v5190 * v5094)
  t103 = (v5238 + v5170)
  t104 = -(v5417)
  t105 = (v5427 - v5253)
  t106 = (v5651 - v5450)
  t107 = (v5661 + v5653)
  t108 = (v5663 + v5633)
  t109 = (v5419 - v5450)
  t110 = (v5699 + v5691)
  t111 = (v5713 ^ v5709)
  t112 = (v5715 * v5709)
  t113 = (v5726 >> 0x3c)
  t114 = (v5735 >> 0x20)
  t115 = (v5737 >> (zext<64>(extract<7:0>(v5728)) & 0x3f))
  t116 = (v5744 ^ v5722)
  t117 = (v5760 ^ v5758)
  t118 = (v5762 * v5758)
  t119 = (v5773 >> 0x3c)
  t120 = (v5782 >> 0x20)
  t121 = (v5784 >> (zext<64>(extract<7:0>(v5775)) & 0x3f))
  t122 = (v5751 * v5709)
  t123 = (v5791 ^ v5769)
  t124 = (v5802 * v5758)
  t125 = (v5798 ^ v5809)
  t126 = (v5822 ^ v5820)
  t127 = (v5824 * v5820)
  t128 = (v5835 >> 0x3c)
  t129 = (v5844 >> 0x20)
  t130 = (v5846 >> (zext<64>(extract<7:0>(v5837)) & 0x3f))
  t131 = (v5860 ^ v5813)
  t132 = (v5853 ^ v5831)
  t133 = (v5869 * v5820)
  t134 = (v5876 ^ v5809)
  t135 = (v5887 ^ v5880)
  t136 = (v5889 | v5862)
  t137 = (v5905 ^ v5903)
  t138 = (v5907 * v5903)
  t139 = (v5918 >> 0x3c)
  t140 = (v5927 >> 0x20)
  t141 = (v5929 >> (zext<64>(extract<7:0>(v5920)) & 0x3f))
  t142 = (v5936 ^ v5914)
  t143 = (v5943 * v5903)
  t144 = (v5950 ^ v5809)
  t145 = (v5961 ^ v5954)
  t146 = (v5963 | v5896)
  t147 = concat(0x0, ((v6010 == 1) ? 0x1 : 0x0))
  t148 = (v6016 ^ v6014)
  t149 = (v6018 * v6014)
  t150 = (v6029 >> 0x3c)
  t151 = (v6038 >> 0x20)
  t152 = (v6040 >> (zext<64>(extract<7:0>(v6031)) & 0x3f))
  t153 = zext<?>(v6054)
  t154 = (v6047 ^ v6025)
  t155 = (v6062 * v6014)
  t156 = (v6069 ^ v5809)
  t157 = (v6091 - v5253)
  t158 = (v6093 - v5450)
  t159 = (v6101 - v5994)
  t160 = (v6125 + v6117)
  t161 = (v5253 + v4528)
  t162 = (v6135 + v5450)
  t163 = (v6151 + v5994)
  t164 = (v6127 * v6055)
  t165 = (v6159 + v6171)
  t166 = (v6173 + v6167)
  t167 = (v6202 * v4541)
  t168 = (v5094 | v4950)
  t169 = (v6215 * v4541)
  t170 = (v6225 * v6223)
  t171 = (v6227 + v6204)
  t172 = zext<?>(v6241)
  t173 = zext<?>(v6244)
  t174 = zext<?>(v6252)
  t175 = (v6261 + v6239)
  t176 = (v6263 - v6253)
  t177 = (v6275 * v4541)
  t178 = (v6265 & v6281)
  t179 = (v6290 >> 0x22)
  t180 = (v6239 >> 0x21)
  t181 = zext<?>(v6306)
  t182 = zext<?>(v6322)
  t183 = (v6267 & v6281)
  t184 = zext<?>(v6346)
  t185 = zext<?>(v6355)
  t186 = (v6356 << 0x22)
  t187 = (v6364 | v6331)
  t188 = (v6219 * v6200)
  t189 = (v6277 + v6378)
  t190 = (v6390 * v6371)
  t191 = (v6371 + v6382)
  t192 = (v6392 + v6382)
  t193 = (v6423 + v6382)
  t194 = (v6404 - v6441)
  t195 = (v6431 - v6441)
  t196 = (v6475 + v6467)
  t197 = (v4541 * v6223)
  t198 = (v6231 + v6441)
  t199 = (v6378 - v6441)
  t200 = (v6497 + v6485)
  t201 = (v6513 + v6531)
  t202 = (v6521 - v6531)
  t203 = (v6543 * v6055)
  t204 = (v6564 + v6535)
  t205 = (v6588 * v6217)
  t206 = (v6607 - v6592)
  t207 = (v6625 + v6617)
  t208 = (v6592 + v6615)
  t209 = (v6580 - v6592)
  t210 = (v6635 + v6645)
  t211 = (v6637 - v6645)
  t212 = (v6665 | v6529)
  t213 = (v6657 * v6678)
  t214 = (v6687 + v6649)
  t215 = (v6712 - v6714)
  t216 = (v6724 * v6590)
  t217 = (v6752 - v6726)
  t218 = (v6770 + v6762)
  t219 = (v6726 + v6760)
  t220 = (v6716 - v6726)
  t221 = (v6780 + v6790)
  t222 = (v6782 - v6790)
  t223 = (v6802 * v6691)
  t224 = (v6810 + v6794)
  t225 = (v6822 - v6824)
  t226 = (v6836 | v5094)
  t227 = (v6843 | v6685)
  t228 = (v6826 * v6868)
  t229 = (v6888 + v6824)
  t230 = (v6730 | v6439)
  t231 = (v6918 * v6920)
  t232 = (v6928 * v6926)
  t233 = (v6930 + v2830)
  t234 = (v6922 * v6942)
  t235 = (v6950 + v6944)
  t236 = (v6954 + v6944)
  t237 = (v6988 * v6685)
  t238 = (v6996 + v6980)
  t239 = (v7133 * v6055)
  t240 = (v7141 + v7125)
  t241 = (v7623 - v7558)
  t242 = (v7625 * v7616)
  t243 = (v7633 + v7558)
  t244 = (v7676 - v7678)
  t245 = (v7668 * v7688)
  t246 = (v7694 * v7688)
  t247 = (v7702 * v7688)
  t248 = (v7688 * v7680)
  t249 = (v7678 + v7714)
  t250 = (v7720 - v7714)
  t251 = (v7680 - v7714)
  t252 = (v7728 + v7756)
  t253 = (v7752 - v7756)
  t254 = (v7768 * v6678)
  t255 = (v7776 + v7760)
  t256 = (v7799 - v7801)
  t257 = (v7803 * v6868)
  t258 = (v7811 + v7801)
  t259 = (v7845 - v7843)
  t260 = (v7857 * v7847)
  t261 = (v7864 + v7843)
  t262 = (v7690 + v7656)
  t263 = (v7891 - v7690)
  t264 = (v7909 + v7901)
  t265 = (v7911 + v5633)
  t266 = (v7901 + v6073)
  t267 = (v7957 + v7949)
  t268 = (v7959 * v7855)
  t269 = (v7967 + v7941)
  t270 = (v8012 + v5152)
  t271 = (v8034 - v8030)
  t272 = (v8050 + v8042)
  t273 = (v8052 * v5094)
  t274 = (v8074 + v8060)
  t275 = (v8004 + v4725)
  t276 = (v8120 + v7710)
  t277 = (v8122 - v8132)
  t278 = (v8144 + v8136)
  t279 = (v8146 + 0x37898)
  t280 = (v8174 + v8166)
  t281 = (v8166 - v8184)
  t282 = (v8198 + v8196)
  t283 = (v8200 * v7855)
  t284 = (v7696 + v7990)
  t285 = (v8212 + v8132)
  t286 = (v8228 + v8184)
  t287 = (v8236 + v8208)
  t288 = (v8252 + v8244)
  t289 = (v8254 + v6181)
  t290 = extract<63:56>(v2048)
  t291 = extract<55:48>(v2048)
  t292 = extract<47:40>(v2048)
  t293 = extract<39:32>(v2048)
  t294 = extract<31:24>(v2048)
  t295 = extract<23:16>(v2048)
  t296 = extract<15:8>(v2048)
  t297 = extract<63:56>(v2050)
  t298 = extract<55:48>(v2050)
  t299 = extract<47:40>(v2050)
  t300 = extract<39:32>(v2050)
  t301 = extract<31:24>(v2050)
  t302 = extract<23:16>(v2050)
  t303 = extract<15:8>(v2050)
  t304 = extract<63:56>(v2054)
  t305 = extract<55:48>(v2054)
  t306 = extract<47:40>(v2054)
  t307 = extract<39:32>(v2054)
  t308 = extract<31:24>(v2054)
  t309 = extract<23:16>(v2054)
  t310 = extract<15:8>(v2054)
  t311 = extract<63:56>(v2058)
  t312 = extract<55:48>(v2058)
  t313 = extract<47:40>(v2058)
  t314 = extract<39:32>(v2058)
  t315 = extract<31:24>(v2058)
  t316 = extract<23:16>(v2058)
  t317 = extract<15:8>(v2058)
  t318 = extract<63:56>(v2056)
  t319 = extract<55:48>(v2056)
  t320 = extract<47:40>(v2056)
  t321 = extract<39:32>(v2056)
  t322 = extract<31:24>(v2056)
  t323 = extract<23:16>(v2056)
  t324 = extract<15:8>(v2056)
  t325 = extract<63:56>(v2051)
  t326 = extract<55:48>(v2051)
  t327 = extract<47:40>(v2051)
  t328 = extract<39:32>(v2051)
  t329 = extract<31:24>(v2051)
  t330 = extract<23:16>(v2051)
  t331 = extract<15:8>(v2051)
  t332 = extract<63:56>(v2053)
  t333 = extract<55:48>(v2053)
  t334 = extract<47:40>(v2053)
  t335 = extract<39:32>(v2053)
  t336 = extract<31:24>(v2053)
  t337 = extract<23:16>(v2053)
  t338 = extract<15:8>(v2053)
  t339 = extract<63:56>(v2055)
  t340 = extract<55:48>(v2055)
  t341 = extract<47:40>(v2055)
  t342 = extract<39:32>(v2055)
  t343 = extract<31:24>(v2055)
  t344 = extract<23:16>(v2055)
  t345 = extract<15:8>(v2055)
  t346 = extract<63:56>(v2057)
  t347 = extract<55:48>(v2057)
  t348 = extract<47:40>(v2057)
  t349 = extract<39:32>(v2057)
  t350 = extract<31:24>(v2057)
  t351 = extract<23:16>(v2057)
  t352 = extract<15:8>(v2057)
  t353 = extract<63:56>(v2403)
  t354 = extract<55:48>(v2403)
  t355 = extract<47:40>(v2403)
  t356 = extract<39:32>(v2403)
  t357 = extract<31:24>(v2403)
  t358 = extract<23:16>(v2403)
  t359 = extract<15:8>(v2403)
  t360 = extract<63:56>(v2059)
  t361 = extract<55:48>(v2059)
  t362 = extract<47:40>(v2059)
  t363 = extract<39:32>(v2059)
  t364 = extract<31:24>(v2059)
  t365 = extract<23:16>(v2059)
  t366 = extract<15:8>(v2059)
  t367 = extract<63:56>(v2049)
  t368 = extract<55:48>(v2049)
  t369 = extract<47:40>(v2049)
  t370 = extract<39:32>(v2049)
  t371 = extract<31:24>(v2049)
  t372 = extract<23:16>(v2049)
  t373 = extract<15:8>(v2049)
  t374 = extract<63:56>(v3456)
  t375 = extract<55:48>(v3456)
  t376 = extract<47:40>(v3456)
  t377 = extract<39:32>(v3456)
  t378 = extract<31:24>(v3456)
  t379 = extract<23:16>(v3456)
  t380 = extract<15:8>(v3456)
  t381 = extract<63:56>(v3510)
  t382 = extract<55:48>(v3510)
  t383 = extract<47:40>(v3510)
  t384 = extract<39:32>(v3510)
  t385 = extract<31:24>(v3510)
  t386 = extract<23:16>(v3510)
  t387 = extract<15:8>(v3510)
  t388 = extract<63:56>(v4556)
  t389 = extract<55:48>(v4556)
  t390 = extract<47:40>(v4556)
  t391 = extract<39:32>(v4556)
  t392 = extract<31:24>(v4556)
  t393 = extract<23:16>(v4556)
  t394 = extract<15:8>(v4556)
  t395 = extract<63:56>(v4569)
  t396 = extract<55:48>(v4569)
  t397 = extract<47:40>(v4569)
  t398 = extract<39:32>(v4569)
  t399 = extract<31:24>(v4569)
  t400 = extract<23:16>(v4569)
  t401 = extract<15:8>(v4569)
  t402 = extract<63:56>(v4582)
  t403 = extract<55:48>(v4582)
  t404 = extract<47:40>(v4582)
  t405 = extract<39:32>(v4582)
  t406 = extract<31:24>(v4582)
  t407 = extract<23:16>(v4582)
  t408 = extract<15:8>(v4582)
  t409 = extract<63:56>(v4595)
  t410 = extract<55:48>(v4595)
  t411 = extract<47:40>(v4595)
  t412 = extract<39:32>(v4595)
  t413 = extract<31:24>(v4595)
  t414 = extract<23:16>(v4595)
  t415 = extract<15:8>(v4595)
  t416 = extract<63:56>(v4608)
  t417 = extract<55:48>(v4608)
  t418 = extract<47:40>(v4608)
  t419 = extract<39:32>(v4608)
  t420 = extract<31:24>(v4608)
  t421 = extract<23:16>(v4608)
  t422 = extract<15:8>(v4608)
  t423 = (v4647 - v4654)
  t424 = (extract<31:0>(v4671) & extract<31:0>(v4488))
  t425 = extract<63:56>(v4725)
  t426 = extract<55:48>(v4725)
  t427 = extract<47:40>(v4725)
  t428 = extract<39:32>(v4725)
  t429 = extract<31:24>(v4725)
  t430 = extract<23:16>(v4725)
  t431 = extract<15:8>(v4725)
  t432 = (extract<31:0>(v5091) & 0x1)
  t433 = extract<63:56>(v5152)
  t434 = extract<55:48>(v5152)
  t435 = extract<47:40>(v5152)
  t436 = extract<39:32>(v5152)
  t437 = extract<31:24>(v5152)
  t438 = extract<23:16>(v5152)
  t439 = extract<15:8>(v5152)
  t440 = extract<63:56>(v5094)
  t441 = extract<55:48>(v5094)
  t442 = extract<47:40>(v5094)
  t443 = extract<39:32>(v5094)
  t444 = extract<31:24>(v5093)
  t445 = extract<23:16>(v5093)
  t446 = extract<15:8>(v5093)
  t447 = (extract<31:0>(v6012) & 0x1)
  t448 = extract<63:56>(v6073)
  t449 = extract<55:48>(v6073)
  t450 = extract<47:40>(v6073)
  t451 = extract<39:32>(v6073)
  t452 = extract<31:24>(v6073)
  t453 = extract<23:16>(v6073)
  t454 = extract<15:8>(v6073)
  t455 = extract<63:56>(v6181)
  t456 = extract<55:48>(v6181)
  t457 = extract<47:40>(v6181)
  t458 = extract<39:32>(v6181)
  t459 = extract<31:24>(v6181)
  t460 = extract<23:16>(v6181)
  t461 = extract<15:8>(v6181)
  t462 = extract<31:0>(v6239)
  t463 = (v6241 & 0x38dd7f13)
  t464 = (v6244 + v6244)
  t465 = (extract<31:0>(v6299) & 0xcb3629d)
  t466 = (v6283 - v6261)
  t467 = (extract<31:0>(v6292) + zext<?>(v6316))
  t468 = (v6283 - v6331)
  t469 = (v6322 - (v6306 + zext<?>(v6340)))
  t470 = (v6346 + 0x2659b14e)
  t471 = extract<63:56>(v6055)
  t472 = extract<55:48>(v6055)
  t473 = extract<47:40>(v6055)
  t474 = extract<39:32>(v6055)
  t475 = extract<31:24>(v6054)
  t476 = extract<23:16>(v6054)
  t477 = extract<15:8>(v6054)
  t478 = extract<63:56>(v6678)
  t479 = extract<55:48>(v6678)
  t480 = extract<47:40>(v6678)
  t481 = extract<39:32>(v6678)
  t482 = extract<31:24>(v6678)
  t483 = extract<23:16>(v6678)
  t484 = extract<15:8>(v6678)
  t485 = extract<63:56>(v6590)
  t486 = extract<55:48>(v6590)
  t487 = extract<47:40>(v6590)
  t488 = extract<39:32>(v6590)
  t489 = extract<31:24>(v6590)
  t490 = extract<23:16>(v6590)
  t491 = extract<15:8>(v6590)
  t492 = extract<63:56>(v6685)
  t493 = extract<55:48>(v6685)
  t494 = extract<47:40>(v6685)
  t495 = extract<39:32>(v6685)
  t496 = extract<31:24>(v6685)
  t497 = extract<23:16>(v6685)
  t498 = extract<15:8>(v6685)
  t499 = extract<63:56>(v6868)
  t500 = extract<55:48>(v6868)
  t501 = extract<47:40>(v6868)
  t502 = extract<39:32>(v6868)
  t503 = extract<31:24>(v6868)
  t504 = extract<23:16>(v6868)
  t505 = extract<15:8>(v6868)
  t506 = extract<63:56>(v6892)
  t507 = extract<55:48>(v6892)
  t508 = extract<47:40>(v6892)
  t509 = extract<39:32>(v6892)
  t510 = extract<31:24>(v6892)
  t511 = extract<23:16>(v6892)
  t512 = extract<15:8>(v6892)
  t513 = extract<63:56>(v7000)
  t514 = extract<55:48>(v7000)
  t515 = extract<47:40>(v7000)
  t516 = extract<39:32>(v7000)
  t517 = extract<31:24>(v7000)
  t518 = extract<23:16>(v7000)
  t519 = extract<15:8>(v7000)
  t520 = extract<63:56>(v7352)
  t521 = extract<55:48>(v7352)
  t522 = extract<47:40>(v7352)
  t523 = extract<39:32>(v7352)
  t524 = extract<31:24>(v7352)
  t525 = extract<23:16>(v7352)
  t526 = extract<15:8>(v7352)
  t527 = extract<63:56>(v6568)
  t528 = extract<55:48>(v6568)
  t529 = extract<47:40>(v6568)
  t530 = extract<39:32>(v6568)
  t531 = extract<31:24>(v6568)
  t532 = extract<23:16>(v6568)
  t533 = extract<15:8>(v6568)
  t534 = extract<63:56>(v6704)
  t535 = extract<55:48>(v6704)
  t536 = extract<47:40>(v6704)
  t537 = extract<39:32>(v6704)
  t538 = extract<31:24>(v6704)
  t539 = extract<23:16>(v6704)
  t540 = extract<15:8>(v6704)
  t541 = extract<63:56>(v6814)
  t542 = extract<55:48>(v6814)
  t543 = extract<47:40>(v6814)
  t544 = extract<39:32>(v6814)
  t545 = extract<31:24>(v6814)
  t546 = extract<23:16>(v6814)
  t547 = extract<15:8>(v6814)
  t548 = extract<63:56>(v7398)
  t549 = extract<55:48>(v7398)
  t550 = extract<47:40>(v7398)
  t551 = extract<39:32>(v7398)
  t552 = extract<31:24>(v7398)
  t553 = extract<23:16>(v7398)
  t554 = extract<15:8>(v7398)
  t555 = extract<63:56>(v7411)
  t556 = extract<55:48>(v7411)
  t557 = extract<47:40>(v7411)
  t558 = extract<39:32>(v7411)
  t559 = extract<31:24>(v7411)
  t560 = extract<23:16>(v7411)
  t561 = extract<15:8>(v7411)
  t562 = extract<63:56>(v7145)
  t563 = extract<55:48>(v7145)
  t564 = extract<47:40>(v7145)
  t565 = extract<39:32>(v7145)
  t566 = extract<31:24>(v7145)
  t567 = extract<23:16>(v7145)
  t568 = extract<15:8>(v7145)
  t569 = extract<63:56>(v7637)
  t570 = extract<55:48>(v7637)
  t571 = extract<47:40>(v7637)
  t572 = extract<39:32>(v7637)
  t573 = extract<31:24>(v7637)
  t574 = extract<23:16>(v7637)
  t575 = extract<15:8>(v7637)
  t576 = extract<63:56>(v7780)
  t577 = extract<55:48>(v7780)
  t578 = extract<47:40>(v7780)
  t579 = extract<39:32>(v7780)
  t580 = extract<31:24>(v7780)
  t581 = extract<23:16>(v7780)
  t582 = extract<15:8>(v7780)
  t583 = extract<63:56>(v7815)
  t584 = extract<55:48>(v7815)
  t585 = extract<47:40>(v7815)
  t586 = extract<39:32>(v7815)
  t587 = extract<31:24>(v7815)
  t588 = extract<23:16>(v7815)
  t589 = extract<15:8>(v7815)
  t590 = extract<63:56>(v7868)
  t591 = extract<55:48>(v7868)
  t592 = extract<47:40>(v7868)
  t593 = extract<39:32>(v7868)
  t594 = extract<31:24>(v7868)
  t595 = extract<23:16>(v7868)
  t596 = extract<15:8>(v7868)
  t597 = extract<63:56>(v7971)
  t598 = extract<55:48>(v7971)
  t599 = extract<47:40>(v7971)
  t600 = extract<39:32>(v7971)
  t601 = extract<31:24>(v7971)
  t602 = extract<23:16>(v7971)
  t603 = extract<15:8>(v7971)
  t604 = extract<63:56>(v8082)
  t605 = extract<55:48>(v8082)
  t606 = extract<47:40>(v8082)
  t607 = extract<39:32>(v8082)
  t608 = extract<31:24>(v8082)
  t609 = extract<23:16>(v8082)
  t610 = extract<15:8>(v8082)
  t611 = extract<63:56>(v8101)
  t612 = extract<55:48>(v8101)
  t613 = extract<47:40>(v8101)
  t614 = extract<39:32>(v8101)
  t615 = extract<31:24>(v8101)
  t616 = extract<23:16>(v8101)
  t617 = extract<15:8>(v8101)
  t618 = extract<7:0>(v8330)
  t619 = (0x2 * extract<7:0>(v8330))
  t620 = (0x3 * extract<7:0>(v8330))
  t621 = (0x4 * extract<7:0>(v8330))
  t622 = (0x5 * extract<7:0>(v8330))
  t623 = (0x6 * extract<7:0>(v8330))
  t624 = (0x7 * extract<7:0>(v8330))
  t625 = (0x8 * extract<7:0>(v8330))
  t626 = (0x9 * extract<7:0>(v8330))
  t627 = (0xa * extract<7:0>(v8330))
  t628 = (0xb * extract<7:0>(v8330))
  t629 = (0xc * extract<7:0>(v8330))
  t630 = (0xd * extract<7:0>(v8330))
  t631 = (0xe * extract<7:0>(v8330))
  t632 = (0xf * extract<7:0>(v8330))
  t633 = (0x10 * extract<7:0>(v8330))
  t634 = (0x11 * extract<7:0>(v8330))
  t635 = (0x12 * extract<7:0>(v8330))
  t636 = (0x13 * extract<7:0>(v8330))
  t637 = (0x14 * extract<7:0>(v8330))
  t638 = (0x15 * extract<7:0>(v8330))
  t639 = (0x16 * extract<7:0>(v8330))
  t640 = (0x17 * extract<7:0>(v8330))
  t641 = (0x18 * extract<7:0>(v8330))
  t642 = (0x19 * extract<7:0>(v8330))
  t643 = (0x1a * extract<7:0>(v8330))
  t644 = (0x1b * extract<7:0>(v8330))
  t645 = (0x1c * extract<7:0>(v8330))
  t646 = (0x1d * extract<7:0>(v8330))
  t647 = (0x1e * extract<7:0>(v8330))
  t648 = (0x1f * extract<7:0>(v8330))
  t649 = (0x20 * extract<7:0>(v8330))
  t650 = (0x21 * extract<7:0>(v8330))
  t651 = (0x22 * extract<7:0>(v8330))
  t652 = (0x23 * extract<7:0>(v8330))
  t653 = (0x24 * extract<7:0>(v8330))
  t654 = (0x25 * extract<7:0>(v8330))
  t655 = (0x26 * extract<7:0>(v8330))
  t656 = (0x27 * extract<7:0>(v8330))
  t657 = (0x28 * extract<7:0>(v8330))
  t658 = (0x29 * extract<7:0>(v8330))
  t659 = (0x2a * extract<7:0>(v8330))
  t660 = (0x2b * extract<7:0>(v8330))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1419d9e89: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140bead3a: mov rbp, rsp
    rbp = v2770;

    // 0x140bead44: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x140bead4c: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x140bead77: mov rax, r8
    rax = v2800;

    // 0x140bead81: mov rcx, r8
    rcx = v2800;

    // 0x140bead84: mov r9, r8
    r9 = v2800;

    // 0x140beadd9: mov rdx, r8
    rdx = v2897;

    // 0x140beaddf: imul rdx, r14
    rdx = v2931;

    // 0x140beae04: mov rdx, r8
    rdx = v2897;

    // 0x140beae0a: imul rdx, r14
    rdx = v3008;

    // 0x140beae2f: mov rdx, r8
    rdx = v2897;

    // 0x140beae35: imul rdx, r14
    rdx = v3085;

    // 0x140beae5a: mov rdx, r8
    rdx = v2897;

    // 0x140beae60: imul rdx, r14
    rdx = v3162;

    // 0x140beae84: mov rdx, r8
    rdx = v2897;

    // 0x140beae8a: imul rdx, r14
    rdx = v3239;

    // 0x140beaeb6: mov rdx, r8
    rdx = v2897;

    // 0x140beaebc: imul rdx, r14
    rdx = v3327;

    // 0x140beaed8: mov r10, r8
    r10 = v2897;

    // 0x140beaede: mov rax, r10
    rax = v3391;

    // 0x140beaee1: imul rax, r14
    rax = v3399;

    // 0x140beaf0f: mov rdi, rsi
    rdi = v2794;

    // 0x140beaf16: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x140beaf25: sub rdx, rcx
    rdx = t1;

    // 0x140beaf2b: sub rdx, rax
    rdx = t2;

    // 0x140beaf2e: imul rdx, r9
    rdx = v3485;

    // 0x140beaf32: mov r15, r9
    r15 = v3454;

    // 0x140beaf39: add rcx, rdx
    rcx = t3;

    // 0x140beaf71: sub r10, rdx
    r10 = t4;

    // 0x140beaf81: mov rcx, rbx
    rcx = v2792;

    // 0x140beafae: imul rdx, r15
    rdx = v3623;

    // 0x140beafcc: mov rsi, rcx
    rsi = v3692;

    // 0x140beafcf: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x140beafde: mov rax, rdx
    rax = v3702;

    // 0x140beb003: add rdx, rcx
    rdx = v3726;

    // 0x140beb006: imul r10, r9
    r10 = v3586;

    // 0x140beb00a: imul rsi, r9
    rsi = v3700;

    // 0x140beb05c: mov rax, rdx
    rax = v3738;

    // 0x140beb069: mov rbx, rdx
    rbx = v3738;

    // 0x140beb09f: mov r13, rdx
    r13 = v3738;

    // 0x140beb0fc: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v2673;

    // 0x140beb103: mov rax, qword ptr [rdx + 0xc0]
    rax = v2390;

    // 0x140beb114: mov rax, rcx
    rax = v4121;

    // 0x140beb134: mov r8, rax
    r8 = v4184;

    // 0x140beb137: imul rsi, r9
    rsi = v4174;

    // 0x140beb13b: mov r13, qword ptr [rdx + 0x30]
    r13 = v2050;

    // 0x140beb13f: mov r9, rdx
    r9 = v4139;

    // 0x140beb14c: mov rdi, r13
    rdi = v4198;

    // 0x140beb14f: xor rdi, rax
    rdi = t5;

    // 0x140beb152: imul rdi, rax
    rdi = t6;

    // 0x140beb156: mov rcx, rdi
    rcx = v4213;

    // 0x140beb159: shr rcx, 0x3c
    rcx = t7;

    // 0x140beb15d: mov rdx, rdi
    rdx = v4213;

    // 0x140beb160: shr rdx, 0x20
    rdx = t8;

    // 0x140beb164: shr rdx, cl
    rdx = t9;

    // 0x140beb171: xor rdx, rdi
    rdx = t10;

    // 0x140beb174: imul rdx, rax
    rdx = t11;

    // 0x140beb182: mov rdi, r13
    rdi = v4198;

    // 0x140beb185: xor rdi, rsi
    rdi = t12;

    // 0x140beb188: imul rdi, rsi
    rdi = t13;

    // 0x140beb18c: mov rcx, rdi
    rcx = v4283;

    // 0x140beb18f: shr rcx, 0x3c
    rcx = t14;

    // 0x140beb193: mov rax, rdi
    rax = v4283;

    // 0x140beb196: shr rax, 0x20
    rax = t15;

    // 0x140beb19a: shr rax, cl
    rax = t16;

    // 0x140beb19d: xor rax, rdi
    rax = t17;

    // 0x140beb1a0: imul rax, rsi
    rax = t18;

    // 0x140beb1a4: xor rdx, rax
    rdx = t19;

    // 0x140beb1b1: add rbx, rdx
    rbx = t20;

    // 0x140beb1be: mov rdi, r13
    rdi = v4198;

    // 0x140beb1c1: xor rdi, rsi
    rdi = t21;

    // 0x140beb1c4: imul rdi, rsi
    rdi = t22;

    // 0x140beb1c8: mov rcx, rdi
    rcx = v4351;

    // 0x140beb1cb: shr rcx, 0x3c
    rcx = t23;

    // 0x140beb1cf: mov rdx, rdi
    rdx = v4351;

    // 0x140beb1d2: shr rdx, 0x20
    rdx = t24;

    // 0x140beb1d6: shr rdx, cl
    rdx = t25;

    // 0x140beb1d9: xor rdx, rdi
    rdx = t26;

    // 0x140beb1dc: imul rdx, rsi
    rdx = t27;

    // 0x140beb1e0: xor rdx, rax
    rdx = t28;

    // 0x140beb1ed: mov rdi, r13
    rdi = v4198;

    // 0x140beb1f0: xor rdi, rsi
    rdi = t29;

    // 0x140beb1f3: imul rdi, rsi
    rdi = t30;

    // 0x140beb1f7: mov rcx, rdi
    rcx = v4409;

    // 0x140beb1fa: shr rcx, 0x3c
    rcx = t31;

    // 0x140beb1fe: mov r8, rdi
    r8 = v4409;

    // 0x140beb201: shr r8, 0x20
    r8 = t32;

    // 0x140beb205: shr r8, cl
    r8 = t33;

    // 0x140beb212: xor rcx, rdx
    rcx = t34;

    // 0x140beb215: xor r8, rdi
    r8 = t35;

    // 0x140beb218: imul r8, rsi
    r8 = t36;

    // 0x140beb21c: xor r8, rax
    r8 = t37;

    // 0x140beb229: xor rsi, r8
    rsi = t38;

    // 0x140beb22e: or rsi, rcx
    rsi = t39;

    // 0x140beb231: sete dl
    rdx = t40;

    // 0x140beb23e: xor r13, rsi
    r13 = t41;

    // 0x140beb241: imul r13, rsi
    r13 = t42;

    // 0x140beb245: mov rcx, r13
    rcx = v4499;

    // 0x140beb248: shr rcx, 0x3c
    rcx = t43;

    // 0x140beb24c: mov rdi, r13
    rdi = v4499;

    // 0x140beb24f: shr rdi, 0x20
    rdi = t44;

    // 0x140beb253: shr rdi, cl
    rdi = t45;

    // 0x140beb256: mov r8, qword ptr [r9]
    r8 = v2710;

    // 0x140beb260: mov r15, qword ptr [r9 + 8]
    r15 = v2048;

    // 0x140beb26c: mov r8, qword ptr [r9 + 0x50]
    r8 = v2054;

    // 0x140beb277: mov r8, qword ptr [r9 + 0x100]
    r8 = v2055;

    // 0x140beb285: mov r8, qword ptr [r9 + 0x150]
    r8 = v2403;

    // 0x140beb293: mov r8, qword ptr [r9 + 0x158]
    r8 = v2059;

    // 0x140beb2a1: mov r8, qword ptr [r9 + 0x170]
    r8 = v2049;

    // 0x140beb2af: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2910;

    // 0x140beb2b3: mov r8, qword ptr [rbp - 0x80]
    r8 = v2939;

    // 0x140beb2bb: xor rdi, r13
    rdi = t46;

    // 0x140beb2be: imul rdi, rsi
    rdi = t47;

    // 0x140beb2c2: xor rdi, rax
    rdi = t48;

    // 0x140beb2d5: sete r8b
    r8 = t49;

    // 0x140beb2e3: mov rdi, r15
    rdi = v4541;

    // 0x140beb2e6: xor rdi, rsi
    rdi = t50;

    // 0x140beb2e9: imul rdi, rsi
    rdi = t51;

    // 0x140beb2ed: mov rcx, rdi
    rcx = v4684;

    // 0x140beb2f0: shr rcx, 0x3c
    rcx = t52;

    // 0x140beb2f4: mov rax, rdi
    rax = v4684;

    // 0x140beb2f7: shr rax, 0x20
    rax = t53;

    // 0x140beb2fb: shr rax, cl
    rax = t54;

    // 0x140beb2fe: and r8d, edx
    r8 = t55;

    // 0x140beb301: imul r8, rbx
    r8 = t56;

    // 0x140beb305: mov rbx, r8
    rbx = v4721;

    // 0x140beb308: xor rax, rdi
    rax = t57;

    // 0x140beb30b: imul rax, rsi
    rax = t58;

    // 0x140beb319: mov rdi, r15
    rdi = v4541;

    // 0x140beb31c: xor rdi, rdx
    rdi = t59;

    // 0x140beb31f: imul rdi, rdx
    rdi = t60;

    // 0x140beb323: mov rcx, rdi
    rcx = v4749;

    // 0x140beb326: shr rcx, 0x3c
    rcx = t61;

    // 0x140beb32a: mov rsi, rdi
    rsi = v4749;

    // 0x140beb32d: shr rsi, 0x20
    rsi = t62;

    // 0x140beb331: shr rsi, cl
    rsi = t63;

    // 0x140beb334: xor rsi, rdi
    rsi = t64;

    // 0x140beb337: imul rsi, rdx
    rsi = t65;

    // 0x140beb33b: xor rax, rsi
    rax = t66;

    // 0x140beb348: mov rdi, r15
    rdi = v4541;

    // 0x140beb34b: xor rdi, rdx
    rdi = t67;

    // 0x140beb34e: imul rdi, rdx
    rdi = t68;

    // 0x140beb352: mov rcx, rdi
    rcx = v4807;

    // 0x140beb355: shr rcx, 0x3c
    rcx = t69;

    // 0x140beb359: mov r8, rdi
    r8 = v4807;

    // 0x140beb35c: shr r8, 0x20
    r8 = t70;

    // 0x140beb360: shr r8, cl
    r8 = t71;

    // 0x140beb36d: xor rcx, rax
    rcx = t72;

    // 0x140beb370: xor r8, rdi
    r8 = t73;

    // 0x140beb373: imul r8, rdx
    r8 = t74;

    // 0x140beb377: xor r8, rsi
    r8 = t75;

    // 0x140beb384: xor rax, r8
    rax = t76;

    // 0x140beb387: or rax, rcx
    rax = t77;

    // 0x140beb394: mov rdi, r15
    rdi = v4541;

    // 0x140beb397: xor rdi, rdx
    rdi = t78;

    // 0x140beb39a: imul rdi, rdx
    rdi = t79;

    // 0x140beb39e: mov rcx, rdi
    rcx = v4890;

    // 0x140beb3a1: shr rcx, 0x3c
    rcx = t80;

    // 0x140beb3a5: mov r8, rdi
    r8 = v4890;

    // 0x140beb3a8: shr r8, 0x20
    r8 = t81;

    // 0x140beb3ac: shr r8, cl
    r8 = t82;

    // 0x140beb3af: xor r8, rdi
    r8 = t83;

    // 0x140beb3b2: imul r8, rdx
    r8 = t84;

    // 0x140beb3b6: xor r8, rsi
    r8 = t85;

    // 0x140beb3c3: xor rcx, r8
    rcx = t86;

    // 0x140beb3c6: mov r12, qword ptr [rbp - 0x88]
    r12 = v3452;

    // 0x140beb3e5: sub r11, rbx
    r11 = t87;

    // 0x140beb3e8: imul r11, rdx
    r11 = v4981;

    // 0x140beb3ec: or rcx, rax
    rcx = t88;

    // 0x140beb3ef: mov rax, qword ptr [rbp - 0x48]
    rax = v2988;

    // 0x140beb3f3: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3016;

    // 0x140beb3f7: mov rax, qword ptr [rcx + rax]
    rax = v4621;

    // 0x140beb402: mov rax, qword ptr [rbp - 0x38]
    rax = v3065;

    // 0x140beb406: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3093;

    // 0x140beb40a: mov rax, qword ptr [rcx + rax]
    rax = v4621;

    // 0x140beb415: mov rax, qword ptr [rbp - 0x20]
    rax = v3142;

    // 0x140beb419: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3170;

    // 0x140beb41d: mov rax, qword ptr [rcx + rax]
    rax = v4621;

    // 0x140beb428: mov rax, qword ptr [rbp - 0x78]
    rax = v3219;

    // 0x140beb42c: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3247;

    // 0x140beb430: mov rax, qword ptr [rcx + rax]
    rax = v4621;

    // 0x140beb438: mov rax, qword ptr [rbp - 0x60]
    rax = v3307;

    // 0x140beb43c: mov rcx, qword ptr [rbp - 8]
    rcx = v3335;

    // 0x140beb440: mov rax, qword ptr [rcx + rax]
    rax = v4621;

    // 0x140beb448: mov rax, qword ptr [rbp - 0x50]
    rax = v3510;

    // 0x140beb44c: mov r10, qword ptr [r10 + rax]
    r10 = v4621;

    // 0x140beb456: sete r13b
    r13 = t89;

    // 0x140beb45a: and r13d, r14d
    r13 = t90;

    // 0x140beb467: mov rdx, r15
    rdx = v4541;

    // 0x140beb46a: xor rdx, rax
    rdx = t91;

    // 0x140beb46d: imul rdx, rax
    rdx = t92;

    // 0x140beb471: mov rcx, rdx
    rcx = v5112;

    // 0x140beb474: shr rcx, 0x3c
    rcx = t93;

    // 0x140beb478: mov r8, rdx
    r8 = v5112;

    // 0x140beb47b: shr r8, 0x20
    r8 = t94;

    // 0x140beb47f: shr r8, cl
    r8 = t95;

    // 0x140beb482: xor r8, rdx
    r8 = t96;

    // 0x140beb485: imul r8, rax
    r8 = t97;

    // 0x140beb489: xor r8, rsi
    r8 = t98;

    // 0x140beb490: add r11, rbx
    r11 = t99;

    // 0x140beb493: mov rax, r8
    rax = v5152;

    // 0x140beb496: sub rax, r11
    rax = t100;

    // 0x140beb4a3: add r14, rax
    r14 = t101;

    // 0x140beb4b0: mov rsi, r10
    rsi = v5087;

    // 0x140beb4ba: mov rcx, rsi
    rcx = v5209;

    // 0x140beb4c1: mov rax, rsi
    rax = v5209;

    // 0x140beb4cb: imul r14, r13
    r14 = t102;

    // 0x140beb4d3: add r14, r11
    r14 = t103;

    // 0x140beb4e7: mov rdi, r10
    rdi = v5087;

    // 0x140beb4f1: mov rcx, rdi
    rcx = v5283;

    // 0x140beb4f8: mov rdx, rdi
    rdx = v5283;

    // 0x140beb516: mov rdi, r10
    rdi = v5087;

    // 0x140beb520: mov rcx, rdi
    rcx = v5341;

    // 0x140beb527: mov r8, rdi
    r8 = v5341;

    // 0x140beb558: mov r11, qword ptr [rbp - 0x28]
    r11 = v3454;

    // 0x140beb55f: mov rdi, r14
    rdi = v5253;

    // 0x140beb562: neg rdi
    rdi = t104;

    // 0x140beb56f: sub rsi, r14
    rsi = t105;

    // 0x140beb57a: imul rsi, r8
    rsi = v5429;

    // 0x140beb58e: mov r9, r10
    r9 = v5087;

    // 0x140beb591: mov rbx, r10
    rbx = v5087;

    // 0x140beb59f: mov rcx, r9
    rcx = v5487;

    // 0x140beb5a6: mov r10, r9
    r10 = v5487;

    // 0x140beb5d1: mov r10, r8
    r10 = v5558;

    // 0x140beb5de: mov r9, rbx
    r9 = v5467;

    // 0x140beb5e8: mov rcx, r9
    rcx = v5573;

    // 0x140beb5ef: mov r11, r9
    r11 = v5573;

    // 0x140beb611: mov rcx, rdi
    rcx = v5419;

    // 0x140beb614: sub rcx, rsi
    rcx = t106;

    // 0x140beb621: add rax, rcx
    rax = t107;

    // 0x140beb624: add rax, r11
    rax = t108;

    // 0x140beb62b: sub rdi, rsi
    rdi = t109;

    // 0x140beb62e: sub rdi, rax
    rdi = v5683;

    // 0x140beb63b: add r8, rdi
    r8 = t110;

    // 0x140beb648: mov rbx, qword ptr [rbp - 0x90]
    rbx = v4556;

    // 0x140beb64f: mov r9, rbx
    r9 = v5711;

    // 0x140beb652: xor r9, rdi
    r9 = t111;

    // 0x140beb655: imul r9, rdi
    r9 = t112;

    // 0x140beb659: mov rcx, r9
    rcx = v5722;

    // 0x140beb65c: shr rcx, 0x3c
    rcx = t113;

    // 0x140beb660: mov rdx, r9
    rdx = v5722;

    // 0x140beb663: shr rdx, 0x20
    rdx = t114;

    // 0x140beb667: shr rdx, cl
    rdx = t115;

    // 0x140beb66a: xor rdx, r9
    rdx = t116;

    // 0x140beb677: mov r11, rbx
    r11 = v5711;

    // 0x140beb67a: xor r11, r10
    r11 = t117;

    // 0x140beb67d: imul r11, r10
    r11 = t118;

    // 0x140beb681: mov rcx, r11
    rcx = v5769;

    // 0x140beb684: shr rcx, 0x3c
    rcx = t119;

    // 0x140beb688: mov r9, r11
    r9 = v5769;

    // 0x140beb68b: shr r9, 0x20
    r9 = t120;

    // 0x140beb68f: shr r9, cl
    r9 = t121;

    // 0x140beb692: imul rdx, rdi
    rdx = t122;

    // 0x140beb696: xor r9, r11
    r9 = t123;

    // 0x140beb699: imul r9, r10
    r9 = t124;

    // 0x140beb69d: xor rdx, r9
    rdx = t125;

    // 0x140beb6aa: mov r10, rbx
    r10 = v5711;

    // 0x140beb6ad: xor r10, rdi
    r10 = t126;

    // 0x140beb6b0: imul r10, rdi
    r10 = t127;

    // 0x140beb6b4: mov rcx, r10
    rcx = v5831;

    // 0x140beb6b7: shr rcx, 0x3c
    rcx = t128;

    // 0x140beb6bb: mov r11, r10
    r11 = v5831;

    // 0x140beb6be: shr r11, 0x20
    r11 = t129;

    // 0x140beb6c2: shr r11, cl
    r11 = t130;

    // 0x140beb6cf: xor rcx, rdx
    rcx = t131;

    // 0x140beb6d2: xor r11, r10
    r11 = t132;

    // 0x140beb6d5: imul r11, rdi
    r11 = t133;

    // 0x140beb6d9: xor r11, r9
    r11 = t134;

    // 0x140beb6e6: xor rdx, r11
    rdx = t135;

    // 0x140beb6e9: or rdx, rcx
    rdx = t136;

    // 0x140beb6f6: mov r10, rbx
    r10 = v5711;

    // 0x140beb6f9: xor r10, rdi
    r10 = t137;

    // 0x140beb6fc: imul r10, rdi
    r10 = t138;

    // 0x140beb700: mov rcx, r10
    rcx = v5914;

    // 0x140beb703: shr rcx, 0x3c
    rcx = t139;

    // 0x140beb707: mov r11, r10
    r11 = v5914;

    // 0x140beb70a: shr r11, 0x20
    r11 = t140;

    // 0x140beb70e: shr r11, cl
    r11 = t141;

    // 0x140beb711: xor r11, r10
    r11 = t142;

    // 0x140beb714: imul r11, rdi
    r11 = t143;

    // 0x140beb718: xor r11, r9
    r11 = t144;

    // 0x140beb725: xor rcx, r11
    rcx = t145;

    // 0x140beb728: mov r10, qword ptr [rbp - 0xd0]
    r10 = v3576;

    // 0x140beb73d: imul r8, rdi
    r8 = v5701;

    // 0x140beb744: or rcx, rdx
    rcx = t146;

    // 0x140beb747: sete r12b
    r12 = t147;

    // 0x140beb755: mov rdi, rbx
    rdi = v5711;

    // 0x140beb758: xor rdi, rdx
    rdi = t148;

    // 0x140beb75b: imul rdi, rdx
    rdi = t149;

    // 0x140beb75f: mov rcx, rdi
    rcx = v6025;

    // 0x140beb762: shr rcx, 0x3c
    rcx = t150;

    // 0x140beb766: mov rbx, rdi
    rbx = v6025;

    // 0x140beb769: shr rbx, 0x20
    rbx = t151;

    // 0x140beb76d: shr rbx, cl
    rbx = t152;

    // 0x140beb770: and r12d, r10d
    r12 = t153;

    // 0x140beb773: xor rbx, rdi
    rbx = t154;

    // 0x140beb776: imul rbx, rdx
    rbx = t155;

    // 0x140beb77a: xor rbx, r9
    rbx = t156;

    // 0x140beb781: mov rcx, rbx
    rcx = v6073;

    // 0x140beb784: sub rcx, r14
    rcx = t157;

    // 0x140beb787: sub rcx, rsi
    rcx = t158;

    // 0x140beb78a: sub rcx, r8
    rcx = t159;

    // 0x140beb78d: sub rcx, rax
    rcx = v6109;

    // 0x140beb79a: add rdx, rcx
    rdx = t160;

    // 0x140beb79d: add r14, qword ptr [rbp - 0xb8]
    r14 = t161;

    // 0x140beb7a4: add r14, rsi
    r14 = t162;

    // 0x140beb7a7: add r14, rax
    r14 = v6143;

    // 0x140beb7aa: add r14, r8
    r14 = t163;

    // 0x140beb7ad: imul rdx, r12
    rdx = t164;

    // 0x140beb7bb: add r14, rax
    r14 = t165;

    // 0x140beb7be: add r14, rdx
    r14 = t166;

    // 0x140beb7d3: imul rdx, r15
    rdx = t167;

    // 0x140beb7d7: or r13, qword ptr [rbp - 0x10]
    r13 = t168;

    // 0x140beb7db: mov r14, r13
    r14 = v6208;

    // 0x140beb7de: mov r11, r13
    r11 = v6208;

    // 0x140beb7e1: imul r14, r15
    r14 = t169;

    // 0x140beb7ef: mov rax, r14
    rax = v6219;

    // 0x140beb7f2: imul rax, rcx
    rax = t170;

    // 0x140beb7f6: add rax, rdx
    rax = t171;

    // 0x140beb7f9: mov r13, qword ptr [rbp - 0xa8]
    r13 = v4595;

    // 0x140beb800: mov esi, r13d
    rsi = t172;

    // 0x140beb803: and esi, 0x38dd7f13
    rsi = t173;

    // 0x140beb809: add esi, esi
    rsi = t174;

    // 0x140beb815: lea rdx, [rdi + r13]
    rdx = t175;

    // 0x140beb819: mov r9, rdx
    r9 = v6263;

    // 0x140beb81c: sub rdx, rsi
    rdx = t176;

    // 0x140beb823: imul r10, r15
    r10 = t177;

    // 0x140beb831: and r9, rbx
    r9 = t178;

    // 0x140beb834: mov rsi, r13
    rsi = v6239;

    // 0x140beb837: shr rsi, 0x22
    rsi = t179;

    // 0x140beb83b: shr r13, 0x21
    r13 = t180;

    // 0x140beb83f: and r13d, 0xcb3629d
    r13 = t181;

    // 0x140beb849: adc esi, 0
    rsi = t182;

    // 0x140beb84c: and rdx, rbx
    rdx = t183;

    // 0x140beb852: sbb esi, r13d
    rsi = t184;

    // 0x140beb855: add esi, 0x2659b14e
    rsi = t185;

    // 0x140beb85b: shl rsi, 0x22
    rsi = t186;

    // 0x140beb85f: or rsi, rdx
    rsi = t187;

    // 0x140beb862: imul r14, r8
    r14 = t188;

    // 0x140beb866: add r10, r14
    r10 = t189;

    // 0x140beb873: imul rdx, rsi
    rdx = t190;

    // 0x140beb877: add rsi, r10
    rsi = t191;

    // 0x140beb87a: add rdx, r10
    rdx = t192;

    // 0x140beb887: mov r9, qword ptr [rbp - 0x88]
    r9 = v3452;

    // 0x140beb898: add rdi, r10
    rdi = t193;

    // 0x140beb89b: mov r13, qword ptr [rbp - 0x30]
    r13 = v5437;

    // 0x140beb89f: imul rsi, r13
    rsi = v6396;

    // 0x140beb8a3: sub rdx, rsi
    rdx = t194;

    // 0x140beb8a6: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5604;

    // 0x140beb8ae: sub rdi, rsi
    rdi = t195;

    // 0x140beb8b1: sub rdi, rdx
    rdi = v6459;

    // 0x140beb8be: add r8, rdi
    r8 = t196;

    // 0x140beb8c1: imul r15, rcx
    r15 = t197;

    // 0x140beb8c5: add rax, rsi
    rax = t198;

    // 0x140beb8c8: sub r14, rsi
    r14 = t199;

    // 0x140beb8cb: add r14, r15
    r14 = t200;

    // 0x140beb8ce: add rax, rdx
    rax = v6489;

    // 0x140beb8d1: sub r14, rdx
    r14 = v6505;

    // 0x140beb8d4: mov r15, qword ptr [rbp - 0x20]
    r15 = v5981;

    // 0x140beb8d8: imul r8, r15
    r8 = v6477;

    // 0x140beb8dc: add rax, r8
    rax = t201;

    // 0x140beb8df: sub r14, r8
    r14 = t202;

    // 0x140beb8e2: mov r8, r12
    r8 = v6055;

    // 0x140beb8e9: imul r14, r12
    r14 = t203;

    // 0x140beb8ed: add r14, rax
    r14 = t204;

    // 0x140beb8f0: mov r12, qword ptr [rbp - 0x68]
    r12 = v4543;

    // 0x140beb8f4: mov rdx, qword ptr [rbp - 0x58]
    rdx = v5055;

    // 0x140beb8fb: mov rax, r12
    rax = v6580;

    // 0x140beb8fe: mov r10, r11
    r10 = v6217;

    // 0x140beb901: imul rax, r11
    rax = t205;

    // 0x140beb90f: mov rsi, r9
    rsi = v6414;

    // 0x140beb918: mov r9, rdx
    r9 = v6578;

    // 0x140beb91b: sub rcx, rax
    rcx = t206;

    // 0x140beb928: add rdx, rcx
    rdx = t207;

    // 0x140beb92b: lea rcx, [rax + r9]
    rcx = t208;

    // 0x140beb92f: sub r12, rax
    r12 = t209;

    // 0x140beb932: imul rdx, r13
    rdx = v6627;

    // 0x140beb936: add rcx, rdx
    rcx = t210;

    // 0x140beb939: sub r12, rdx
    r12 = t211;

    // 0x140beb93c: mov rdx, r8
    rdx = v6551;

    // 0x140beb93f: or rdx, r15
    rdx = t212;

    // 0x140beb942: mov rdi, rbx
    rdi = v6453;

    // 0x140beb945: mov rax, rbx
    rax = v6453;

    // 0x140beb948: or rax, rdx
    rax = v6667;

    // 0x140beb94b: mov rbx, rdx
    rbx = v6667;

    // 0x140beb94e: imul r12, rax
    r12 = t213;

    // 0x140beb952: mov r8, rax
    r8 = v6678;

    // 0x140beb959: add r12, rcx
    r12 = t214;

    // 0x140beb95c: mov r11, qword ptr [rbp - 0x90]
    r11 = v4556;

    // 0x140beb963: mov rdx, qword ptr [rbp - 8]
    rdx = v5072;

    // 0x140beb967: sub r11, rdx
    r11 = t215;

    // 0x140beb96a: mov rax, r11
    rax = v6716;

    // 0x140beb96d: imul rax, r10
    rax = t216;

    // 0x140beb971: mov r9, r10
    r9 = v6590;

    // 0x140beb988: mov rsi, rdx
    rsi = v6714;

    // 0x140beb98b: sub rcx, rax
    rcx = t217;

    // 0x140beb998: add rdx, rcx
    rdx = t218;

    // 0x140beb99b: lea rcx, [rax + rsi]
    rcx = t219;

    // 0x140beb99f: sub r11, rax
    r11 = t220;

    // 0x140beb9a2: imul rdx, r13
    rdx = v6772;

    // 0x140beb9a6: add rcx, rdx
    rcx = t221;

    // 0x140beb9a9: sub r11, rdx
    r11 = t222;

    // 0x140beb9ac: imul r11, r8
    r11 = t223;

    // 0x140beb9b0: add r11, rcx
    r11 = t224;

    // 0x140beb9b3: mov rax, qword ptr [rbp - 0xa0]
    rax = v3456;

    // 0x140beb9ba: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v5038;

    // 0x140beb9c1: sub rax, rdx
    rax = t225;

    // 0x140beb9c4: mov r8, qword ptr [rbp - 0x10]
    r8 = v4950;

    // 0x140beb9c8: or r8, r13
    r8 = v6834;

    // 0x140beb9cb: or r8, qword ptr [rbp - 0x48]
    r8 = t226;

    // 0x140beb9cf: or r8, rbx
    r8 = t227;

    // 0x140beb9d6: or r8, rdi
    r8 = v6850;

    // 0x140beb9dd: mov r10, rdi
    r10 = v6674;

    // 0x140beb9e0: imul rax, r8
    rax = t228;

    // 0x140beb9e4: add rax, rdx
    rax = t229;

    // 0x140beb9ee: or r9, r13
    r9 = t230;

    // 0x140beb9f1: mov rcx, r9
    rcx = v6911;

    // 0x140beb9f4: mov rdi, qword ptr [rbp - 0x98]
    rdi = v2792;

    // 0x140beb9fb: imul rcx, rdi
    rcx = t231;

    // 0x140beba09: mov rax, rcx
    rax = v6922;

    // 0x140beba0c: imul rax, rdx
    rax = t232;

    // 0x140beba10: add rax, qword ptr [rbp - 0x110]
    rax = t233;

    // 0x140beba21: imul rcx, rsi
    rcx = t234;

    // 0x140beba37: add rsi, rcx
    rsi = t235;

    // 0x140beba3a: add rdi, rcx
    rdi = t236;

    // 0x140beba3d: mov rcx, rdi
    rcx = v6966;

    // 0x140beba44: add rax, rsi
    rax = v6934;

    // 0x140beba47: sub rcx, rsi
    rcx = v6974;

    // 0x140beba4a: imul rcx, rbx
    rcx = t237;

    // 0x140beba4e: add rcx, rax
    rcx = t238;

    // 0x140beba66: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3702;

    // 0x140beba7f: mov rdx, r9
    rdx = v7029;

    // 0x140beba86: add rdx, rcx
    rdx = v7025;

    // 0x140beba9b: add rax, r9
    rax = v7049;

    // 0x140bebaa2: add rdx, rax
    rdx = v7067;

    // 0x140bebaa5: sub r9, rax
    r9 = v7049;

    // 0x140bebab0: add rax, qword ptr [rbp - 0xe8]
    rax = v4121;

    // 0x140bebab7: add rax, r9
    rax = v7093;

    // 0x140bebabe: add rdi, r9
    rdi = v7079;

    // 0x140bebac1: imul rax, r15
    rax = v7101;

    // 0x140bebac5: add rdx, rax
    rdx = v7121;

    // 0x140bebacb: imul rdi, qword ptr [rbp - 0x28]
    rdi = t239;

    // 0x140bebad0: add rdi, rdx
    rdi = t240;

    // 0x140bebad3: mov r13, qword ptr [rbp - 0x40]
    r13 = v5087;

    // 0x140bebae1: mov rcx, r13
    rcx = v7153;

    // 0x140bebae7: mov r8, r13
    r8 = v7153;

    // 0x140bebaea: mov rdx, r13
    rdx = v7153;

    // 0x140bebb14: mov rbx, r10
    rbx = v7209;

    // 0x140bebb1b: mov r9, rdx
    r9 = v7184;

    // 0x140bebb22: mov rsi, rdx
    rsi = v7184;

    // 0x140bebb43: mov r13, r15
    r13 = v7186;

    // 0x140bebb50: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3663;

    // 0x140bebb57: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3750;

    // 0x140bebb5e: mov r15, qword ptr [rbp - 0xf8]
    r15 = v4242;

    // 0x140bebb79: mov r15, qword ptr [rbp - 0xb0]
    r15 = v2673;

    // 0x140bebb80: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6181;

    // 0x140bebb93: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v6892;

    // 0x140bebba1: mov rcx, qword ptr [rbp - 0x98]
    rcx = v7000;

    // 0x140bebbc4: mov rcx, rax
    rcx = v7455;

    // 0x140bebbf7: or rcx, rsi
    rcx = v7517;

    // 0x140bebc04: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3452;

    // 0x140bebc25: mov rdi, qword ptr [rbp - 0x130]
    rdi = v3422;

    // 0x140bebc2c: or rdi, rsi
    rdi = v7591;

    // 0x140bebc2f: or rdi, qword ptr [rbp - 0x58]
    rdi = v6685;

    // 0x140bebc33: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5604;

    // 0x140bebc37: or rdi, rdx
    rdi = v7607;

    // 0x140bebc3a: mov r8, qword ptr [rbp - 0x100]
    r8 = v4569;

    // 0x140bebc41: sub r8, rcx
    r8 = t241;

    // 0x140bebc44: imul r8, rdi
    r8 = t242;

    // 0x140bebc48: add r8, rcx
    r8 = t243;

    // 0x140bebc52: mov r13, qword ptr [rbp - 0x40]
    r13 = v5087;

    // 0x140bebc66: mov r11, qword ptr [rbp - 0x108]
    r11 = v4582;

    // 0x140bebc6d: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v5004;

    // 0x140bebc74: sub r11, rdi
    r11 = t244;

    // 0x140bebc77: mov rax, qword ptr [rbp - 0x50]
    rax = v6590;

    // 0x140bebc7b: imul r8, rax
    r8 = t245;

    // 0x140bebc89: imul rcx, rax
    rcx = t246;

    // 0x140bebc9e: imul rbx, rax
    rbx = t247;

    // 0x140bebca2: imul rax, r11
    rax = t248;

    // 0x140bebca6: mov r9, qword ptr [rbp - 0xc0]
    r9 = v3702;

    // 0x140bebcb0: add rdi, rax
    rdi = t249;

    // 0x140bebcb3: sub r9, rax
    r9 = t250;

    // 0x140bebcb6: sub r11, rax
    r11 = t251;

    // 0x140bebcb9: mov rax, r11
    rax = v7744;

    // 0x140bebcbc: mov r12, qword ptr [rbp - 0x30]
    r12 = v5437;

    // 0x140bebcc0: imul r9, r12
    r9 = v7736;

    // 0x140bebcc4: add rdi, r9
    rdi = t252;

    // 0x140bebcc7: sub rax, r9
    rax = t253;

    // 0x140bebcca: imul rax, qword ptr [rbp - 0x68]
    rax = t254;

    // 0x140bebccf: add rax, rdi
    rax = t255;

    // 0x140bebcd9: mov rax, qword ptr [rbp - 0xa8]
    rax = v4595;

    // 0x140bebce0: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v5021;

    // 0x140bebce7: sub rax, rdi
    rax = t256;

    // 0x140bebcea: imul rax, qword ptr [rbp - 8]
    rax = t257;

    // 0x140bebcef: add rax, rdi
    rax = t258;

    // 0x140bebcf9: mov rax, qword ptr [rbp - 0x138]
    rax = v3546;

    // 0x140bebd00: or rax, rsi
    rax = v7591;

    // 0x140bebd03: mov rsi, qword ptr [rbp - 0x90]
    rsi = v4556;

    // 0x140bebd0a: mov rdi, qword ptr [rbp - 0x118]
    rdi = v4608;

    // 0x140bebd11: sub rdi, rsi
    rdi = t259;

    // 0x140bebd14: mov r14, qword ptr [rbp - 0x28]
    r14 = v6055;

    // 0x140bebd18: or rax, r14
    rax = v7855;

    // 0x140bebd1b: imul rax, rdi
    rax = t260;

    // 0x140bebd1f: add rax, rsi
    rax = t261;

    // 0x140bebd29: mov r11, qword ptr [rbp - 0xb8]
    r11 = v4528;

    // 0x140bebd30: mov rax, r11
    rax = v7887;

    // 0x140bebd36: lea rsi, [r8 + r13]
    rsi = t262;

    // 0x140bebd3a: sub rax, r8
    rax = t263;

    // 0x140bebd47: add rdi, rax
    rdi = t264;

    // 0x140bebd4a: add rdi, qword ptr [rbp - 0x70]
    rdi = t265;

    // 0x140bebd4e: add rax, qword ptr [rbp - 0x60]
    rax = t266;

    // 0x140bebd56: mov r13, rdx
    r13 = v7614;

    // 0x140bebd59: add rsi, rdi
    rsi = v7899;

    // 0x140bebd5c: sub rax, rdi
    rax = v7927;

    // 0x140bebd69: add rdi, rax
    rdi = t267;

    // 0x140bebd6c: imul rdi, r14
    rdi = t268;

    // 0x140bebd70: add rdi, rsi
    rdi = t269;

    // 0x140bebd7a: mov r9, qword ptr [rbp - 0xc8]
    r9 = v4141;

    // 0x140bebd81: mov rsi, r11
    rsi = v7887;

    // 0x140bebda4: imul rdi, qword ptr [rbp - 0x10]
    rdi = v8022;

    // 0x140bebda9: add rsi, qword ptr [rbp - 0x78]
    rsi = t270;

    // 0x140bebdad: sub rsi, rdi
    rsi = t271;

    // 0x140bebdba: add r8, rsi
    r8 = t272;

    // 0x140bebdbd: imul r8, qword ptr [rbp - 0x48]
    r8 = t273;

    // 0x140bebdd2: add rdx, r8
    rdx = t274;

    // 0x140bebddc: add rax, qword ptr [rbp - 0x80]
    rax = t275;

    // 0x140bebdf1: mov rdi, rbx
    rdi = v7710;

    // 0x140bebdf4: add rax, rbx
    rax = t276;

    // 0x140bebdf7: imul rax, r12
    rax = v8124;

    // 0x140bebdfb: sub rdi, rax
    rdi = t277;

    // 0x140bebe08: add rdx, rdi
    rdx = t278;

    // 0x140bebe0b: add rdx, 0x37898
    rdx = t279;

    // 0x140bebe16: sub rdi, rdx
    rdi = v8136;

    // 0x140bebe23: add rsi, rdi
    rsi = t280;

    // 0x140bebe26: imul rsi, qword ptr [rbp - 0x20]
    rsi = v8176;

    // 0x140bebe2b: sub rdi, rsi
    rdi = t281;

    // 0x140bebe2e: mov r8, rdi
    r8 = v8188;

    // 0x140bebe3b: add rdi, r8
    rdi = t282;

    // 0x140bebe3e: imul rdi, r14
    rdi = t283;

    // 0x140bebe42: add rcx, r9
    rcx = t284;

    // 0x140bebe45: add rcx, rax
    rcx = t285;

    // 0x140bebe48: add rcx, rdx
    rcx = v8220;

    // 0x140bebe4b: add rcx, rsi
    rcx = t286;

    // 0x140bebe4e: add rcx, rdi
    rcx = t287;

    // 0x140bebe5b: add rax, rcx
    rax = t288;

    // 0x140bebe5e: add rax, qword ptr [rbp - 0x38]
    rax = t289;

    // 0x140bebe62: mov r12, r15
    r12 = v7350;

    // 0x140bebe6c: pop rbp
    rbp = v2057;

    // 0x140429819: mov rsp, r12
    rsp = v8270;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6568;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6704;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6814;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7398;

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
    rax = v7145;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7637;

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
    rbx = v7780;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7815;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7868;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140429829: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t290;
    *(uint8_t*)0x7fff001fee4e = t291;
    *(uint8_t*)0x7fff001fee4d = t292;
    *(uint8_t*)0x7fff001fee4c = t293;
    *(uint8_t*)0x7fff001fee4b = t294;
    *(uint8_t*)0x7fff001fee4a = t295;
    *(uint8_t*)0x7fff001fee49 = t296;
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
    *(uint8_t*)0x7fff001fee77 = t297;
    *(uint8_t*)0x7fff001fee76 = t298;
    *(uint8_t*)0x7fff001fee75 = t299;
    *(uint8_t*)0x7fff001fee74 = t300;
    *(uint8_t*)0x7fff001fee73 = t301;
    *(uint8_t*)0x7fff001fee72 = t302;
    *(uint8_t*)0x7fff001fee71 = t303;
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
    *(uint8_t*)0x7fff001fee97 = t304;
    *(uint8_t*)0x7fff001fee96 = t305;
    *(uint8_t*)0x7fff001fee95 = t306;
    *(uint8_t*)0x7fff001fee94 = t307;
    *(uint8_t*)0x7fff001fee93 = t308;
    *(uint8_t*)0x7fff001fee92 = t309;
    *(uint8_t*)0x7fff001fee91 = t310;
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
    *(uint8_t*)0x7fff001feecf = t311;
    *(uint8_t*)0x7fff001feece = t312;
    *(uint8_t*)0x7fff001feecd = t313;
    *(uint8_t*)0x7fff001feecc = t314;
    *(uint8_t*)0x7fff001feecb = t315;
    *(uint8_t*)0x7fff001feeca = t316;
    *(uint8_t*)0x7fff001feec9 = t317;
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
    *(uint8_t*)0x7fff001fee27 = t318;
    *(uint8_t*)0x7fff001fee26 = t319;
    *(uint8_t*)0x7fff001fee25 = t320;
    *(uint8_t*)0x7fff001fee24 = t321;
    *(uint8_t*)0x7fff001fee23 = t322;
    *(uint8_t*)0x7fff001fee22 = t323;
    *(uint8_t*)0x7fff001fee21 = t324;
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
    *(uint8_t*)0x7fff001fef2f = t325;
    *(uint8_t*)0x7fff001fef2e = t326;
    *(uint8_t*)0x7fff001fef2d = t327;
    *(uint8_t*)0x7fff001fef2c = t328;
    *(uint8_t*)0x7fff001fef2b = t329;
    *(uint8_t*)0x7fff001fef2a = t330;
    *(uint8_t*)0x7fff001fef29 = t331;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t332;
    *(uint8_t*)0x7fff001fef3e = t333;
    *(uint8_t*)0x7fff001fef3d = t334;
    *(uint8_t*)0x7fff001fef3c = t335;
    *(uint8_t*)0x7fff001fef3b = t336;
    *(uint8_t*)0x7fff001fef3a = t337;
    *(uint8_t*)0x7fff001fef39 = t338;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t339;
    *(uint8_t*)0x7fff001fef46 = t340;
    *(uint8_t*)0x7fff001fef45 = t341;
    *(uint8_t*)0x7fff001fef44 = t342;
    *(uint8_t*)0x7fff001fef43 = t343;
    *(uint8_t*)0x7fff001fef42 = t344;
    *(uint8_t*)0x7fff001fef41 = t345;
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
    *(uint8_t*)0x7fff001fef67 = t346;
    *(uint8_t*)0x7fff001fef66 = t347;
    *(uint8_t*)0x7fff001fef65 = t348;
    *(uint8_t*)0x7fff001fef64 = t349;
    *(uint8_t*)0x7fff001fef63 = t350;
    *(uint8_t*)0x7fff001fef62 = t351;
    *(uint8_t*)0x7fff001fef61 = t352;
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
    *(uint8_t*)0x7fff001fef97 = t353;
    *(uint8_t*)0x7fff001fef96 = t354;
    *(uint8_t*)0x7fff001fef95 = t355;
    *(uint8_t*)0x7fff001fef94 = t356;
    *(uint8_t*)0x7fff001fef93 = t357;
    *(uint8_t*)0x7fff001fef92 = t358;
    *(uint8_t*)0x7fff001fef91 = t359;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t360;
    *(uint8_t*)0x7fff001fef9e = t361;
    *(uint8_t*)0x7fff001fef9d = t362;
    *(uint8_t*)0x7fff001fef9c = t363;
    *(uint8_t*)0x7fff001fef9b = t364;
    *(uint8_t*)0x7fff001fef9a = t365;
    *(uint8_t*)0x7fff001fef99 = t366;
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
    *(uint8_t*)0x7fff001fefb7 = t367;
    *(uint8_t*)0x7fff001fefb6 = t368;
    *(uint8_t*)0x7fff001fefb5 = t369;
    *(uint8_t*)0x7fff001fefb4 = t370;
    *(uint8_t*)0x7fff001fefb3 = t371;
    *(uint8_t*)0x7fff001fefb2 = t372;
    *(uint8_t*)0x7fff001fefb1 = t373;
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

    // 0x14041c47a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1419d9e9a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1419d9eab: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140bead39: push rbp
    *(uint8_t*)0x7fff001fee37 = t346;
    *(uint8_t*)0x7fff001fee36 = t347;
    *(uint8_t*)0x7fff001fee35 = t348;
    *(uint8_t*)0x7fff001fee34 = t349;
    *(uint8_t*)0x7fff001fee33 = t350;
    *(uint8_t*)0x7fff001fee32 = t351;
    *(uint8_t*)0x7fff001fee31 = t352;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140bead66: mov qword ptr [rbp - 0x98], rbx
    *(uint64_t*)0x7fff001fed98 = v2792;

    // 0x140bead8e: cmp rdx, 0x40
    *(bytes<0>*)<sym> = 0x3b91ff000;

    // 0x140beadad: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x4b19f2536bef6f80;

    // 0x140beadd5: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v2910;

    // 0x140beade3: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v2939;

    // 0x140beadee: cmp rdx, 0x48
    *(bytes<0>*)<sym> = 0x3b91ff000;

    // 0x140beae00: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v2988;

    // 0x140beae0e: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3016;

    // 0x140beae19: cmp rdx, 0x50
    *(bytes<0>*)<sym> = 0x3b91ff000;

    // 0x140beae2b: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v3065;

    // 0x140beae39: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3093;

    // 0x140beae44: cmp rdx, 0x58
    *(bytes<0>*)<sym> = 0x3b91ff000;

    // 0x140beae56: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v3142;

    // 0x140beae64: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3170;

    // 0x140beae6f: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x60;

    // 0x140beae80: mov qword ptr [rbp - 0x78], r10
    *(uint64_t*)0x7fff001fedb8 = v3219;

    // 0x140beae8e: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v3247;

    // 0x140beae96: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = 0x7;
    *(uint8_t*)0x7fff001fed26 = 0x74;
    *(uint8_t*)0x7fff001fed25 = 0x9f;
    *(uint8_t*)0x7fff001fed24 = 0x17;
    *(uint8_t*)0x7fff001fed23 = 0xb9;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xf0;
    *(uint64_t*)0x7fff001fed20 = v2830;

    // 0x140beaea0: cmp rdx, 0x68
    *(bytes<0>*)<sym> = 0x3b91ff000;

    // 0x140beaeb2: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v3307;

    // 0x140beaec0: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v3335;

    // 0x140beaecb: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x70;

    // 0x140beaef1: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x429a0c3be462c015;

    // 0x140beaef8: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3422;

    // 0x140beaf0c: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x429a0c3be462c016;

    // 0x140beaf1e: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t374;
    *(uint8_t*)0x7fff001fed96 = t375;
    *(uint8_t*)0x7fff001fed95 = t376;
    *(uint8_t*)0x7fff001fed94 = t377;
    *(uint8_t*)0x7fff001fed93 = t378;
    *(uint8_t*)0x7fff001fed92 = t379;
    *(uint8_t*)0x7fff001fed91 = t380;
    *(uint64_t*)0x7fff001fed90 = v3456;

    // 0x140beaf35: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v3454;

    // 0x140beaf3c: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t381;
    *(uint8_t*)0x7fff001fede6 = t382;
    *(uint8_t*)0x7fff001fede5 = t383;
    *(uint8_t*)0x7fff001fede4 = t384;
    *(uint8_t*)0x7fff001fede3 = t385;
    *(uint8_t*)0x7fff001fede2 = t386;
    *(uint8_t*)0x7fff001fede1 = t387;
    *(uint64_t*)0x7fff001fede0 = v3510;

    // 0x140beaf4c: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x16158134fc62c937;

    // 0x140beaf53: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3546;

    // 0x140beaf67: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x16158134fc62c938;

    // 0x140beafa4: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0xda;
    *(uint8_t*)0x7fff001fedae = 0x3;
    *(uint8_t*)0x7fff001fedad = 0xeb;
    *(uint8_t*)0x7fff001fedac = 0xc3;
    *(uint8_t*)0x7fff001fedab = 0x79;
    *(uint8_t*)0x7fff001fedaa = 0x2f;
    *(uint8_t*)0x7fff001feda9 = 0xcd;
    *(uint64_t*)0x7fff001feda8 = v3452;

    // 0x140beafb5: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0xba;
    *(uint8_t*)0x7fff001fed0e = 0x2b;
    *(uint8_t*)0x7fff001fed0d = 0xe7;
    *(uint8_t*)0x7fff001fed0c = 0x9c;
    *(uint8_t*)0x7fff001fed0b = 0x98;
    *(uint8_t*)0x7fff001fed0a = 0xd;
    *(uint8_t*)0x7fff001fed09 = 0xc0;
    *(uint64_t*)0x7fff001fed08 = v3663;

    // 0x140beafd7: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3702;

    // 0x140beb00e: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3576;

    // 0x140beb015: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0x45;
    *(uint8_t*)0x7fff001fed16 = 0xd4;
    *(uint8_t*)0x7fff001fed15 = 0x98;
    *(uint8_t*)0x7fff001fed14 = 0x62;
    *(uint8_t*)0x7fff001fed13 = 0x68;
    *(uint8_t*)0x7fff001fed12 = 0x12;
    *(uint8_t*)0x7fff001fed11 = 0x2f;
    *(uint64_t*)0x7fff001fed10 = v3750;

    // 0x140beb034: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x140beb078: cmp edi, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140beb07e: cmp r12d, esi
    *(bytes<0>*)<sym> = 0x121b7e;

    // 0x140beb0b7: test ebx, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140beb0c6: cmp esi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140beb0d0: cmp eax, r15d
    *(bytes<0>*)<sym> = 0x116d8a;

    // 0x140beb0f5: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x46;
    *(uint8_t*)0x7fff001fed4e = 0x50;
    *(uint8_t*)0x7fff001fed4d = 0x54;
    *(uint8_t*)0x7fff001fed4c = 0x5b;
    *(uint8_t*)0x7fff001fed4b = 0x62;
    *(uint8_t*)0x7fff001fed4a = 0x92;
    *(uint8_t*)0x7fff001fed49 = 0x1b;
    *(uint64_t*)0x7fff001fed48 = v4121;

    // 0x140beb10a: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x3d;
    *(uint64_t*)0x7fff001fed68 = v4141;

    // 0x140beb16a: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x46;
    *(uint8_t*)0x7fff001fed3e = 0x50;
    *(uint8_t*)0x7fff001fed3d = 0x54;
    *(uint8_t*)0x7fff001fed3c = 0x5b;
    *(uint8_t*)0x7fff001fed3b = 0x62;
    *(uint8_t*)0x7fff001fed3a = 0x92;
    *(uint8_t*)0x7fff001fed39 = 0x1b;
    *(uint64_t*)0x7fff001fed38 = v4242;

    // 0x140beb259: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0x8b;
    *(uint8_t*)0x7fff001fed7e = 0xba;
    *(uint8_t*)0x7fff001fed7d = 0xf7;
    *(uint8_t*)0x7fff001fed7c = 0xcd;
    *(uint8_t*)0x7fff001fed7b = 0x48;
    *(uint8_t*)0x7fff001fed7a = 0x7b;
    *(uint8_t*)0x7fff001fed79 = 0x55;
    *(uint64_t*)0x7fff001fed78 = v4528;

    // 0x140beb268: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v4543;

    // 0x140beb270: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = t388;
    *(uint8_t*)0x7fff001feda6 = t389;
    *(uint8_t*)0x7fff001feda5 = t390;
    *(uint8_t*)0x7fff001feda4 = t391;
    *(uint8_t*)0x7fff001feda3 = t392;
    *(uint8_t*)0x7fff001feda2 = t393;
    *(uint8_t*)0x7fff001feda1 = t394;
    *(uint64_t*)0x7fff001feda0 = v4556;

    // 0x140beb27e: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t395;
    *(uint8_t*)0x7fff001fed36 = t396;
    *(uint8_t*)0x7fff001fed35 = t397;
    *(uint8_t*)0x7fff001fed34 = t398;
    *(uint8_t*)0x7fff001fed33 = t399;
    *(uint8_t*)0x7fff001fed32 = t400;
    *(uint8_t*)0x7fff001fed31 = t401;
    *(uint64_t*)0x7fff001fed30 = v4569;

    // 0x140beb28c: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = t402;
    *(uint8_t*)0x7fff001fed2e = t403;
    *(uint8_t*)0x7fff001fed2d = t404;
    *(uint8_t*)0x7fff001fed2c = t405;
    *(uint8_t*)0x7fff001fed2b = t406;
    *(uint8_t*)0x7fff001fed2a = t407;
    *(uint8_t*)0x7fff001fed29 = t408;
    *(uint64_t*)0x7fff001fed28 = v4582;

    // 0x140beb29a: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t409;
    *(uint8_t*)0x7fff001fed8e = t410;
    *(uint8_t*)0x7fff001fed8d = t411;
    *(uint8_t*)0x7fff001fed8c = t412;
    *(uint8_t*)0x7fff001fed8b = t413;
    *(uint8_t*)0x7fff001fed8a = t414;
    *(uint8_t*)0x7fff001fed89 = t415;
    *(uint64_t*)0x7fff001fed88 = v4595;

    // 0x140beb2a8: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = t416;
    *(uint8_t*)0x7fff001fed1e = t417;
    *(uint8_t*)0x7fff001fed1d = t418;
    *(uint8_t*)0x7fff001fed1c = t419;
    *(uint8_t*)0x7fff001fed1b = t420;
    *(uint8_t*)0x7fff001fed1a = t421;
    *(uint8_t*)0x7fff001fed19 = t422;
    *(uint64_t*)0x7fff001fed18 = v4608;

    // 0x140beb2b7: mov qword ptr [r8 + r11], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x4c;
    *(uint8_t*)0x7fff001fecf6 = 0x9e;
    *(uint8_t*)0x7fff001fecf5 = 0x1d;
    *(uint8_t*)0x7fff001fecf4 = 0x8d;
    *(uint8_t*)0x7fff001fecf3 = 0x81;
    *(uint8_t*)0x7fff001fecf2 = 0x3a;
    *(uint8_t*)0x7fff001fecf1 = 0x7a;
    *(uint64_t*)0x7fff001fecf0 = v4621;

    // 0x140beb2d2: cmp rdi, rax
    *(bytes<0>*)<sym> = t423;

    // 0x140beb2fe: and r8d, edx
    *(bytes<0>*)<sym> = t424;

    // 0x140beb3d3: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4950;

    // 0x140beb3e1: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = t425;
    *(uint8_t*)0x7fff001fedb6 = t426;
    *(uint8_t*)0x7fff001fedb5 = t427;
    *(uint8_t*)0x7fff001fedb4 = t428;
    *(uint8_t*)0x7fff001fedb3 = t429;
    *(uint8_t*)0x7fff001fedb2 = t430;
    *(uint8_t*)0x7fff001fedb1 = t431;
    *(uint64_t*)0x7fff001fedb0 = v4725;

    // 0x140beb3fb: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x4c;
    *(uint8_t*)0x7fff001fed56 = 0x9e;
    *(uint8_t*)0x7fff001fed55 = 0x1d;
    *(uint8_t*)0x7fff001fed54 = 0x8d;
    *(uint8_t*)0x7fff001fed53 = 0x81;
    *(uint8_t*)0x7fff001fed52 = 0x3a;
    *(uint8_t*)0x7fff001fed51 = 0x7a;
    *(uint64_t*)0x7fff001fed50 = v5004;

    // 0x140beb40e: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x4c;
    *(uint8_t*)0x7fff001fed46 = 0x9e;
    *(uint8_t*)0x7fff001fed45 = 0x1d;
    *(uint8_t*)0x7fff001fed44 = 0x8d;
    *(uint8_t*)0x7fff001fed43 = 0x81;
    *(uint8_t*)0x7fff001fed42 = 0x3a;
    *(uint8_t*)0x7fff001fed41 = 0x7a;
    *(uint64_t*)0x7fff001fed40 = v5021;

    // 0x140beb421: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x4c;
    *(uint8_t*)0x7fff001fed5e = 0x9e;
    *(uint8_t*)0x7fff001fed5d = 0x1d;
    *(uint8_t*)0x7fff001fed5c = 0x8d;
    *(uint8_t*)0x7fff001fed5b = 0x81;
    *(uint8_t*)0x7fff001fed5a = 0x3a;
    *(uint8_t*)0x7fff001fed59 = 0x7a;
    *(uint64_t*)0x7fff001fed58 = v5038;

    // 0x140beb434: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v5055;

    // 0x140beb444: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v5072;

    // 0x140beb45a: and r13d, r14d
    *(bytes<0>*)<sym> = t432;

    // 0x140beb48c: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t433;
    *(uint8_t*)0x7fff001fedbe = t434;
    *(uint8_t*)0x7fff001fedbd = t435;
    *(uint8_t*)0x7fff001fedbc = t436;
    *(uint8_t*)0x7fff001fedbb = t437;
    *(uint8_t*)0x7fff001fedba = t438;
    *(uint8_t*)0x7fff001fedb9 = t439;
    *(uint64_t*)0x7fff001fedb8 = v5152;

    // 0x140beb4cf: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = t440;
    *(uint8_t*)0x7fff001fedee = t441;
    *(uint8_t*)0x7fff001feded = t442;
    *(uint8_t*)0x7fff001fedec = t443;
    *(uint8_t*)0x7fff001fedeb = t444;
    *(uint8_t*)0x7fff001fedea = t445;
    *(uint8_t*)0x7fff001fede9 = t446;
    *(uint64_t*)0x7fff001fede8 = v5094;

    // 0x140beb576: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5437;

    // 0x140beb594: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x4c;
    *(uint8_t*)0x7fff001fedf6 = 0x9e;
    *(uint8_t*)0x7fff001fedf5 = 0x1d;
    *(uint8_t*)0x7fff001fedf4 = 0x8d;
    *(uint8_t*)0x7fff001fedf3 = 0x81;
    *(uint8_t*)0x7fff001fedf2 = 0x3a;
    *(uint8_t*)0x7fff001fedf1 = 0x7a;
    *(uint64_t*)0x7fff001fedf0 = v5087;

    // 0x140beb5ca: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xd438efef8b964bcd;

    // 0x140beb5ff: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5604;

    // 0x140beb60d: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0xfb;
    *(uint8_t*)0x7fff001fedc6 = 0x4b;
    *(uint8_t*)0x7fff001fedc5 = 0x18;
    *(uint8_t*)0x7fff001fedc4 = 0xf9;
    *(uint8_t*)0x7fff001fedc3 = 0xaf;
    *(uint8_t*)0x7fff001fedc2 = 0x17;
    *(uint8_t*)0x7fff001fedc1 = 0xa5;
    *(uint64_t*)0x7fff001fedc0 = v5633;

    // 0x140beb739: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5981;

    // 0x140beb770: and r12d, r10d
    *(bytes<0>*)<sym> = t447;

    // 0x140beb77d: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = t448;
    *(uint8_t*)0x7fff001fedd6 = t449;
    *(uint8_t*)0x7fff001fedd5 = t450;
    *(uint8_t*)0x7fff001fedd4 = t451;
    *(uint8_t*)0x7fff001fedd3 = t452;
    *(uint8_t*)0x7fff001fedd2 = t453;
    *(uint8_t*)0x7fff001fedd1 = t454;
    *(uint64_t*)0x7fff001fedd0 = v6073;

    // 0x140beb7c1: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = t455;
    *(uint8_t*)0x7fff001fedfe = t456;
    *(uint8_t*)0x7fff001fedfd = t457;
    *(uint8_t*)0x7fff001fedfc = t458;
    *(uint8_t*)0x7fff001fedfb = t459;
    *(uint8_t*)0x7fff001fedfa = t460;
    *(uint8_t*)0x7fff001fedf9 = t461;
    *(uint64_t*)0x7fff001fedf8 = v6181;

    // 0x140beb800: mov esi, r13d
    *(bytes<0>*)<sym> = t462;

    // 0x140beb803: and esi, 0x38dd7f13
    *(bytes<0>*)<sym> = t463;

    // 0x140beb809: add esi, esi
    *(bytes<0>*)<sym> = t464;

    // 0x140beb83f: and r13d, 0xcb3629d
    *(bytes<0>*)<sym> = t465;

    // 0x140beb846: cmp r9, rdi
    *(bytes<0>*)<sym> = t466;

    // 0x140beb849: adc esi, 0
    *(bytes<0>*)<sym> = t467;

    // 0x140beb84f: cmp r9, rdx
    *(bytes<0>*)<sym> = t468;

    // 0x140beb852: sbb esi, r13d
    *(bytes<0>*)<sym> = t469;

    // 0x140beb855: add esi, 0x2659b14e
    *(bytes<0>*)<sym> = t470;

    // 0x140beb8e5: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = t471;
    *(uint8_t*)0x7fff001fee0e = t472;
    *(uint8_t*)0x7fff001fee0d = t473;
    *(uint8_t*)0x7fff001fee0c = t474;
    *(uint8_t*)0x7fff001fee0b = t475;
    *(uint8_t*)0x7fff001fee0a = t476;
    *(uint8_t*)0x7fff001fee09 = t477;
    *(uint64_t*)0x7fff001fee08 = v6055;

    // 0x140beb955: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t478;
    *(uint8_t*)0x7fff001fedce = t479;
    *(uint8_t*)0x7fff001fedcd = t480;
    *(uint8_t*)0x7fff001fedcc = t481;
    *(uint8_t*)0x7fff001fedcb = t482;
    *(uint8_t*)0x7fff001fedca = t483;
    *(uint8_t*)0x7fff001fedc9 = t484;
    *(uint64_t*)0x7fff001fedc8 = v6678;

    // 0x140beb974: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = t485;
    *(uint8_t*)0x7fff001fede6 = t486;
    *(uint8_t*)0x7fff001fede5 = t487;
    *(uint8_t*)0x7fff001fede4 = t488;
    *(uint8_t*)0x7fff001fede3 = t489;
    *(uint8_t*)0x7fff001fede2 = t490;
    *(uint8_t*)0x7fff001fede1 = t491;
    *(uint64_t*)0x7fff001fede0 = v6590;

    // 0x140beb9d2: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = t492;
    *(uint8_t*)0x7fff001fedde = t493;
    *(uint8_t*)0x7fff001feddd = t494;
    *(uint8_t*)0x7fff001feddc = t495;
    *(uint8_t*)0x7fff001feddb = t496;
    *(uint8_t*)0x7fff001fedda = t497;
    *(uint8_t*)0x7fff001fedd9 = t498;
    *(uint64_t*)0x7fff001fedd8 = v6685;

    // 0x140beb9d9: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = t499;
    *(uint8_t*)0x7fff001fee2e = t500;
    *(uint8_t*)0x7fff001fee2d = t501;
    *(uint8_t*)0x7fff001fee2c = t502;
    *(uint8_t*)0x7fff001fee2b = t503;
    *(uint8_t*)0x7fff001fee2a = t504;
    *(uint8_t*)0x7fff001fee29 = t505;
    *(uint64_t*)0x7fff001fee28 = v6868;

    // 0x140beb9e7: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t506;
    *(uint8_t*)0x7fff001fed96 = t507;
    *(uint8_t*)0x7fff001fed95 = t508;
    *(uint8_t*)0x7fff001fed94 = t509;
    *(uint8_t*)0x7fff001fed93 = t510;
    *(uint8_t*)0x7fff001fed92 = t511;
    *(uint8_t*)0x7fff001fed91 = t512;
    *(uint64_t*)0x7fff001fed90 = v6892;

    // 0x140beba51: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t513;
    *(uint8_t*)0x7fff001fed9e = t514;
    *(uint8_t*)0x7fff001fed9d = t515;
    *(uint8_t*)0x7fff001fed9c = t516;
    *(uint8_t*)0x7fff001fed9b = t517;
    *(uint8_t*)0x7fff001fed9a = t518;
    *(uint8_t*)0x7fff001fed99 = t519;
    *(uint64_t*)0x7fff001fed98 = v7000;

    // 0x140bebb37: cmp r8, rdx
    *(bytes<0>*)<sym> = 0xffffffffe30db6be;

    // 0x140bebb49: cmp rcx, rdx
    *(bytes<0>*)<sym> = 0xffffffffff9b6ffc;

    // 0x140bebb65: mov qword ptr [rdx + rcx], r15
    *(uint8_t*)0x7fff001ff00f = 0x46;
    *(uint8_t*)0x7fff001ff00e = 0x50;
    *(uint8_t*)0x7fff001ff00d = 0x54;
    *(uint8_t*)0x7fff001ff00c = 0x5b;
    *(uint8_t*)0x7fff001ff00b = 0x62;
    *(uint8_t*)0x7fff001ff00a = 0x92;
    *(uint8_t*)0x7fff001ff009 = 0x1b;
    *(uint64_t*)0x7fff001ff008 = v7320;

    // 0x140bebb76: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xfffffffd9dc833c4;

    // 0x140bebb84: mov qword ptr [r15], rcx
    *(uint8_t*)0x7fff001fee47 = t520;
    *(uint8_t*)0x7fff001fee46 = t521;
    *(uint8_t*)0x7fff001fee45 = t522;
    *(uint8_t*)0x7fff001fee44 = t523;
    *(uint8_t*)0x7fff001fee43 = t524;
    *(uint8_t*)0x7fff001fee42 = t525;
    *(uint8_t*)0x7fff001fee41 = t526;
    *(uint64_t*)0x7fff001fee40 = v7352;

    // 0x140bebb87: mov qword ptr [r15 + 8], r14
    *(uint8_t*)0x7fff001fee4f = t527;
    *(uint8_t*)0x7fff001fee4e = t528;
    *(uint8_t*)0x7fff001fee4d = t529;
    *(uint8_t*)0x7fff001fee4c = t530;
    *(uint8_t*)0x7fff001fee4b = t531;
    *(uint8_t*)0x7fff001fee4a = t532;
    *(uint8_t*)0x7fff001fee49 = t533;
    *(uint64_t*)0x7fff001fee48 = v6568;

    // 0x140bebb8b: mov qword ptr [r15 + 0x48], r12
    *(uint8_t*)0x7fff001fee8f = t534;
    *(uint8_t*)0x7fff001fee8e = t535;
    *(uint8_t*)0x7fff001fee8d = t536;
    *(uint8_t*)0x7fff001fee8c = t537;
    *(uint8_t*)0x7fff001fee8b = t538;
    *(uint8_t*)0x7fff001fee8a = t539;
    *(uint8_t*)0x7fff001fee89 = t540;
    *(uint64_t*)0x7fff001fee88 = v6704;

    // 0x140bebb8f: mov qword ptr [r15 + 0x50], r11
    *(uint8_t*)0x7fff001fee97 = t541;
    *(uint8_t*)0x7fff001fee96 = t542;
    *(uint8_t*)0x7fff001fee95 = t543;
    *(uint8_t*)0x7fff001fee94 = t544;
    *(uint8_t*)0x7fff001fee93 = t545;
    *(uint8_t*)0x7fff001fee92 = t546;
    *(uint8_t*)0x7fff001fee91 = t547;
    *(uint64_t*)0x7fff001fee90 = v6814;

    // 0x140bebb9a: mov qword ptr [r15 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t548;
    *(uint8_t*)0x7fff001feece = t549;
    *(uint8_t*)0x7fff001feecd = t550;
    *(uint8_t*)0x7fff001feecc = t551;
    *(uint8_t*)0x7fff001feecb = t552;
    *(uint8_t*)0x7fff001feeca = t553;
    *(uint8_t*)0x7fff001feec9 = t554;
    *(uint64_t*)0x7fff001feec8 = v7398;

    // 0x140bebba8: mov qword ptr [r15 + 0xa8], rcx
    *(uint8_t*)0x7fff001feeef = t555;
    *(uint8_t*)0x7fff001feeee = t556;
    *(uint8_t*)0x7fff001feeed = t557;
    *(uint8_t*)0x7fff001feeec = t558;
    *(uint8_t*)0x7fff001feeeb = t559;
    *(uint8_t*)0x7fff001feeea = t560;
    *(uint8_t*)0x7fff001feee9 = t561;
    *(uint64_t*)0x7fff001feee8 = v7411;

    // 0x140bebbdd: cmp rax, rdx
    *(bytes<0>*)<sym> = 0xffffffffc0000008;

    // 0x140bebbe6: cmp rdx, rsi
    *(bytes<0>*)<sym> = 0xbffffffb;

    // 0x140bebbec: mov qword ptr [r15 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t562;
    *(uint8_t*)0x7fff001fef36 = t563;
    *(uint8_t*)0x7fff001fef35 = t564;
    *(uint8_t*)0x7fff001fef34 = t565;
    *(uint8_t*)0x7fff001fef33 = t566;
    *(uint8_t*)0x7fff001fef32 = t567;
    *(uint8_t*)0x7fff001fef31 = t568;
    *(uint64_t*)0x7fff001fef30 = v7145;

    // 0x140bebc4b: mov qword ptr [r15 + 0x100], r8
    *(uint8_t*)0x7fff001fef47 = t569;
    *(uint8_t*)0x7fff001fef46 = t570;
    *(uint8_t*)0x7fff001fef45 = t571;
    *(uint8_t*)0x7fff001fef44 = t572;
    *(uint8_t*)0x7fff001fef43 = t573;
    *(uint8_t*)0x7fff001fef42 = t574;
    *(uint8_t*)0x7fff001fef41 = t575;
    *(uint64_t*)0x7fff001fef40 = v7637;

    // 0x140bebcd2: mov qword ptr [r15 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t576;
    *(uint8_t*)0x7fff001fef96 = t577;
    *(uint8_t*)0x7fff001fef95 = t578;
    *(uint8_t*)0x7fff001fef94 = t579;
    *(uint8_t*)0x7fff001fef93 = t580;
    *(uint8_t*)0x7fff001fef92 = t581;
    *(uint8_t*)0x7fff001fef91 = t582;
    *(uint64_t*)0x7fff001fef90 = v7780;

    // 0x140bebcf2: mov qword ptr [r15 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t583;
    *(uint8_t*)0x7fff001fef9e = t584;
    *(uint8_t*)0x7fff001fef9d = t585;
    *(uint8_t*)0x7fff001fef9c = t586;
    *(uint8_t*)0x7fff001fef9b = t587;
    *(uint8_t*)0x7fff001fef9a = t588;
    *(uint8_t*)0x7fff001fef99 = t589;
    *(uint64_t*)0x7fff001fef98 = v7815;

    // 0x140bebd22: mov qword ptr [r15 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t590;
    *(uint8_t*)0x7fff001fefb6 = t591;
    *(uint8_t*)0x7fff001fefb5 = t592;
    *(uint8_t*)0x7fff001fefb4 = t593;
    *(uint8_t*)0x7fff001fefb3 = t594;
    *(uint8_t*)0x7fff001fefb2 = t595;
    *(uint8_t*)0x7fff001fefb1 = t596;
    *(uint64_t*)0x7fff001fefb0 = v7868;

    // 0x140bebd73: mov qword ptr [r15 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = t597;
    *(uint8_t*)0x7fff001fefde = t598;
    *(uint8_t*)0x7fff001fefdd = t599;
    *(uint8_t*)0x7fff001fefdc = t600;
    *(uint8_t*)0x7fff001fefdb = t601;
    *(uint8_t*)0x7fff001fefda = t602;
    *(uint8_t*)0x7fff001fefd9 = t603;
    *(uint64_t*)0x7fff001fefd8 = v7971;

    // 0x140bebdd5: mov qword ptr [r15 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t604;
    *(uint8_t*)0x7fff001fefe6 = t605;
    *(uint8_t*)0x7fff001fefe5 = t606;
    *(uint8_t*)0x7fff001fefe4 = t607;
    *(uint8_t*)0x7fff001fefe3 = t608;
    *(uint8_t*)0x7fff001fefe2 = t609;
    *(uint8_t*)0x7fff001fefe1 = t610;
    *(uint64_t*)0x7fff001fefe0 = v8082;

    // 0x140bebde0: mov qword ptr [r15 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = t611;
    *(uint8_t*)0x7fff001fefee = t612;
    *(uint8_t*)0x7fff001fefed = t613;
    *(uint8_t*)0x7fff001fefec = t614;
    *(uint8_t*)0x7fff001fefeb = t615;
    *(uint8_t*)0x7fff001fefea = t616;
    *(uint8_t*)0x7fff001fefe9 = t617;
    *(uint64_t*)0x7fff001fefe8 = v8101;

    // 0x14042981c: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0x98;
    *(uint64_t*)0x7fff001fee38 = 0x140429821;

    // 0x140429829: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0x98;
    *(uint64_t*)0x7fff001feff8 = 0x14042982d;

    // 0x4650545b62921b7e: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t618;
    *(uint8_t*)0x4650545b62921b7e = t618;

    // 0x4650545b62921b80: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t619;
    *(uint8_t*)0x4650545b62921b7e = t619;

    // 0x4650545b62921b82: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t620;
    *(uint8_t*)0x4650545b62921b7e = t620;

    // 0x4650545b62921b84: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t621;
    *(uint8_t*)0x4650545b62921b7e = t621;

    // 0x4650545b62921b86: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t622;
    *(uint8_t*)0x4650545b62921b7e = t622;

    // 0x4650545b62921b88: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t623;
    *(uint8_t*)0x4650545b62921b7e = t623;

    // 0x4650545b62921b8a: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t624;
    *(uint8_t*)0x4650545b62921b7e = t624;

    // 0x4650545b62921b8c: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t625;
    *(uint8_t*)0x4650545b62921b7e = t625;

    // 0x4650545b62921b8e: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t626;
    *(uint8_t*)0x4650545b62921b7e = t626;

    // 0x4650545b62921b90: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t627;
    *(uint8_t*)0x4650545b62921b7e = t627;

    // 0x4650545b62921b92: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t628;
    *(uint8_t*)0x4650545b62921b7e = t628;

    // 0x4650545b62921b94: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t629;
    *(uint8_t*)0x4650545b62921b7e = t629;

    // 0x4650545b62921b96: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t630;
    *(uint8_t*)0x4650545b62921b7e = t630;

    // 0x4650545b62921b98: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t631;
    *(uint8_t*)0x4650545b62921b7e = t631;

    // 0x4650545b62921b9a: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t632;
    *(uint8_t*)0x4650545b62921b7e = t632;

    // 0x4650545b62921b9c: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t633;
    *(uint8_t*)0x4650545b62921b7e = t633;

    // 0x4650545b62921b9e: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t634;
    *(uint8_t*)0x4650545b62921b7e = t634;

    // 0x4650545b62921ba0: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t635;
    *(uint8_t*)0x4650545b62921b7e = t635;

    // 0x4650545b62921ba2: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t636;
    *(uint8_t*)0x4650545b62921b7e = t636;

    // 0x4650545b62921ba4: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t637;
    *(uint8_t*)0x4650545b62921b7e = t637;

    // 0x4650545b62921ba6: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t638;
    *(uint8_t*)0x4650545b62921b7e = t638;

    // 0x4650545b62921ba8: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t639;
    *(uint8_t*)0x4650545b62921b7e = t639;

    // 0x4650545b62921baa: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t640;
    *(uint8_t*)0x4650545b62921b7e = t640;

    // 0x4650545b62921bac: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t641;
    *(uint8_t*)0x4650545b62921b7e = t641;

    // 0x4650545b62921bae: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t642;
    *(uint8_t*)0x4650545b62921b7e = t642;

    // 0x4650545b62921bb0: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t643;
    *(uint8_t*)0x4650545b62921b7e = t643;

    // 0x4650545b62921bb2: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t644;
    *(uint8_t*)0x4650545b62921b7e = t644;

    // 0x4650545b62921bb4: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t645;
    *(uint8_t*)0x4650545b62921b7e = t645;

    // 0x4650545b62921bb6: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t646;
    *(uint8_t*)0x4650545b62921b7e = t646;

    // 0x4650545b62921bb8: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t647;
    *(uint8_t*)0x4650545b62921b7e = t647;

    // 0x4650545b62921bba: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t648;
    *(uint8_t*)0x4650545b62921b7e = t648;

    // 0x4650545b62921bbc: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t649;
    *(uint8_t*)0x4650545b62921b7e = t649;

    // 0x4650545b62921bbe: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t650;
    *(uint8_t*)0x4650545b62921b7e = t650;

    // 0x4650545b62921bc0: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t651;
    *(uint8_t*)0x4650545b62921b7e = t651;

    // 0x4650545b62921bc2: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t652;
    *(uint8_t*)0x4650545b62921b7e = t652;

    // 0x4650545b62921bc4: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t653;
    *(uint8_t*)0x4650545b62921b7e = t653;

    // 0x4650545b62921bc6: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t654;
    *(uint8_t*)0x4650545b62921b7e = t654;

    // 0x4650545b62921bc8: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t655;
    *(uint8_t*)0x4650545b62921b7e = t655;

    // 0x4650545b62921bca: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t656;
    *(uint8_t*)0x4650545b62921b7e = t656;

    // 0x4650545b62921bcc: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t657;
    *(uint8_t*)0x4650545b62921b7e = t657;

    // 0x4650545b62921bce: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t658;
    *(uint8_t*)0x4650545b62921b7e = t658;

    // 0x4650545b62921bd0: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t659;
    *(uint8_t*)0x4650545b62921b7e = t659;

    // 0x4650545b62921bd2: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t660;
    *(uint8_t*)0x4650545b62921b7e = t660;
```
