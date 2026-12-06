# Devirtualized pseudocode — chain driver_1403feb55

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403feb55` |
| seed | `0xef83efeabe00879d` |
| insns_emulated | `3189` |
| expected_insns | `746` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xff548438909b271` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 722 |
| raw mem_writes | 5699 |
| stmts after lifting | 1743 |
| constant-only writes before fold | 917 |
| constant-only writes after fold  | 917 |
| byte-stores coalesced | 87 |
| stmts killed by DCE | 394 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.79 |

## Final register state (meta.final_regs)

```
   rax = 0xff5484389099fd7
   rcx = 0x14032b440
   rdx = 0x1
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xff548438909b273
```

## CSE common sub-expressions

```
    t1 = (v4035 ^ v4033)
    t2 = (v4037 * v4033)
    t3 = (v4048 >> 0x3c)
    t4 = (v4057 >> 0x20)
    t5 = (v4059 >> (zext<64>(extract<7:0>(v4050)) & 0x3f))
    t6 = (v4066 ^ v4044)
    t7 = (v4077 * v4033)
    t8 = (v4090 ^ v4088)
    t9 = (v4092 * v4088)
   t10 = (v4103 >> 0x3c)
   t11 = (v4112 >> 0x20)
   t12 = (v4114 >> (zext<64>(extract<7:0>(v4105)) & 0x3f))
   t13 = (v4121 ^ v4099)
   t14 = (v4128 * v4088)
   t15 = (v4135 ^ v4084)
   t16 = (v4146 ^ v4139)
   t17 = (v4170 ^ v4168)
   t18 = (v4172 * v4168)
   t19 = (v4183 >> 0x3c)
   t20 = (v4192 >> 0x20)
   t21 = (v4194 >> (zext<64>(extract<7:0>(v4185)) & 0x3f))
   t22 = (v4201 ^ v4179)
   t23 = (v4208 * v4168)
   t24 = (v4215 ^ v4084)
   t25 = (v4226 ^ v4219)
   t26 = (v4295 | v4228)
   t27 = concat(extract<63:8>(v4228), ((v4302 == 1) ? 0x1 : 0x0))
   t28 = (v4308 ^ v4306)
   t29 = (v4310 * v4306)
   t30 = (v4321 >> 0x3c)
   t31 = (v4330 >> 0x20)
   t32 = (v4332 >> (zext<64>(extract<7:0>(v4323)) & 0x3f))
   t33 = (v4339 ^ v4317)
   t34 = (v4346 * v4306)
   t35 = concat(0x0, (0x1 & ((v4302 == 1) ? 0x1 : 0x0)))
   t36 = (v4353 ^ v4084)
   t37 = (v4371 ^ v4364)
   t38 = concat(0x0, ((v4385 == 1) ? 0x1 : 0x0))
   t39 = (v4031 ^ v4402)
   t40 = (v4404 * v4402)
   t41 = (v4415 >> 0x3c)
   t42 = (v4424 >> 0x20)
   t43 = (v4426 >> (zext<64>(extract<7:0>(v4417)) & 0x3f))
   t44 = zext<?>(v4441)
   t45 = zext<?>(v4444)
   t46 = (v4433 ^ v4411)
   t47 = (v4463 * v4402)
   t48 = (v4470 ^ v4084)
   t49 = (v4474 - v4481)
   t50 = (v4497 + v4489)
   t51 = (v4499 * v4445)
   t52 = (v4507 + v4481)
   t53 = (v4525 ^ v4523)
   t54 = (v4527 * v4523)
   t55 = (v4538 >> 0x3c)
   t56 = (v4547 >> 0x20)
   t57 = (v4549 >> (zext<64>(extract<7:0>(v4540)) & 0x3f))
   t58 = (v4565 ^ v4563)
   t59 = (v4567 * v4563)
   t60 = (v4578 >> 0x3c)
   t61 = (v4587 >> 0x20)
   t62 = (v4589 >> (zext<64>(extract<7:0>(v4580)) & 0x3f))
   t63 = (v4556 ^ v4534)
   t64 = (v4603 * v4523)
   t65 = (v4596 ^ v4574)
   t66 = (v4614 * v4563)
   t67 = (v4610 ^ v4621)
   t68 = (v4632 ^ v4625)
   t69 = (v4643 ^ v4641)
   t70 = (v4645 * v4641)
   t71 = (v4656 >> 0x3c)
   t72 = (v4665 >> 0x20)
   t73 = (v4667 >> (zext<64>(extract<7:0>(v4658)) & 0x3f))
   t74 = (v4674 ^ v4652)
   t75 = (v4681 * v4641)
   t76 = (v4688 ^ v4621)
   t77 = (v4699 ^ v4692)
   t78 = (v4728 - v4519)
   t79 = (v4701 | v4634)
   t80 = concat(extract<63:8>(v4634), ((v4762 == 1) ? 0x1 : 0x0))
   t81 = (v4768 ^ v4766)
   t82 = (v4770 * v4766)
   t83 = (v4781 >> 0x3c)
   t84 = (v4790 >> 0x20)
   t85 = (v4792 >> (zext<64>(extract<7:0>(v4783)) & 0x3f))
   t86 = concat(extract<63:8>(v4634), (((v4762 == 1) ? 0x1 : 0x0) & 0x1))
   t87 = (v4799 ^ v4777)
   t88 = (v4813 * v4766)
   t89 = (v4820 ^ v4621)
   t90 = concat(0x0, ((v4846 == 1) ? 0x1 : 0x0))
   t91 = (v4521 ^ v4852)
   t92 = (v4854 * v4852)
   t93 = (v4865 >> 0x3c)
   t94 = (v4874 >> 0x20)
   t95 = (v4876 >> (zext<64>(extract<7:0>(v4867)) & 0x3f))
   t96 = zext<?>(v4891)
   t97 = zext<?>(v4894)
   t98 = (v4883 ^ v4861)
   t99 = (v4915 * v4852)
  t100 = (v4922 ^ v4621)
  t101 = (v4926 - v4519)
  t102 = (v4933 - v4755)
  t103 = (v4977 ^ v4975)
  t104 = (v4979 * v4975)
  t105 = (v4990 >> 0x3c)
  t106 = (v4999 >> 0x20)
  t107 = (v5001 >> (zext<64>(extract<7:0>(v4992)) & 0x3f))
  t108 = (v5015 + v4954)
  t109 = (v5008 ^ v4986)
  t110 = (v5025 * v4975)
  t111 = (v5038 ^ v5036)
  t112 = (v5040 * v5036)
  t113 = (v5051 >> 0x3c)
  t114 = (v5060 >> 0x20)
  t115 = (v5062 >> (zext<64>(extract<7:0>(v5053)) & 0x3f))
  t116 = (v5069 ^ v5047)
  t117 = (v5076 * v5036)
  t118 = (v5083 ^ v5032)
  t119 = (v5096 ^ v5094)
  t120 = (v5098 * v5094)
  t121 = (v5109 >> 0x3c)
  t122 = (v5118 >> 0x20)
  t123 = (v5120 >> (zext<64>(extract<7:0>(v5111)) & 0x3f))
  t124 = (v5134 ^ v5087)
  t125 = (v5127 ^ v5105)
  t126 = (v5143 * v5094)
  t127 = (v5150 ^ v5032)
  t128 = (v5161 ^ v5154)
  t129 = (v5163 | v5136)
  t130 = (v5179 ^ v5177)
  t131 = (v5181 * v5177)
  t132 = (v5192 >> 0x3c)
  t133 = (v5201 >> 0x20)
  t134 = (v5203 >> (zext<64>(extract<7:0>(v5194)) & 0x3f))
  t135 = (v5210 ^ v5188)
  t136 = (v5217 * v5177)
  t137 = (v5224 ^ v5032)
  t138 = (v5235 ^ v5228)
  t139 = (v5017 * v4902)
  t140 = (v4755 + v5244)
  t141 = (v5259 + v4941)
  t142 = (v5269 - v5261)
  t143 = (v5237 | v5170)
  t144 = concat(0x0, ((v5308 == 1) ? 0x1 : 0x0))
  t145 = (v4973 ^ v5312)
  t146 = (v5314 * v5312)
  t147 = (v5325 >> 0x3c)
  t148 = (v5334 >> 0x20)
  t149 = (v5336 >> (zext<64>(extract<7:0>(v5327)) & 0x3f))
  t150 = (v5343 ^ v5321)
  t151 = (v5478 * v5312)
  t152 = (v5485 ^ v5032)
  t153 = (v5496 - v4519)
  t154 = (v5498 - v4755)
  t155 = (v5506 - v5244)
  t156 = (v5530 + v5522)
  t157 = (v5261 + v5361)
  t158 = (v5556 + v5548)
  t159 = (v5374 - v5611)
  t160 = (v5613 - v5604)
  t161 = (v5629 + v5621)
  t162 = (v5639 | v4263)
  t163 = (v5648 * v5631)
  t164 = (v5676 - v5663)
  t165 = (v5692 + v5684)
  t166 = (v5631 - v5663)
  t167 = (v5710 + v5663)
  t168 = (v5702 - v5726)
  t169 = (v5718 + v5726)
  t170 = (v5746 + v5738)
  t171 = (v5730 * v5769)
  t172 = (v5748 + v5776)
  t173 = (v5797 - v5790)
  t174 = (v5807 + v5799)
  t175 = (v5809 * v5854)
  t176 = (v5885 * v5650)
  t177 = (v5875 + v5887)
  t178 = (v5901 - v5887)
  t179 = (v5877 - v5887)
  t180 = (v5899 + v5921)
  t181 = (v5911 - v5921)
  t182 = (v5933 * v5769)
  t183 = (v5941 + v5925)
  t184 = (v5953 | v4228)
  t185 = (v5962 - v5964)
  t186 = concat(extract<63:8>(v5887), 0x0)
  t187 = (v5955 | v4148)
  t188 = concat(0x7fff001fee, ((v5988 == 0) ? 0x1 : 0x0))
  t189 = concat(0x7fff001fee, (((v5988 == 0) ? 0x1 : 0x0) & 0x46))
  t190 = zext<?>(v6064)
  t191 = (v6065 | v6067)
  t192 = (v6069 | v6056)
  t193 = (v6076 * v5966)
  t194 = (v6083 + v5964)
  t195 = (v6117 - v6110)
  t196 = (v6127 + v6119)
  t197 = (v6161 + v6155)
  t198 = (v6197 - v6190)
  t199 = (v6207 + v6199)
  t200 = (v6209 * v5854)
  t201 = (v6223 + v6217)
  t202 = (v6250 + v5489)
  t203 = (v6295 * v6297)
  t204 = (v6305 * v6297)
  t205 = (v6317 + v6313)
  t206 = (v6313 - v6327)
  t207 = (v6339 + v6331)
  t208 = (v6341 * v6067)
  t209 = (v6331 - v6349)
  t210 = (v6361 + v6353)
  t211 = (v6385 + v6383)
  t212 = (v6299 + v5389)
  t213 = (v6399 + v6327)
  t214 = (v6407 + v6349)
  t215 = (v6439 + v6431)
  t216 = (v6441 + v5992)
  t217 = extract<63:56>(v2048)
  t218 = extract<55:48>(v2048)
  t219 = extract<47:40>(v2048)
  t220 = extract<39:32>(v2048)
  t221 = extract<31:24>(v2048)
  t222 = extract<23:16>(v2048)
  t223 = extract<15:8>(v2048)
  t224 = extract<63:56>(v2050)
  t225 = extract<55:48>(v2050)
  t226 = extract<47:40>(v2050)
  t227 = extract<39:32>(v2050)
  t228 = extract<31:24>(v2050)
  t229 = extract<23:16>(v2050)
  t230 = extract<15:8>(v2050)
  t231 = extract<63:56>(v2054)
  t232 = extract<55:48>(v2054)
  t233 = extract<47:40>(v2054)
  t234 = extract<39:32>(v2054)
  t235 = extract<31:24>(v2054)
  t236 = extract<23:16>(v2054)
  t237 = extract<15:8>(v2054)
  t238 = extract<63:56>(v2058)
  t239 = extract<55:48>(v2058)
  t240 = extract<47:40>(v2058)
  t241 = extract<39:32>(v2058)
  t242 = extract<31:24>(v2058)
  t243 = extract<23:16>(v2058)
  t244 = extract<15:8>(v2058)
  t245 = extract<63:56>(v2056)
  t246 = extract<55:48>(v2056)
  t247 = extract<47:40>(v2056)
  t248 = extract<39:32>(v2056)
  t249 = extract<31:24>(v2056)
  t250 = extract<23:16>(v2056)
  t251 = extract<15:8>(v2056)
  t252 = extract<63:56>(v2051)
  t253 = extract<55:48>(v2051)
  t254 = extract<47:40>(v2051)
  t255 = extract<39:32>(v2051)
  t256 = extract<31:24>(v2051)
  t257 = extract<23:16>(v2051)
  t258 = extract<15:8>(v2051)
  t259 = extract<63:56>(v2053)
  t260 = extract<55:48>(v2053)
  t261 = extract<47:40>(v2053)
  t262 = extract<39:32>(v2053)
  t263 = extract<31:24>(v2053)
  t264 = extract<23:16>(v2053)
  t265 = extract<15:8>(v2053)
  t266 = extract<63:56>(v2055)
  t267 = extract<55:48>(v2055)
  t268 = extract<47:40>(v2055)
  t269 = extract<39:32>(v2055)
  t270 = extract<31:24>(v2055)
  t271 = extract<23:16>(v2055)
  t272 = extract<15:8>(v2055)
  t273 = extract<63:56>(v2057)
  t274 = extract<55:48>(v2057)
  t275 = extract<47:40>(v2057)
  t276 = extract<39:32>(v2057)
  t277 = extract<31:24>(v2057)
  t278 = extract<23:16>(v2057)
  t279 = extract<15:8>(v2057)
  t280 = extract<63:56>(v2403)
  t281 = extract<55:48>(v2403)
  t282 = extract<47:40>(v2403)
  t283 = extract<39:32>(v2403)
  t284 = extract<31:24>(v2403)
  t285 = extract<23:16>(v2403)
  t286 = extract<15:8>(v2403)
  t287 = extract<63:56>(v2059)
  t288 = extract<55:48>(v2059)
  t289 = extract<47:40>(v2059)
  t290 = extract<39:32>(v2059)
  t291 = extract<31:24>(v2059)
  t292 = extract<23:16>(v2059)
  t293 = extract<15:8>(v2059)
  t294 = extract<63:56>(v2049)
  t295 = extract<55:48>(v2049)
  t296 = extract<47:40>(v2049)
  t297 = extract<39:32>(v2049)
  t298 = extract<31:24>(v2049)
  t299 = extract<23:16>(v2049)
  t300 = extract<15:8>(v2049)
  t301 = extract<63:56>(v4148)
  t302 = extract<55:48>(v4148)
  t303 = extract<47:40>(v4148)
  t304 = extract<39:32>(v4148)
  t305 = extract<31:24>(v4148)
  t306 = extract<23:16>(v4148)
  t307 = extract<15:8>(v4148)
  t308 = extract<63:56>(v4228)
  t309 = extract<55:48>(v4228)
  t310 = extract<47:40>(v4228)
  t311 = extract<39:32>(v4228)
  t312 = extract<31:24>(v4228)
  t313 = extract<23:16>(v4228)
  t314 = extract<15:8>(v4228)
  t315 = extract<63:56>(v4380)
  t316 = extract<55:48>(v4380)
  t317 = extract<47:40>(v4380)
  t318 = extract<39:32>(v4380)
  t319 = extract<31:24>(v4380)
  t320 = extract<23:16>(v4380)
  t321 = extract<15:8>(v4380)
  t322 = (0x1 & ((v4302 == 1) ? 0x1 : 0x0))
  t323 = zext<?>(v4440)
  t324 = (extract<31:0>(v4400) & v4441)
  t325 = extract<63:56>(v4445)
  t326 = extract<55:48>(v4445)
  t327 = extract<47:40>(v4445)
  t328 = extract<39:32>(v4445)
  t329 = extract<31:24>(v4444)
  t330 = extract<23:16>(v4444)
  t331 = extract<15:8>(v4444)
  t332 = (v4824 - v4831)
  t333 = (((v4762 == 1) ? 0x1 : 0x0) & 0x1)
  t334 = zext<?>(v4890)
  t335 = (extract<31:0>(v4850) & v4891)
  t336 = extract<63:56>(v4895)
  t337 = extract<55:48>(v4895)
  t338 = extract<47:40>(v4895)
  t339 = extract<39:32>(v4895)
  t340 = extract<31:24>(v4894)
  t341 = extract<23:16>(v4894)
  t342 = extract<15:8>(v4894)
  t343 = extract<63:56>(v4519)
  t344 = extract<55:48>(v4519)
  t345 = extract<47:40>(v4519)
  t346 = extract<39:32>(v4519)
  t347 = extract<31:24>(v4519)
  t348 = extract<23:16>(v4519)
  t349 = extract<15:8>(v4519)
  t350 = extract<63:56>(v4755)
  t351 = extract<55:48>(v4755)
  t352 = extract<47:40>(v4755)
  t353 = extract<39:32>(v4755)
  t354 = extract<31:24>(v4755)
  t355 = extract<23:16>(v4755)
  t356 = extract<15:8>(v4755)
  t357 = extract<63:56>(v5376)
  t358 = extract<55:48>(v5376)
  t359 = extract<47:40>(v5376)
  t360 = extract<39:32>(v5376)
  t361 = extract<31:24>(v5376)
  t362 = extract<23:16>(v5376)
  t363 = extract<15:8>(v5376)
  t364 = extract<63:56>(v5402)
  t365 = extract<55:48>(v5402)
  t366 = extract<47:40>(v5402)
  t367 = extract<39:32>(v5402)
  t368 = extract<31:24>(v5402)
  t369 = extract<23:16>(v5402)
  t370 = extract<15:8>(v5402)
  t371 = extract<63:56>(v5415)
  t372 = extract<55:48>(v5415)
  t373 = extract<47:40>(v5415)
  t374 = extract<39:32>(v5415)
  t375 = extract<31:24>(v5415)
  t376 = extract<23:16>(v5415)
  t377 = extract<15:8>(v5415)
  t378 = extract<63:56>(v5428)
  t379 = extract<55:48>(v5428)
  t380 = extract<47:40>(v5428)
  t381 = extract<39:32>(v5428)
  t382 = extract<31:24>(v5428)
  t383 = extract<23:16>(v5428)
  t384 = extract<15:8>(v5428)
  t385 = extract<63:56>(v5581)
  t386 = extract<55:48>(v5581)
  t387 = extract<47:40>(v5581)
  t388 = extract<39:32>(v5581)
  t389 = extract<31:24>(v5581)
  t390 = extract<23:16>(v5581)
  t391 = extract<15:8>(v5581)
  t392 = extract<63:56>(v5641)
  t393 = extract<55:48>(v5641)
  t394 = extract<47:40>(v5641)
  t395 = extract<39:32>(v5641)
  t396 = extract<31:24>(v5641)
  t397 = extract<23:16>(v5641)
  t398 = extract<15:8>(v5641)
  t399 = extract<63:56>(v5992)
  t400 = extract<55:48>(v5992)
  t401 = extract<47:40>(v5992)
  t402 = extract<39:32>(v5992)
  t403 = extract<31:24>(v5992)
  t404 = extract<23:16>(v5992)
  t405 = extract<15:8>(v5992)
  t406 = extract<63:56>(v5780)
  t407 = extract<55:48>(v5780)
  t408 = extract<47:40>(v5780)
  t409 = extract<39:32>(v5780)
  t410 = extract<31:24>(v5780)
  t411 = extract<23:16>(v5780)
  t412 = extract<15:8>(v5780)
  t413 = extract<63:56>(v5865)
  t414 = extract<55:48>(v5865)
  t415 = extract<47:40>(v5865)
  t416 = extract<39:32>(v5865)
  t417 = extract<31:24>(v5865)
  t418 = extract<23:16>(v5865)
  t419 = extract<15:8>(v5865)
  t420 = extract<63:56>(v5945)
  t421 = extract<55:48>(v5945)
  t422 = extract<47:40>(v5945)
  t423 = extract<39:32>(v5945)
  t424 = extract<31:24>(v5945)
  t425 = extract<23:16>(v5945)
  t426 = extract<15:8>(v5945)
  t427 = (((v5988 == 0) ? 0x1 : 0x0) & 0x46)
  t428 = zext<?>(v6063)
  t429 = extract<63:56>(v6087)
  t430 = extract<55:48>(v6087)
  t431 = extract<47:40>(v6087)
  t432 = extract<39:32>(v6087)
  t433 = extract<31:24>(v6087)
  t434 = extract<23:16>(v6087)
  t435 = extract<15:8>(v6087)
  t436 = extract<63:56>(v6169)
  t437 = extract<55:48>(v6169)
  t438 = extract<47:40>(v6169)
  t439 = extract<39:32>(v6169)
  t440 = extract<31:24>(v6169)
  t441 = extract<23:16>(v6169)
  t442 = extract<15:8>(v6169)
  t443 = extract<63:56>(v6231)
  t444 = extract<55:48>(v6231)
  t445 = extract<47:40>(v6231)
  t446 = extract<39:32>(v6231)
  t447 = extract<31:24>(v6231)
  t448 = extract<23:16>(v6231)
  t449 = extract<15:8>(v6231)
  t450 = extract<7:0>(v6517)
  t451 = (0x2 * extract<7:0>(v6517))
  t452 = (0x3 * extract<7:0>(v6517))
  t453 = (0x4 * extract<7:0>(v6517))
  t454 = (0x5 * extract<7:0>(v6517))
  t455 = (0x6 * extract<7:0>(v6517))
  t456 = (0x7 * extract<7:0>(v6517))
  t457 = (0x8 * extract<7:0>(v6517))
  t458 = (0x9 * extract<7:0>(v6517))
  t459 = (0xa * extract<7:0>(v6517))
  t460 = (0xb * extract<7:0>(v6517))
  t461 = (0xc * extract<7:0>(v6517))
  t462 = (0xd * extract<7:0>(v6517))
  t463 = (0xe * extract<7:0>(v6517))
  t464 = (0xf * extract<7:0>(v6517))
  t465 = (0x10 * extract<7:0>(v6517))
  t466 = (0x11 * extract<7:0>(v6517))
  t467 = (0x12 * extract<7:0>(v6517))
  t468 = (0x13 * extract<7:0>(v6517))
  t469 = (0x14 * extract<7:0>(v6517))
  t470 = (0x15 * extract<7:0>(v6517))
  t471 = (0x16 * extract<7:0>(v6517))
  t472 = (0x17 * extract<7:0>(v6517))
  t473 = (0x18 * extract<7:0>(v6517))
  t474 = (0x19 * extract<7:0>(v6517))
  t475 = (0x1a * extract<7:0>(v6517))
  t476 = (0x1b * extract<7:0>(v6517))
  t477 = (0x1c * extract<7:0>(v6517))
  t478 = (0x1d * extract<7:0>(v6517))
  t479 = (0x1e * extract<7:0>(v6517))
  t480 = (0x1f * extract<7:0>(v6517))
  t481 = (0x20 * extract<7:0>(v6517))
  t482 = (0x21 * extract<7:0>(v6517))
  t483 = (0x22 * extract<7:0>(v6517))
  t484 = (0x23 * extract<7:0>(v6517))
  t485 = (0x24 * extract<7:0>(v6517))
  t486 = (0x25 * extract<7:0>(v6517))
  t487 = (0x26 * extract<7:0>(v6517))
  t488 = (0x27 * extract<7:0>(v6517))
  t489 = (0x28 * extract<7:0>(v6517))
  t490 = (0x29 * extract<7:0>(v6517))
  t491 = (0x2a * extract<7:0>(v6517))
  t492 = (0x2b * extract<7:0>(v6517))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14255c6ef: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141eac744: mov rbp, rsp
    rbp = v2783;

    // 0x141eac74e: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x141eac756: mov r14, qword ptr [r12 + 0x1a0]
    r14 = v2744;

    // 0x141eac7a9: mov rdx, rcx
    rdx = v2871;

    // 0x141eac7ac: imul rdx, rdi
    rdx = v2879;

    // 0x141eac7fd: imul rsi, rbx
    rsi = v2961;

    // 0x141eac830: mov r8, r9
    r8 = v3020;

    // 0x141eac83a: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x141eac852: add r10, rcx
    r10 = v3073;

    // 0x141eac859: mov rsi, r9
    rsi = v3043;

    // 0x141eac86a: mov rax, rsi
    rax = v3102;

    // 0x141eac870: mov rcx, rax
    rcx = v3113;

    // 0x141eac8a2: add rax, rcx
    rax = v3118;

    // 0x141eac8b4: add rcx, rax
    rcx = v3198;

    // 0x141eac8b7: add rsi, rsi
    rsi = v3191;

    // 0x141eac8ba: mov r8, rcx
    r8 = v3200;

    // 0x141eac8bd: sub rcx, rsi
    rcx = v3200;

    // 0x141eac8c3: mov r10, rax
    r10 = v3173;

    // 0x141eac8e6: mov rdx, r8
    rdx = v3251;

    // 0x141eac914: mov r15, r10
    r15 = v3351;

    // 0x141eac917: mov rsi, r9
    rsi = v3043;

    // 0x141eac928: mov rax, rsi
    rax = v3362;

    // 0x141eac92e: mov rcx, rax
    rcx = v3373;

    // 0x141eac967: add rax, rcx
    rax = v3378;

    // 0x141eac976: lea rcx, [rax + r8]
    rcx = v3460;

    // 0x141eac97d: add r8, r8
    r8 = v3464;

    // 0x141eac980: mov rsi, rcx
    rsi = v3462;

    // 0x141eac983: sub rcx, r8
    rcx = v3462;

    // 0x141eac989: mov r13, r12
    r13 = v2673;

    // 0x141eac98c: mov r9, rax
    r9 = v3444;

    // 0x141eac9a0: mov r8, rax
    r8 = v3444;

    // 0x141eac9d7: mov r12, r9
    r12 = v3616;

    // 0x141eac9e8: mov r8, rax
    r8 = v3625;

    // 0x141eac9f2: mov rcx, r8
    rcx = v3638;

    // 0x141eac9f9: mov rdx, r8
    rdx = v3638;

    // 0x141eaca0d: mov r10, rax
    r10 = v3625;

    // 0x141eaca17: mov rcx, r10
    rcx = v3678;

    // 0x141eaca1e: mov r11, r10
    r11 = v3678;

    // 0x141eaca50: mov r9, rax
    r9 = v3625;

    // 0x141eaca5a: mov rcx, r9
    rcx = v3757;

    // 0x141eaca61: mov r10, r9
    r10 = v3757;

    // 0x141eaca8c: mov r10, rax
    r10 = v3625;

    // 0x141eaca96: mov rcx, r10
    rcx = v3824;

    // 0x141eaca9d: mov r11, r10
    r11 = v3824;

    // 0x141eacacf: imul r12, rbx
    r12 = v3891;

    // 0x141eacaf7: mov rcx, rax
    rcx = v3958;

    // 0x141eacafe: mov r10, rax
    r10 = v3958;

    // 0x141eacb26: mov rdx, qword ptr [r13 + 0x120]
    rdx = v2057;

    // 0x141eacb37: mov r10, rdx
    r10 = v4031;

    // 0x141eacb3a: xor r10, r9
    r10 = t1;

    // 0x141eacb3d: imul r10, r9
    r10 = t2;

    // 0x141eacb41: mov rcx, r10
    rcx = v4044;

    // 0x141eacb44: shr rcx, 0x3c
    rcx = t3;

    // 0x141eacb48: mov rsi, r10
    rsi = v4044;

    // 0x141eacb4b: shr rsi, 0x20
    rsi = t4;

    // 0x141eacb4f: shr rsi, cl
    rsi = t5;

    // 0x141eacb56: xor rsi, r10
    rsi = t6;

    // 0x141eacb59: imul rsi, r9
    rsi = t7;

    // 0x141eacb67: mov r9, rdx
    r9 = v4031;

    // 0x141eacb6a: xor r9, r8
    r9 = t8;

    // 0x141eacb6d: imul r9, r8
    r9 = t9;

    // 0x141eacb71: mov rcx, r9
    rcx = v4099;

    // 0x141eacb74: shr rcx, 0x3c
    rcx = t10;

    // 0x141eacb78: mov r10, r9
    r10 = v4099;

    // 0x141eacb7b: shr r10, 0x20
    r10 = t11;

    // 0x141eacb7f: shr r10, cl
    r10 = t12;

    // 0x141eacb82: xor r10, r9
    r10 = t13;

    // 0x141eacb85: imul r10, r8
    r10 = t14;

    // 0x141eacb89: xor r10, rsi
    r10 = t15;

    // 0x141eacb96: xor rcx, r10
    rcx = t16;

    // 0x141eacb99: mov r11, rcx
    r11 = v4148;

    // 0x141eacbad: mov r9, rdx
    r9 = v4031;

    // 0x141eacbb0: xor r9, r8
    r9 = t17;

    // 0x141eacbb3: imul r9, r8
    r9 = t18;

    // 0x141eacbb7: mov rcx, r9
    rcx = v4179;

    // 0x141eacbba: shr rcx, 0x3c
    rcx = t19;

    // 0x141eacbbe: mov r10, r9
    r10 = v4179;

    // 0x141eacbc1: shr r10, 0x20
    r10 = t20;

    // 0x141eacbc5: shr r10, cl
    r10 = t21;

    // 0x141eacbc8: xor r10, r9
    r10 = t22;

    // 0x141eacbcb: imul r10, r8
    r10 = t23;

    // 0x141eacbcf: xor r10, rsi
    r10 = t24;

    // 0x141eacbdc: xor r8, r10
    r8 = t25;

    // 0x141eacbf2: mov r15, r14
    r15 = v2807;

    // 0x141eacc08: sub r9, rax
    r9 = v4281;

    // 0x141eacc0b: imul r9, rcx
    r9 = v4283;

    // 0x141eacc0f: mov rcx, r11
    rcx = v4155;

    // 0x141eacc12: or rcx, r8
    rcx = t26;

    // 0x141eacc15: sete r8b
    r8 = t27;

    // 0x141eacc23: mov r11, rdx
    r11 = v4031;

    // 0x141eacc26: xor r11, r10
    r11 = t28;

    // 0x141eacc29: imul r11, r10
    r11 = t29;

    // 0x141eacc2d: mov rcx, r11
    rcx = v4317;

    // 0x141eacc30: shr rcx, 0x3c
    rcx = t30;

    // 0x141eacc34: mov r14, r11
    r14 = v4317;

    // 0x141eacc37: shr r14, 0x20
    r14 = t31;

    // 0x141eacc3b: shr r14, cl
    r14 = t32;

    // 0x141eacc3e: xor r14, r11
    r14 = t33;

    // 0x141eacc41: imul r14, r10
    r14 = t34;

    // 0x141eacc45: and dil, r8b
    rdi = t35;

    // 0x141eacc48: xor r14, rsi
    r14 = t36;

    // 0x141eacc58: xor rcx, r14
    rcx = t37;

    // 0x141eacc62: sete r8b
    r8 = t38;

    // 0x141eacc66: mov r10, r8
    r10 = v4398;

    // 0x141eacc73: xor rdx, r8
    rdx = t39;

    // 0x141eacc76: imul rdx, r8
    rdx = t40;

    // 0x141eacc7a: mov rcx, rdx
    rcx = v4411;

    // 0x141eacc7d: shr rcx, 0x3c
    rcx = t41;

    // 0x141eacc81: mov r11, rdx
    r11 = v4411;

    // 0x141eacc84: shr r11, 0x20
    r11 = t42;

    // 0x141eacc88: shr r11, cl
    r11 = t43;

    // 0x141eacc8b: movzx ecx, dil
    rcx = t44;

    // 0x141eacc8f: and r10d, ecx
    r10 = t45;

    // 0x141eacc96: xor r11, rdx
    r11 = t46;

    // 0x141eacc99: imul r11, r8
    r11 = t47;

    // 0x141eacc9d: xor r11, rsi
    r11 = t48;

    // 0x141eacca0: add r9, rax
    r9 = v4291;

    // 0x141eacca3: sub r11, r9
    r11 = t49;

    // 0x141eaccb0: add rax, r11
    rax = t50;

    // 0x141eaccb3: imul rax, r10
    rax = t51;

    // 0x141eaccb7: add rax, r9
    rax = t52;

    // 0x141eaccba: mov r10, rax
    r10 = v4511;

    // 0x141eaccbd: mov rax, qword ptr [r13 + 0x158]
    rax = v2059;

    // 0x141eaccce: mov r8, rax
    r8 = v4521;

    // 0x141eaccd1: xor r8, rdi
    r8 = t53;

    // 0x141eaccd4: imul r8, rdi
    r8 = t54;

    // 0x141eaccd8: mov rcx, r8
    rcx = v4534;

    // 0x141eaccdb: shr rcx, 0x3c
    rcx = t55;

    // 0x141eaccdf: mov rsi, r8
    rsi = v4534;

    // 0x141eacce2: shr rsi, 0x20
    rsi = t56;

    // 0x141eacce6: shr rsi, cl
    rsi = t57;

    // 0x141eaccf3: mov r11, rax
    r11 = v4521;

    // 0x141eaccf6: xor r11, r9
    r11 = t58;

    // 0x141eaccf9: imul r11, r9
    r11 = t59;

    // 0x141eaccfd: mov rcx, r11
    rcx = v4574;

    // 0x141eacd00: shr rcx, 0x3c
    rcx = t60;

    // 0x141eacd04: mov rdx, r11
    rdx = v4574;

    // 0x141eacd07: shr rdx, 0x20
    rdx = t61;

    // 0x141eacd0b: shr rdx, cl
    rdx = t62;

    // 0x141eacd0e: xor rsi, r8
    rsi = t63;

    // 0x141eacd11: imul rsi, rdi
    rsi = t64;

    // 0x141eacd15: xor rdx, r11
    rdx = t65;

    // 0x141eacd18: imul rdx, r9
    rdx = t66;

    // 0x141eacd1c: xor rsi, rdx
    rsi = t67;

    // 0x141eacd29: xor rdi, rsi
    rdi = t68;

    // 0x141eacd36: mov r8, rax
    r8 = v4521;

    // 0x141eacd39: xor r8, rsi
    r8 = t69;

    // 0x141eacd3c: imul r8, rsi
    r8 = t70;

    // 0x141eacd40: mov rcx, r8
    rcx = v4652;

    // 0x141eacd43: shr rcx, 0x3c
    rcx = t71;

    // 0x141eacd47: mov r9, r8
    r9 = v4652;

    // 0x141eacd4a: shr r9, 0x20
    r9 = t72;

    // 0x141eacd4e: shr r9, cl
    r9 = t73;

    // 0x141eacd51: xor r9, r8
    r9 = t74;

    // 0x141eacd54: imul r9, rsi
    r9 = t75;

    // 0x141eacd58: xor r9, rdx
    r9 = t76;

    // 0x141eacd65: xor rcx, r9
    rcx = t77;

    // 0x141eacd7c: sub r8, r10
    r8 = t78;

    // 0x141eacd87: imul r8, rsi
    r8 = v4730;

    // 0x141eacd8b: mov r11, r8
    r11 = v4751;

    // 0x141eacd8e: or rcx, rdi
    rcx = t79;

    // 0x141eacd91: sete dil
    rdi = t80;

    // 0x141eacd9f: mov r8, rax
    r8 = v4521;

    // 0x141eacda2: xor r8, rsi
    r8 = t81;

    // 0x141eacda5: imul r8, rsi
    r8 = t82;

    // 0x141eacda9: mov rcx, r8
    rcx = v4777;

    // 0x141eacdac: shr rcx, 0x3c
    rcx = t83;

    // 0x141eacdb0: mov r9, r8
    r9 = v4777;

    // 0x141eacdb3: shr r9, 0x20
    r9 = t84;

    // 0x141eacdb7: shr r9, cl
    r9 = t85;

    // 0x141eacdba: and dil, bl
    rdi = t86;

    // 0x141eacdbd: xor r9, r8
    r9 = t87;

    // 0x141eacdc0: imul r9, rsi
    r9 = t88;

    // 0x141eacdc4: xor r9, rdx
    r9 = t89;

    // 0x141eacdd6: sete sil
    rsi = t90;

    // 0x141eacdda: mov r9, rsi
    r9 = v4848;

    // 0x141eacde7: xor rax, r8
    rax = t91;

    // 0x141eacdea: imul rax, r8
    rax = t92;

    // 0x141eacdee: mov rcx, rax
    rcx = v4861;

    // 0x141eacdf1: shr rcx, 0x3c
    rcx = t93;

    // 0x141eacdf5: mov rsi, rax
    rsi = v4861;

    // 0x141eacdf8: shr rsi, 0x20
    rsi = t94;

    // 0x141eacdfc: shr rsi, cl
    rsi = t95;

    // 0x141eacdff: movzx ecx, dil
    rcx = t96;

    // 0x141eace03: and r9d, ecx
    r9 = t97;

    // 0x141eace06: mov rdi, r9
    rdi = v4895;

    // 0x141eace0d: xor rsi, rax
    rsi = t98;

    // 0x141eace10: imul rsi, r8
    rsi = t99;

    // 0x141eace14: xor rsi, rdx
    rsi = t100;

    // 0x141eace17: sub rsi, r10
    rsi = t101;

    // 0x141eace1a: mov r14, r10
    r14 = v4519;

    // 0x141eace21: sub rsi, r11
    rsi = t102;

    // 0x141eace28: mov r9, qword ptr [r13 + 0x50]
    r9 = v2054;

    // 0x141eace36: mov r8, r9
    r8 = v4973;

    // 0x141eace39: xor r8, rax
    r8 = t103;

    // 0x141eace3c: imul r8, rax
    r8 = t104;

    // 0x141eace40: mov rcx, r8
    rcx = v4986;

    // 0x141eace43: shr rcx, 0x3c
    rcx = t105;

    // 0x141eace47: mov rdx, r8
    rdx = v4986;

    // 0x141eace4a: shr rdx, 0x20
    rdx = t106;

    // 0x141eace4e: shr rdx, cl
    rdx = t107;

    // 0x141eace5b: add r10, rsi
    r10 = t108;

    // 0x141eace5e: xor rdx, r8
    rdx = t109;

    // 0x141eace61: imul rdx, rax
    rdx = t110;

    // 0x141eace6f: mov r8, r9
    r8 = v4973;

    // 0x141eace72: xor r8, rsi
    r8 = t111;

    // 0x141eace75: imul r8, rsi
    r8 = t112;

    // 0x141eace79: mov rcx, r8
    rcx = v5047;

    // 0x141eace7c: shr rcx, 0x3c
    rcx = t113;

    // 0x141eace80: mov rax, r8
    rax = v5047;

    // 0x141eace83: shr rax, 0x20
    rax = t114;

    // 0x141eace87: shr rax, cl
    rax = t115;

    // 0x141eace8a: xor rax, r8
    rax = t116;

    // 0x141eace8d: imul rax, rsi
    rax = t117;

    // 0x141eace91: xor rax, rdx
    rax = t118;

    // 0x141eace9e: mov r8, r9
    r8 = v4973;

    // 0x141eacea1: xor r8, rsi
    r8 = t119;

    // 0x141eacea4: imul r8, rsi
    r8 = t120;

    // 0x141eacea8: mov rcx, r8
    rcx = v5105;

    // 0x141eaceab: shr rcx, 0x3c
    rcx = t121;

    // 0x141eaceaf: mov rbx, r8
    rbx = v5105;

    // 0x141eaceb2: shr rbx, 0x20
    rbx = t122;

    // 0x141eaceb6: shr rbx, cl
    rbx = t123;

    // 0x141eacec3: xor rcx, rax
    rcx = t124;

    // 0x141eacec6: xor rbx, r8
    rbx = t125;

    // 0x141eacec9: imul rbx, rsi
    rbx = t126;

    // 0x141eacecd: xor rbx, rdx
    rbx = t127;

    // 0x141eaceda: xor r8, rbx
    r8 = t128;

    // 0x141eacedd: or r8, rcx
    r8 = t129;

    // 0x141eaceea: mov rsi, r9
    rsi = v4973;

    // 0x141eaceed: xor rsi, rax
    rsi = t130;

    // 0x141eacef0: imul rsi, rax
    rsi = t131;

    // 0x141eacef4: mov rcx, rsi
    rcx = v5188;

    // 0x141eacef7: shr rcx, 0x3c
    rcx = t132;

    // 0x141eacefb: mov rbx, rsi
    rbx = v5188;

    // 0x141eacefe: shr rbx, 0x20
    rbx = t133;

    // 0x141eacf02: shr rbx, cl
    rbx = t134;

    // 0x141eacf05: xor rbx, rsi
    rbx = t135;

    // 0x141eacf08: imul rbx, rax
    rbx = t136;

    // 0x141eacf0c: xor rbx, rdx
    rbx = t137;

    // 0x141eacf19: xor rcx, rbx
    rcx = t138;

    // 0x141eacf1c: imul r10, rdi
    r10 = t139;

    // 0x141eacf20: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3020;

    // 0x141eacf29: lea rax, [r11 + r10]
    rax = t140;

    // 0x141eacf2d: add rax, r14
    rax = t141;

    // 0x141eacf3a: sub rsi, rax
    rsi = t142;

    // 0x141eacf4c: or rcx, r8
    rcx = t143;

    // 0x141eacf4f: sete r14b
    r14 = t144;

    // 0x141eacf5d: xor r9, r11
    r9 = t145;

    // 0x141eacf60: imul r9, r11
    r9 = t146;

    // 0x141eacf64: mov rcx, r9
    rcx = v5321;

    // 0x141eacf67: shr rcx, 0x3c
    rcx = t147;

    // 0x141eacf6b: mov r12, r9
    r12 = v5321;

    // 0x141eacf6e: shr r12, 0x20
    r12 = t148;

    // 0x141eacf72: shr r12, cl
    r12 = t149;

    // 0x141eacf79: mov r8, qword ptr [r13]
    r8 = v2710;

    // 0x141eacf84: mov rcx, qword ptr [r13 + 8]
    rcx = v2048;

    // 0x141eacf88: mov rbx, qword ptr [r13 + 0x30]
    rbx = v2050;

    // 0x141eacf90: mov rbx, qword ptr [r13 + 0xc0]
    rbx = v2390;

    // 0x141eacf9b: mov rbx, qword ptr [r13 + 0x100]
    rbx = v2055;

    // 0x141eacfa6: mov rbx, qword ptr [r13 + 0x150]
    rbx = v2403;

    // 0x141eacfb1: mov rbx, qword ptr [r13 + 0x170]
    rbx = v2049;

    // 0x141eacfbf: mov rbx, qword ptr [r13 + 0x198]
    rbx = v2729;

    // 0x141eacfd4: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3081;

    // 0x141eacfd8: mov r15, qword ptr [rbp - 0xa0]
    r15 = v3914;

    // 0x141eacfe7: xor r12, r9
    r12 = t150;

    // 0x141eacfea: imul r12, r11
    r12 = t151;

    // 0x141eacfee: xor r12, rdx
    r12 = t152;

    // 0x141eacff1: mov rdx, r12
    rdx = v5489;

    // 0x141eacff4: sub rdx, qword ptr [rbp - 0x50]
    rdx = t153;

    // 0x141eacff8: sub rdx, qword ptr [rbp - 0x58]
    rdx = t154;

    // 0x141eacffc: sub rdx, r10
    rdx = t155;

    // 0x141eacfff: sub rdx, rsi
    rdx = v5514;

    // 0x141ead00c: add rdi, rdx
    rdi = t156;

    // 0x141ead00f: add rax, r8
    rax = t157;

    // 0x141ead012: add rax, rsi
    rax = v5540;

    // 0x141ead01f: add rdx, rax
    rdx = t158;

    // 0x141ead02a: add rdx, rdi
    rdx = v5558;

    // 0x141ead03b: mov r8, qword ptr [rbp - 0x28]
    r8 = v4261;

    // 0x141ead042: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5389;

    // 0x141ead046: sub rcx, rsi
    rcx = t159;

    // 0x141ead049: sub rcx, rax
    rcx = t160;

    // 0x141ead056: add r9, rcx
    r9 = t161;

    // 0x141ead059: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4445;

    // 0x141ead05d: or rdx, qword ptr [rbp - 0x98]
    rdx = t162;

    // 0x141ead064: mov rcx, rdx
    rcx = v5641;

    // 0x141ead067: mov r13, rdx
    r13 = v5641;

    // 0x141ead06e: imul rcx, r9
    rcx = t163;

    // 0x141ead082: sub rdx, rcx
    rdx = t164;

    // 0x141ead08f: add rdi, rdx
    rdi = t165;

    // 0x141ead092: sub r9, rcx
    r9 = t166;

    // 0x141ead098: add rax, rcx
    rax = t167;

    // 0x141ead09b: imul rdi, qword ptr [rbp - 0x48]
    rdi = v5694;

    // 0x141ead0a0: sub r9, rdi
    r9 = t168;

    // 0x141ead0a3: add rax, rdi
    rax = t169;

    // 0x141ead0b0: add rdi, rax
    rdi = t170;

    // 0x141ead0b3: mov rdx, r14
    rdx = v5471;

    // 0x141ead0b6: or rdx, qword ptr [rbp - 0x40]
    rdx = v5279;

    // 0x141ead0ba: mov rax, rdx
    rax = v5758;

    // 0x141ead0bd: mov r14, qword ptr [rbp - 0x30]
    r14 = v4895;

    // 0x141ead0c1: or rax, r14
    rax = v5767;

    // 0x141ead0c4: imul r9, rax
    r9 = t171;

    // 0x141ead0c8: add rdi, r9
    rdi = t172;

    // 0x141ead0d8: mov rsi, qword ptr [rbp - 0x60]
    rsi = v5376;

    // 0x141ead0dc: sub rsi, rcx
    rsi = t173;

    // 0x141ead0e9: add r11, rsi
    r11 = t174;

    // 0x141ead104: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v2902;

    // 0x141ead10b: or rbx, r8
    rbx = v5831;

    // 0x141ead10e: or rbx, r14
    rbx = v5767;

    // 0x141ead111: or rbx, rdx
    rbx = v5847;

    // 0x141ead114: imul r11, rbx
    r11 = t175;

    // 0x141ead118: add r10, r11
    r10 = v5861;

    // 0x141ead11b: mov r14, qword ptr [rbp - 0xd0]
    r14 = v3043;

    // 0x141ead122: mov r15, qword ptr [rbp - 0xc0]
    r15 = v3358;

    // 0x141ead12c: mov r11, r14
    r11 = v5877;

    // 0x141ead12f: imul r11, r13
    r11 = t176;

    // 0x141ead133: add r15, r11
    r15 = t177;

    // 0x141ead136: mov r13, r15
    r13 = v5891;

    // 0x141ead139: mov r15, qword ptr [rbp - 0xc8]
    r15 = v3891;

    // 0x141ead140: sub r15, r11
    r15 = t178;

    // 0x141ead143: sub r14, r11
    r14 = t179;

    // 0x141ead146: mov r9, qword ptr [rbp - 0x48]
    r9 = v4738;

    // 0x141ead14a: imul r15, r9
    r15 = v5903;

    // 0x141ead14e: add r13, r15
    r13 = t180;

    // 0x141ead151: sub r14, r15
    r14 = t181;

    // 0x141ead154: imul r14, rax
    r14 = t182;

    // 0x141ead158: add r14, r13
    r14 = t183;

    // 0x141ead15b: mov rax, qword ptr [rbp - 0xa8]
    rax = v4380;

    // 0x141ead162: or rax, qword ptr [rbp - 0xb0]
    rax = t184;

    // 0x141ead169: mov r13, qword ptr [rbp - 0x70]
    r13 = v5402;

    // 0x141ead16d: mov rsi, qword ptr [rbp - 0x68]
    rsi = v5441;

    // 0x141ead171: sub r13, rsi
    r13 = t185;

    // 0x141ead174: mov r11b, byte ptr [rbp - 2]
    r11 = t186;

    // 0x141ead17b: or rax, qword ptr [rbp - 0xb8]
    rax = t187;

    // 0x141ead182: mov rax, qword ptr [rbp - 0x78]
    rax = v3496;

    // 0x141ead186: mov r15, qword ptr [rbp - 0x18]
    r15 = v5581;

    // 0x141ead19c: mov r10, rax
    r10 = v5990;

    // 0x141ead19f: setne al
    rax = t188;

    // 0x141ead1a2: or al, r11b
    rax = t188;

    // 0x141ead1a5: and al, cl
    rax = t189;

    // 0x141ead1a7: or rdx, r9
    rdx = v5919;

    // 0x141ead1aa: movzx eax, al
    rax = t190;

    // 0x141ead1ad: mov r11, qword ptr [rbp - 0x30]
    r11 = v4895;

    // 0x141ead1b1: or rax, r11
    rax = t191;

    // 0x141ead1b4: or rax, rdx
    rax = t192;

    // 0x141ead1b7: imul rax, r13
    rax = t193;

    // 0x141ead1bb: add rax, rsi
    rax = t194;

    // 0x141ead1cf: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4261;

    // 0x141ead1d6: mov rcx, qword ptr [rbp - 0x80]
    rcx = v5415;

    // 0x141ead1da: sub rcx, rax
    rcx = t195;

    // 0x141ead1e7: add rdx, rcx
    rdx = t196;

    // 0x141ead1ea: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v2990;

    // 0x141ead1f1: or rdi, r8
    rdi = v6137;

    // 0x141ead1f4: mov r8, qword ptr [rbp - 0x10]
    r8 = v5471;

    // 0x141ead1f8: or rdi, r8
    rdi = v6139;

    // 0x141ead1fb: imul rdi, rdx
    rdi = v6129;

    // 0x141ead20c: add rcx, rdi
    rcx = t197;

    // 0x141ead223: mov rdx, qword ptr [rbp - 0x90]
    rdx = v5428;

    // 0x141ead22a: sub rdx, rax
    rdx = t198;

    // 0x141ead237: add rcx, rdx
    rcx = t199;

    // 0x141ead23a: imul rcx, rbx
    rcx = t200;

    // 0x141ead24b: add rdx, rcx
    rdx = t201;

    // 0x141ead25f: add rax, r12
    rax = t202;

    // 0x141ead277: mov rsi, r8
    rsi = v6146;

    // 0x141ead27a: add rcx, rax
    rcx = v6262;

    // 0x141ead28e: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5641;

    // 0x141ead292: imul rax, rcx
    rax = t203;

    // 0x141ead2a7: imul r8, rcx
    r8 = t204;

    // 0x141ead2b5: add rcx, r8
    rcx = t205;

    // 0x141ead2b8: imul rcx, r9
    rcx = v6319;

    // 0x141ead2bc: sub r8, rcx
    r8 = t206;

    // 0x141ead2c9: add rdx, r8
    rdx = t207;

    // 0x141ead2cc: imul rdx, r11
    rdx = t208;

    // 0x141ead2d0: sub r8, rdx
    r8 = t209;

    // 0x141ead2dd: add rdi, r8
    rdi = t210;

    // 0x141ead2e5: sub r8, rdi
    r8 = v6353;

    // 0x141ead2e8: mov r9, r8
    r9 = v6375;

    // 0x141ead2f5: add r8, r9
    r8 = t211;

    // 0x141ead2fc: add rax, qword ptr [rbp - 0x38]
    rax = t212;

    // 0x141ead300: add rax, rcx
    rax = t213;

    // 0x141ead303: add rax, rdx
    rax = t214;

    // 0x141ead306: add rax, rdi
    rax = v6415;

    // 0x141ead309: add rax, r8
    rax = v6423;

    // 0x141ead316: add rcx, rax
    rcx = t215;

    // 0x141ead319: add rcx, r15
    rcx = t216;

    // 0x141ead31c: mov r12, r10
    r12 = v6038;

    // 0x141ead326: pop rbp
    rbp = v2057;

    // 0x1403bba4f: mov rsp, r12
    rsp = v6457;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5780;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5865;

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
    rax = v5945;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6087;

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
    rbx = v6169;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6231;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403bba5f: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t217;
    *(uint8_t*)0x7fff001fee4e = t218;
    *(uint8_t*)0x7fff001fee4d = t219;
    *(uint8_t*)0x7fff001fee4c = t220;
    *(uint8_t*)0x7fff001fee4b = t221;
    *(uint8_t*)0x7fff001fee4a = t222;
    *(uint8_t*)0x7fff001fee49 = t223;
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
    *(uint8_t*)0x7fff001fee77 = t224;
    *(uint8_t*)0x7fff001fee76 = t225;
    *(uint8_t*)0x7fff001fee75 = t226;
    *(uint8_t*)0x7fff001fee74 = t227;
    *(uint8_t*)0x7fff001fee73 = t228;
    *(uint8_t*)0x7fff001fee72 = t229;
    *(uint8_t*)0x7fff001fee71 = t230;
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
    *(uint8_t*)0x7fff001fee97 = t231;
    *(uint8_t*)0x7fff001fee96 = t232;
    *(uint8_t*)0x7fff001fee95 = t233;
    *(uint8_t*)0x7fff001fee94 = t234;
    *(uint8_t*)0x7fff001fee93 = t235;
    *(uint8_t*)0x7fff001fee92 = t236;
    *(uint8_t*)0x7fff001fee91 = t237;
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
    *(uint8_t*)0x7fff001feecf = t238;
    *(uint8_t*)0x7fff001feece = t239;
    *(uint8_t*)0x7fff001feecd = t240;
    *(uint8_t*)0x7fff001feecc = t241;
    *(uint8_t*)0x7fff001feecb = t242;
    *(uint8_t*)0x7fff001feeca = t243;
    *(uint8_t*)0x7fff001feec9 = t244;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t245;
    *(uint8_t*)0x7fff001fee26 = t246;
    *(uint8_t*)0x7fff001fee25 = t247;
    *(uint8_t*)0x7fff001fee24 = t248;
    *(uint8_t*)0x7fff001fee23 = t249;
    *(uint8_t*)0x7fff001fee22 = t250;
    *(uint8_t*)0x7fff001fee21 = t251;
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
    *(uint8_t*)0x7fff001fef2f = t252;
    *(uint8_t*)0x7fff001fef2e = t253;
    *(uint8_t*)0x7fff001fef2d = t254;
    *(uint8_t*)0x7fff001fef2c = t255;
    *(uint8_t*)0x7fff001fef2b = t256;
    *(uint8_t*)0x7fff001fef2a = t257;
    *(uint8_t*)0x7fff001fef29 = t258;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t259;
    *(uint8_t*)0x7fff001fef3e = t260;
    *(uint8_t*)0x7fff001fef3d = t261;
    *(uint8_t*)0x7fff001fef3c = t262;
    *(uint8_t*)0x7fff001fef3b = t263;
    *(uint8_t*)0x7fff001fef3a = t264;
    *(uint8_t*)0x7fff001fef39 = t265;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t266;
    *(uint8_t*)0x7fff001fef46 = t267;
    *(uint8_t*)0x7fff001fef45 = t268;
    *(uint8_t*)0x7fff001fef44 = t269;
    *(uint8_t*)0x7fff001fef43 = t270;
    *(uint8_t*)0x7fff001fef42 = t271;
    *(uint8_t*)0x7fff001fef41 = t272;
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
    *(uint8_t*)0x7fff001fef67 = t273;
    *(uint8_t*)0x7fff001fef66 = t274;
    *(uint8_t*)0x7fff001fef65 = t275;
    *(uint8_t*)0x7fff001fef64 = t276;
    *(uint8_t*)0x7fff001fef63 = t277;
    *(uint8_t*)0x7fff001fef62 = t278;
    *(uint8_t*)0x7fff001fef61 = t279;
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
    *(uint8_t*)0x7fff001fef97 = t280;
    *(uint8_t*)0x7fff001fef96 = t281;
    *(uint8_t*)0x7fff001fef95 = t282;
    *(uint8_t*)0x7fff001fef94 = t283;
    *(uint8_t*)0x7fff001fef93 = t284;
    *(uint8_t*)0x7fff001fef92 = t285;
    *(uint8_t*)0x7fff001fef91 = t286;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t287;
    *(uint8_t*)0x7fff001fef9e = t288;
    *(uint8_t*)0x7fff001fef9d = t289;
    *(uint8_t*)0x7fff001fef9c = t290;
    *(uint8_t*)0x7fff001fef9b = t291;
    *(uint8_t*)0x7fff001fef9a = t292;
    *(uint8_t*)0x7fff001fef99 = t293;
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
    *(uint8_t*)0x7fff001fefb7 = t294;
    *(uint8_t*)0x7fff001fefb6 = t295;
    *(uint8_t*)0x7fff001fefb5 = t296;
    *(uint8_t*)0x7fff001fefb4 = t297;
    *(uint8_t*)0x7fff001fefb3 = t298;
    *(uint8_t*)0x7fff001fefb2 = t299;
    *(uint8_t*)0x7fff001fefb1 = t300;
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

    // 0x1403feb6c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14255c700: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14255c70e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14255c723: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0xa9;
    *(uint8_t*)0x7fff001fefe6 = 0x96;
    *(uint8_t*)0x7fff001fefe5 = 0x2;
    *(uint8_t*)0x7fff001fefe4 = 0xf;
    *(uint8_t*)0x7fff001fefe3 = 0x8f;
    *(uint8_t*)0x7fff001fefe2 = 0x3b;
    *(uint8_t*)0x7fff001fefe1 = 0xfd;
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x141eac743: push rbp
    *(uint8_t*)0x7fff001fee37 = t273;
    *(uint8_t*)0x7fff001fee36 = t274;
    *(uint8_t*)0x7fff001fee35 = t275;
    *(uint8_t*)0x7fff001fee34 = t276;
    *(uint8_t*)0x7fff001fee33 = t277;
    *(uint8_t*)0x7fff001fee32 = t278;
    *(uint8_t*)0x7fff001fee31 = t279;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141eac775: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x3d11a896a521385b;

    // 0x141eac778: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x141eac788: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x3d11a896a521385c;

    // 0x141eac7bd: cmp r14, rsi
    *(bytes<0>*)<sym> = 0x13d6c8e196d2e9a5;

    // 0x141eac7c4: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v2902;

    // 0x141eac7d7: cmp r14, rsi
    *(bytes<0>*)<sym> = 0x13d6c8e196d2e9a6;

    // 0x141eac80e: cmp r14, r8
    *(bytes<0>*)<sym> = 0xe5ecea1dd0fd14db;

    // 0x141eac815: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v2990;

    // 0x141eac829: cmp r14, r8
    *(bytes<0>*)<sym> = 0xe5ecea1dd0fd14dc;

    // 0x141eac833: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v3020;

    // 0x141eac855: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v3081;

    // 0x141eac8ef: cmp rcx, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x141eac8f8: cmp rdx, 0x2589e8db
    *(bytes<0>*)<sym> = 0x0;

    // 0x141eac943: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3043;

    // 0x141eac9b7: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141eac9bf: cmp rsi, r8
    *(bytes<0>*)<sym> = v3525;

    // 0x141eacabe: mov qword ptr [rbp - 0xc0], r15
    *(uint8_t*)0x7fff001fed77 = 0x51;
    *(uint8_t*)0x7fff001fed76 = 0x5a;
    *(uint8_t*)0x7fff001fed75 = 0x8;
    *(uint8_t*)0x7fff001fed74 = 0xd0;
    *(uint8_t*)0x7fff001fed73 = 0x96;
    *(uint8_t*)0x7fff001fed72 = 0x27;
    *(uint8_t*)0x7fff001fed71 = 0xa3;
    *(uint64_t*)0x7fff001fed70 = v3358;

    // 0x141eacac8: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0xbe;
    *(uint8_t*)0x7fff001fed6e = 0x9b;
    *(uint8_t*)0x7fff001fed6d = 0x3f;
    *(uint8_t*)0x7fff001fed6c = 0x72;
    *(uint8_t*)0x7fff001fed6b = 0xf2;
    *(uint8_t*)0x7fff001fed6a = 0xe1;
    *(uint8_t*)0x7fff001fed69 = 0xfc;
    *(uint64_t*)0x7fff001fed68 = v3891;

    // 0x141eacad6: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0xf;
    *(uint8_t*)0x7fff001fed96 = 0xf5;
    *(uint8_t*)0x7fff001fed95 = 0x48;
    *(uint8_t*)0x7fff001fed94 = 0x43;
    *(uint8_t*)0x7fff001fed93 = 0x89;
    *(uint8_t*)0x7fff001fed92 = 0x9;
    *(uint8_t*)0x7fff001fed91 = 0x9f;
    *(uint64_t*)0x7fff001fed90 = v3914;

    // 0x141eacb1e: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xcf14e7d17b1e5b38;

    // 0x141eacb9c: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t301;
    *(uint8_t*)0x7fff001fed7e = t302;
    *(uint8_t*)0x7fff001fed7d = t303;
    *(uint8_t*)0x7fff001fed7c = t304;
    *(uint8_t*)0x7fff001fed7b = t305;
    *(uint8_t*)0x7fff001fed7a = t306;
    *(uint8_t*)0x7fff001fed79 = t307;
    *(uint64_t*)0x7fff001fed78 = v4148;

    // 0x141eacbdf: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = t308;
    *(uint8_t*)0x7fff001fed86 = t309;
    *(uint8_t*)0x7fff001fed85 = t310;
    *(uint8_t*)0x7fff001fed84 = t311;
    *(uint8_t*)0x7fff001fed83 = t312;
    *(uint8_t*)0x7fff001fed82 = t313;
    *(uint8_t*)0x7fff001fed81 = t314;
    *(uint64_t*)0x7fff001fed80 = v4228;

    // 0x141eacbec: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x46;

    // 0x141eacbf7: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4263;

    // 0x141eacc5b: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t315;
    *(uint8_t*)0x7fff001fed8e = t316;
    *(uint8_t*)0x7fff001fed8d = t317;
    *(uint8_t*)0x7fff001fed8c = t318;
    *(uint8_t*)0x7fff001fed8b = t319;
    *(uint8_t*)0x7fff001fed8a = t320;
    *(uint8_t*)0x7fff001fed89 = t321;
    *(uint64_t*)0x7fff001fed88 = v4380;

    // 0x141eacc8b: movzx ecx, dil
    *(bytes<0>*)<sym> = t322;
    *(bytes<0>*)<sym> = t323;

    // 0x141eacc8f: and r10d, ecx
    *(bytes<0>*)<sym> = t324;

    // 0x141eacc92: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = t325;
    *(uint8_t*)0x7fff001fee16 = t326;
    *(uint8_t*)0x7fff001fee15 = t327;
    *(uint8_t*)0x7fff001fee14 = t328;
    *(uint8_t*)0x7fff001fee13 = t329;
    *(uint8_t*)0x7fff001fee12 = t330;
    *(uint8_t*)0x7fff001fee11 = t331;
    *(uint64_t*)0x7fff001fee10 = v4445;

    // 0x141eacd68: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = 0xa9;
    *(uint8_t*)0x7fff001fee0e = 0x96;
    *(uint8_t*)0x7fff001fee0d = 0x2;
    *(uint8_t*)0x7fff001fee0c = 0xf;
    *(uint8_t*)0x7fff001fee0b = 0x8f;
    *(uint8_t*)0x7fff001fee0a = 0x3b;
    *(uint8_t*)0x7fff001fee09 = 0xfd;
    *(uint64_t*)0x7fff001fee08 = v4261;

    // 0x141eacd83: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4738;

    // 0x141eacdd3: cmp r9, rcx
    *(bytes<0>*)<sym> = t332;

    // 0x141eacdff: movzx ecx, dil
    *(bytes<0>*)<sym> = t333;
    *(bytes<0>*)<sym> = t334;

    // 0x141eace03: and r9d, ecx
    *(bytes<0>*)<sym> = t335;

    // 0x141eace09: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = t336;
    *(uint8_t*)0x7fff001fee06 = t337;
    *(uint8_t*)0x7fff001fee05 = t338;
    *(uint8_t*)0x7fff001fee04 = t339;
    *(uint8_t*)0x7fff001fee03 = t340;
    *(uint8_t*)0x7fff001fee02 = t341;
    *(uint8_t*)0x7fff001fee01 = t342;
    *(uint64_t*)0x7fff001fee00 = v4895;

    // 0x141eace1d: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = t343;
    *(uint8_t*)0x7fff001fede6 = t344;
    *(uint8_t*)0x7fff001fede5 = t345;
    *(uint8_t*)0x7fff001fede4 = t346;
    *(uint8_t*)0x7fff001fede3 = t347;
    *(uint8_t*)0x7fff001fede2 = t348;
    *(uint8_t*)0x7fff001fede1 = t349;
    *(uint64_t*)0x7fff001fede0 = v4519;

    // 0x141eace24: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = t350;
    *(uint8_t*)0x7fff001fedde = t351;
    *(uint8_t*)0x7fff001feddd = t352;
    *(uint8_t*)0x7fff001feddc = t353;
    *(uint8_t*)0x7fff001feddb = t354;
    *(uint8_t*)0x7fff001fedda = t355;
    *(uint8_t*)0x7fff001fedd9 = t356;
    *(uint64_t*)0x7fff001fedd8 = v4755;

    // 0x141eacf41: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5279;

    // 0x141eacf75: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v3496;

    // 0x141eacf7d: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0xfc;
    *(uint8_t*)0x7fff001fedae = 0x6b;
    *(uint8_t*)0x7fff001fedad = 0xc3;
    *(uint8_t*)0x7fff001fedac = 0x8a;
    *(uint8_t*)0x7fff001fedab = 0xa3;
    *(uint8_t*)0x7fff001fedaa = 0x39;
    *(uint8_t*)0x7fff001feda9 = 0x5d;
    *(uint64_t*)0x7fff001feda8 = v5361;

    // 0x141eacf8c: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = t357;
    *(uint8_t*)0x7fff001fedd6 = t358;
    *(uint8_t*)0x7fff001fedd5 = t359;
    *(uint8_t*)0x7fff001fedd4 = t360;
    *(uint8_t*)0x7fff001fedd3 = t361;
    *(uint8_t*)0x7fff001fedd2 = t362;
    *(uint8_t*)0x7fff001fedd1 = t363;
    *(uint64_t*)0x7fff001fedd0 = v5376;

    // 0x141eacf97: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x1;
    *(uint8_t*)0x7fff001fedfb = 0x40;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x3d;
    *(uint64_t*)0x7fff001fedf8 = v5389;

    // 0x141eacfa2: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = t364;
    *(uint8_t*)0x7fff001fedc6 = t365;
    *(uint8_t*)0x7fff001fedc5 = t366;
    *(uint8_t*)0x7fff001fedc4 = t367;
    *(uint8_t*)0x7fff001fedc3 = t368;
    *(uint8_t*)0x7fff001fedc2 = t369;
    *(uint8_t*)0x7fff001fedc1 = t370;
    *(uint64_t*)0x7fff001fedc0 = v5402;

    // 0x141eacfad: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = t371;
    *(uint8_t*)0x7fff001fedb6 = t372;
    *(uint8_t*)0x7fff001fedb5 = t373;
    *(uint8_t*)0x7fff001fedb4 = t374;
    *(uint8_t*)0x7fff001fedb3 = t375;
    *(uint8_t*)0x7fff001fedb2 = t376;
    *(uint8_t*)0x7fff001fedb1 = t377;
    *(uint64_t*)0x7fff001fedb0 = v5415;

    // 0x141eacfb8: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = t378;
    *(uint8_t*)0x7fff001feda6 = t379;
    *(uint8_t*)0x7fff001feda5 = t380;
    *(uint8_t*)0x7fff001feda4 = t381;
    *(uint8_t*)0x7fff001feda3 = t382;
    *(uint8_t*)0x7fff001feda2 = t383;
    *(uint8_t*)0x7fff001feda1 = t384;
    *(uint64_t*)0x7fff001feda0 = v5428;

    // 0x141eacfc6: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = 0x5d;
    *(uint8_t*)0x7fff001fedce = 0x86;
    *(uint8_t*)0x7fff001fedcd = 0x69;
    *(uint8_t*)0x7fff001fedcc = 0x23;
    *(uint8_t*)0x7fff001fedcb = 0xff;
    *(uint8_t*)0x7fff001fedca = 0xb;
    *(uint8_t*)0x7fff001fedc9 = 0x6a;
    *(uint64_t*)0x7fff001fedc8 = v5441;

    // 0x141eacfdf: mov qword ptr [r13 + rbx], r15
    *(uint8_t*)0x7fff001ff00f = 0xf;
    *(uint8_t*)0x7fff001ff00e = 0xf5;
    *(uint8_t*)0x7fff001ff00d = 0x48;
    *(uint8_t*)0x7fff001ff00c = 0x43;
    *(uint8_t*)0x7fff001ff00b = 0x89;
    *(uint8_t*)0x7fff001ff00a = 0x9;
    *(uint8_t*)0x7fff001ff009 = 0x9f;
    *(uint64_t*)0x7fff001ff008 = v5458;

    // 0x141ead026: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5471;

    // 0x141ead02d: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t385;
    *(uint8_t*)0x7fff001fee1e = t386;
    *(uint8_t*)0x7fff001fee1d = t387;
    *(uint8_t*)0x7fff001fee1c = t388;
    *(uint8_t*)0x7fff001fee1b = t389;
    *(uint8_t*)0x7fff001fee1a = t390;
    *(uint8_t*)0x7fff001fee19 = t391;
    *(uint64_t*)0x7fff001fee18 = v5581;

    // 0x141ead06a: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t392;
    *(uint8_t*)0x7fff001fee16 = t393;
    *(uint8_t*)0x7fff001fee15 = t394;
    *(uint8_t*)0x7fff001fee14 = t395;
    *(uint8_t*)0x7fff001fee13 = t396;
    *(uint8_t*)0x7fff001fee12 = t397;
    *(uint8_t*)0x7fff001fee11 = t398;
    *(uint64_t*)0x7fff001fee10 = v5641;

    // 0x141ead18a: mov qword ptr [rax], r15
    *(uint8_t*)0x7fff001fee47 = t399;
    *(uint8_t*)0x7fff001fee46 = t400;
    *(uint8_t*)0x7fff001fee45 = t401;
    *(uint8_t*)0x7fff001fee44 = t402;
    *(uint8_t*)0x7fff001fee43 = t403;
    *(uint8_t*)0x7fff001fee42 = t404;
    *(uint8_t*)0x7fff001fee41 = t405;
    *(uint64_t*)0x7fff001fee40 = v5992;

    // 0x141ead18d: mov qword ptr [rax + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t406;
    *(uint8_t*)0x7fff001fee4e = t407;
    *(uint8_t*)0x7fff001fee4d = t408;
    *(uint8_t*)0x7fff001fee4c = t409;
    *(uint8_t*)0x7fff001fee4b = t410;
    *(uint8_t*)0x7fff001fee4a = t411;
    *(uint8_t*)0x7fff001fee49 = t412;
    *(uint64_t*)0x7fff001fee48 = v5780;

    // 0x141ead191: mov qword ptr [rax + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t413;
    *(uint8_t*)0x7fff001fee76 = t414;
    *(uint8_t*)0x7fff001fee75 = t415;
    *(uint8_t*)0x7fff001fee74 = t416;
    *(uint8_t*)0x7fff001fee73 = t417;
    *(uint8_t*)0x7fff001fee72 = t418;
    *(uint8_t*)0x7fff001fee71 = t419;
    *(uint64_t*)0x7fff001fee70 = v5865;

    // 0x141ead195: mov qword ptr [rax + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = t420;
    *(uint8_t*)0x7fff001fef36 = t421;
    *(uint8_t*)0x7fff001fef35 = t422;
    *(uint8_t*)0x7fff001fef34 = t423;
    *(uint8_t*)0x7fff001fef33 = t424;
    *(uint8_t*)0x7fff001fef32 = t425;
    *(uint8_t*)0x7fff001fef31 = t426;
    *(uint64_t*)0x7fff001fef30 = v5945;

    // 0x141ead1aa: movzx eax, al
    *(bytes<0>*)<sym> = t427;
    *(bytes<0>*)<sym> = t428;

    // 0x141ead1be: mov qword ptr [r10 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t429;
    *(uint8_t*)0x7fff001fef46 = t430;
    *(uint8_t*)0x7fff001fef45 = t431;
    *(uint8_t*)0x7fff001fef44 = t432;
    *(uint8_t*)0x7fff001fef43 = t433;
    *(uint8_t*)0x7fff001fef42 = t434;
    *(uint8_t*)0x7fff001fef41 = t435;
    *(uint64_t*)0x7fff001fef40 = v6087;

    // 0x141ead20f: mov qword ptr [r10 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t436;
    *(uint8_t*)0x7fff001fef96 = t437;
    *(uint8_t*)0x7fff001fef95 = t438;
    *(uint8_t*)0x7fff001fef94 = t439;
    *(uint8_t*)0x7fff001fef93 = t440;
    *(uint8_t*)0x7fff001fef92 = t441;
    *(uint8_t*)0x7fff001fef91 = t442;
    *(uint64_t*)0x7fff001fef90 = v6169;

    // 0x141ead24e: mov qword ptr [r10 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t443;
    *(uint8_t*)0x7fff001fefb6 = t444;
    *(uint8_t*)0x7fff001fefb5 = t445;
    *(uint8_t*)0x7fff001fefb4 = t446;
    *(uint8_t*)0x7fff001fefb3 = t447;
    *(uint8_t*)0x7fff001fefb2 = t448;
    *(uint8_t*)0x7fff001fefb1 = t449;
    *(uint64_t*)0x7fff001fefb0 = v6231;

    // 0x141ead27d: mov qword ptr [r10 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x13;
    *(uint8_t*)0x7fff001fefde = 0x7;
    *(uint8_t*)0x7fff001fefdd = 0x5c;
    *(uint8_t*)0x7fff001fefdc = 0x62;
    *(uint8_t*)0x7fff001fefdb = 0xa6;
    *(uint8_t*)0x7fff001fefda = 0x79;
    *(uint8_t*)0x7fff001fefd9 = 0x53;
    *(uint64_t*)0x7fff001fefd8 = v6276;

    // 0x1403bba52: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xba;
    *(uint64_t*)0x7fff001fee38 = 0x1403bba57;

    // 0x1403bba5f: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xba;
    *(uint64_t*)0x7fff001feff8 = 0x1403bba63;

    // 0xff5484389099fd7: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t450;
    *(uint8_t*)0xff5484389099fd7 = t450;

    // 0xff5484389099fd9: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t451;
    *(uint8_t*)0xff5484389099fd7 = t451;

    // 0xff5484389099fdb: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t452;
    *(uint8_t*)0xff5484389099fd7 = t452;

    // 0xff5484389099fdd: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t453;
    *(uint8_t*)0xff5484389099fd7 = t453;

    // 0xff5484389099fdf: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t454;
    *(uint8_t*)0xff5484389099fd7 = t454;

    // 0xff5484389099fe1: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t455;
    *(uint8_t*)0xff5484389099fd7 = t455;

    // 0xff5484389099fe3: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t456;
    *(uint8_t*)0xff5484389099fd7 = t456;

    // 0xff5484389099fe5: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t457;
    *(uint8_t*)0xff5484389099fd7 = t457;

    // 0xff5484389099fe7: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t458;
    *(uint8_t*)0xff5484389099fd7 = t458;

    // 0xff5484389099fe9: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t459;
    *(uint8_t*)0xff5484389099fd7 = t459;

    // 0xff5484389099feb: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t460;
    *(uint8_t*)0xff5484389099fd7 = t460;

    // 0xff5484389099fed: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t461;
    *(uint8_t*)0xff5484389099fd7 = t461;

    // 0xff5484389099fef: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t462;
    *(uint8_t*)0xff5484389099fd7 = t462;

    // 0xff5484389099ff1: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t463;
    *(uint8_t*)0xff5484389099fd7 = t463;

    // 0xff5484389099ff3: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t464;
    *(uint8_t*)0xff5484389099fd7 = t464;

    // 0xff5484389099ff5: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t465;
    *(uint8_t*)0xff5484389099fd7 = t465;

    // 0xff5484389099ff7: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t466;
    *(uint8_t*)0xff5484389099fd7 = t466;

    // 0xff5484389099ff9: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t467;
    *(uint8_t*)0xff5484389099fd7 = t467;

    // 0xff5484389099ffb: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t468;
    *(uint8_t*)0xff5484389099fd7 = t468;

    // 0xff5484389099ffd: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t469;
    *(uint8_t*)0xff5484389099fd7 = t469;

    // 0xff5484389099fff: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t470;
    *(uint8_t*)0xff5484389099fd7 = t470;

    // 0xff548438909a001: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t471;
    *(uint8_t*)0xff5484389099fd7 = t471;

    // 0xff548438909a003: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t472;
    *(uint8_t*)0xff5484389099fd7 = t472;

    // 0xff548438909a005: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t473;
    *(uint8_t*)0xff5484389099fd7 = t473;

    // 0xff548438909a007: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t474;
    *(uint8_t*)0xff5484389099fd7 = t474;

    // 0xff548438909a009: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t475;
    *(uint8_t*)0xff5484389099fd7 = t475;

    // 0xff548438909a00b: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t476;
    *(uint8_t*)0xff5484389099fd7 = t476;

    // 0xff548438909a00d: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t477;
    *(uint8_t*)0xff5484389099fd7 = t477;

    // 0xff548438909a00f: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t478;
    *(uint8_t*)0xff5484389099fd7 = t478;

    // 0xff548438909a011: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t479;
    *(uint8_t*)0xff5484389099fd7 = t479;

    // 0xff548438909a013: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t480;
    *(uint8_t*)0xff5484389099fd7 = t480;

    // 0xff548438909a015: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t481;
    *(uint8_t*)0xff5484389099fd7 = t481;

    // 0xff548438909a017: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t482;
    *(uint8_t*)0xff5484389099fd7 = t482;

    // 0xff548438909a019: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t483;
    *(uint8_t*)0xff5484389099fd7 = t483;

    // 0xff548438909a01b: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t484;
    *(uint8_t*)0xff5484389099fd7 = t484;

    // 0xff548438909a01d: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t485;
    *(uint8_t*)0xff5484389099fd7 = t485;

    // 0xff548438909a01f: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t486;
    *(uint8_t*)0xff5484389099fd7 = t486;

    // 0xff548438909a021: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t487;
    *(uint8_t*)0xff5484389099fd7 = t487;

    // 0xff548438909a023: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t488;
    *(uint8_t*)0xff5484389099fd7 = t488;

    // 0xff548438909a025: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t489;
    *(uint8_t*)0xff5484389099fd7 = t489;

    // 0xff548438909a027: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t490;
    *(uint8_t*)0xff5484389099fd7 = t490;

    // 0xff548438909a029: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t491;
    *(uint8_t*)0xff5484389099fd7 = t491;

    // 0xff548438909a02b: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t492;
    *(uint8_t*)0xff5484389099fd7 = t492;
```
