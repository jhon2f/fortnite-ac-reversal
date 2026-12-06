# Devirtualized pseudocode — chain driver_1403eaf2f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403eaf2f` |
| seed | `0x3db6a37656fcfef0` |
| insns_emulated | `4000` |
| expected_insns | `1069` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xedd13aa91561e3f4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1252 |
| raw mem_writes | 7539 |
| stmts after lifting | 8791 |
| constant-only writes before fold | 7239 |
| constant-only writes after fold  | 7239 |
| byte-stores coalesced | 286 |
| stmts killed by DCE | 6519 |
| CSE duplicate RHS avoided | 22 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.19 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x64c37411beecf39b
   rdx = 0x0
   r12 = 0xbb9714381cf24942
   r13 = 0x874485154459741e
   rsp = 0x7fff001fef08
   rip = 0xedd13aa91561e3f6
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
  t153 = (v6047 ^ v6025)
  t154 = (v6061 * v6014)
  t155 = (v6068 ^ v5809)
  t156 = (v6090 - v5253)
  t157 = (v6092 - v5450)
  t158 = (v6124 + v6116)
  t159 = (v5253 + v4528)
  t160 = (v6134 + v5450)
  t161 = (v6158 + v6170)
  t162 = (v6201 * v4541)
  t163 = (v5094 | v4950)
  t164 = (v6214 * v4541)
  t165 = (v6224 * v6222)
  t166 = (v6226 + v6203)
  t167 = zext<?>(v6240)
  t168 = zext<?>(v6243)
  t169 = zext<?>(v6251)
  t170 = (v6260 + v6238)
  t171 = (v6262 - v6252)
  t172 = (v6274 * v4541)
  t173 = (v6264 & v6280)
  t174 = (v6289 >> 0x22)
  t175 = (v6238 >> 0x21)
  t176 = zext<?>(v6305)
  t177 = zext<?>(v6321)
  t178 = (v6266 & v6280)
  t179 = zext<?>(v6345)
  t180 = zext<?>(v6354)
  t181 = (v6355 << 0x22)
  t182 = (v6363 | v6330)
  t183 = (v6218 * v6199)
  t184 = (v6276 + v6377)
  t185 = (v6389 * v6370)
  t186 = (v6370 + v6381)
  t187 = (v6391 + v6381)
  t188 = (v6422 + v6381)
  t189 = (v6403 - v6440)
  t190 = (v6430 - v6440)
  t191 = (v6474 + v6466)
  t192 = (v4541 * v6222)
  t193 = (v6230 + v6440)
  t194 = (v6377 - v6440)
  t195 = (v6496 + v6484)
  t196 = (v6587 * v6216)
  t197 = (v6606 - v6591)
  t198 = (v6624 + v6616)
  t199 = (v6591 + v6614)
  t200 = (v6579 - v6591)
  t201 = (v6634 + v6644)
  t202 = (v6636 - v6644)
  t203 = (v6711 - v6713)
  t204 = (v6723 * v6589)
  t205 = (v6751 - v6725)
  t206 = (v6769 + v6761)
  t207 = (v6725 + v6759)
  t208 = (v6715 - v6725)
  t209 = (v6779 + v6789)
  t210 = (v6781 - v6789)
  t211 = (v6821 - v6823)
  t212 = (v6835 | v5094)
  t213 = (v6825 * v6867)
  t214 = (v6887 + v6823)
  t215 = (v6729 | v6438)
  t216 = (v6917 * v6919)
  t217 = (v6927 * v6925)
  t218 = (v6929 + v2830)
  t219 = (v6921 * v6941)
  t220 = (v6949 + v6943)
  t221 = (v6953 + v6943)
  t222 = (v7622 - v7557)
  t223 = (v7675 - v7677)
  t224 = (v7667 * v7687)
  t225 = (v7693 * v7687)
  t226 = (v7701 * v7687)
  t227 = (v7687 * v7679)
  t228 = (v7677 + v7713)
  t229 = (v7719 - v7713)
  t230 = (v7679 - v7713)
  t231 = (v7727 + v7755)
  t232 = (v7751 - v7755)
  t233 = (v7798 - v7800)
  t234 = (v7802 * v6867)
  t235 = (v7810 + v7800)
  t236 = (v7844 - v7842)
  t237 = (v7863 + v7842)
  t238 = (v7890 - v7689)
  t239 = (v7908 + v7900)
  t240 = (v7910 + v5633)
  t241 = (v7900 + v6072)
  t242 = (v7956 + v7948)
  t243 = (v8011 + v5152)
  t244 = (v8033 - v8029)
  t245 = (v8049 + v8041)
  t246 = (v8051 * v5094)
  t247 = (v8073 + v8059)
  t248 = (v8003 + v4725)
  t249 = (v8119 + v7709)
  t250 = (v8121 - v8131)
  t251 = (v8143 + v8135)
  t252 = (v8145 + 0x37898)
  t253 = (v8173 + v8165)
  t254 = (v8197 + v8195)
  t255 = (v7695 + v7989)
  t256 = (v8211 + v8131)
  t257 = (v8251 + v8243)
  t258 = (v8253 + v6180)
  t259 = zext<?>(v9077)
  t260 = zext<?>(v9154)
  t261 = zext<?>(v9231)
  t262 = zext<?>(v9384)
  t263 = zext<?>(v9613)
  t264 = zext<?>(v9652)
  t265 = zext<?>(v9729)
  t266 = zext<?>(v9844)
  t267 = zext<?>(v9883)
  t268 = zext<?>(v9922)
  t269 = concat(extract<63:8>(v10100), 0x1)
  t270 = concat(extract<63:8>(v10082), 0x0)
  t271 = concat(extract<63:8>(v10082), 0x1)
  t272 = (v10674 ^ v10082)
  t273 = (v10960 * v10958)
  t274 = (v10966 >> 0x20)
  t275 = (v10975 >> 0x3c)
  t276 = (v10968 >> (zext<64>(extract<7:0>(v10977)) & 0x3f))
  t277 = (v10984 ^ v10962)
  t278 = (v10993 * v10958)
  t279 = (v11000 ^ v10954)
  t280 = (v11025 * v11004)
  t281 = -(v11027)
  t282 = (v11043 * v11004)
  t283 = (v11049 ^ v10954)
  t284 = (v11051 ^ v11045)
  t285 = (v11065 * v11004)
  t286 = (v11071 - v11067)
  t287 = extract<63:56>(v2048)
  t288 = extract<55:48>(v2048)
  t289 = extract<47:40>(v2048)
  t290 = extract<39:32>(v2048)
  t291 = extract<31:24>(v2048)
  t292 = extract<23:16>(v2048)
  t293 = extract<15:8>(v2048)
  t294 = extract<63:56>(v2050)
  t295 = extract<55:48>(v2050)
  t296 = extract<47:40>(v2050)
  t297 = extract<39:32>(v2050)
  t298 = extract<31:24>(v2050)
  t299 = extract<23:16>(v2050)
  t300 = extract<15:8>(v2050)
  t301 = extract<63:56>(v2054)
  t302 = extract<55:48>(v2054)
  t303 = extract<47:40>(v2054)
  t304 = extract<39:32>(v2054)
  t305 = extract<31:24>(v2054)
  t306 = extract<23:16>(v2054)
  t307 = extract<15:8>(v2054)
  t308 = extract<63:56>(v2058)
  t309 = extract<55:48>(v2058)
  t310 = extract<47:40>(v2058)
  t311 = extract<39:32>(v2058)
  t312 = extract<31:24>(v2058)
  t313 = extract<23:16>(v2058)
  t314 = extract<15:8>(v2058)
  t315 = extract<63:56>(v2056)
  t316 = extract<55:48>(v2056)
  t317 = extract<47:40>(v2056)
  t318 = extract<39:32>(v2056)
  t319 = extract<31:24>(v2056)
  t320 = extract<23:16>(v2056)
  t321 = extract<15:8>(v2056)
  t322 = extract<63:56>(v2051)
  t323 = extract<55:48>(v2051)
  t324 = extract<47:40>(v2051)
  t325 = extract<39:32>(v2051)
  t326 = extract<31:24>(v2051)
  t327 = extract<23:16>(v2051)
  t328 = extract<15:8>(v2051)
  t329 = extract<63:56>(v2053)
  t330 = extract<55:48>(v2053)
  t331 = extract<47:40>(v2053)
  t332 = extract<39:32>(v2053)
  t333 = extract<31:24>(v2053)
  t334 = extract<23:16>(v2053)
  t335 = extract<15:8>(v2053)
  t336 = extract<63:56>(v2055)
  t337 = extract<55:48>(v2055)
  t338 = extract<47:40>(v2055)
  t339 = extract<39:32>(v2055)
  t340 = extract<31:24>(v2055)
  t341 = extract<23:16>(v2055)
  t342 = extract<15:8>(v2055)
  t343 = extract<63:56>(v2057)
  t344 = extract<55:48>(v2057)
  t345 = extract<47:40>(v2057)
  t346 = extract<39:32>(v2057)
  t347 = extract<31:24>(v2057)
  t348 = extract<23:16>(v2057)
  t349 = extract<15:8>(v2057)
  t350 = extract<63:56>(v2403)
  t351 = extract<55:48>(v2403)
  t352 = extract<47:40>(v2403)
  t353 = extract<39:32>(v2403)
  t354 = extract<31:24>(v2403)
  t355 = extract<23:16>(v2403)
  t356 = extract<15:8>(v2403)
  t357 = extract<63:56>(v2059)
  t358 = extract<55:48>(v2059)
  t359 = extract<47:40>(v2059)
  t360 = extract<39:32>(v2059)
  t361 = extract<31:24>(v2059)
  t362 = extract<23:16>(v2059)
  t363 = extract<15:8>(v2059)
  t364 = extract<63:56>(v2049)
  t365 = extract<55:48>(v2049)
  t366 = extract<47:40>(v2049)
  t367 = extract<39:32>(v2049)
  t368 = extract<31:24>(v2049)
  t369 = extract<23:16>(v2049)
  t370 = extract<15:8>(v2049)
  t371 = extract<63:56>(v3456)
  t372 = extract<55:48>(v3456)
  t373 = extract<47:40>(v3456)
  t374 = extract<39:32>(v3456)
  t375 = extract<31:24>(v3456)
  t376 = extract<23:16>(v3456)
  t377 = extract<15:8>(v3456)
  t378 = extract<63:56>(v3510)
  t379 = extract<55:48>(v3510)
  t380 = extract<47:40>(v3510)
  t381 = extract<39:32>(v3510)
  t382 = extract<31:24>(v3510)
  t383 = extract<23:16>(v3510)
  t384 = extract<15:8>(v3510)
  t385 = extract<63:56>(v4556)
  t386 = extract<55:48>(v4556)
  t387 = extract<47:40>(v4556)
  t388 = extract<39:32>(v4556)
  t389 = extract<31:24>(v4556)
  t390 = extract<23:16>(v4556)
  t391 = extract<15:8>(v4556)
  t392 = extract<63:56>(v4569)
  t393 = extract<55:48>(v4569)
  t394 = extract<47:40>(v4569)
  t395 = extract<39:32>(v4569)
  t396 = extract<31:24>(v4569)
  t397 = extract<23:16>(v4569)
  t398 = extract<15:8>(v4569)
  t399 = extract<63:56>(v4582)
  t400 = extract<55:48>(v4582)
  t401 = extract<47:40>(v4582)
  t402 = extract<39:32>(v4582)
  t403 = extract<31:24>(v4582)
  t404 = extract<23:16>(v4582)
  t405 = extract<15:8>(v4582)
  t406 = extract<63:56>(v4595)
  t407 = extract<55:48>(v4595)
  t408 = extract<47:40>(v4595)
  t409 = extract<39:32>(v4595)
  t410 = extract<31:24>(v4595)
  t411 = extract<23:16>(v4595)
  t412 = extract<15:8>(v4595)
  t413 = extract<63:56>(v4608)
  t414 = extract<55:48>(v4608)
  t415 = extract<47:40>(v4608)
  t416 = extract<39:32>(v4608)
  t417 = extract<31:24>(v4608)
  t418 = extract<23:16>(v4608)
  t419 = extract<15:8>(v4608)
  t420 = (v4647 - v4654)
  t421 = (extract<31:0>(v4671) & extract<31:0>(v4488))
  t422 = extract<63:56>(v4725)
  t423 = extract<55:48>(v4725)
  t424 = extract<47:40>(v4725)
  t425 = extract<39:32>(v4725)
  t426 = extract<31:24>(v4725)
  t427 = extract<23:16>(v4725)
  t428 = extract<15:8>(v4725)
  t429 = (extract<31:0>(v5091) & 0x1)
  t430 = extract<63:56>(v5152)
  t431 = extract<55:48>(v5152)
  t432 = extract<47:40>(v5152)
  t433 = extract<39:32>(v5152)
  t434 = extract<31:24>(v5152)
  t435 = extract<23:16>(v5152)
  t436 = extract<15:8>(v5152)
  t437 = extract<63:56>(v5094)
  t438 = extract<55:48>(v5094)
  t439 = extract<47:40>(v5094)
  t440 = extract<39:32>(v5094)
  t441 = extract<31:24>(v5093)
  t442 = extract<23:16>(v5093)
  t443 = extract<15:8>(v5093)
  t444 = extract<63:56>(v6072)
  t445 = extract<55:48>(v6072)
  t446 = extract<47:40>(v6072)
  t447 = extract<39:32>(v6072)
  t448 = extract<31:24>(v6072)
  t449 = extract<23:16>(v6072)
  t450 = extract<15:8>(v6072)
  t451 = extract<63:56>(v6180)
  t452 = extract<55:48>(v6180)
  t453 = extract<47:40>(v6180)
  t454 = extract<39:32>(v6180)
  t455 = extract<31:24>(v6180)
  t456 = extract<23:16>(v6180)
  t457 = extract<15:8>(v6180)
  t458 = extract<31:0>(v6238)
  t459 = (v6240 & 0x38dd7f13)
  t460 = (v6243 + v6243)
  t461 = (extract<31:0>(v6298) & 0xcb3629d)
  t462 = (v6282 - v6260)
  t463 = (extract<31:0>(v6291) + zext<?>(v6315))
  t464 = (v6282 - v6330)
  t465 = (v6321 - (v6305 + zext<?>(v6339)))
  t466 = (v6345 + 0x2659b14e)
  t467 = extract<63:56>(v6589)
  t468 = extract<55:48>(v6589)
  t469 = extract<47:40>(v6589)
  t470 = extract<39:32>(v6589)
  t471 = extract<31:24>(v6589)
  t472 = extract<23:16>(v6589)
  t473 = extract<15:8>(v6589)
  t474 = extract<63:56>(v6867)
  t475 = extract<55:48>(v6867)
  t476 = extract<47:40>(v6867)
  t477 = extract<39:32>(v6867)
  t478 = extract<31:24>(v6867)
  t479 = extract<23:16>(v6867)
  t480 = extract<15:8>(v6867)
  t481 = extract<63:56>(v6891)
  t482 = extract<55:48>(v6891)
  t483 = extract<47:40>(v6891)
  t484 = extract<39:32>(v6891)
  t485 = extract<31:24>(v6891)
  t486 = extract<23:16>(v6891)
  t487 = extract<15:8>(v6891)
  t488 = extract<63:56>(v6999)
  t489 = extract<55:48>(v6999)
  t490 = extract<47:40>(v6999)
  t491 = extract<39:32>(v6999)
  t492 = extract<31:24>(v6999)
  t493 = extract<23:16>(v6999)
  t494 = extract<15:8>(v6999)
  t495 = extract<63:56>(v7351)
  t496 = extract<55:48>(v7351)
  t497 = extract<47:40>(v7351)
  t498 = extract<39:32>(v7351)
  t499 = extract<31:24>(v7351)
  t500 = extract<23:16>(v7351)
  t501 = extract<15:8>(v7351)
  t502 = extract<63:56>(v6567)
  t503 = extract<55:48>(v6567)
  t504 = extract<47:40>(v6567)
  t505 = extract<39:32>(v6567)
  t506 = extract<31:24>(v6567)
  t507 = extract<23:16>(v6567)
  t508 = extract<15:8>(v6567)
  t509 = extract<63:56>(v6703)
  t510 = extract<55:48>(v6703)
  t511 = extract<47:40>(v6703)
  t512 = extract<39:32>(v6703)
  t513 = extract<31:24>(v6703)
  t514 = extract<23:16>(v6703)
  t515 = extract<15:8>(v6703)
  t516 = extract<63:56>(v6813)
  t517 = extract<55:48>(v6813)
  t518 = extract<47:40>(v6813)
  t519 = extract<39:32>(v6813)
  t520 = extract<31:24>(v6813)
  t521 = extract<23:16>(v6813)
  t522 = extract<15:8>(v6813)
  t523 = extract<63:56>(v7397)
  t524 = extract<55:48>(v7397)
  t525 = extract<47:40>(v7397)
  t526 = extract<39:32>(v7397)
  t527 = extract<31:24>(v7397)
  t528 = extract<23:16>(v7397)
  t529 = extract<15:8>(v7397)
  t530 = extract<63:56>(v7410)
  t531 = extract<55:48>(v7410)
  t532 = extract<47:40>(v7410)
  t533 = extract<39:32>(v7410)
  t534 = extract<31:24>(v7410)
  t535 = extract<23:16>(v7410)
  t536 = extract<15:8>(v7410)
  t537 = extract<63:56>(v7779)
  t538 = extract<55:48>(v7779)
  t539 = extract<47:40>(v7779)
  t540 = extract<39:32>(v7779)
  t541 = extract<31:24>(v7779)
  t542 = extract<23:16>(v7779)
  t543 = extract<15:8>(v7779)
  t544 = extract<63:56>(v7814)
  t545 = extract<55:48>(v7814)
  t546 = extract<47:40>(v7814)
  t547 = extract<39:32>(v7814)
  t548 = extract<31:24>(v7814)
  t549 = extract<23:16>(v7814)
  t550 = extract<15:8>(v7814)
  t551 = extract<63:56>(v7867)
  t552 = extract<55:48>(v7867)
  t553 = extract<47:40>(v7867)
  t554 = extract<39:32>(v7867)
  t555 = extract<31:24>(v7867)
  t556 = extract<23:16>(v7867)
  t557 = extract<15:8>(v7867)
  t558 = extract<63:56>(v7970)
  t559 = extract<55:48>(v7970)
  t560 = extract<47:40>(v7970)
  t561 = extract<39:32>(v7970)
  t562 = extract<31:24>(v7970)
  t563 = extract<23:16>(v7970)
  t564 = extract<15:8>(v7970)
  t565 = extract<63:56>(v8081)
  t566 = extract<55:48>(v8081)
  t567 = extract<47:40>(v8081)
  t568 = extract<39:32>(v8081)
  t569 = extract<31:24>(v8081)
  t570 = extract<23:16>(v8081)
  t571 = extract<15:8>(v8081)
  t572 = extract<63:56>(v8100)
  t573 = extract<55:48>(v8100)
  t574 = extract<47:40>(v8100)
  t575 = extract<39:32>(v8100)
  t576 = extract<31:24>(v8100)
  t577 = extract<23:16>(v8100)
  t578 = extract<15:8>(v8100)
  t579 = extract<63:56>(v8297)
  t580 = extract<55:48>(v8297)
  t581 = extract<47:40>(v8297)
  t582 = extract<39:32>(v8297)
  t583 = extract<31:24>(v8297)
  t584 = extract<23:16>(v8297)
  t585 = extract<15:8>(v8297)
  t586 = extract<63:56>(v8303)
  t587 = extract<55:48>(v8303)
  t588 = extract<47:40>(v8303)
  t589 = extract<39:32>(v8303)
  t590 = extract<31:24>(v8303)
  t591 = extract<23:16>(v8303)
  t592 = extract<15:8>(v8303)
  t593 = extract<63:56>(v8307)
  t594 = extract<55:48>(v8307)
  t595 = extract<47:40>(v8307)
  t596 = extract<39:32>(v8307)
  t597 = extract<31:24>(v8307)
  t598 = extract<23:16>(v8307)
  t599 = extract<15:8>(v8307)
  t600 = extract<63:56>(v8309)
  t601 = extract<55:48>(v8309)
  t602 = extract<47:40>(v8309)
  t603 = extract<39:32>(v8309)
  t604 = extract<31:24>(v8309)
  t605 = extract<23:16>(v8309)
  t606 = extract<15:8>(v8309)
  t607 = extract<63:56>(v8317)
  t608 = extract<55:48>(v8317)
  t609 = extract<47:40>(v8317)
  t610 = extract<39:32>(v8317)
  t611 = extract<31:24>(v8317)
  t612 = extract<23:16>(v8317)
  t613 = extract<15:8>(v8317)
  t614 = extract<63:56>(v8347)
  t615 = extract<55:48>(v8347)
  t616 = extract<47:40>(v8347)
  t617 = extract<39:32>(v8347)
  t618 = extract<31:24>(v8347)
  t619 = extract<23:16>(v8347)
  t620 = extract<15:8>(v8347)
  t621 = extract<63:56>(v8327)
  t622 = extract<55:48>(v8327)
  t623 = extract<47:40>(v8327)
  t624 = extract<39:32>(v8327)
  t625 = extract<31:24>(v8327)
  t626 = extract<23:16>(v8327)
  t627 = extract<15:8>(v8327)
  t628 = extract<63:56>(v8331)
  t629 = extract<55:48>(v8331)
  t630 = extract<47:40>(v8331)
  t631 = extract<39:32>(v8331)
  t632 = extract<31:24>(v8331)
  t633 = extract<23:16>(v8331)
  t634 = extract<15:8>(v8331)
  t635 = extract<63:56>(v8339)
  t636 = extract<55:48>(v8339)
  t637 = extract<47:40>(v8339)
  t638 = extract<39:32>(v8339)
  t639 = extract<31:24>(v8339)
  t640 = extract<23:16>(v8339)
  t641 = extract<15:8>(v8339)
  t642 = extract<63:56>(v8719)
  t643 = extract<55:48>(v8719)
  t644 = extract<47:40>(v8719)
  t645 = extract<39:32>(v8719)
  t646 = extract<31:24>(v8719)
  t647 = extract<23:16>(v8719)
  t648 = extract<15:8>(v8719)
  t649 = extract<63:56>(v8349)
  t650 = extract<55:48>(v8349)
  t651 = extract<47:40>(v8349)
  t652 = extract<39:32>(v8349)
  t653 = extract<31:24>(v8349)
  t654 = extract<23:16>(v8349)
  t655 = extract<15:8>(v8349)
  t656 = extract<63:56>(v8353)
  t657 = extract<55:48>(v8353)
  t658 = extract<47:40>(v8353)
  t659 = extract<39:32>(v8353)
  t660 = extract<31:24>(v8353)
  t661 = extract<23:16>(v8353)
  t662 = extract<15:8>(v8353)
  t663 = concat(v8410, v8411, v8412, v8413, v8414, v8415, v8416, v8417, v8391, v8392, v8393, v8394, v8395, v8396, v8397, v8398)
  t664 = concat(v8440, v8441, v8442, v8443, v8444, v8445, v8446, v8447, v8421, v8422, v8423, v8424, v8425, v8426, v8427, v8428)
  t665 = concat(v8481, v8482, v8483, v8484, v8485, v8486, v8487, v8488, v8470, v8471, v8472, v8473, v8474, v8475, v8476, v8477)
  t666 = concat(v8587, v8588, v8589, v8590, v8591, v8592, v8593, v8594, v8549, v8550, v8551, v8552, v8553, v8554, v8555, v8556)
  t667 = concat(v8777, v8778, v8779, v8780, v8781, v8782, v8783, v8784, v8766, v8767, v8768, v8769, v8770, v8771, v8772, v8773)
  t668 = concat(v8799, v8800, v8801, v8802, v8803, v8804, v8805, v8806, v8788, v8789, v8790, v8791, v8792, v8793, v8794, v8795)
  t669 = concat(v8840, v8841, v8842, v8843, v8844, v8845, v8846, v8847, v8821, v8822, v8823, v8824, v8825, v8826, v8827, v8828)
  t670 = concat(v8900, v8901, v8902, v8903, v8904, v8905, v8906, v8907, v8881, v8882, v8883, v8884, v8885, v8886, v8887, v8888)
  t671 = concat(v8930, v8931, v8932, v8933, v8934, v8935, v8936, v8937, v8911, v8912, v8913, v8914, v8915, v8916, v8917, v8918)
  t672 = concat(v8941, v8942, v8943, v8944, v8945, v8946, v8947, v8948, v8922, v8923, v8924, v8925, v8926, v8927, v8928, v8929)
  t673 = extract<63:56>(v10086)
  t674 = extract<55:48>(v10086)
  t675 = extract<47:40>(v10086)
  t676 = extract<39:32>(v10086)
  t677 = extract<31:24>(v10086)
  t678 = extract<23:16>(v10086)
  t679 = extract<15:8>(v10086)
  t680 = extract<63:56>(v10096)
  t681 = extract<55:48>(v10096)
  t682 = extract<47:40>(v10096)
  t683 = extract<39:32>(v10096)
  t684 = extract<31:24>(v10096)
  t685 = extract<23:16>(v10096)
  t686 = extract<15:8>(v10096)
  t687 = extract<63:56>(v10084)
  t688 = extract<55:48>(v10084)
  t689 = extract<47:40>(v10084)
  t690 = extract<39:32>(v10084)
  t691 = extract<31:24>(v10084)
  t692 = extract<23:16>(v10084)
  t693 = extract<15:8>(v10084)
  t694 = extract<63:56>(v10088)
  t695 = extract<55:48>(v10088)
  t696 = extract<47:40>(v10088)
  t697 = extract<39:32>(v10088)
  t698 = extract<31:24>(v10088)
  t699 = extract<23:16>(v10088)
  t700 = extract<15:8>(v10088)
  t701 = extract<63:56>(v10104)
  t702 = extract<55:48>(v10104)
  t703 = extract<47:40>(v10104)
  t704 = extract<39:32>(v10104)
  t705 = extract<31:24>(v10104)
  t706 = extract<23:16>(v10104)
  t707 = extract<15:8>(v10104)
  t708 = extract<63:56>(v10100)
  t709 = extract<55:48>(v10100)
  t710 = extract<47:40>(v10100)
  t711 = extract<39:32>(v10100)
  t712 = extract<31:24>(v10100)
  t713 = extract<23:16>(v10100)
  t714 = extract<15:8>(v10100)
  t715 = extract<63:56>(v10102)
  t716 = extract<55:48>(v10102)
  t717 = extract<47:40>(v10102)
  t718 = extract<39:32>(v10102)
  t719 = extract<31:24>(v10102)
  t720 = extract<23:16>(v10102)
  t721 = extract<15:8>(v10102)
  t722 = extract<63:56>(v10082)
  t723 = extract<55:48>(v10082)
  t724 = extract<47:40>(v10082)
  t725 = extract<39:32>(v10082)
  t726 = extract<31:24>(v10082)
  t727 = extract<23:16>(v10082)
  t728 = extract<15:8>(v10082)
  t729 = extract<63:56>(v10385)
  t730 = extract<55:48>(v10385)
  t731 = extract<47:40>(v10385)
  t732 = extract<39:32>(v10385)
  t733 = extract<31:24>(v10385)
  t734 = extract<23:16>(v10385)
  t735 = extract<15:8>(v10385)
  t736 = extract<63:56>(v10676)
  t737 = extract<55:48>(v10676)
  t738 = extract<47:40>(v10676)
  t739 = extract<39:32>(v10676)
  t740 = extract<31:24>(v10676)
  t741 = extract<23:16>(v10676)
  t742 = extract<15:8>(v10676)
  t743 = extract<63:56>(v10832)
  t744 = extract<55:48>(v10832)
  t745 = extract<47:40>(v10832)
  t746 = extract<39:32>(v10832)
  t747 = extract<31:24>(v10832)
  t748 = extract<23:16>(v10832)
  t749 = extract<15:8>(v10832)
  t750 = extract<63:56>(v10840)
  t751 = extract<55:48>(v10840)
  t752 = extract<47:40>(v10840)
  t753 = extract<39:32>(v10840)
  t754 = extract<31:24>(v10840)
  t755 = extract<23:16>(v10840)
  t756 = extract<15:8>(v10840)
  t757 = extract<63:56>(v10870)
  t758 = extract<55:48>(v10870)
  t759 = extract<47:40>(v10870)
  t760 = extract<39:32>(v10870)
  t761 = extract<31:24>(v10870)
  t762 = extract<23:16>(v10870)
  t763 = extract<15:8>(v10870)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141040c2f: mov rax, qword ptr [r12]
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

    // 0x140beb167: add r8, rsi
    r8 = v4192;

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

    // 0x140beb4b3: xor rsi, rdx
    rsi = v5198;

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

    // 0x140beb4ea: xor rdi, rsi
    rdi = v5272;

    // 0x140beb4f1: mov rcx, rdi
    rcx = v5283;

    // 0x140beb4f8: mov rdx, rdi
    rdx = v5283;

    // 0x140beb516: mov rdi, r10
    rdi = v5087;

    // 0x140beb519: xor rdi, rsi
    rdi = v5330;

    // 0x140beb520: mov rcx, rdi
    rcx = v5341;

    // 0x140beb527: mov r8, rdi
    r8 = v5341;

    // 0x140beb52e: shr r8, cl
    r8 = v5356;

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

    // 0x140beb598: xor r9, r8
    r9 = v5463;

    // 0x140beb59f: mov rcx, r9
    rcx = v5487;

    // 0x140beb5a6: mov r10, r9
    r10 = v5487;

    // 0x140beb5d1: mov r10, r8
    r10 = v5558;

    // 0x140beb5de: mov r9, rbx
    r9 = v5467;

    // 0x140beb5e1: xor r9, r8
    r9 = v5562;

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

    // 0x140beb773: xor rbx, rdi
    rbx = t153;

    // 0x140beb776: imul rbx, rdx
    rbx = t154;

    // 0x140beb77a: xor rbx, r9
    rbx = t155;

    // 0x140beb781: mov rcx, rbx
    rcx = v6072;

    // 0x140beb784: sub rcx, r14
    rcx = t156;

    // 0x140beb787: sub rcx, rsi
    rcx = t157;

    // 0x140beb78a: sub rcx, r8
    rcx = v6100;

    // 0x140beb78d: sub rcx, rax
    rcx = v6108;

    // 0x140beb79a: add rdx, rcx
    rdx = t158;

    // 0x140beb79d: add r14, qword ptr [rbp - 0xb8]
    r14 = t159;

    // 0x140beb7a4: add r14, rsi
    r14 = t160;

    // 0x140beb7a7: add r14, rax
    r14 = v6142;

    // 0x140beb7aa: add r14, r8
    r14 = v6150;

    // 0x140beb7bb: add r14, rax
    r14 = t161;

    // 0x140beb7be: add r14, rdx
    r14 = v6172;

    // 0x140beb7d3: imul rdx, r15
    rdx = t162;

    // 0x140beb7d7: or r13, qword ptr [rbp - 0x10]
    r13 = t163;

    // 0x140beb7db: mov r14, r13
    r14 = v6207;

    // 0x140beb7de: mov r11, r13
    r11 = v6207;

    // 0x140beb7e1: imul r14, r15
    r14 = t164;

    // 0x140beb7ef: mov rax, r14
    rax = v6218;

    // 0x140beb7f2: imul rax, rcx
    rax = t165;

    // 0x140beb7f6: add rax, rdx
    rax = t166;

    // 0x140beb7f9: mov r13, qword ptr [rbp - 0xa8]
    r13 = v4595;

    // 0x140beb800: mov esi, r13d
    rsi = t167;

    // 0x140beb803: and esi, 0x38dd7f13
    rsi = t168;

    // 0x140beb809: add esi, esi
    rsi = t169;

    // 0x140beb815: lea rdx, [rdi + r13]
    rdx = t170;

    // 0x140beb819: mov r9, rdx
    r9 = v6262;

    // 0x140beb81c: sub rdx, rsi
    rdx = t171;

    // 0x140beb823: imul r10, r15
    r10 = t172;

    // 0x140beb831: and r9, rbx
    r9 = t173;

    // 0x140beb834: mov rsi, r13
    rsi = v6238;

    // 0x140beb837: shr rsi, 0x22
    rsi = t174;

    // 0x140beb83b: shr r13, 0x21
    r13 = t175;

    // 0x140beb83f: and r13d, 0xcb3629d
    r13 = t176;

    // 0x140beb849: adc esi, 0
    rsi = t177;

    // 0x140beb84c: and rdx, rbx
    rdx = t178;

    // 0x140beb852: sbb esi, r13d
    rsi = t179;

    // 0x140beb855: add esi, 0x2659b14e
    rsi = t180;

    // 0x140beb85b: shl rsi, 0x22
    rsi = t181;

    // 0x140beb85f: or rsi, rdx
    rsi = t182;

    // 0x140beb862: imul r14, r8
    r14 = t183;

    // 0x140beb866: add r10, r14
    r10 = t184;

    // 0x140beb873: imul rdx, rsi
    rdx = t185;

    // 0x140beb877: add rsi, r10
    rsi = t186;

    // 0x140beb87a: add rdx, r10
    rdx = t187;

    // 0x140beb887: mov r9, qword ptr [rbp - 0x88]
    r9 = v3452;

    // 0x140beb898: add rdi, r10
    rdi = t188;

    // 0x140beb89b: mov r13, qword ptr [rbp - 0x30]
    r13 = v5437;

    // 0x140beb89f: imul rsi, r13
    rsi = v6395;

    // 0x140beb8a3: sub rdx, rsi
    rdx = t189;

    // 0x140beb8a6: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5604;

    // 0x140beb8ae: sub rdi, rsi
    rdi = t190;

    // 0x140beb8b1: sub rdi, rdx
    rdi = v6458;

    // 0x140beb8be: add r8, rdi
    r8 = t191;

    // 0x140beb8c1: imul r15, rcx
    r15 = t192;

    // 0x140beb8c5: add rax, rsi
    rax = t193;

    // 0x140beb8c8: sub r14, rsi
    r14 = t194;

    // 0x140beb8cb: add r14, r15
    r14 = t195;

    // 0x140beb8ce: add rax, rdx
    rax = v6488;

    // 0x140beb8d1: sub r14, rdx
    r14 = v6504;

    // 0x140beb8d4: mov r15, qword ptr [rbp - 0x20]
    r15 = v5981;

    // 0x140beb8dc: add rax, r8
    rax = v6512;

    // 0x140beb8df: sub r14, r8
    r14 = v6520;

    // 0x140beb8e2: mov r8, r12
    r8 = v6054;

    // 0x140beb8ed: add r14, rax
    r14 = v6534;

    // 0x140beb8f0: mov r12, qword ptr [rbp - 0x68]
    r12 = v4543;

    // 0x140beb8f4: mov rdx, qword ptr [rbp - 0x58]
    rdx = v5055;

    // 0x140beb8fb: mov rax, r12
    rax = v6579;

    // 0x140beb8fe: mov r10, r11
    r10 = v6216;

    // 0x140beb901: imul rax, r11
    rax = t196;

    // 0x140beb90f: mov rsi, r9
    rsi = v6413;

    // 0x140beb918: mov r9, rdx
    r9 = v6577;

    // 0x140beb91b: sub rcx, rax
    rcx = t197;

    // 0x140beb928: add rdx, rcx
    rdx = t198;

    // 0x140beb92b: lea rcx, [rax + r9]
    rcx = t199;

    // 0x140beb92f: sub r12, rax
    r12 = t200;

    // 0x140beb932: imul rdx, r13
    rdx = v6626;

    // 0x140beb936: add rcx, rdx
    rcx = t201;

    // 0x140beb939: sub r12, rdx
    r12 = t202;

    // 0x140beb93c: mov rdx, r8
    rdx = v6550;

    // 0x140beb93f: or rdx, r15
    rdx = v6528;

    // 0x140beb942: mov rdi, rbx
    rdi = v6452;

    // 0x140beb945: mov rax, rbx
    rax = v6452;

    // 0x140beb948: or rax, rdx
    rax = v6666;

    // 0x140beb94b: mov rbx, rdx
    rbx = v6666;

    // 0x140beb952: mov r8, rax
    r8 = v6677;

    // 0x140beb959: add r12, rcx
    r12 = v6648;

    // 0x140beb95c: mov r11, qword ptr [rbp - 0x90]
    r11 = v4556;

    // 0x140beb963: mov rdx, qword ptr [rbp - 8]
    rdx = v5072;

    // 0x140beb967: sub r11, rdx
    r11 = t203;

    // 0x140beb96a: mov rax, r11
    rax = v6715;

    // 0x140beb96d: imul rax, r10
    rax = t204;

    // 0x140beb971: mov r9, r10
    r9 = v6589;

    // 0x140beb988: mov rsi, rdx
    rsi = v6713;

    // 0x140beb98b: sub rcx, rax
    rcx = t205;

    // 0x140beb998: add rdx, rcx
    rdx = t206;

    // 0x140beb99b: lea rcx, [rax + rsi]
    rcx = t207;

    // 0x140beb99f: sub r11, rax
    r11 = t208;

    // 0x140beb9a2: imul rdx, r13
    rdx = v6771;

    // 0x140beb9a6: add rcx, rdx
    rcx = t209;

    // 0x140beb9a9: sub r11, rdx
    r11 = t210;

    // 0x140beb9b0: add r11, rcx
    r11 = v6793;

    // 0x140beb9b3: mov rax, qword ptr [rbp - 0xa0]
    rax = v3456;

    // 0x140beb9ba: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v5038;

    // 0x140beb9c1: sub rax, rdx
    rax = t211;

    // 0x140beb9c4: mov r8, qword ptr [rbp - 0x10]
    r8 = v4950;

    // 0x140beb9c8: or r8, r13
    r8 = v6833;

    // 0x140beb9cb: or r8, qword ptr [rbp - 0x48]
    r8 = t212;

    // 0x140beb9cf: or r8, rbx
    r8 = v6842;

    // 0x140beb9d6: or r8, rdi
    r8 = v6849;

    // 0x140beb9dd: mov r10, rdi
    r10 = v6673;

    // 0x140beb9e0: imul rax, r8
    rax = t213;

    // 0x140beb9e4: add rax, rdx
    rax = t214;

    // 0x140beb9ee: or r9, r13
    r9 = t215;

    // 0x140beb9f1: mov rcx, r9
    rcx = v6910;

    // 0x140beb9f4: mov rdi, qword ptr [rbp - 0x98]
    rdi = v2792;

    // 0x140beb9fb: imul rcx, rdi
    rcx = t216;

    // 0x140beba09: mov rax, rcx
    rax = v6921;

    // 0x140beba0c: imul rax, rdx
    rax = t217;

    // 0x140beba10: add rax, qword ptr [rbp - 0x110]
    rax = t218;

    // 0x140beba21: imul rcx, rsi
    rcx = t219;

    // 0x140beba37: add rsi, rcx
    rsi = t220;

    // 0x140beba3a: add rdi, rcx
    rdi = t221;

    // 0x140beba3d: mov rcx, rdi
    rcx = v6965;

    // 0x140beba44: add rax, rsi
    rax = v6933;

    // 0x140beba47: sub rcx, rsi
    rcx = v6973;

    // 0x140beba4e: add rcx, rax
    rcx = v6979;

    // 0x140beba66: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3702;

    // 0x140beba7f: mov rdx, r9
    rdx = v7028;

    // 0x140beba86: add rdx, rcx
    rdx = v7024;

    // 0x140beba9b: add rax, r9
    rax = v7048;

    // 0x140bebaa2: add rdx, rax
    rdx = v7066;

    // 0x140bebaa5: sub r9, rax
    r9 = v7048;

    // 0x140bebab0: add rax, qword ptr [rbp - 0xe8]
    rax = v4121;

    // 0x140bebab7: add rax, r9
    rax = v7092;

    // 0x140bebabe: add rdi, r9
    rdi = v7078;

    // 0x140bebac5: add rdx, rax
    rdx = v7120;

    // 0x140bebac8: sub rdi, rax
    rdi = v7112;

    // 0x140bebad0: add rdi, rdx
    rdi = v7124;

    // 0x140bebad3: mov r13, qword ptr [rbp - 0x40]
    r13 = v5087;

    // 0x140bebae1: mov rcx, r13
    rcx = v7152;

    // 0x140bebae4: sub rcx, rax
    rcx = v7171;

    // 0x140bebae7: mov r8, r13
    r8 = v7152;

    // 0x140bebaea: mov rdx, r13
    rdx = v7152;

    // 0x140bebb0e: add r10, rcx
    r10 = v7198;

    // 0x140bebb14: mov rbx, r10
    rbx = v7208;

    // 0x140bebb1b: mov r9, rdx
    r9 = v7183;

    // 0x140bebb22: mov rsi, rdx
    rsi = v7183;

    // 0x140bebb2f: add rdx, r13
    rdx = v7196;

    // 0x140bebb3d: add rcx, r13
    rcx = v7196;

    // 0x140bebb43: mov r13, r15
    r13 = v7185;

    // 0x140bebb50: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3663;

    // 0x140bebb57: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3750;

    // 0x140bebb5e: mov r15, qword ptr [rbp - 0xf8]
    r15 = v4242;

    // 0x140bebb79: mov r15, qword ptr [rbp - 0xb0]
    r15 = v2673;

    // 0x140bebb80: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6180;

    // 0x140bebb93: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v6891;

    // 0x140bebba1: mov rcx, qword ptr [rbp - 0x98]
    rcx = v6999;

    // 0x140bebbc4: mov rcx, rax
    rcx = v7454;

    // 0x140bebbf7: or rcx, rsi
    rcx = v7516;

    // 0x140bebc04: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3452;

    // 0x140bebc25: mov rdi, qword ptr [rbp - 0x130]
    rdi = v3422;

    // 0x140bebc2c: or rdi, rsi
    rdi = v7590;

    // 0x140bebc2f: or rdi, qword ptr [rbp - 0x58]
    rdi = v6684;

    // 0x140bebc33: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5604;

    // 0x140bebc37: or rdi, rdx
    rdi = v7613;

    // 0x140bebc3a: mov r8, qword ptr [rbp - 0x100]
    r8 = v4569;

    // 0x140bebc41: sub r8, rcx
    r8 = t222;

    // 0x140bebc48: add r8, rcx
    r8 = v7557;

    // 0x140bebc52: mov r13, qword ptr [rbp - 0x40]
    r13 = v5087;

    // 0x140bebc56: sub rax, r13
    rax = v7568;

    // 0x140bebc66: mov r11, qword ptr [rbp - 0x108]
    r11 = v4582;

    // 0x140bebc6d: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v5004;

    // 0x140bebc74: sub r11, rdi
    r11 = t223;

    // 0x140bebc77: mov rax, qword ptr [rbp - 0x50]
    rax = v6589;

    // 0x140bebc7b: imul r8, rax
    r8 = t224;

    // 0x140bebc89: imul rcx, rax
    rcx = t225;

    // 0x140bebc9e: imul rbx, rax
    rbx = t226;

    // 0x140bebca2: imul rax, r11
    rax = t227;

    // 0x140bebca6: mov r9, qword ptr [rbp - 0xc0]
    r9 = v3702;

    // 0x140bebcb0: add rdi, rax
    rdi = t228;

    // 0x140bebcb3: sub r9, rax
    r9 = t229;

    // 0x140bebcb6: sub r11, rax
    r11 = t230;

    // 0x140bebcb9: mov rax, r11
    rax = v7743;

    // 0x140bebcbc: mov r12, qword ptr [rbp - 0x30]
    r12 = v5437;

    // 0x140bebcc0: imul r9, r12
    r9 = v7735;

    // 0x140bebcc4: add rdi, r9
    rdi = t231;

    // 0x140bebcc7: sub rax, r9
    rax = t232;

    // 0x140bebccf: add rax, rdi
    rax = v7759;

    // 0x140bebcd9: mov rax, qword ptr [rbp - 0xa8]
    rax = v4595;

    // 0x140bebce0: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v5021;

    // 0x140bebce7: sub rax, rdi
    rax = t233;

    // 0x140bebcea: imul rax, qword ptr [rbp - 8]
    rax = t234;

    // 0x140bebcef: add rax, rdi
    rax = t235;

    // 0x140bebcf9: mov rax, qword ptr [rbp - 0x138]
    rax = v3546;

    // 0x140bebd00: or rax, rsi
    rax = v7833;

    // 0x140bebd03: mov rsi, qword ptr [rbp - 0x90]
    rsi = v4556;

    // 0x140bebd0a: mov rdi, qword ptr [rbp - 0x118]
    rdi = v4608;

    // 0x140bebd11: sub rdi, rsi
    rdi = t236;

    // 0x140bebd14: mov r14, qword ptr [rbp - 0x28]
    r14 = v6054;

    // 0x140bebd18: or rax, r14
    rax = v7835;

    // 0x140bebd1b: imul rax, rdi
    rax = v7846;

    // 0x140bebd1f: add rax, rsi
    rax = t237;

    // 0x140bebd29: mov r11, qword ptr [rbp - 0xb8]
    r11 = v4528;

    // 0x140bebd30: mov rax, r11
    rax = v7886;

    // 0x140bebd33: sub rax, r13
    rax = v7888;

    // 0x140bebd36: lea rsi, [r8 + r13]
    rsi = v7689;

    // 0x140bebd3a: sub rax, r8
    rax = t238;

    // 0x140bebd47: add rdi, rax
    rdi = t239;

    // 0x140bebd4a: add rdi, qword ptr [rbp - 0x70]
    rdi = t240;

    // 0x140bebd4e: add rax, qword ptr [rbp - 0x60]
    rax = t241;

    // 0x140bebd56: mov r13, rdx
    r13 = v7613;

    // 0x140bebd59: add rsi, rdi
    rsi = v7898;

    // 0x140bebd5c: sub rax, rdi
    rax = v7926;

    // 0x140bebd69: add rdi, rax
    rdi = t242;

    // 0x140bebd70: add rdi, rsi
    rdi = v7940;

    // 0x140bebd7a: mov r9, qword ptr [rbp - 0xc8]
    r9 = v4141;

    // 0x140bebd81: mov rsi, r11
    rsi = v7886;

    // 0x140bebda4: imul rdi, qword ptr [rbp - 0x10]
    rdi = v8021;

    // 0x140bebda9: add rsi, qword ptr [rbp - 0x78]
    rsi = t243;

    // 0x140bebdad: sub rsi, rdi
    rsi = t244;

    // 0x140bebdba: add r8, rsi
    r8 = t245;

    // 0x140bebdbd: imul r8, qword ptr [rbp - 0x48]
    r8 = t246;

    // 0x140bebdd2: add rdx, r8
    rdx = t247;

    // 0x140bebddc: add rax, qword ptr [rbp - 0x80]
    rax = t248;

    // 0x140bebdf1: mov rdi, rbx
    rdi = v7709;

    // 0x140bebdf4: add rax, rbx
    rax = t249;

    // 0x140bebdf7: imul rax, r12
    rax = v8123;

    // 0x140bebdfb: sub rdi, rax
    rdi = t250;

    // 0x140bebe08: add rdx, rdi
    rdx = t251;

    // 0x140bebe0b: add rdx, 0x37898
    rdx = t252;

    // 0x140bebe16: sub rdi, rdx
    rdi = v8135;

    // 0x140bebe23: add rsi, rdi
    rsi = t253;

    // 0x140bebe2b: sub rdi, rsi
    rdi = v8165;

    // 0x140bebe2e: mov r8, rdi
    r8 = v8187;

    // 0x140bebe3b: add rdi, r8
    rdi = t254;

    // 0x140bebe42: add rcx, r9
    rcx = t255;

    // 0x140bebe45: add rcx, rax
    rcx = t256;

    // 0x140bebe48: add rcx, rdx
    rcx = v8219;

    // 0x140bebe4b: add rcx, rsi
    rcx = v8227;

    // 0x140bebe4e: add rcx, rdi
    rcx = v8235;

    // 0x140bebe5b: add rax, rcx
    rax = t257;

    // 0x140bebe5e: add rax, qword ptr [rbp - 0x38]
    rax = t258;

    // 0x140bebe62: mov r12, r15
    r12 = v7349;

    // 0x140bebe6c: pop rbp
    rbp = v2057;

    // 0x140477141: mov rsp, r12
    rsp = v8269;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6567;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6703;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6813;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7397;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7144;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7636;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7779;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7814;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7867;

    // 0x14038d2f8: pop rax
    rax = v8329;

    // 0x14038d313: pop rax
    rax = v8597;

    // 0x14038d3d5: pop rbx
    rbx = v8347;

    // 0x14038d3d6: pop rax
    rax = v8644;

    // 0x1400156ed: mov rax, qword ptr [r12 + 0xb8]
    rax = v8706;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v9022;

    // 0x14038efcd: mov rsp, r12
    rsp = v8989;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t259;
    zmm0 = t260;
    zmm0 = t261;
    zmm0 = t262;
    zmm0 = t263;
    zmm0 = t264;
    zmm0 = t265;
    zmm0 = t266;
    zmm0 = t267;
    zmm0 = t268;

    // 0x14038f004: mov r12, rsp
    r12 = v9062;

    // 0x141b21bc2: mov rbp, rsp
    rbp = v10056;

    // 0x141b21bc6: mov rdx, qword ptr [r12]
    rdx = v8297;

    // 0x141b21bca: mov rdi, qword ptr [r12 + 0x40]
    rdi = v8307;

    // 0x141b21bcf: mov r8, qword ptr [r12 + 0x48]
    r8 = v8309;

    // 0x141b21bd4: mov r9, qword ptr [r12 + 0x80]
    r9 = v8317;

    // 0x141b21bf4: mov r10, qword ptr [r12 + 0xf0]
    r10 = v8331;

    // 0x141b21c04: mov rbx, qword ptr [r12 + 0x118]
    rbx = v8339;

    // 0x141b21c0c: mov r14, qword ptr [r12 + 0x148]
    r14 = v8719;

    // 0x141b21c14: mov r15, qword ptr [r12 + 0x150]
    r15 = v8349;

    // 0x141b21c64: sete bl
    rbx = t269;

    // 0x141b21c6b: mov r10, r8
    r10 = v10220;

    // 0x141b21c6e: cmove r10, r9
    r10 = v10232;

    // 0x141b21c72: mov r10, qword ptr [r10]
    r10 = v9044;

    // 0x141b21c75: cmovne rdi, r9
    rdi = v10218;

    // 0x141b21c7c: cmove r9, r8
    r9 = v10220;

    // 0x141b21cba: sete dl
    rdx = t270;

    // 0x141b21cbd: or dl, bl
    rdx = t271;

    // 0x141b21cce: cmove rcx, r10
    rcx = v10094;

    // 0x141b21cec: cmove rax, rsi
    rax = v10334;

    // 0x141b21cf4: pop rbp
    rbp = v8339;

    // 0x142b9fc81: mov rbp, rsp
    rbp = v10390;

    // 0x142b9fc85: mov rcx, qword ptr [r12]
    rcx = v10248;

    // 0x142b9fc91: mov rdx, qword ptr [r12 + 0x118]
    rdx = v8339;

    // 0x142b9fcae: sete bl
    rbx = t269;

    // 0x142b9fcb5: mov r9, rdi
    r9 = v10424;

    // 0x142b9fcb8: cmove r9, r8
    r9 = v10436;

    // 0x142b9fcbc: mov r9, qword ptr [r9]
    r9 = v10375;

    // 0x142b9fcbf: cmovne rsi, r8
    rsi = v10422;

    // 0x142b9fcc6: cmove r8, rdi
    r8 = v10424;

    // 0x142b9fd07: cmove rcx, rdx
    rcx = v10512;

    // 0x142b9fd1b: cmove rax, rdi
    rax = v10497;

    // 0x142b9fd23: pop rbp
    rbp = v10385;

    // 0x140415c99: mov rbp, qword ptr [r12 + 0x190]
    rbp = v10493;

    // 0x1421da2f6: mov rax, qword ptr [r12 + 0xa0]
    rax = v10296;

    // 0x1421da306: mov rdx, qword ptr [r12 + 0x190]
    rdx = v10554;

    // 0x1403ee124: mov rbp, qword ptr [r12 + 0x190]
    rbp = v10597;

    // 0x1403ee134: mov cr8, rax
    cr8 = v10621;

    // 0x1403db286: mov rbp, qword ptr [r12 + 0x190]
    rbp = v10629;

    // 0x141eba5f7: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v10296;

    // 0x141eba607: mov rdx, qword ptr [r12 + 0x118]
    rdx = v10514;

    // 0x141eba619: xor rsi, qword ptr [r12 + 0x80]
    rsi = t272;

    // 0x141eba621: mov rdi, qword ptr [r12 + 0x190]
    rdi = v10653;

    // 0x140438df2: mov rsp, r12
    rsp = v10037;

    // 0x14038d3d8: mov rcx, qword ptr [rsp + 8]
    rcx = v10724;

    // 0x14038d3dd: movups xmm2, xmmword ptr [rsp + 0x10]
    zmm2 = 0x0;

    // 0x14038d3e2: movups xmm12, xmmword ptr [rsp + 0x20]
    zmm12 = 0x0;

    // 0x14038d3e8: mov r8, qword ptr [rsp + 0x30]
    r8 = v10676;

    // 0x14038d3ed: movups xmm9, xmmword ptr [rsp + 0x38]
    zmm9 = 0x0;

    // 0x14038d3f3: mov r12, qword ptr [rsp + 0x48]
    r12 = v10272;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = v8309;

    // 0x14038d3fd: movups xmm3, xmmword ptr [rsp + 0x58]
    zmm3 = 0x0;

    // 0x14038d402: movups xmm8, xmmword ptr [rsp + 0x68]
    zmm8 = 0x0;

    // 0x14038d408: movups xmm5, xmmword ptr [rsp + 0x78]
    zmm5 = 0x0;

    // 0x14038d40d: mov rsi, qword ptr [rsp + 0x88]
    rsi = v10082;

    // 0x14038d415: movups xmm15, xmmword ptr [rsp + 0x98]
    zmm15 = 0x0;

    // 0x14038d41e: movups xmm7, xmmword ptr [rsp + 0xb0]
    zmm7 = 0x0;

    // 0x14038d426: movups xmm14, xmmword ptr [rsp + 0xc8]
    zmm14 = 0x0;

    // 0x14038d42f: movups xmm6, xmmword ptr [rsp + 0xd8]
    zmm6 = 0x0;

    // 0x14038d437: mov r9, qword ptr [rsp + 0xe8]
    r9 = v10717;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = v10463;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v10362;

    // 0x14038d457: mov r11, qword ptr [rsp + 0x108]
    r11 = 0x0;

    // 0x14038d45f: movups xmm11, xmmword ptr [rsp + 0x110]
    zmm11 = 0x0;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v10514;

    // 0x14038d478: movups xmm4, xmmword ptr [rsp + 0x130]
    zmm4 = 0x0;

    // 0x14038d480: movups xmm10, xmmword ptr [rsp + 0x140]
    zmm10 = 0x0;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v10676;

    // 0x14038d491: mov rdi, qword ptr [rsp + 0x158]
    rdi = v10685;

    // 0x14038d499: movups xmm0, xmmword ptr [rsp + 0x160]
    zmm0 = 0x0;

    // 0x14038d4a1: mov rdx, qword ptr [rsp + 0x170]
    rdx = v10694;

    // 0x14038d4a9: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x14038d4b1: movups xmm13, xmmword ptr [rsp + 0x188]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v10826;

    // 0x14014ff7b: mov rax, rcx
    rax = v10820;

    // 0x14014ff88: mov r10, rsi
    r10 = v10954;

    // 0x14014ff8b: imul r10, r8
    r10 = t273;

    // 0x14014ff8f: mov rbx, r10
    rbx = v10962;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t274;

    // 0x14014ff96: mov rcx, r10
    rcx = v10962;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t275;

    // 0x14014ff9d: shr rbx, cl
    rbx = t276;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v10876;

    // 0x14014ffa3: xor rbx, r10
    rbx = t277;

    // 0x14014ffa6: imul rbx, r8
    rbx = t278;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t279;

    // 0x14014ffb1: or rax, r9
    rax = v10850;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t280;

    // 0x14014ffc9: neg rcx
    rcx = t281;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t282;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t283;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t284;

    // 0x14014fff8: imul rdx, rbx
    rdx = t285;

    // 0x140150003: sub r9, rdx
    r9 = t286;

    // 0x140150006: mov rdx, rax
    rdx = v11018;

    // 0x140150009: call r9
    rsp = 0x7fff001fef08;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t287;
    *(uint8_t*)0x7fff001fee4e = t288;
    *(uint8_t*)0x7fff001fee4d = t289;
    *(uint8_t*)0x7fff001fee4c = t290;
    *(uint8_t*)0x7fff001fee4b = t291;
    *(uint8_t*)0x7fff001fee4a = t292;
    *(uint8_t*)0x7fff001fee49 = t293;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t294;
    *(uint8_t*)0x7fff001fee76 = t295;
    *(uint8_t*)0x7fff001fee75 = t296;
    *(uint8_t*)0x7fff001fee74 = t297;
    *(uint8_t*)0x7fff001fee73 = t298;
    *(uint8_t*)0x7fff001fee72 = t299;
    *(uint8_t*)0x7fff001fee71 = t300;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t301;
    *(uint8_t*)0x7fff001fee96 = t302;
    *(uint8_t*)0x7fff001fee95 = t303;
    *(uint8_t*)0x7fff001fee94 = t304;
    *(uint8_t*)0x7fff001fee93 = t305;
    *(uint8_t*)0x7fff001fee92 = t306;
    *(uint8_t*)0x7fff001fee91 = t307;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t308;
    *(uint8_t*)0x7fff001feece = t309;
    *(uint8_t*)0x7fff001feecd = t310;
    *(uint8_t*)0x7fff001feecc = t311;
    *(uint8_t*)0x7fff001feecb = t312;
    *(uint8_t*)0x7fff001feeca = t313;
    *(uint8_t*)0x7fff001feec9 = t314;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t315;
    *(uint8_t*)0x7fff001fee26 = t316;
    *(uint8_t*)0x7fff001fee25 = t317;
    *(uint8_t*)0x7fff001fee24 = t318;
    *(uint8_t*)0x7fff001fee23 = t319;
    *(uint8_t*)0x7fff001fee22 = t320;
    *(uint8_t*)0x7fff001fee21 = t321;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t322;
    *(uint8_t*)0x7fff001fef2e = t323;
    *(uint8_t*)0x7fff001fef2d = t324;
    *(uint8_t*)0x7fff001fef2c = t325;
    *(uint8_t*)0x7fff001fef2b = t326;
    *(uint8_t*)0x7fff001fef2a = t327;
    *(uint8_t*)0x7fff001fef29 = t328;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t329;
    *(uint8_t*)0x7fff001fef3e = t330;
    *(uint8_t*)0x7fff001fef3d = t331;
    *(uint8_t*)0x7fff001fef3c = t332;
    *(uint8_t*)0x7fff001fef3b = t333;
    *(uint8_t*)0x7fff001fef3a = t334;
    *(uint8_t*)0x7fff001fef39 = t335;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t336;
    *(uint8_t*)0x7fff001fef46 = t337;
    *(uint8_t*)0x7fff001fef45 = t338;
    *(uint8_t*)0x7fff001fef44 = t339;
    *(uint8_t*)0x7fff001fef43 = t340;
    *(uint8_t*)0x7fff001fef42 = t341;
    *(uint8_t*)0x7fff001fef41 = t342;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t343;
    *(uint8_t*)0x7fff001fef66 = t344;
    *(uint8_t*)0x7fff001fef65 = t345;
    *(uint8_t*)0x7fff001fef64 = t346;
    *(uint8_t*)0x7fff001fef63 = t347;
    *(uint8_t*)0x7fff001fef62 = t348;
    *(uint8_t*)0x7fff001fef61 = t349;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t350;
    *(uint8_t*)0x7fff001fef96 = t351;
    *(uint8_t*)0x7fff001fef95 = t352;
    *(uint8_t*)0x7fff001fef94 = t353;
    *(uint8_t*)0x7fff001fef93 = t354;
    *(uint8_t*)0x7fff001fef92 = t355;
    *(uint8_t*)0x7fff001fef91 = t356;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t357;
    *(uint8_t*)0x7fff001fef9e = t358;
    *(uint8_t*)0x7fff001fef9d = t359;
    *(uint8_t*)0x7fff001fef9c = t360;
    *(uint8_t*)0x7fff001fef9b = t361;
    *(uint8_t*)0x7fff001fef9a = t362;
    *(uint8_t*)0x7fff001fef99 = t363;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t364;
    *(uint8_t*)0x7fff001fefb6 = t365;
    *(uint8_t*)0x7fff001fefb5 = t366;
    *(uint8_t*)0x7fff001fefb4 = t367;
    *(uint8_t*)0x7fff001fefb3 = t368;
    *(uint8_t*)0x7fff001fefb2 = t369;
    *(uint8_t*)0x7fff001fefb1 = t370;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403eaf46: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141040c40: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141040c51: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140bead39: push rbp
    *(uint8_t*)0x7fff001fee37 = t343;
    *(uint8_t*)0x7fff001fee36 = t344;
    *(uint8_t*)0x7fff001fee35 = t345;
    *(uint8_t*)0x7fff001fee34 = t346;
    *(uint8_t*)0x7fff001fee33 = t347;
    *(uint8_t*)0x7fff001fee32 = t348;
    *(uint8_t*)0x7fff001fee31 = t349;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140bead66: mov qword ptr [rbp - 0x98], rbx
    *(uint64_t*)0x7fff001fed98 = v2792;

    // 0x140bead8e: cmp rdx, 0x40
    *(bytes<0>*)<sym> = 0x3b91ff000;

    // 0x140beadad: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x15f478f103dd3f9a;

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
    *(bytes<0>*)<sym> = 0xd7492d97c50902f;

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
    *(bytes<0>*)<sym> = 0xd7492d97c509030;

    // 0x140beaf1e: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t371;
    *(uint8_t*)0x7fff001fed96 = t372;
    *(uint8_t*)0x7fff001fed95 = t373;
    *(uint8_t*)0x7fff001fed94 = t374;
    *(uint8_t*)0x7fff001fed93 = t375;
    *(uint8_t*)0x7fff001fed92 = t376;
    *(uint8_t*)0x7fff001fed91 = t377;
    *(uint64_t*)0x7fff001fed90 = v3456;

    // 0x140beaf35: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v3454;

    // 0x140beaf3c: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t378;
    *(uint8_t*)0x7fff001fede6 = t379;
    *(uint8_t*)0x7fff001fede5 = t380;
    *(uint8_t*)0x7fff001fede4 = t381;
    *(uint8_t*)0x7fff001fede3 = t382;
    *(uint8_t*)0x7fff001fede2 = t383;
    *(uint8_t*)0x7fff001fede1 = t384;
    *(uint64_t*)0x7fff001fede0 = v3510;

    // 0x140beaf4c: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xe0f007d294509951;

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
    *(bytes<0>*)<sym> = 0xe0f007d294509952;

    // 0x140beafa4: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v3452;

    // 0x140beafb5: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xf0;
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
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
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
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0xb;
    *(uint8_t*)0x7fff001fed39 = 0x72;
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
    *(uint8_t*)0x7fff001feda7 = t385;
    *(uint8_t*)0x7fff001feda6 = t386;
    *(uint8_t*)0x7fff001feda5 = t387;
    *(uint8_t*)0x7fff001feda4 = t388;
    *(uint8_t*)0x7fff001feda3 = t389;
    *(uint8_t*)0x7fff001feda2 = t390;
    *(uint8_t*)0x7fff001feda1 = t391;
    *(uint64_t*)0x7fff001feda0 = v4556;

    // 0x140beb27e: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t392;
    *(uint8_t*)0x7fff001fed36 = t393;
    *(uint8_t*)0x7fff001fed35 = t394;
    *(uint8_t*)0x7fff001fed34 = t395;
    *(uint8_t*)0x7fff001fed33 = t396;
    *(uint8_t*)0x7fff001fed32 = t397;
    *(uint8_t*)0x7fff001fed31 = t398;
    *(uint64_t*)0x7fff001fed30 = v4569;

    // 0x140beb28c: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = t399;
    *(uint8_t*)0x7fff001fed2e = t400;
    *(uint8_t*)0x7fff001fed2d = t401;
    *(uint8_t*)0x7fff001fed2c = t402;
    *(uint8_t*)0x7fff001fed2b = t403;
    *(uint8_t*)0x7fff001fed2a = t404;
    *(uint8_t*)0x7fff001fed29 = t405;
    *(uint64_t*)0x7fff001fed28 = v4582;

    // 0x140beb29a: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t406;
    *(uint8_t*)0x7fff001fed8e = t407;
    *(uint8_t*)0x7fff001fed8d = t408;
    *(uint8_t*)0x7fff001fed8c = t409;
    *(uint8_t*)0x7fff001fed8b = t410;
    *(uint8_t*)0x7fff001fed8a = t411;
    *(uint8_t*)0x7fff001fed89 = t412;
    *(uint64_t*)0x7fff001fed88 = v4595;

    // 0x140beb2a8: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = t413;
    *(uint8_t*)0x7fff001fed1e = t414;
    *(uint8_t*)0x7fff001fed1d = t415;
    *(uint8_t*)0x7fff001fed1c = t416;
    *(uint8_t*)0x7fff001fed1b = t417;
    *(uint8_t*)0x7fff001fed1a = t418;
    *(uint8_t*)0x7fff001fed19 = t419;
    *(uint64_t*)0x7fff001fed18 = v4608;

    // 0x140beb2b7: mov qword ptr [r8 + r11], rcx
    *(uint8_t*)0x7fff001fecf7 = 0xd6;
    *(uint8_t*)0x7fff001fecf6 = 0x60;
    *(uint8_t*)0x7fff001fecf5 = 0xb4;
    *(uint8_t*)0x7fff001fecf4 = 0xeb;
    *(uint8_t*)0x7fff001fecf3 = 0x59;
    *(uint8_t*)0x7fff001fecf2 = 0x68;
    *(uint8_t*)0x7fff001fecf1 = 0x2a;
    *(uint64_t*)0x7fff001fecf0 = v4621;

    // 0x140beb2d2: cmp rdi, rax
    *(bytes<0>*)<sym> = t420;

    // 0x140beb2fe: and r8d, edx
    *(bytes<0>*)<sym> = t421;

    // 0x140beb3d3: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4950;

    // 0x140beb3e1: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = t422;
    *(uint8_t*)0x7fff001fedb6 = t423;
    *(uint8_t*)0x7fff001fedb5 = t424;
    *(uint8_t*)0x7fff001fedb4 = t425;
    *(uint8_t*)0x7fff001fedb3 = t426;
    *(uint8_t*)0x7fff001fedb2 = t427;
    *(uint8_t*)0x7fff001fedb1 = t428;
    *(uint64_t*)0x7fff001fedb0 = v4725;

    // 0x140beb3fb: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0xd6;
    *(uint8_t*)0x7fff001fed56 = 0x60;
    *(uint8_t*)0x7fff001fed55 = 0xb4;
    *(uint8_t*)0x7fff001fed54 = 0xeb;
    *(uint8_t*)0x7fff001fed53 = 0x59;
    *(uint8_t*)0x7fff001fed52 = 0x68;
    *(uint8_t*)0x7fff001fed51 = 0x2a;
    *(uint64_t*)0x7fff001fed50 = v5004;

    // 0x140beb40e: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0xd6;
    *(uint8_t*)0x7fff001fed46 = 0x60;
    *(uint8_t*)0x7fff001fed45 = 0xb4;
    *(uint8_t*)0x7fff001fed44 = 0xeb;
    *(uint8_t*)0x7fff001fed43 = 0x59;
    *(uint8_t*)0x7fff001fed42 = 0x68;
    *(uint8_t*)0x7fff001fed41 = 0x2a;
    *(uint64_t*)0x7fff001fed40 = v5021;

    // 0x140beb421: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0xd6;
    *(uint8_t*)0x7fff001fed5e = 0x60;
    *(uint8_t*)0x7fff001fed5d = 0xb4;
    *(uint8_t*)0x7fff001fed5c = 0xeb;
    *(uint8_t*)0x7fff001fed5b = 0x59;
    *(uint8_t*)0x7fff001fed5a = 0x68;
    *(uint8_t*)0x7fff001fed59 = 0x2a;
    *(uint64_t*)0x7fff001fed58 = v5038;

    // 0x140beb434: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v5055;

    // 0x140beb444: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v5072;

    // 0x140beb45a: and r13d, r14d
    *(bytes<0>*)<sym> = t429;

    // 0x140beb48c: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t430;
    *(uint8_t*)0x7fff001fedbe = t431;
    *(uint8_t*)0x7fff001fedbd = t432;
    *(uint8_t*)0x7fff001fedbc = t433;
    *(uint8_t*)0x7fff001fedbb = t434;
    *(uint8_t*)0x7fff001fedba = t435;
    *(uint8_t*)0x7fff001fedb9 = t436;
    *(uint64_t*)0x7fff001fedb8 = v5152;

    // 0x140beb4cf: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = t437;
    *(uint8_t*)0x7fff001fedee = t438;
    *(uint8_t*)0x7fff001feded = t439;
    *(uint8_t*)0x7fff001fedec = t440;
    *(uint8_t*)0x7fff001fedeb = t441;
    *(uint8_t*)0x7fff001fedea = t442;
    *(uint8_t*)0x7fff001fede9 = t443;
    *(uint64_t*)0x7fff001fede8 = v5094;

    // 0x140beb576: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v5437;

    // 0x140beb594: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v5087;

    // 0x140beb5ca: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x1d11ee9aab7f9f4d;

    // 0x140beb5ff: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v5604;

    // 0x140beb60d: mov qword ptr [rbp - 0x70], r11
    *(uint64_t*)0x7fff001fedc0 = v5633;

    // 0x140beb739: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v5981;

    // 0x140beb77d: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = t444;
    *(uint8_t*)0x7fff001fedd6 = t445;
    *(uint8_t*)0x7fff001fedd5 = t446;
    *(uint8_t*)0x7fff001fedd4 = t447;
    *(uint8_t*)0x7fff001fedd3 = t448;
    *(uint8_t*)0x7fff001fedd2 = t449;
    *(uint8_t*)0x7fff001fedd1 = t450;
    *(uint64_t*)0x7fff001fedd0 = v6072;

    // 0x140beb7c1: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = t451;
    *(uint8_t*)0x7fff001fedfe = t452;
    *(uint8_t*)0x7fff001fedfd = t453;
    *(uint8_t*)0x7fff001fedfc = t454;
    *(uint8_t*)0x7fff001fedfb = t455;
    *(uint8_t*)0x7fff001fedfa = t456;
    *(uint8_t*)0x7fff001fedf9 = t457;
    *(uint64_t*)0x7fff001fedf8 = v6180;

    // 0x140beb800: mov esi, r13d
    *(bytes<0>*)<sym> = t458;

    // 0x140beb803: and esi, 0x38dd7f13
    *(bytes<0>*)<sym> = t459;

    // 0x140beb809: add esi, esi
    *(bytes<0>*)<sym> = t460;

    // 0x140beb83f: and r13d, 0xcb3629d
    *(bytes<0>*)<sym> = t461;

    // 0x140beb846: cmp r9, rdi
    *(bytes<0>*)<sym> = t462;

    // 0x140beb849: adc esi, 0
    *(bytes<0>*)<sym> = t463;

    // 0x140beb84f: cmp r9, rdx
    *(bytes<0>*)<sym> = t464;

    // 0x140beb852: sbb esi, r13d
    *(bytes<0>*)<sym> = t465;

    // 0x140beb855: add esi, 0x2659b14e
    *(bytes<0>*)<sym> = t466;

    // 0x140beb8e5: mov qword ptr [rbp - 0x28], r12
    *(uint64_t*)0x7fff001fee08 = v6054;

    // 0x140beb955: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v6677;

    // 0x140beb974: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = t467;
    *(uint8_t*)0x7fff001fede6 = t468;
    *(uint8_t*)0x7fff001fede5 = t469;
    *(uint8_t*)0x7fff001fede4 = t470;
    *(uint8_t*)0x7fff001fede3 = t471;
    *(uint8_t*)0x7fff001fede2 = t472;
    *(uint8_t*)0x7fff001fede1 = t473;
    *(uint64_t*)0x7fff001fede0 = v6589;

    // 0x140beb9d2: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v6684;

    // 0x140beb9d9: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = t474;
    *(uint8_t*)0x7fff001fee2e = t475;
    *(uint8_t*)0x7fff001fee2d = t476;
    *(uint8_t*)0x7fff001fee2c = t477;
    *(uint8_t*)0x7fff001fee2b = t478;
    *(uint8_t*)0x7fff001fee2a = t479;
    *(uint8_t*)0x7fff001fee29 = t480;
    *(uint64_t*)0x7fff001fee28 = v6867;

    // 0x140beb9e7: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t481;
    *(uint8_t*)0x7fff001fed96 = t482;
    *(uint8_t*)0x7fff001fed95 = t483;
    *(uint8_t*)0x7fff001fed94 = t484;
    *(uint8_t*)0x7fff001fed93 = t485;
    *(uint8_t*)0x7fff001fed92 = t486;
    *(uint8_t*)0x7fff001fed91 = t487;
    *(uint64_t*)0x7fff001fed90 = v6891;

    // 0x140beba51: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t488;
    *(uint8_t*)0x7fff001fed9e = t489;
    *(uint8_t*)0x7fff001fed9d = t490;
    *(uint8_t*)0x7fff001fed9c = t491;
    *(uint8_t*)0x7fff001fed9b = t492;
    *(uint8_t*)0x7fff001fed9a = t493;
    *(uint8_t*)0x7fff001fed99 = t494;
    *(uint64_t*)0x7fff001fed98 = v6999;

    // 0x140bebb37: cmp r8, rdx
    *(bytes<0>*)<sym> = 0xffffffffe30db6be;

    // 0x140bebb49: cmp rcx, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bebb65: mov qword ptr [rdx + rcx], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0xb;
    *(uint8_t*)0x7fff001ff009 = 0x72;
    *(uint64_t*)0x7fff001ff008 = v7319;

    // 0x140bebb76: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x1cf24942;

    // 0x140bebb84: mov qword ptr [r15], rcx
    *(uint8_t*)0x7fff001fee47 = t495;
    *(uint8_t*)0x7fff001fee46 = t496;
    *(uint8_t*)0x7fff001fee45 = t497;
    *(uint8_t*)0x7fff001fee44 = t498;
    *(uint8_t*)0x7fff001fee43 = t499;
    *(uint8_t*)0x7fff001fee42 = t500;
    *(uint8_t*)0x7fff001fee41 = t501;
    *(uint64_t*)0x7fff001fee40 = v7351;

    // 0x140bebb87: mov qword ptr [r15 + 8], r14
    *(uint8_t*)0x7fff001fee4f = t502;
    *(uint8_t*)0x7fff001fee4e = t503;
    *(uint8_t*)0x7fff001fee4d = t504;
    *(uint8_t*)0x7fff001fee4c = t505;
    *(uint8_t*)0x7fff001fee4b = t506;
    *(uint8_t*)0x7fff001fee4a = t507;
    *(uint8_t*)0x7fff001fee49 = t508;
    *(uint64_t*)0x7fff001fee48 = v6567;

    // 0x140bebb8b: mov qword ptr [r15 + 0x48], r12
    *(uint8_t*)0x7fff001fee8f = t509;
    *(uint8_t*)0x7fff001fee8e = t510;
    *(uint8_t*)0x7fff001fee8d = t511;
    *(uint8_t*)0x7fff001fee8c = t512;
    *(uint8_t*)0x7fff001fee8b = t513;
    *(uint8_t*)0x7fff001fee8a = t514;
    *(uint8_t*)0x7fff001fee89 = t515;
    *(uint64_t*)0x7fff001fee88 = v6703;

    // 0x140bebb8f: mov qword ptr [r15 + 0x50], r11
    *(uint8_t*)0x7fff001fee97 = t516;
    *(uint8_t*)0x7fff001fee96 = t517;
    *(uint8_t*)0x7fff001fee95 = t518;
    *(uint8_t*)0x7fff001fee94 = t519;
    *(uint8_t*)0x7fff001fee93 = t520;
    *(uint8_t*)0x7fff001fee92 = t521;
    *(uint8_t*)0x7fff001fee91 = t522;
    *(uint64_t*)0x7fff001fee90 = v6813;

    // 0x140bebb9a: mov qword ptr [r15 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t523;
    *(uint8_t*)0x7fff001feece = t524;
    *(uint8_t*)0x7fff001feecd = t525;
    *(uint8_t*)0x7fff001feecc = t526;
    *(uint8_t*)0x7fff001feecb = t527;
    *(uint8_t*)0x7fff001feeca = t528;
    *(uint8_t*)0x7fff001feec9 = t529;
    *(uint64_t*)0x7fff001feec8 = v7397;

    // 0x140bebba8: mov qword ptr [r15 + 0xa8], rcx
    *(uint8_t*)0x7fff001feeef = t530;
    *(uint8_t*)0x7fff001feeee = t531;
    *(uint8_t*)0x7fff001feeed = t532;
    *(uint8_t*)0x7fff001feeec = t533;
    *(uint8_t*)0x7fff001feeeb = t534;
    *(uint8_t*)0x7fff001feeea = t535;
    *(uint8_t*)0x7fff001feee9 = t536;
    *(uint64_t*)0x7fff001feee8 = v7410;

    // 0x140bebbdd: cmp rax, rdx
    *(bytes<0>*)<sym> = 0xffffffffc0000008;

    // 0x140bebbe6: cmp rdx, rsi
    *(bytes<0>*)<sym> = 0x3ffffffe;

    // 0x140bebbec: mov qword ptr [r15 + 0xf0], rdi
    *(uint64_t*)0x7fff001fef30 = v7144;

    // 0x140bebc4b: mov qword ptr [r15 + 0x100], r8
    *(uint64_t*)0x7fff001fef40 = v7636;

    // 0x140bebcd2: mov qword ptr [r15 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t537;
    *(uint8_t*)0x7fff001fef96 = t538;
    *(uint8_t*)0x7fff001fef95 = t539;
    *(uint8_t*)0x7fff001fef94 = t540;
    *(uint8_t*)0x7fff001fef93 = t541;
    *(uint8_t*)0x7fff001fef92 = t542;
    *(uint8_t*)0x7fff001fef91 = t543;
    *(uint64_t*)0x7fff001fef90 = v7779;

    // 0x140bebcf2: mov qword ptr [r15 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t544;
    *(uint8_t*)0x7fff001fef9e = t545;
    *(uint8_t*)0x7fff001fef9d = t546;
    *(uint8_t*)0x7fff001fef9c = t547;
    *(uint8_t*)0x7fff001fef9b = t548;
    *(uint8_t*)0x7fff001fef9a = t549;
    *(uint8_t*)0x7fff001fef99 = t550;
    *(uint64_t*)0x7fff001fef98 = v7814;

    // 0x140bebd22: mov qword ptr [r15 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t551;
    *(uint8_t*)0x7fff001fefb6 = t552;
    *(uint8_t*)0x7fff001fefb5 = t553;
    *(uint8_t*)0x7fff001fefb4 = t554;
    *(uint8_t*)0x7fff001fefb3 = t555;
    *(uint8_t*)0x7fff001fefb2 = t556;
    *(uint8_t*)0x7fff001fefb1 = t557;
    *(uint64_t*)0x7fff001fefb0 = v7867;

    // 0x140bebd73: mov qword ptr [r15 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = t558;
    *(uint8_t*)0x7fff001fefde = t559;
    *(uint8_t*)0x7fff001fefdd = t560;
    *(uint8_t*)0x7fff001fefdc = t561;
    *(uint8_t*)0x7fff001fefdb = t562;
    *(uint8_t*)0x7fff001fefda = t563;
    *(uint8_t*)0x7fff001fefd9 = t564;
    *(uint64_t*)0x7fff001fefd8 = v7970;

    // 0x140bebdd5: mov qword ptr [r15 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t565;
    *(uint8_t*)0x7fff001fefe6 = t566;
    *(uint8_t*)0x7fff001fefe5 = t567;
    *(uint8_t*)0x7fff001fefe4 = t568;
    *(uint8_t*)0x7fff001fefe3 = t569;
    *(uint8_t*)0x7fff001fefe2 = t570;
    *(uint8_t*)0x7fff001fefe1 = t571;
    *(uint64_t*)0x7fff001fefe0 = v8081;

    // 0x140bebde0: mov qword ptr [r15 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = t572;
    *(uint8_t*)0x7fff001fefee = t573;
    *(uint8_t*)0x7fff001fefed = t574;
    *(uint8_t*)0x7fff001fefec = t575;
    *(uint8_t*)0x7fff001fefeb = t576;
    *(uint8_t*)0x7fff001fefea = t577;
    *(uint8_t*)0x7fff001fefe9 = t578;
    *(uint64_t*)0x7fff001fefe8 = v8100;

    // 0x140477151: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0x71;
    *(uint64_t*)0x7fff001feff8 = 0x140477155;

    // 0x140391a37: call 0x14038d2b0
    *(uint64_t*)0x7fff001fee30 = 0x140391a3c;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint8_t*)0x7fff001fee3f = t579;
    *(uint8_t*)0x7fff001fee3e = t580;
    *(uint8_t*)0x7fff001fee3d = t581;
    *(uint8_t*)0x7fff001fee3c = t582;
    *(uint8_t*)0x7fff001fee3b = t583;
    *(uint8_t*)0x7fff001fee3a = t584;
    *(uint8_t*)0x7fff001fee39 = t585;
    *(uint64_t*)0x7fff001fee38 = v8297;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fee67 = t586;
    *(uint8_t*)0x7fff001fee66 = t587;
    *(uint8_t*)0x7fff001fee65 = t588;
    *(uint8_t*)0x7fff001fee64 = t589;
    *(uint8_t*)0x7fff001fee63 = t590;
    *(uint8_t*)0x7fff001fee62 = t591;
    *(uint8_t*)0x7fff001fee61 = t592;
    *(uint64_t*)0x7fff001fee60 = v8303;

    // 0x14038d2c5: movups xmmword ptr [rsp + 0x38], xmm9
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint8_t*)0x7fff001fee7f = t593;
    *(uint8_t*)0x7fff001fee7e = t594;
    *(uint8_t*)0x7fff001fee7d = t595;
    *(uint8_t*)0x7fff001fee7c = t596;
    *(uint8_t*)0x7fff001fee7b = t597;
    *(uint8_t*)0x7fff001fee7a = t598;
    *(uint8_t*)0x7fff001fee79 = t599;
    *(uint64_t*)0x7fff001fee78 = v8307;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fee87 = t600;
    *(uint8_t*)0x7fff001fee86 = t601;
    *(uint8_t*)0x7fff001fee85 = t602;
    *(uint8_t*)0x7fff001fee84 = t603;
    *(uint8_t*)0x7fff001fee83 = t604;
    *(uint8_t*)0x7fff001fee82 = t605;
    *(uint8_t*)0x7fff001fee81 = t606;
    *(uint64_t*)0x7fff001fee80 = v8309;

    // 0x14038d2d5: movups xmmword ptr [rsp + 0x58], xmm3
    *(uint128_t*)0x7fff001fee88 = 0x0;

    // 0x14038d2da: movups xmmword ptr [rsp + 0x68], xmm8
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d2e0: movups xmmword ptr [rsp + 0x78], xmm5
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001feebf = t607;
    *(uint8_t*)0x7fff001feebe = t608;
    *(uint8_t*)0x7fff001feebd = t609;
    *(uint8_t*)0x7fff001feebc = t610;
    *(uint8_t*)0x7fff001feebb = t611;
    *(uint8_t*)0x7fff001feeba = t612;
    *(uint8_t*)0x7fff001feeb9 = t613;
    *(uint64_t*)0x7fff001feeb8 = v8317;

    // 0x14038d2ed: push rax
    *(uint64_t*)0x7fff001fee28 = v8329;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001feec0 = v8583;

    // 0x14038d2f9: movups xmmword ptr [rsp + 0x98], xmm15
    *(uint128_t*)0x7fff001feec8 = 0x0;

    // 0x14038d302: push rax
    *(uint64_t*)0x7fff001fee28 = v8597;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001feed8 = v8631;

    // 0x14038d31c: call 0x14038d3bb
    *(uint64_t*)0x7fff001fee28 = 0x14038d321;

    // 0x14038d3bb: push rax
    *(uint64_t*)0x7fff001fee20 = v8644;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fee1f = t614;
    *(uint8_t*)0x7fff001fee1e = t615;
    *(uint8_t*)0x7fff001fee1d = t616;
    *(uint8_t*)0x7fff001fee1c = t617;
    *(uint8_t*)0x7fff001fee1b = t618;
    *(uint8_t*)0x7fff001fee1a = t619;
    *(uint8_t*)0x7fff001fee19 = t620;
    *(uint64_t*)0x7fff001fee18 = v8347;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001feef0 = v8706;

    // 0x14038d321: movups xmmword ptr [rsp + 0xc8], xmm14
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x14038d32a: movups xmmword ptr [rsp + 0xd8], xmm6
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001fef1f = t621;
    *(uint8_t*)0x7fff001fef1e = t622;
    *(uint8_t*)0x7fff001fef1d = t623;
    *(uint8_t*)0x7fff001fef1c = t624;
    *(uint8_t*)0x7fff001fef1b = t625;
    *(uint8_t*)0x7fff001fef1a = t626;
    *(uint8_t*)0x7fff001fef19 = t627;
    *(uint64_t*)0x7fff001fef18 = v8327;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint64_t*)0x7fff001fef20 = v8722;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fef2f = t628;
    *(uint8_t*)0x7fff001fef2e = t629;
    *(uint8_t*)0x7fff001fef2d = t630;
    *(uint8_t*)0x7fff001fef2c = t631;
    *(uint8_t*)0x7fff001fef2b = t632;
    *(uint8_t*)0x7fff001fef2a = t633;
    *(uint8_t*)0x7fff001fef29 = t634;
    *(uint64_t*)0x7fff001fef28 = v8331;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint64_t*)0x7fff001fef30 = v8333;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint64_t*)0x7fff001fef38 = v8335;

    // 0x14038d35a: movups xmmword ptr [rsp + 0x110], xmm11
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001fef57 = t635;
    *(uint8_t*)0x7fff001fef56 = t636;
    *(uint8_t*)0x7fff001fef55 = t637;
    *(uint8_t*)0x7fff001fef54 = t638;
    *(uint8_t*)0x7fff001fef53 = t639;
    *(uint8_t*)0x7fff001fef52 = t640;
    *(uint8_t*)0x7fff001fef51 = t641;
    *(uint64_t*)0x7fff001fef50 = v8339;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint64_t*)0x7fff001fef58 = v8341;

    // 0x14038d373: movups xmmword ptr [rsp + 0x130], xmm4
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x14038d37b: movups xmmword ptr [rsp + 0x140], xmm10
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

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001fef87 = t642;
    *(uint8_t*)0x7fff001fef86 = t643;
    *(uint8_t*)0x7fff001fef85 = t644;
    *(uint8_t*)0x7fff001fef84 = t645;
    *(uint8_t*)0x7fff001fef83 = t646;
    *(uint8_t*)0x7fff001fef82 = t647;
    *(uint8_t*)0x7fff001fef81 = t648;
    *(uint64_t*)0x7fff001fef80 = v8719;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint8_t*)0x7fff001fef8f = t649;
    *(uint8_t*)0x7fff001fef8e = t650;
    *(uint8_t*)0x7fff001fef8d = t651;
    *(uint8_t*)0x7fff001fef8c = t652;
    *(uint8_t*)0x7fff001fef8b = t653;
    *(uint8_t*)0x7fff001fef8a = t654;
    *(uint8_t*)0x7fff001fef89 = t655;
    *(uint64_t*)0x7fff001fef88 = v8349;

    // 0x14038d394: movups xmmword ptr [rsp + 0x160], xmm0
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001fefa7 = t656;
    *(uint8_t*)0x7fff001fefa6 = t657;
    *(uint8_t*)0x7fff001fefa5 = t658;
    *(uint8_t*)0x7fff001fefa4 = t659;
    *(uint8_t*)0x7fff001fefa3 = t660;
    *(uint8_t*)0x7fff001fefa2 = t661;
    *(uint8_t*)0x7fff001fefa1 = t662;
    *(uint64_t*)0x7fff001fefa0 = v8353;

    // 0x14038d3a4: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint128_t*)0x7fff001fefa8 = 0x0;

    // 0x14038d3ac: movups xmmword ptr [rsp + 0x188], xmm13
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x140015708: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd0 = v9022;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v9044;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t663;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedaf = v8410;
    *(uint8_t*)0x7fff001fedae = v8411;
    *(uint8_t*)0x7fff001fedad = v8412;
    *(uint8_t*)0x7fff001fedac = v8413;
    *(uint8_t*)0x7fff001fedab = v8414;
    *(uint8_t*)0x7fff001fedaa = v8415;
    *(uint8_t*)0x7fff001feda9 = v8416;
    *(uint8_t*)0x7fff001feda7 = v8391;
    *(uint8_t*)0x7fff001feda6 = v8392;
    *(uint8_t*)0x7fff001feda5 = v8393;
    *(uint8_t*)0x7fff001feda4 = v8394;
    *(uint8_t*)0x7fff001feda3 = v8395;
    *(uint8_t*)0x7fff001feda2 = v8396;
    *(uint8_t*)0x7fff001feda1 = v8397;
    *(uint128_t*)0x7fff001feda0 = v9077;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint128_t*)0x7fff001fedb0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t664;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedcf = v8440;
    *(uint8_t*)0x7fff001fedce = v8441;
    *(uint8_t*)0x7fff001fedcd = v8442;
    *(uint8_t*)0x7fff001fedcc = v8443;
    *(uint8_t*)0x7fff001fedcb = v8444;
    *(uint8_t*)0x7fff001fedca = v8445;
    *(uint8_t*)0x7fff001fedc9 = v8446;
    *(uint8_t*)0x7fff001fedc7 = v8421;
    *(uint8_t*)0x7fff001fedc6 = v8422;
    *(uint8_t*)0x7fff001fedc5 = v8423;
    *(uint8_t*)0x7fff001fedc4 = v8424;
    *(uint8_t*)0x7fff001fedc3 = v8425;
    *(uint8_t*)0x7fff001fedc2 = v8426;
    *(uint8_t*)0x7fff001fedc1 = v8427;
    *(uint128_t*)0x7fff001fedc0 = v9154;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint128_t*)0x7fff001fedd0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t665;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedef = v8481;
    *(uint8_t*)0x7fff001fedee = v8482;
    *(uint8_t*)0x7fff001feded = v8483;
    *(uint8_t*)0x7fff001fedec = v8484;
    *(uint8_t*)0x7fff001fedeb = v8485;
    *(uint8_t*)0x7fff001fedea = v8486;
    *(uint8_t*)0x7fff001fede9 = v8487;
    *(uint8_t*)0x7fff001fede7 = v8470;
    *(uint8_t*)0x7fff001fede6 = v8471;
    *(uint8_t*)0x7fff001fede5 = v8472;
    *(uint8_t*)0x7fff001fede4 = v8473;
    *(uint8_t*)0x7fff001fede3 = v8474;
    *(uint8_t*)0x7fff001fede2 = v8475;
    *(uint8_t*)0x7fff001fede1 = v8476;
    *(uint128_t*)0x7fff001fede0 = v9231;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint128_t*)0x7fff001fedf0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint128_t*)0x7fff001fee00 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint128_t*)0x7fff001fee10 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t666;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee2f = v8587;
    *(uint8_t*)0x7fff001fee2e = v8588;
    *(uint8_t*)0x7fff001fee2d = v8589;
    *(uint8_t*)0x7fff001fee2c = v8590;
    *(uint8_t*)0x7fff001fee2b = v8591;
    *(uint8_t*)0x7fff001fee2a = v8592;
    *(uint8_t*)0x7fff001fee29 = v8593;
    *(uint8_t*)0x7fff001fee27 = v8549;
    *(uint8_t*)0x7fff001fee26 = v8550;
    *(uint8_t*)0x7fff001fee25 = v8551;
    *(uint8_t*)0x7fff001fee24 = v8552;
    *(uint8_t*)0x7fff001fee23 = v8553;
    *(uint8_t*)0x7fff001fee22 = v8554;
    *(uint8_t*)0x7fff001fee21 = v8555;
    *(uint128_t*)0x7fff001fee20 = v9384;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x0;
    *(uint8_t*)0x7fff001fee3b = 0x0;
    *(uint8_t*)0x7fff001fee3a = 0x0;
    *(uint8_t*)0x7fff001fee39 = 0x0;
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x0;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x0;
    *(uint128_t*)0x7fff001fee30 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff10;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint128_t*)0x7fff001fee40 = 0x7fff001feff8;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff20;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x1;
    *(uint8_t*)0x7fff001fee5b = 0x40;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x3d;
    *(uint8_t*)0x7fff001fee58 = 0xc3;
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint128_t*)0x7fff001fee50 = 0x140003dc30000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint128_t*)0x7fff001fee70 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t667;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee8f = v8777;
    *(uint8_t*)0x7fff001fee8e = v8778;
    *(uint8_t*)0x7fff001fee8d = v8779;
    *(uint8_t*)0x7fff001fee8c = v8780;
    *(uint8_t*)0x7fff001fee8b = v8781;
    *(uint8_t*)0x7fff001fee8a = v8782;
    *(uint8_t*)0x7fff001fee89 = v8783;
    *(uint8_t*)0x7fff001fee87 = v8766;
    *(uint8_t*)0x7fff001fee86 = v8767;
    *(uint8_t*)0x7fff001fee85 = v8768;
    *(uint8_t*)0x7fff001fee84 = v8769;
    *(uint8_t*)0x7fff001fee83 = v8770;
    *(uint8_t*)0x7fff001fee82 = v8771;
    *(uint8_t*)0x7fff001fee81 = v8772;
    *(uint128_t*)0x7fff001fee80 = v9613;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t668;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee9f = v8799;
    *(uint8_t*)0x7fff001fee9e = v8800;
    *(uint8_t*)0x7fff001fee9d = v8801;
    *(uint8_t*)0x7fff001fee9c = v8802;
    *(uint8_t*)0x7fff001fee9b = v8803;
    *(uint8_t*)0x7fff001fee9a = v8804;
    *(uint8_t*)0x7fff001fee99 = v8805;
    *(uint8_t*)0x7fff001fee97 = v8788;
    *(uint8_t*)0x7fff001fee96 = v8789;
    *(uint8_t*)0x7fff001fee95 = v8790;
    *(uint8_t*)0x7fff001fee94 = v8791;
    *(uint8_t*)0x7fff001fee93 = v8792;
    *(uint8_t*)0x7fff001fee92 = v8793;
    *(uint8_t*)0x7fff001fee91 = v8794;
    *(uint128_t*)0x7fff001fee90 = v9652;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint128_t*)0x7fff001feea0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t669;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feebf = v8840;
    *(uint8_t*)0x7fff001feebe = v8841;
    *(uint8_t*)0x7fff001feebd = v8842;
    *(uint8_t*)0x7fff001feebc = v8843;
    *(uint8_t*)0x7fff001feebb = v8844;
    *(uint8_t*)0x7fff001feeba = v8845;
    *(uint8_t*)0x7fff001feeb9 = v8846;
    *(uint8_t*)0x7fff001feeb7 = v8821;
    *(uint8_t*)0x7fff001feeb6 = v8822;
    *(uint8_t*)0x7fff001feeb5 = v8823;
    *(uint8_t*)0x7fff001feeb4 = v8824;
    *(uint8_t*)0x7fff001feeb3 = v8825;
    *(uint8_t*)0x7fff001feeb2 = v8826;
    *(uint8_t*)0x7fff001feeb1 = v8827;
    *(uint128_t*)0x7fff001feeb0 = v9729;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint128_t*)0x7fff001feec0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t670;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeef = v8900;
    *(uint8_t*)0x7fff001feeee = v8901;
    *(uint8_t*)0x7fff001feeed = v8902;
    *(uint8_t*)0x7fff001feeec = v8903;
    *(uint8_t*)0x7fff001feeeb = v8904;
    *(uint8_t*)0x7fff001feeea = v8905;
    *(uint8_t*)0x7fff001feee9 = v8906;
    *(uint8_t*)0x7fff001feee7 = v8881;
    *(uint8_t*)0x7fff001feee6 = v8882;
    *(uint8_t*)0x7fff001feee5 = v8883;
    *(uint8_t*)0x7fff001feee4 = v8884;
    *(uint8_t*)0x7fff001feee3 = v8885;
    *(uint8_t*)0x7fff001feee2 = v8886;
    *(uint8_t*)0x7fff001feee1 = v8887;
    *(uint128_t*)0x7fff001feee0 = v9844;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t671;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeff = v8930;
    *(uint8_t*)0x7fff001feefe = v8931;
    *(uint8_t*)0x7fff001feefd = v8932;
    *(uint8_t*)0x7fff001feefc = v8933;
    *(uint8_t*)0x7fff001feefb = v8934;
    *(uint8_t*)0x7fff001feefa = v8935;
    *(uint8_t*)0x7fff001feef9 = v8936;
    *(uint8_t*)0x7fff001feef7 = v8911;
    *(uint8_t*)0x7fff001feef6 = v8912;
    *(uint8_t*)0x7fff001feef5 = v8913;
    *(uint8_t*)0x7fff001feef4 = v8914;
    *(uint8_t*)0x7fff001feef3 = v8915;
    *(uint8_t*)0x7fff001feef2 = v8916;
    *(uint8_t*)0x7fff001feef1 = v8917;
    *(uint128_t*)0x7fff001feef0 = v9883;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t672;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef0f = v8941;
    *(uint8_t*)0x7fff001fef0e = v8942;
    *(uint8_t*)0x7fff001fef0d = v8943;
    *(uint8_t*)0x7fff001fef0c = v8944;
    *(uint8_t*)0x7fff001fef0b = v8945;
    *(uint8_t*)0x7fff001fef0a = v8946;
    *(uint8_t*)0x7fff001fef09 = v8947;
    *(uint8_t*)0x7fff001fef07 = v8922;
    *(uint8_t*)0x7fff001fef06 = v8923;
    *(uint8_t*)0x7fff001fef05 = v8924;
    *(uint8_t*)0x7fff001fef04 = v8925;
    *(uint8_t*)0x7fff001fef03 = v8926;
    *(uint8_t*)0x7fff001fef02 = v8927;
    *(uint8_t*)0x7fff001fef01 = v8928;
    *(uint128_t*)0x7fff001fef00 = v9922;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b21bc1: push rbp
    *(uint8_t*)0x7fff001fed97 = t635;
    *(uint8_t*)0x7fff001fed96 = t636;
    *(uint8_t*)0x7fff001fed95 = t637;
    *(uint8_t*)0x7fff001fed94 = t638;
    *(uint8_t*)0x7fff001fed93 = t639;
    *(uint8_t*)0x7fff001fed92 = t640;
    *(uint8_t*)0x7fff001fed91 = t641;
    *(uint64_t*)0x7fff001fed90 = v8339;

    // 0x141b21bc5: push rax
    *(uint64_t*)0x7fff001fed88 = v9044;

    // 0x141b21c1c: mov qword ptr [rsi - 8], r11
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x23;
    *(uint8_t*)0x7fff001feff2 = 0xc8;
    *(uint8_t*)0x7fff001feff1 = 0xb6;
    *(uint64_t*)0x7fff001feff0 = v10098;

    // 0x141b21c20: mov qword ptr [rsi - 0x10], r8
    *(uint8_t*)0x7fff001fefef = t673;
    *(uint8_t*)0x7fff001fefee = t674;
    *(uint8_t*)0x7fff001fefed = t675;
    *(uint8_t*)0x7fff001fefec = t676;
    *(uint8_t*)0x7fff001fefeb = t677;
    *(uint8_t*)0x7fff001fefea = t678;
    *(uint8_t*)0x7fff001fefe9 = t679;
    *(uint64_t*)0x7fff001fefe8 = v10086;

    // 0x141b21c24: mov qword ptr [rsi - 0x18], r10
    *(uint8_t*)0x7fff001fefe7 = t680;
    *(uint8_t*)0x7fff001fefe6 = t681;
    *(uint8_t*)0x7fff001fefe5 = t682;
    *(uint8_t*)0x7fff001fefe4 = t683;
    *(uint8_t*)0x7fff001fefe3 = t684;
    *(uint8_t*)0x7fff001fefe2 = t685;
    *(uint8_t*)0x7fff001fefe1 = t686;
    *(uint64_t*)0x7fff001fefe0 = v10096;

    // 0x141b21c28: mov qword ptr [rsi - 0x20], rdi
    *(uint8_t*)0x7fff001fefdf = t687;
    *(uint8_t*)0x7fff001fefde = t688;
    *(uint8_t*)0x7fff001fefdd = t689;
    *(uint8_t*)0x7fff001fefdc = t690;
    *(uint8_t*)0x7fff001fefdb = t691;
    *(uint8_t*)0x7fff001fefda = t692;
    *(uint8_t*)0x7fff001fefd9 = t693;
    *(uint64_t*)0x7fff001fefd8 = v10084;

    // 0x141b21c2c: mov qword ptr [rsi - 0x28], r9
    *(uint8_t*)0x7fff001fefd7 = t694;
    *(uint8_t*)0x7fff001fefd6 = t695;
    *(uint8_t*)0x7fff001fefd5 = t696;
    *(uint8_t*)0x7fff001fefd4 = t697;
    *(uint8_t*)0x7fff001fefd3 = t698;
    *(uint8_t*)0x7fff001fefd2 = t699;
    *(uint8_t*)0x7fff001fefd1 = t700;
    *(uint64_t*)0x7fff001fefd0 = v10088;

    // 0x141b21c30: mov qword ptr [rsi - 0x30], r15
    *(uint8_t*)0x7fff001fefcf = t701;
    *(uint8_t*)0x7fff001fefce = t702;
    *(uint8_t*)0x7fff001fefcd = t703;
    *(uint8_t*)0x7fff001fefcc = t704;
    *(uint8_t*)0x7fff001fefcb = t705;
    *(uint8_t*)0x7fff001fefca = t706;
    *(uint8_t*)0x7fff001fefc9 = t707;
    *(uint64_t*)0x7fff001fefc8 = v10104;

    // 0x141b21c34: mov qword ptr [rsi - 0x38], rbx
    *(uint8_t*)0x7fff001fefc7 = t708;
    *(uint8_t*)0x7fff001fefc6 = t709;
    *(uint8_t*)0x7fff001fefc5 = t710;
    *(uint8_t*)0x7fff001fefc4 = t711;
    *(uint8_t*)0x7fff001fefc3 = t712;
    *(uint8_t*)0x7fff001fefc2 = t713;
    *(uint8_t*)0x7fff001fefc1 = t714;
    *(uint64_t*)0x7fff001fefc0 = v10100;

    // 0x141b21c38: mov qword ptr [rsi - 0x40], r14
    *(uint8_t*)0x7fff001fefbf = t715;
    *(uint8_t*)0x7fff001fefbe = t716;
    *(uint8_t*)0x7fff001fefbd = t717;
    *(uint8_t*)0x7fff001fefbc = t718;
    *(uint8_t*)0x7fff001fefbb = t719;
    *(uint8_t*)0x7fff001fefba = t720;
    *(uint8_t*)0x7fff001fefb9 = t721;
    *(uint64_t*)0x7fff001fefb8 = v10102;

    // 0x141b21c40: mov qword ptr [rsi - 0x48], 0xeac2f66
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0xe;
    *(uint8_t*)0x7fff001fefb2 = 0xac;
    *(uint8_t*)0x7fff001fefb1 = 0x2f;
    *(uint64_t*)0x7fff001fefb0 = 0xeac2f66;

    // 0x141b21c48: mov qword ptr [rax + 0x373f55], rdi
    *(uint8_t*)0x140377d1f = 0x0;
    *(uint8_t*)0x140377d1e = 0x0;
    *(uint8_t*)0x140377d1d = 0x7f;
    *(uint8_t*)0x140377d1c = 0xff;
    *(uint8_t*)0x140377d1b = 0x0;
    *(uint8_t*)0x140377d1a = 0x1f;
    *(uint8_t*)0x140377d19 = 0xef;
    *(uint64_t*)0x140377d18 = v10194;

    // 0x141b21c5d: cmp byte ptr [rax + 0x327dd5], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b21c79: mov byte ptr [rdi], 1
    *(uint8_t*)0x14032bb98 = 0x1;

    // 0x141b21c8a: mov qword ptr [r9], rdi
    *(uint8_t*)0x14032bb97 = 0x3c;
    *(uint8_t*)0x14032bb96 = 0xd3;
    *(uint8_t*)0x14032bb95 = 0x91;
    *(uint8_t*)0x14032bb94 = 0x2d;
    *(uint8_t*)0x14032bb93 = 0x58;
    *(uint8_t*)0x14032bb92 = 0xab;
    *(uint8_t*)0x14032bb91 = 0x3d;
    *(uint64_t*)0x14032bb90 = v10248;

    // 0x141b21c8d: mov qword ptr [r12], rdi
    *(uint64_t*)0x7fff001feda0 = v10248;

    // 0x141b21c9b: mov qword ptr [r12 + 0x40], r8
    *(uint8_t*)0x7fff001fede7 = 0xbb;
    *(uint8_t*)0x7fff001fede6 = 0x97;
    *(uint8_t*)0x7fff001fede5 = 0x14;
    *(uint8_t*)0x7fff001fede4 = 0x38;
    *(uint8_t*)0x7fff001fede3 = 0x1c;
    *(uint8_t*)0x7fff001fede2 = 0xf2;
    *(uint8_t*)0x7fff001fede1 = 0x49;
    *(uint64_t*)0x7fff001fede0 = v10272;

    // 0x141b21ca0: mov qword ptr [r12 + 0x80], rdx
    *(uint8_t*)0x7fff001fee27 = t722;
    *(uint8_t*)0x7fff001fee26 = t723;
    *(uint8_t*)0x7fff001fee25 = t724;
    *(uint8_t*)0x7fff001fee24 = t725;
    *(uint8_t*)0x7fff001fee23 = t726;
    *(uint8_t*)0x7fff001fee22 = t727;
    *(uint8_t*)0x7fff001fee21 = t728;
    *(uint64_t*)0x7fff001fee20 = v10082;

    // 0x141b21caf: mov qword ptr [r12 + 0xa0], rsi
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x7f;
    *(uint8_t*)0x7fff001fee44 = 0xff;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x1f;
    *(uint8_t*)0x7fff001fee41 = 0xef;
    *(uint64_t*)0x7fff001fee40 = v10296;

    // 0x141b21cb7: cmp r10, rdi
    *(bytes<0>*)<sym> = 0xc32c6ed2a754c20c;

    // 0x141b21ccc: test dl, dl
    *(bytes<0>*)<sym> = 0x1;

    // 0x141b21cd2: mov qword ptr [r12 + 0xe8], rcx
    *(uint64_t*)0x7fff001fee88 = v10349;

    // 0x141b21ce4: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fee9f = 0x78;
    *(uint8_t*)0x7fff001fee9e = 0xbb;
    *(uint8_t*)0x7fff001fee9d = 0x7a;
    *(uint8_t*)0x7fff001fee9c = 0xea;
    *(uint8_t*)0x7fff001fee9b = 0xbb;
    *(uint8_t*)0x7fff001fee9a = 0xa6;
    *(uint8_t*)0x7fff001fee99 = 0x8b;
    *(uint64_t*)0x7fff001fee98 = v10362;

    // 0x142b9fc80: push rbp
    *(uint8_t*)0x7fff001fed97 = t729;
    *(uint8_t*)0x7fff001fed96 = t730;
    *(uint8_t*)0x7fff001fed95 = t731;
    *(uint8_t*)0x7fff001fed94 = t732;
    *(uint8_t*)0x7fff001fed93 = t733;
    *(uint8_t*)0x7fff001fed92 = t734;
    *(uint8_t*)0x7fff001fed91 = t735;
    *(uint64_t*)0x7fff001fed90 = v10385;

    // 0x142b9fc84: push rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x49;
    *(uint8_t*)0x7fff001fed89 = 0xc7;
    *(uint64_t*)0x7fff001fed88 = v10375;

    // 0x142b9fca7: cmp byte ptr [rax + 0x327e15], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b9fcc3: mov byte ptr [rsi], 1
    *(uint8_t*)0x14032bbd8 = 0x1;

    // 0x142b9fcca: mov qword ptr [r8], rcx
    *(uint8_t*)0x14032bbd7 = 0x3c;
    *(uint8_t*)0x14032bbd6 = 0xd3;
    *(uint8_t*)0x14032bbd5 = 0x91;
    *(uint8_t*)0x14032bbd4 = 0x2d;
    *(uint8_t*)0x14032bbd3 = 0x58;
    *(uint8_t*)0x14032bbd2 = 0xab;
    *(uint8_t*)0x14032bbd1 = 0x3d;
    *(uint64_t*)0x14032bbd0 = v10416;

    // 0x142b9fcd7: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fee97 = 0x87;
    *(uint8_t*)0x7fff001fee96 = 0x44;
    *(uint8_t*)0x7fff001fee95 = 0x85;
    *(uint8_t*)0x7fff001fee94 = 0x15;
    *(uint8_t*)0x7fff001fee93 = 0x44;
    *(uint8_t*)0x7fff001fee92 = 0x59;
    *(uint8_t*)0x7fff001fee91 = 0x74;
    *(uint64_t*)0x7fff001fee90 = v10463;

    // 0x142b9fcdf: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xc32c6ed3e79e89bb;

    // 0x142b9fcfb: test cl, cl
    *(bytes<0>*)<sym> = 0x1;

    // 0x142b9fd0b: mov qword ptr [r12 + 0x118], rcx
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0xff;
    *(uint8_t*)0x7fff001feebc = 0xff;
    *(uint8_t*)0x7fff001feebb = 0xff;
    *(uint8_t*)0x7fff001feeba = 0xff;
    *(uint8_t*)0x7fff001feeb9 = 0xf0;
    *(uint64_t*)0x7fff001feeb8 = v10514;

    // 0x142b9fd13: mov qword ptr [r12 + 0x190], rsi
    *(uint64_t*)0x7fff001fef30 = v10493;

    // 0x140415ca5: mov qword ptr [r12 + 0x190], rax
    *(uint64_t*)0x7fff001fef30 = v10554;

    // 0x1421da30e: mov qword ptr [rax + 0x28], rdx
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v10573;

    // 0x1421da312: mov qword ptr [r12 + 0xe8], 2
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = 0x2;

    // 0x1421da325: mov qword ptr [r12 + 0x190], rax
    *(uint64_t*)0x7fff001fef30 = v10597;

    // 0x14016403d: mov qword ptr [r12 + 0x190], rcx
    *(uint64_t*)0x7fff001fef30 = v10629;

    // 0x1403db291: mov qword ptr [r12 + 0x190], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v10653;

    // 0x141eba641: mov qword ptr [rcx + 8], r10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x1;
    *(uint8_t*)0x7fff001fef6b = 0x40;
    *(uint8_t*)0x7fff001fef6a = 0x14;
    *(uint8_t*)0x7fff001fef69 = 0xff;
    *(uint64_t*)0x7fff001fef68 = v10696;

    // 0x141eba653: mov qword ptr [r12], r8
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v10724;

    // 0x141eba657: mov qword ptr [r12 + 0x28], rsi
    *(uint8_t*)0x7fff001fedcf = t736;
    *(uint8_t*)0x7fff001fedce = t737;
    *(uint8_t*)0x7fff001fedcd = t738;
    *(uint8_t*)0x7fff001fedcc = t739;
    *(uint8_t*)0x7fff001fedcb = t740;
    *(uint8_t*)0x7fff001fedca = t741;
    *(uint8_t*)0x7fff001fedc9 = t742;
    *(uint64_t*)0x7fff001fedc8 = v10676;

    // 0x141eba65c: mov qword ptr [r12 + 0xe0], rdx
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint64_t*)0x7fff001fee80 = v10717;

    // 0x141eba664: mov qword ptr [r12 + 0x148], rsi
    *(uint8_t*)0x7fff001feeef = t736;
    *(uint8_t*)0x7fff001feeee = t737;
    *(uint8_t*)0x7fff001feeed = t738;
    *(uint8_t*)0x7fff001feeec = t739;
    *(uint8_t*)0x7fff001feeeb = t740;
    *(uint8_t*)0x7fff001feeea = t741;
    *(uint8_t*)0x7fff001feee9 = t742;
    *(uint64_t*)0x7fff001feee8 = v10676;

    // 0x141eba66c: mov qword ptr [r12 + 0x150], rdi
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint64_t*)0x7fff001feef0 = v10685;

    // 0x141eba674: mov qword ptr [r12 + 0x168], r9
    *(uint64_t*)0x7fff001fef08 = v10694;

    // 0x140438df5: call 0x14038d3d8
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x43;
    *(uint8_t*)0x7fff001fed99 = 0x8d;
    *(uint64_t*)0x7fff001fed98 = 0x140438dfa;

    // 0x140438e02: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x1;
    *(uint8_t*)0x7fff001fef5b = 0x40;
    *(uint8_t*)0x7fff001fef5a = 0x43;
    *(uint8_t*)0x7fff001fef59 = 0x8e;
    *(uint64_t*)0x7fff001fef58 = 0x140438e06;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001fef57 = t743;
    *(uint8_t*)0x7fff001fef56 = t744;
    *(uint8_t*)0x7fff001fef55 = t745;
    *(uint8_t*)0x7fff001fef54 = t746;
    *(uint8_t*)0x7fff001fef53 = t747;
    *(uint8_t*)0x7fff001fef52 = t748;
    *(uint8_t*)0x7fff001fef51 = t749;
    *(uint64_t*)0x7fff001fef50 = v10832;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fef4f = t750;
    *(uint8_t*)0x7fff001fef4e = t751;
    *(uint8_t*)0x7fff001fef4d = t752;
    *(uint8_t*)0x7fff001fef4c = t753;
    *(uint8_t*)0x7fff001fef4b = t754;
    *(uint8_t*)0x7fff001fef4a = t755;
    *(uint8_t*)0x7fff001fef49 = t756;
    *(uint64_t*)0x7fff001fef48 = v10840;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint64_t*)0x7fff001fef40 = v10872;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fef3f = t757;
    *(uint8_t*)0x7fff001fef3e = t758;
    *(uint8_t*)0x7fff001fef3d = t759;
    *(uint8_t*)0x7fff001fef3c = t760;
    *(uint8_t*)0x7fff001fef3b = t761;
    *(uint8_t*)0x7fff001fef3a = t762;
    *(uint8_t*)0x7fff001fef39 = t763;
    *(uint64_t*)0x7fff001fef38 = v10870;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x1;
    *(uint8_t*)0x7fff001fef0b = 0x40;
    *(uint8_t*)0x7fff001fef0a = 0x15;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint64_t*)0x7fff001fef08 = 0x14015000c;

    // 0xedd13aa91561e3f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
