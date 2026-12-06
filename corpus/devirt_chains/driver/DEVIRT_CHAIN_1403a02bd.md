# Devirtualized pseudocode — chain driver_1403a02bd

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403a02bd` |
| seed | `0xe0ab5125642516db` |
| insns_emulated | `3249` |
| expected_insns | `758` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc7ac146427048ab3` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 794 |
| raw mem_writes | 5780 |
| stmts after lifting | 1912 |
| constant-only writes before fold | 886 |
| constant-only writes after fold  | 886 |
| byte-stores coalesced | 101 |
| stmts killed by DCE | 447 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.61 |

## Final register state (meta.final_regs)

```
   rax = 0xc7ac146427047829
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001feed8
   rip = 0xc7ac146427048ab5
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3062)
    t2 = zext<?>(v3723)
    t3 = zext<?>(v3732)
    t4 = zext<?>(v3745)
    t5 = zext<?>(v3754)
    t6 = zext<?>(v3763)
    t7 = zext<?>(v3776)
    t8 = (v4023 ^ v4021)
    t9 = (v4025 * v4021)
   t10 = (v4036 >> 0x3c)
   t11 = (v4045 >> 0x20)
   t12 = (v4047 >> (zext<64>(extract<7:0>(v4038)) & 0x3f))
   t13 = (v4054 ^ v4032)
   t14 = (v4074 * v4021)
   t15 = (v4087 ^ v4085)
   t16 = (v4089 * v4085)
   t17 = (v4100 >> 0x3c)
   t18 = (v4109 >> 0x20)
   t19 = (v4111 >> (zext<64>(extract<7:0>(v4102)) & 0x3f))
   t20 = (v4118 ^ v4096)
   t21 = (v4125 * v4085)
   t22 = (v4081 ^ v4132)
   t23 = (v4145 ^ v4143)
   t24 = (v4147 * v4143)
   t25 = (v4158 >> 0x3c)
   t26 = (v4167 >> 0x20)
   t27 = (v4169 >> (zext<64>(extract<7:0>(v4160)) & 0x3f))
   t28 = (v4183 + v4136)
   t29 = (v4176 ^ v4154)
   t30 = (v4193 * v4143)
   t31 = (v4200 ^ v4132)
   t32 = (v4213 ^ v4211)
   t33 = (v4215 * v4211)
   t34 = (v4226 >> 0x3c)
   t35 = (v4235 >> 0x20)
   t36 = (v4237 >> (zext<64>(extract<7:0>(v4228)) & 0x3f))
   t37 = (v4251 ^ v4204)
   t38 = (v4244 ^ v4222)
   t39 = (v4273 * v4211)
   t40 = (v4280 ^ v4132)
   t41 = (v4291 ^ v4284)
   t42 = (v4293 | v4260)
   t43 = concat(0x0, ((v4323 == 1) ? 0x1 : 0x0))
   t44 = (v4329 ^ v4327)
   t45 = (v4331 * v4327)
   t46 = (v4342 >> 0x3c)
   t47 = (v4351 >> 0x20)
   t48 = (v4353 >> (zext<64>(extract<7:0>(v4344)) & 0x3f))
   t49 = (v4360 ^ v4338)
   t50 = (v4367 * v4327)
   t51 = (v4374 ^ v4132)
   t52 = (v4385 ^ v4378)
   t53 = concat(0x0, ((v4392 == 1) ? 0x1 : 0x0))
   t54 = zext<?>(v4409)
   t55 = (v4432 ^ v4430)
   t56 = (v4434 * v4430)
   t57 = (v4445 >> 0x3c)
   t58 = (v4454 >> 0x20)
   t59 = (v4456 >> (zext<64>(extract<7:0>(v4447)) & 0x3f))
   t60 = (v4463 ^ v4441)
   t61 = (v4479 ^ v4477)
   t62 = (v4481 * v4477)
   t63 = (v4492 >> 0x3c)
   t64 = (v4501 >> 0x20)
   t65 = (v4503 >> (zext<64>(extract<7:0>(v4494)) & 0x3f))
   t66 = (v4470 * v4430)
   t67 = (v4510 ^ v4488)
   t68 = (v4521 * v4477)
   t69 = (v4517 ^ v4528)
   t70 = (v4541 ^ v4539)
   t71 = (v4543 * v4539)
   t72 = (v4554 >> 0x3c)
   t73 = (v4563 >> 0x20)
   t74 = (v4565 >> (zext<64>(extract<7:0>(v4556)) & 0x3f))
   t75 = (v4579 ^ v4532)
   t76 = (v4572 ^ v4550)
   t77 = (v4601 * v4539)
   t78 = (v4608 ^ v4528)
   t79 = (v4619 ^ v4612)
   t80 = (v4643 ^ v4641)
   t81 = (v4645 * v4641)
   t82 = (v4656 >> 0x3c)
   t83 = (v4665 >> 0x20)
   t84 = (v4667 >> (zext<64>(extract<7:0>(v4658)) & 0x3f))
   t85 = (v4674 ^ v4652)
   t86 = (v4681 * v4641)
   t87 = (v4688 ^ v4528)
   t88 = (v4699 ^ v4692)
   t89 = (v4185 * v4417)
   t90 = (v4732 - v4708)
   t91 = (v4746 | v4588)
   t92 = (v4748 | v4701)
   t93 = concat(0x0, ((v4760 == 1) ? 0x1 : 0x0))
   t94 = zext<?>(v4766)
   t95 = (v4789 ^ v4787)
   t96 = (v4791 * v4787)
   t97 = (v4802 >> 0x3c)
   t98 = (v4811 >> 0x20)
   t99 = (v4813 >> (zext<64>(extract<7:0>(v4804)) & 0x3f))
  t100 = (v4820 ^ v4798)
  t101 = (v4827 * v4787)
  t102 = (v4834 ^ v4528)
  t103 = (v4742 + v4708)
  t104 = (v4853 - v4845)
  t105 = (v4863 + v4855)
  t106 = (v4865 * v4774)
  t107 = (v4877 - v4845)
  t108 = (v4879 - v4873)
  t109 = (v4897 ^ v4895)
  t110 = (v4899 * v4895)
  t111 = (v4910 >> 0x3c)
  t112 = (v4919 >> 0x20)
  t113 = (v4921 >> (zext<64>(extract<7:0>(v4912)) & 0x3f))
  t114 = (v4937 ^ v4935)
  t115 = (v4939 * v4935)
  t116 = (v4950 >> 0x3c)
  t117 = (v4959 >> 0x20)
  t118 = (v4961 >> (zext<64>(extract<7:0>(v4952)) & 0x3f))
  t119 = (v4928 ^ v4906)
  t120 = (v4975 * v4895)
  t121 = (v4968 ^ v4946)
  t122 = (v4986 * v4935)
  t123 = (v4993 ^ v4982)
  t124 = (v5004 ^ v4997)
  t125 = (v5015 ^ v5013)
  t126 = (v5017 * v5013)
  t127 = (v5028 >> 0x3c)
  t128 = (v5037 >> 0x20)
  t129 = (v5039 >> (zext<64>(extract<7:0>(v5030)) & 0x3f))
  t130 = (v5046 ^ v5024)
  t131 = (v5053 * v5013)
  t132 = (v5060 ^ v4982)
  t133 = (v5071 ^ v5064)
  t134 = (v5082 ^ v5080)
  t135 = (v5084 * v5080)
  t136 = (v5095 >> 0x3c)
  t137 = (v5104 >> 0x20)
  t138 = (v5106 >> (zext<64>(extract<7:0>(v5097)) & 0x3f))
  t139 = (v5073 | v5006)
  t140 = (v5113 ^ v5091)
  t141 = (v5127 * v5080)
  t142 = (v5134 ^ v4982)
  t143 = (v5145 ^ v5138)
  t144 = (v5147 | v5120)
  t145 = concat(0x0, ((v5196 == 1) ? 0x1 : 0x0))
  t146 = (v2829 ^ v5202)
  t147 = (v5204 * v5202)
  t148 = (v5215 >> 0x3c)
  t149 = (v5224 >> 0x20)
  t150 = (v5226 >> (zext<64>(extract<7:0>(v5217)) & 0x3f))
  t151 = zext<?>(v5240)
  t152 = (v5233 ^ v5211)
  t153 = (v5248 * v5202)
  t154 = (v5255 ^ v4982)
  t155 = (v5266 - v4845)
  t156 = (v5268 - v4873)
  t157 = (v5276 - v5167)
  t158 = (v5292 + v5284)
  t159 = (v4845 + v2790)
  t160 = (v5302 + v4873)
  t161 = (v5310 + v5167)
  t162 = (v5326 + v5318)
  t163 = (v5294 * v5241)
  t164 = (v5328 + v5347)
  t165 = (v4701 | v4621)
  t166 = -(v5379)
  t167 = (v5391 | v5171)
  t168 = (v5372 | v4581)
  t169 = concat(extract<63:8>(v5393), ((v5418 == 0) ? 0x1 : 0x0))
  t170 = (v5422 | v4253)
  t171 = concat(0x0, ((v5418 == 0) ? 0x1 : 0x0))
  t172 = (v5424 | v4293)
  t173 = concat(0x0, ((v5454 == 0) ? 0x1 : 0x0))
  t174 = zext<?>(v5460)
  t175 = zext<?>(v5469)
  t176 = zext<?>(v5472)
  t177 = (v5473 | v5400)
  t178 = (v5480 * v5383)
  t179 = (v5487 + v5379)
  t180 = (v5532 - v5530)
  t181 = (v5534 - v5523)
  t182 = (v5550 + v5542)
  t183 = (v5560 * v5562)
  t184 = (v5523 + v5564)
  t185 = (v5570 - v5577)
  t186 = (v5587 + v5579)
  t187 = (v5564 + v5597)
  t188 = (v5552 - v5601)
  t189 = (v5609 * v5617)
  t190 = (v5625 - v5577)
  t191 = (v5632 - v5597)
  t192 = (v5640 - v5619)
  t193 = (v5656 + v5648)
  t194 = (v5668 - v5577)
  t195 = (v5672 - v5597)
  t196 = (v5680 - v5619)
  t197 = (v5692 - v5688)
  t198 = (v5708 + v5700)
  t199 = (v5718 + v5601)
  t200 = (v5726 + v5619)
  t201 = (v5734 + v5688)
  t202 = (v5750 + v5742)
  t203 = (v5710 * v5241)
  t204 = (v5752 + v5760)
  t205 = (v5792 - v5785)
  t206 = (v5802 + v5794)
  t207 = (v5812 * v5562)
  t208 = (v5785 + v5816)
  t209 = (v5822 - v5829)
  t210 = (v5845 + v5837)
  t211 = (v5804 - v5816)
  t212 = (v5855 - v5865)
  t213 = (v5869 * v5617)
  t214 = (v5883 - v5829)
  t215 = (v5890 - v5865)
  t216 = (v5898 - v5877)
  t217 = (v5914 + v5906)
  t218 = (v5865 + v5829)
  t219 = (v5924 + v5877)
  t220 = (v5940 + v5932)
  t221 = (v5916 * v5950)
  t222 = (v5942 + v5952)
  t223 = (v5997 * v5814)
  t224 = (v6005 - v5999)
  t225 = (v6021 - v5999)
  t226 = (v5999 + v6015)
  t227 = (v6023 - v6015)
  t228 = (v5989 - v6031)
  t229 = (v6055 * v5617)
  t230 = (v6039 - v6057)
  t231 = (v6047 - v6057)
  t232 = (v6031 + v6079)
  t233 = (v6081 + v6057)
  t234 = (v6071 - v6097)
  t235 = (v6089 + v6097)
  t236 = (v6101 * v6117)
  t237 = (v6109 + v6119)
  t238 = (v6151 - v6144)
  t239 = (v6161 + v6153)
  t240 = (v6191 | v5950)
  t241 = (v6200 * v6163)
  t242 = (v6213 + v6207)
  t243 = (v6240 * v6242)
  t244 = (v6244 * v6117)
  t245 = (v6248 + v6242)
  t246 = (v6271 - v5977)
  t247 = (v6273 + v6281)
  t248 = (v6291 * v6293)
  t249 = (v6299 - v6295)
  t250 = (v6283 - v6295)
  t251 = (v6315 - v6311)
  t252 = (v6323 * v6189)
  t253 = (v6335 - v6295)
  t254 = (v6337 - v6311)
  t255 = (v6345 - v6331)
  t256 = (v6353 * v6198)
  t257 = (v6295 + v6079)
  t258 = (v6365 + v6311)
  t259 = (v6373 + v6331)
  t260 = (v6381 + v6361)
  t261 = (v5259 - v4838)
  t262 = (v6416 + v6408)
  t263 = (v4838 + v2790)
  t264 = (v6434 + v6426)
  t265 = (v6418 * v6117)
  t266 = (v6436 + v6444)
  t267 = (v6467 * v6293)
  t268 = (v6473 * v6293)
  t269 = (v6479 + v6475)
  t270 = (v6475 - v6489)
  t271 = (v6501 + v6493)
  t272 = (v6503 * v6189)
  t273 = (v6493 - v6511)
  t274 = (v6523 + v6515)
  t275 = (v6515 - v6533)
  t276 = (v6545 + v6537)
  t277 = (v6547 * v6117)
  t278 = (v6469 + v2893)
  t279 = (v6559 + v6489)
  t280 = (v6567 + v6511)
  t281 = (v6575 + v6533)
  t282 = (v6583 + v6555)
  t283 = (v6599 + v6591)
  t284 = (v6601 + v5351)
  t285 = (v6852 * v6850)
  t286 = (v6858 >> 0x20)
  t287 = (v6867 >> 0x3c)
  t288 = (v6860 >> (zext<64>(extract<7:0>(v6869)) & 0x3f))
  t289 = (v6876 ^ v6854)
  t290 = (v6883 * v6850)
  t291 = (v6890 ^ v6844)
  t292 = (v6901 * v6894)
  t293 = (v6907 ^ v6903)
  t294 = (v6909 * v6842)
  t295 = (v6920 * v6894)
  t296 = -(v6922)
  t297 = (v6938 * v6894)
  t298 = -(v6940)
  t299 = (v6956 * v6894)
  t300 = (v6962 ^ v6844)
  t301 = (v6964 ^ v6958)
  t302 = (v6846 * v6894)
  t303 = (v6998 - v6994)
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
  t388 = extract<63:56>(v2803)
  t389 = extract<55:48>(v2803)
  t390 = extract<47:40>(v2803)
  t391 = extract<39:32>(v2803)
  t392 = extract<31:24>(v2803)
  t393 = extract<23:16>(v2803)
  t394 = extract<15:8>(v2803)
  t395 = extract<63:56>(v2816)
  t396 = extract<55:48>(v2816)
  t397 = extract<47:40>(v2816)
  t398 = extract<39:32>(v2816)
  t399 = extract<31:24>(v2816)
  t400 = extract<23:16>(v2816)
  t401 = extract<15:8>(v2816)
  t402 = extract<63:56>(v2982)
  t403 = extract<55:48>(v2982)
  t404 = extract<47:40>(v2982)
  t405 = extract<39:32>(v2982)
  t406 = extract<31:24>(v2982)
  t407 = extract<23:16>(v2982)
  t408 = extract<15:8>(v2982)
  t409 = extract<63:56>(v3049)
  t410 = extract<55:48>(v3049)
  t411 = extract<47:40>(v3049)
  t412 = extract<39:32>(v3049)
  t413 = extract<31:24>(v3049)
  t414 = extract<23:16>(v3049)
  t415 = extract<15:8>(v3049)
  t416 = extract<31:0>(v2403)
  t417 = extract<63:56>(v3067)
  t418 = extract<55:48>(v3067)
  t419 = extract<47:40>(v3067)
  t420 = extract<39:32>(v3067)
  t421 = extract<31:24>(v3067)
  t422 = extract<23:16>(v3067)
  t423 = extract<15:8>(v3067)
  t424 = extract<63:56>(v3047)
  t425 = extract<55:48>(v3047)
  t426 = extract<47:40>(v3047)
  t427 = extract<39:32>(v3047)
  t428 = extract<31:24>(v3047)
  t429 = extract<23:16>(v3047)
  t430 = extract<15:8>(v3047)
  t431 = extract<63:56>(v3065)
  t432 = extract<55:48>(v3065)
  t433 = extract<47:40>(v3065)
  t434 = extract<39:32>(v3065)
  t435 = extract<31:24>(v3065)
  t436 = extract<23:16>(v3065)
  t437 = extract<15:8>(v3065)
  t438 = (0x68eadd81 - extract<31:0>(v3065))
  t439 = (v3723 + 0x9cf9e5c3)
  t440 = (v3062 - extract<31:0>(v3065))
  t441 = (v3745 - v3732)
  t442 = (v3732 + extract<31:0>(v3065))
  t443 = (v3754 + v3763)
  t444 = extract<31:24>(v3776)
  t445 = extract<23:16>(v3776)
  t446 = extract<15:8>(v3776)
  t447 = extract<7:0>(v3776)
  t448 = extract<63:56>(v4253)
  t449 = extract<55:48>(v4253)
  t450 = extract<47:40>(v4253)
  t451 = extract<39:32>(v4253)
  t452 = extract<31:24>(v4253)
  t453 = extract<23:16>(v4253)
  t454 = extract<15:8>(v4253)
  t455 = extract<63:56>(v4293)
  t456 = extract<55:48>(v4293)
  t457 = extract<47:40>(v4293)
  t458 = extract<39:32>(v4293)
  t459 = extract<31:24>(v4293)
  t460 = extract<23:16>(v4293)
  t461 = extract<15:8>(v4293)
  t462 = extract<63:56>(v4387)
  t463 = extract<55:48>(v4387)
  t464 = extract<47:40>(v4387)
  t465 = extract<39:32>(v4387)
  t466 = extract<31:24>(v4387)
  t467 = extract<23:16>(v4387)
  t468 = extract<15:8>(v4387)
  t469 = (extract<31:0>(v4407) & extract<31:0>(v4325))
  t470 = extract<63:56>(v4410)
  t471 = extract<55:48>(v4410)
  t472 = extract<47:40>(v4410)
  t473 = extract<39:32>(v4410)
  t474 = extract<31:24>(v4409)
  t475 = extract<23:16>(v4409)
  t476 = extract<15:8>(v4409)
  t477 = extract<63:56>(v4581)
  t478 = extract<55:48>(v4581)
  t479 = extract<47:40>(v4581)
  t480 = extract<39:32>(v4581)
  t481 = extract<31:24>(v4581)
  t482 = extract<23:16>(v4581)
  t483 = extract<15:8>(v4581)
  t484 = extract<63:56>(v4621)
  t485 = extract<55:48>(v4621)
  t486 = extract<47:40>(v4621)
  t487 = extract<39:32>(v4621)
  t488 = extract<31:24>(v4621)
  t489 = extract<23:16>(v4621)
  t490 = extract<15:8>(v4621)
  t491 = (extract<31:0>(v4764) & 0x1)
  t492 = extract<63:56>(v4767)
  t493 = extract<55:48>(v4767)
  t494 = extract<47:40>(v4767)
  t495 = extract<39:32>(v4767)
  t496 = extract<31:24>(v4766)
  t497 = extract<23:16>(v4766)
  t498 = extract<15:8>(v4766)
  t499 = (extract<31:0>(v5200) & 0x1)
  t500 = extract<63:56>(v5241)
  t501 = extract<55:48>(v5241)
  t502 = extract<47:40>(v5241)
  t503 = extract<39:32>(v5241)
  t504 = extract<31:24>(v5240)
  t505 = extract<23:16>(v5240)
  t506 = extract<15:8>(v5240)
  t507 = extract<63:56>(v5351)
  t508 = extract<55:48>(v5351)
  t509 = extract<47:40>(v5351)
  t510 = extract<39:32>(v5351)
  t511 = extract<31:24>(v5351)
  t512 = extract<23:16>(v5351)
  t513 = extract<15:8>(v5351)
  t514 = extract<63:56>(v5393)
  t515 = extract<55:48>(v5393)
  t516 = extract<47:40>(v5393)
  t517 = extract<39:32>(v5393)
  t518 = extract<31:24>(v5393)
  t519 = extract<23:16>(v5393)
  t520 = extract<15:8>(v5393)
  t521 = (extract<31:0>(v5456) | 0x1)
  t522 = ((v5418 == 0) ? 0x1 : 0x0)
  t523 = zext<?>(v5468)
  t524 = (v5469 & v5460)
  t525 = extract<63:56>(v5359)
  t526 = extract<55:48>(v5359)
  t527 = extract<47:40>(v5359)
  t528 = extract<39:32>(v5359)
  t529 = extract<31:24>(v5359)
  t530 = extract<23:16>(v5359)
  t531 = extract<15:8>(v5359)
  t532 = extract<63:56>(v5491)
  t533 = extract<55:48>(v5491)
  t534 = extract<47:40>(v5491)
  t535 = extract<39:32>(v5491)
  t536 = extract<31:24>(v5491)
  t537 = extract<23:16>(v5491)
  t538 = extract<15:8>(v5491)
  t539 = extract<63:56>(v5764)
  t540 = extract<55:48>(v5764)
  t541 = extract<47:40>(v5764)
  t542 = extract<39:32>(v5764)
  t543 = extract<31:24>(v5764)
  t544 = extract<23:16>(v5764)
  t545 = extract<15:8>(v5764)
  t546 = extract<63:56>(v5956)
  t547 = extract<55:48>(v5956)
  t548 = extract<47:40>(v5956)
  t549 = extract<39:32>(v5956)
  t550 = extract<31:24>(v5956)
  t551 = extract<23:16>(v5956)
  t552 = extract<15:8>(v5956)
  t553 = extract<63:56>(v6123)
  t554 = extract<55:48>(v6123)
  t555 = extract<47:40>(v6123)
  t556 = extract<39:32>(v6123)
  t557 = extract<31:24>(v6123)
  t558 = extract<23:16>(v6123)
  t559 = extract<15:8>(v6123)
  t560 = extract<63:56>(v6221)
  t561 = extract<55:48>(v6221)
  t562 = extract<47:40>(v6221)
  t563 = extract<39:32>(v6221)
  t564 = extract<31:24>(v6221)
  t565 = extract<23:16>(v6221)
  t566 = extract<15:8>(v6221)
  t567 = extract<63:56>(v6252)
  t568 = extract<55:48>(v6252)
  t569 = extract<47:40>(v6252)
  t570 = extract<39:32>(v6252)
  t571 = extract<31:24>(v6252)
  t572 = extract<23:16>(v6252)
  t573 = extract<15:8>(v6252)
  t574 = extract<63:56>(v6389)
  t575 = extract<55:48>(v6389)
  t576 = extract<47:40>(v6389)
  t577 = extract<39:32>(v6389)
  t578 = extract<31:24>(v6389)
  t579 = extract<23:16>(v6389)
  t580 = extract<15:8>(v6389)
  t581 = extract<63:56>(v6448)
  t582 = extract<55:48>(v6448)
  t583 = extract<47:40>(v6448)
  t584 = extract<39:32>(v6448)
  t585 = extract<31:24>(v6448)
  t586 = extract<23:16>(v6448)
  t587 = extract<15:8>(v6448)
  t588 = extract<63:56>(v6679)
  t589 = extract<55:48>(v6679)
  t590 = extract<47:40>(v6679)
  t591 = extract<39:32>(v6679)
  t592 = extract<31:24>(v6679)
  t593 = extract<23:16>(v6679)
  t594 = extract<15:8>(v6679)
  t595 = extract<63:56>(v6655)
  t596 = extract<55:48>(v6655)
  t597 = extract<47:40>(v6655)
  t598 = extract<39:32>(v6655)
  t599 = extract<31:24>(v6655)
  t600 = extract<23:16>(v6655)
  t601 = extract<15:8>(v6655)
  t602 = extract<63:56>(v6677)
  t603 = extract<55:48>(v6677)
  t604 = extract<47:40>(v6677)
  t605 = extract<39:32>(v6677)
  t606 = extract<31:24>(v6677)
  t607 = extract<23:16>(v6677)
  t608 = extract<15:8>(v6677)
  t609 = extract<63:56>(v6663)
  t610 = extract<55:48>(v6663)
  t611 = extract<47:40>(v6663)
  t612 = extract<39:32>(v6663)
  t613 = extract<31:24>(v6663)
  t614 = extract<23:16>(v6663)
  t615 = extract<15:8>(v6663)
  t616 = extract<63:56>(v6695)
  t617 = extract<55:48>(v6695)
  t618 = extract<47:40>(v6695)
  t619 = extract<39:32>(v6695)
  t620 = extract<31:24>(v6695)
  t621 = extract<23:16>(v6695)
  t622 = extract<15:8>(v6695)
  t623 = extract<63:56>(v6685)
  t624 = extract<55:48>(v6685)
  t625 = extract<47:40>(v6685)
  t626 = extract<39:32>(v6685)
  t627 = extract<31:24>(v6685)
  t628 = extract<23:16>(v6685)
  t629 = extract<15:8>(v6685)
  t630 = extract<63:56>(v6693)
  t631 = extract<55:48>(v6693)
  t632 = extract<47:40>(v6693)
  t633 = extract<39:32>(v6693)
  t634 = extract<31:24>(v6693)
  t635 = extract<23:16>(v6693)
  t636 = extract<15:8>(v6693)
  t637 = extract<63:56>(v6699)
  t638 = extract<55:48>(v6699)
  t639 = extract<47:40>(v6699)
  t640 = extract<39:32>(v6699)
  t641 = extract<31:24>(v6699)
  t642 = extract<23:16>(v6699)
  t643 = extract<15:8>(v6699)
  t644 = extract<7:0>(v7000)
  t645 = (0x2 * extract<7:0>(v7000))
  t646 = (0x3 * extract<7:0>(v7000))
  t647 = (0x4 * extract<7:0>(v7000))
  t648 = (0x5 * extract<7:0>(v7000))
  t649 = (0x6 * extract<7:0>(v7000))
  t650 = (0x7 * extract<7:0>(v7000))
  t651 = (0x8 * extract<7:0>(v7000))
  t652 = (0x9 * extract<7:0>(v7000))
  t653 = (0xa * extract<7:0>(v7000))
  t654 = (0xb * extract<7:0>(v7000))
  t655 = (0xc * extract<7:0>(v7000))
  t656 = (0xd * extract<7:0>(v7000))
  t657 = (0xe * extract<7:0>(v7000))
  t658 = (0xf * extract<7:0>(v7000))
  t659 = (0x10 * extract<7:0>(v7000))
  t660 = (0x11 * extract<7:0>(v7000))
  t661 = (0x12 * extract<7:0>(v7000))
  t662 = (0x13 * extract<7:0>(v7000))
  t663 = (0x14 * extract<7:0>(v7000))
  t664 = (0x15 * extract<7:0>(v7000))
  t665 = (0x16 * extract<7:0>(v7000))
  t666 = (0x17 * extract<7:0>(v7000))
  t667 = (0x18 * extract<7:0>(v7000))
  t668 = (0x19 * extract<7:0>(v7000))
  t669 = (0x1a * extract<7:0>(v7000))
  t670 = (0x1b * extract<7:0>(v7000))
  t671 = (0x1c * extract<7:0>(v7000))
  t672 = (0x1d * extract<7:0>(v7000))
  t673 = (0x1e * extract<7:0>(v7000))
  t674 = (0x1f * extract<7:0>(v7000))
  t675 = (0x20 * extract<7:0>(v7000))
  t676 = (0x21 * extract<7:0>(v7000))
  t677 = (0x22 * extract<7:0>(v7000))
  t678 = (0x23 * extract<7:0>(v7000))
  t679 = (0x24 * extract<7:0>(v7000))
  t680 = (0x25 * extract<7:0>(v7000))
  t681 = (0x26 * extract<7:0>(v7000))
  t682 = (0x27 * extract<7:0>(v7000))
  t683 = (0x28 * extract<7:0>(v7000))
  t684 = (0x29 * extract<7:0>(v7000))
  t685 = (0x2a * extract<7:0>(v7000))
  t686 = (0x2b * extract<7:0>(v7000))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141e6ba87: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14202842e: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x142028437: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x142028444: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x142028451: mov r13, qword ptr [r12 + 0x88]
    r13 = v2058;

    // 0x142028459: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x142028461: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x1420284a1: mov r14, qword ptr [r12 + 0xc0]
    r14 = v2390;

    // 0x1420284c6: imul rdi, rsi
    rdi = v2914;

    // 0x1420284de: mov rbp, r9
    rbp = v2943;

    // 0x142028501: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x14202851c: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x14202852c: imul r9, rbp
    r9 = v2974;

    // 0x142028533: mov rdi, qword ptr [r12 + 0x100]
    rdi = v2055;

    // 0x14202853b: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x14202854b: mov ecx, dword ptr [r12 + 0x150]
    rcx = t1;

    // 0x142028553: mov rbx, qword ptr [r12 + 0x158]
    rbx = v2059;

    // 0x14202855b: mov r8, qword ptr [r12 + 0x170]
    r8 = v2049;

    // 0x1420285a8: imul r10, rsi
    r10 = v3123;

    // 0x1420285d2: imul r11, rbp
    r11 = v3162;

    // 0x142028611: imul r9, rsi
    r9 = v3239;

    // 0x14202863b: imul r10, rbp
    r10 = v3278;

    // 0x14202865f: mov r10, r8
    r10 = v3316;

    // 0x142028677: mov r9, r8
    r9 = v3355;

    // 0x1420286a7: mov rdi, r9
    rdi = v3363;

    // 0x1420286aa: imul rdi, rsi
    rdi = v3414;

    // 0x1420286ae: mov r9, r8
    r9 = v3395;

    // 0x1420286b4: imul r9, rbp
    r9 = v3422;

    // 0x14202870b: imul r10, rsi
    r10 = v3512;

    // 0x142028735: imul r11, rbp
    r11 = v3551;

    // 0x142028774: imul r9, rsi
    r9 = v3628;

    // 0x14202879e: imul r10, rbp
    r10 = v3667;

    // 0x1420287b3: sub edi, ebx
    rdi = t2;

    // 0x1420287b5: add edi, 0x9cf9e5c3
    rdi = t3;

    // 0x1420287bb: imul edi, esi
    rdi = t3;

    // 0x1420287be: sub ecx, ebx
    rcx = t4;

    // 0x1420287c0: sub ecx, edi
    rcx = t5;

    // 0x1420287c2: add edi, ebx
    rdi = t6;

    // 0x1420287c4: imul ecx, ebp
    rcx = t5;

    // 0x1420287c7: add ecx, edi
    rcx = t7;

    // 0x142028800: imul rdi, rsi
    rdi = v3822;

    // 0x14202882a: imul r9, rbp
    r9 = v3861;

    // 0x14202885f: imul rdi, rsi
    rdi = v3936;

    // 0x142028896: imul r9, rbp
    r9 = v3975;

    // 0x1420288a7: mov r9, r13
    r9 = v2829;

    // 0x1420288aa: xor r9, rax
    r9 = t8;

    // 0x1420288ad: imul r9, rax
    r9 = t9;

    // 0x1420288b1: mov rcx, r9
    rcx = v4032;

    // 0x1420288b4: shr rcx, 0x3c
    rcx = t10;

    // 0x1420288b8: mov rdi, r9
    rdi = v4032;

    // 0x1420288bb: shr rdi, 0x20
    rdi = t11;

    // 0x1420288bf: shr rdi, cl
    rdi = t12;

    // 0x1420288d0: xor rdi, r9
    rdi = t13;

    // 0x1420288d3: imul rdi, rax
    rdi = t14;

    // 0x1420288e1: mov r9, r13
    r9 = v2829;

    // 0x1420288e4: xor r9, rdx
    r9 = t15;

    // 0x1420288e7: imul r9, rdx
    r9 = t16;

    // 0x1420288eb: mov rcx, r9
    rcx = v4096;

    // 0x1420288ee: shr rcx, 0x3c
    rcx = t17;

    // 0x1420288f2: mov rax, r9
    rax = v4096;

    // 0x1420288f5: shr rax, 0x20
    rax = t18;

    // 0x1420288f9: shr rax, cl
    rax = t19;

    // 0x1420288fc: xor rax, r9
    rax = t20;

    // 0x1420288ff: imul rax, rdx
    rax = t21;

    // 0x142028903: xor rdi, rax
    rdi = t22;

    // 0x142028910: mov r11, r13
    r11 = v2829;

    // 0x142028913: xor r11, r10
    r11 = t23;

    // 0x142028916: imul r11, r10
    r11 = t24;

    // 0x14202891a: mov rcx, r11
    rcx = v4154;

    // 0x14202891d: shr rcx, 0x3c
    rcx = t25;

    // 0x142028921: mov rdx, r11
    rdx = v4154;

    // 0x142028924: shr rdx, 0x20
    rdx = t26;

    // 0x142028928: shr rdx, cl
    rdx = t27;

    // 0x142028935: add r9, rdi
    r9 = t28;

    // 0x142028938: xor rdx, r11
    rdx = t29;

    // 0x14202893b: imul rdx, r10
    rdx = t30;

    // 0x14202893f: xor rdx, rax
    rdx = t31;

    // 0x14202894c: mov r10, r13
    r10 = v2829;

    // 0x14202894f: xor r10, rdi
    r10 = t32;

    // 0x142028952: imul r10, rdi
    r10 = t33;

    // 0x142028956: mov rcx, r10
    rcx = v4222;

    // 0x142028959: shr rcx, 0x3c
    rcx = t34;

    // 0x14202895d: mov r11, r10
    r11 = v4222;

    // 0x142028960: shr r11, 0x20
    r11 = t35;

    // 0x142028964: shr r11, cl
    r11 = t36;

    // 0x142028971: xor rcx, rdx
    rcx = t37;

    // 0x142028974: mov r8, rcx
    r8 = v4253;

    // 0x14202897c: xor r11, r10
    r11 = t38;

    // 0x14202897f: imul r11, rdi
    r11 = t39;

    // 0x142028983: xor r11, rax
    r11 = t40;

    // 0x142028990: xor rcx, r11
    rcx = t41;

    // 0x14202899a: or rcx, r8
    rcx = t42;

    // 0x14202899d: sete dl
    rdx = t43;

    // 0x1420289aa: mov r10, r13
    r10 = v2829;

    // 0x1420289ad: xor r10, rdi
    r10 = t44;

    // 0x1420289b0: imul r10, rdi
    r10 = t45;

    // 0x1420289b4: mov rcx, r10
    rcx = v4338;

    // 0x1420289b7: shr rcx, 0x3c
    rcx = t46;

    // 0x1420289bb: mov r11, r10
    r11 = v4338;

    // 0x1420289be: shr r11, 0x20
    r11 = t47;

    // 0x1420289c2: shr r11, cl
    r11 = t48;

    // 0x1420289c5: xor r11, r10
    r11 = t49;

    // 0x1420289c8: imul r11, rdi
    r11 = t50;

    // 0x1420289cc: xor r11, rax
    r11 = t51;

    // 0x1420289d9: xor rax, r11
    rax = t52;

    // 0x1420289e6: sete al
    rax = t53;

    // 0x1420289e9: and eax, edx
    rax = t54;

    // 0x1420289eb: mov r8, rax
    r8 = v4410;

    // 0x1420289fd: mov rax, r13
    rax = v2829;

    // 0x142028a00: xor rax, rdi
    rax = t55;

    // 0x142028a03: imul rax, rdi
    rax = t56;

    // 0x142028a07: mov rcx, rax
    rcx = v4441;

    // 0x142028a0a: shr rcx, 0x3c
    rcx = t57;

    // 0x142028a0e: mov rdx, rax
    rdx = v4441;

    // 0x142028a11: shr rdx, 0x20
    rdx = t58;

    // 0x142028a15: shr rdx, cl
    rdx = t59;

    // 0x142028a18: xor rdx, rax
    rdx = t60;

    // 0x142028a25: mov r11, r13
    r11 = v2829;

    // 0x142028a28: xor r11, r10
    r11 = t61;

    // 0x142028a2b: imul r11, r10
    r11 = t62;

    // 0x142028a2f: mov rcx, r11
    rcx = v4488;

    // 0x142028a32: shr rcx, 0x3c
    rcx = t63;

    // 0x142028a36: mov rax, r11
    rax = v4488;

    // 0x142028a39: shr rax, 0x20
    rax = t64;

    // 0x142028a3d: shr rax, cl
    rax = t65;

    // 0x142028a40: imul rdx, rdi
    rdx = t66;

    // 0x142028a44: xor rax, r11
    rax = t67;

    // 0x142028a47: imul rax, r10
    rax = t68;

    // 0x142028a4b: xor rdx, rax
    rdx = t69;

    // 0x142028a58: mov r10, r13
    r10 = v2829;

    // 0x142028a5b: xor r10, rdi
    r10 = t70;

    // 0x142028a5e: imul r10, rdi
    r10 = t71;

    // 0x142028a62: mov rcx, r10
    rcx = v4550;

    // 0x142028a65: shr rcx, 0x3c
    rcx = t72;

    // 0x142028a69: mov r11, r10
    r11 = v4550;

    // 0x142028a6c: shr r11, 0x20
    r11 = t73;

    // 0x142028a70: shr r11, cl
    r11 = t74;

    // 0x142028a7d: xor rcx, rdx
    rcx = t75;

    // 0x142028a80: mov rbx, rcx
    rbx = v4581;

    // 0x142028a88: xor r11, r10
    r11 = t76;

    // 0x142028a8b: imul r11, rdi
    r11 = t77;

    // 0x142028a8f: xor r11, rax
    r11 = t78;

    // 0x142028a9c: xor rcx, r11
    rcx = t79;

    // 0x142028a9f: mov r14, rcx
    r14 = v4621;

    // 0x142028ab1: mov rdi, r13
    rdi = v2829;

    // 0x142028ab4: xor rdi, rdx
    rdi = t80;

    // 0x142028ab7: imul rdi, rdx
    rdi = t81;

    // 0x142028abb: mov rcx, rdi
    rcx = v4652;

    // 0x142028abe: shr rcx, 0x3c
    rcx = t82;

    // 0x142028ac2: mov r11, rdi
    r11 = v4652;

    // 0x142028ac5: shr r11, 0x20
    r11 = t83;

    // 0x142028ac9: shr r11, cl
    r11 = t84;

    // 0x142028acc: xor r11, rdi
    r11 = t85;

    // 0x142028acf: imul r11, rdx
    r11 = t86;

    // 0x142028ad3: xor r11, rax
    r11 = t87;

    // 0x142028ae0: xor r10, r11
    r10 = t88;

    // 0x142028ae3: imul r9, r8
    r9 = t89;

    // 0x142028afb: sub rdx, r9
    rdx = t90;

    // 0x142028afe: imul rdx, rcx
    rdx = v4734;

    // 0x142028b02: mov rcx, r14
    rcx = v4628;

    // 0x142028b05: or rcx, rbx
    rcx = t91;

    // 0x142028b08: or rcx, r10
    rcx = t92;

    // 0x142028b10: sete cl
    rcx = t93;

    // 0x142028b13: and ecx, esi
    rcx = t94;

    // 0x142028b15: mov r8, rcx
    r8 = v4767;

    // 0x142028b27: mov rdi, r13
    rdi = v2829;

    // 0x142028b2a: xor rdi, rsi
    rdi = t95;

    // 0x142028b2d: imul rdi, rsi
    rdi = t96;

    // 0x142028b31: mov rcx, rdi
    rcx = v4798;

    // 0x142028b34: shr rcx, 0x3c
    rcx = t97;

    // 0x142028b38: mov r11, rdi
    r11 = v4798;

    // 0x142028b3b: shr r11, 0x20
    r11 = t98;

    // 0x142028b3f: shr r11, cl
    r11 = t99;

    // 0x142028b42: xor r11, rdi
    r11 = t100;

    // 0x142028b45: imul r11, rsi
    r11 = t101;

    // 0x142028b49: xor r11, rax
    r11 = t102;

    // 0x142028b4c: add rdx, r9
    rdx = t103;

    // 0x142028b4f: mov rax, r11
    rax = v4838;

    // 0x142028b52: sub rax, rdx
    rax = t104;

    // 0x142028b5f: add rdi, rax
    rdi = t105;

    // 0x142028b62: imul rdi, r8
    rdi = t106;

    // 0x142028b70: sub r8, rdx
    r8 = t107;

    // 0x142028b73: sub r8, rdi
    r8 = t108;

    // 0x142028b80: mov r14, r13
    r14 = v2829;

    // 0x142028b83: xor r14, r9
    r14 = t109;

    // 0x142028b86: imul r14, r9
    r14 = t110;

    // 0x142028b8a: mov rcx, r14
    rcx = v4906;

    // 0x142028b8d: shr rcx, 0x3c
    rcx = t111;

    // 0x142028b91: mov rax, r14
    rax = v4906;

    // 0x142028b94: shr rax, 0x20
    rax = t112;

    // 0x142028b98: shr rax, cl
    rax = t113;

    // 0x142028ba5: mov rbp, r13
    rbp = v2829;

    // 0x142028ba8: xor rbp, rsi
    rbp = t114;

    // 0x142028bab: imul rbp, rsi
    rbp = t115;

    // 0x142028baf: mov rcx, rbp
    rcx = v4946;

    // 0x142028bb2: shr rcx, 0x3c
    rcx = t116;

    // 0x142028bb6: mov rbx, rbp
    rbx = v4946;

    // 0x142028bb9: shr rbx, 0x20
    rbx = t117;

    // 0x142028bbd: shr rbx, cl
    rbx = t118;

    // 0x142028bc0: xor rax, r14
    rax = t119;

    // 0x142028bc3: imul rax, r9
    rax = t120;

    // 0x142028bc7: xor rbx, rbp
    rbx = t121;

    // 0x142028bca: imul rbx, rsi
    rbx = t122;

    // 0x142028bce: xor rbx, rax
    rbx = t123;

    // 0x142028bdb: xor r14, rbx
    r14 = t124;

    // 0x142028be8: mov r9, r13
    r9 = v2829;

    // 0x142028beb: xor r9, rsi
    r9 = t125;

    // 0x142028bee: imul r9, rsi
    r9 = t126;

    // 0x142028bf2: mov rcx, r9
    rcx = v5024;

    // 0x142028bf5: shr rcx, 0x3c
    rcx = t127;

    // 0x142028bf9: mov rbx, r9
    rbx = v5024;

    // 0x142028bfc: shr rbx, 0x20
    rbx = t128;

    // 0x142028c00: shr rbx, cl
    rbx = t129;

    // 0x142028c03: xor rbx, r9
    rbx = t130;

    // 0x142028c06: imul rbx, rsi
    rbx = t131;

    // 0x142028c0a: xor rbx, rax
    rbx = t132;

    // 0x142028c17: xor r9, rbx
    r9 = t133;

    // 0x142028c24: mov rbx, r13
    rbx = v2829;

    // 0x142028c27: xor rbx, rsi
    rbx = t134;

    // 0x142028c2a: imul rbx, rsi
    rbx = t135;

    // 0x142028c2e: mov rcx, rbx
    rcx = v5091;

    // 0x142028c31: shr rcx, 0x3c
    rcx = t136;

    // 0x142028c35: mov rbp, rbx
    rbp = v5091;

    // 0x142028c38: shr rbp, 0x20
    rbp = t137;

    // 0x142028c3c: shr rbp, cl
    rbp = t138;

    // 0x142028c3f: or r9, r14
    r9 = t139;

    // 0x142028c42: xor rbp, rbx
    rbp = t140;

    // 0x142028c45: imul rbp, rsi
    rbp = t141;

    // 0x142028c49: xor rbp, rax
    rbp = t142;

    // 0x142028c56: xor rcx, rbp
    rcx = t143;

    // 0x142028c59: mov rbp, qword ptr [rsp]
    rbp = v2945;

    // 0x142028c65: imul r8, rsi
    r8 = v4887;

    // 0x142028c69: mov rbx, rsi
    rbx = v5165;

    // 0x142028c73: or rcx, r9
    rcx = t144;

    // 0x142028c76: sete sil
    rsi = t145;

    // 0x142028c7a: mov r14, rsi
    r14 = v5198;

    // 0x142028c87: xor r13, rsi
    r13 = t146;

    // 0x142028c8a: imul r13, rsi
    r13 = t147;

    // 0x142028c8e: mov rcx, r13
    rcx = v5211;

    // 0x142028c91: shr rcx, 0x3c
    rcx = t148;

    // 0x142028c95: mov r9, r13
    r9 = v5211;

    // 0x142028c98: shr r9, 0x20
    r9 = t149;

    // 0x142028c9c: shr r9, cl
    r9 = t150;

    // 0x142028c9f: and r14d, ebp
    r14 = t151;

    // 0x142028ca2: xor r9, r13
    r9 = t152;

    // 0x142028ca5: imul r9, rsi
    r9 = t153;

    // 0x142028ca9: xor r9, rax
    r9 = t154;

    // 0x142028cac: mov rax, r9
    rax = v5259;

    // 0x142028caf: sub rax, rdx
    rax = t155;

    // 0x142028cb2: sub rax, rdi
    rax = t156;

    // 0x142028cb5: sub rax, r8
    rax = t157;

    // 0x142028cc2: add rsi, rax
    rsi = t158;

    // 0x142028cc5: add rdx, qword ptr [rsp + 0x38]
    rdx = t159;

    // 0x142028cca: add rdx, rdi
    rdx = t160;

    // 0x142028ccd: add rdx, r8
    rdx = t161;

    // 0x142028cda: add rax, rdx
    rax = t162;

    // 0x142028ce1: imul rsi, r14
    rsi = t163;

    // 0x142028ce5: add rax, rsi
    rax = t164;

    // 0x142028ce8: mov rdi, rax
    rdi = v5351;

    // 0x142028cf0: or r10, qword ptr [rsp + 0x40]
    r10 = t165;

    // 0x142028cf5: mov rax, qword ptr [rsp + 0x88]
    rax = v2803;

    // 0x142028cfd: mov rcx, qword ptr [rsp + 8]
    rcx = v3082;

    // 0x142028d02: sub rcx, rax
    rcx = t166;

    // 0x142028d05: mov rdx, r14
    rdx = v5241;

    // 0x142028d08: or rdx, rbx
    rdx = t167;

    // 0x142028d0b: mov r14, rdx
    r14 = v5393;

    // 0x142028d13: or r10, qword ptr [rsp + 0x48]
    r10 = t168;

    // 0x142028d18: setne dl
    rdx = t169;

    // 0x142028d1b: mov r8, qword ptr [rsp + 0x60]
    r8 = v4387;

    // 0x142028d20: or r8, qword ptr [rsp + 0x68]
    r8 = t170;

    // 0x142028d25: mov rsi, qword ptr [rsp + 0x30]
    rsi = v2861;

    // 0x142028d2c: or bl, dl
    rbx = t171;

    // 0x142028d30: or r8, qword ptr [rsp + 0x70]
    r8 = t172;

    // 0x142028d35: setne dl
    rdx = t173;

    // 0x142028d38: mov r13, qword ptr [rsp + 0x18]
    r13 = v4714;

    // 0x142028d3d: or edx, r13d
    rdx = t174;

    // 0x142028d40: movzx esi, bl
    rsi = t175;

    // 0x142028d43: and esi, edx
    rsi = t176;

    // 0x142028d45: or rsi, r14
    rsi = t177;

    // 0x142028d48: imul rsi, rcx
    rsi = t178;

    // 0x142028d4c: add rsi, rax
    rsi = t179;

    // 0x142028d65: mov rbp, qword ptr [rsp + 0x28]
    rbp = v2893;

    // 0x142028d6a: mov rax, qword ptr [rsp + 0xa8]
    rax = v2816;

    // 0x142028d72: sub rax, rbp
    rax = t180;

    // 0x142028d75: sub rax, rdx
    rax = t181;

    // 0x142028d82: add rsi, rax
    rsi = t182;

    // 0x142028d85: mov rdi, rsi
    rdi = v5552;

    // 0x142028d88: mov rcx, qword ptr [rsp + 0x20]
    rcx = v4410;

    // 0x142028d8d: imul rdi, rcx
    rdi = t183;

    // 0x142028d9e: lea r10, [rdx + rdi]
    r10 = t184;

    // 0x142028da2: sub r8, r10
    r8 = t185;

    // 0x142028daf: add rbx, r8
    rbx = t186;

    // 0x142028db2: imul rbx, r13
    rbx = v5589;

    // 0x142028db6: add rdi, rbx
    rdi = t187;

    // 0x142028db9: sub rsi, rdi
    rsi = t188;

    // 0x142028dbc: mov r14, qword ptr [rsp + 0x50]
    r14 = v4767;

    // 0x142028dc1: imul rsi, r14
    rsi = t189;

    // 0x142028dd2: sub r8, r10
    r8 = t190;

    // 0x142028dd5: sub r8, rbx
    r8 = t191;

    // 0x142028dd8: sub r8, rsi
    r8 = t192;

    // 0x142028de5: add r13, r8
    r13 = t193;

    // 0x142028df6: sub r8, r10
    r8 = t194;

    // 0x142028df9: sub r8, rbx
    r8 = t195;

    // 0x142028dfc: imul r13, qword ptr [rsp + 0x10]
    r13 = v5658;

    // 0x142028e02: sub r8, rsi
    r8 = t196;

    // 0x142028e05: sub r8, r13
    r8 = t197;

    // 0x142028e12: add r10, r8
    r10 = t198;

    // 0x142028e18: add rdx, rdi
    rdx = t199;

    // 0x142028e1b: add rdx, rsi
    rdx = t200;

    // 0x142028e1e: add rdx, r13
    rdx = t201;

    // 0x142028e2b: add rsi, rdx
    rsi = t202;

    // 0x142028e2e: imul r10, qword ptr [rsp]
    r10 = t203;

    // 0x142028e33: add rsi, r10
    rsi = t204;

    // 0x142028e48: mov rax, qword ptr [rsp + 0xb0]
    rax = v2982;

    // 0x142028e50: sub rax, rdx
    rax = t205;

    // 0x142028e5d: add rsi, rax
    rsi = t206;

    // 0x142028e60: mov r8, rsi
    r8 = v5804;

    // 0x142028e63: mov rbx, rcx
    rbx = v5562;

    // 0x142028e66: imul r8, rcx
    r8 = t207;

    // 0x142028e77: add rdx, r8
    rdx = t208;

    // 0x142028e7a: sub r10, rdx
    r10 = t209;

    // 0x142028e87: add rdi, r10
    rdi = t210;

    // 0x142028e8a: sub rsi, r8
    rsi = t211;

    // 0x142028e8d: mov r13, qword ptr [rsp + 0x18]
    r13 = v4714;

    // 0x142028e92: imul rdi, r13
    rdi = v5847;

    // 0x142028e96: sub rsi, rdi
    rsi = t212;

    // 0x142028e99: imul rsi, r14
    rsi = t213;

    // 0x142028eaa: sub r8, rdx
    r8 = t214;

    // 0x142028ead: sub r8, rdi
    r8 = t215;

    // 0x142028eb0: sub r8, rsi
    r8 = t216;

    // 0x142028ebd: add r10, r8
    r10 = t217;

    // 0x142028ec0: add rdi, rdx
    rdi = t218;

    // 0x142028ec3: add rdi, rsi
    rdi = t219;

    // 0x142028ed0: add rdx, rdi
    rdx = t220;

    // 0x142028ed3: mov rcx, qword ptr [rsp + 8]
    rcx = v5393;

    // 0x142028ed8: imul r10, rcx
    r10 = t221;

    // 0x142028edc: add rdx, r10
    rdx = t222;

    // 0x142028ee7: mov r10, qword ptr [rsp + 0xb8]
    r10 = v3022;

    // 0x142028eef: mov rdx, qword ptr [rsp + 0x80]
    rdx = v3316;

    // 0x142028f07: mov rsi, r10
    rsi = v5989;

    // 0x142028f0a: imul rsi, rbx
    rsi = t223;

    // 0x142028f0e: mov rbx, qword ptr [rsp + 0x90]
    rbx = v3355;

    // 0x142028f16: mov rdi, rbx
    rdi = v6003;

    // 0x142028f19: sub rdi, rsi
    rdi = t224;

    // 0x142028f1c: imul rdi, r13
    rdi = v6007;

    // 0x142028f20: mov rbp, qword ptr [rsp + 0x98]
    rbp = v3395;

    // 0x142028f28: mov r8, rbp
    r8 = v6019;

    // 0x142028f2b: sub r8, rsi
    r8 = t225;

    // 0x142028f2e: add rsi, rdi
    rsi = t226;

    // 0x142028f31: sub r8, rdi
    r8 = t227;

    // 0x142028f34: sub r10, rsi
    r10 = t228;

    // 0x142028f37: mov rdi, r10
    rdi = v6047;

    // 0x142028f3a: imul rdi, r14
    rdi = t229;

    // 0x142028f3e: mov rax, r14
    rax = v5617;

    // 0x142028f41: sub r8, rdi
    r8 = t230;

    // 0x142028f44: sub r10, rdi
    r10 = t231;

    // 0x142028f47: mov r13, qword ptr [rsp + 0xa0]
    r13 = v3436;

    // 0x142028f4f: add rsi, r13
    rsi = t232;

    // 0x142028f52: add rsi, rdi
    rsi = t233;

    // 0x142028f55: imul r8, qword ptr [rsp + 0x10]
    r8 = v6063;

    // 0x142028f5b: sub r10, r8
    r10 = t234;

    // 0x142028f5e: add rsi, r8
    rsi = t235;

    // 0x142028f61: mov r14, qword ptr [rsp]
    r14 = v5241;

    // 0x142028f65: imul r10, r14
    r10 = t236;

    // 0x142028f69: add rsi, r10
    rsi = t237;

    // 0x142028f81: mov r8, qword ptr [rsp + 0xc0]
    r8 = v3049;

    // 0x142028f89: sub r8, rsi
    r8 = t238;

    // 0x142028f96: add rdi, r8
    rdi = t239;

    // 0x142028fa4: or r8, qword ptr [rsp + 0x30]
    r8 = v2861;

    // 0x142028fa9: mov r10, rax
    r10 = v6061;

    // 0x142028fac: or r8, rax
    r8 = v6061;

    // 0x142028faf: mov rax, rcx
    rax = v5950;

    // 0x142028fb2: or r8, rcx
    r8 = t240;

    // 0x142028fb5: imul r8, rdi
    r8 = t241;

    // 0x142028fc6: add rdi, r8
    rdi = t242;

    // 0x142028fdb: mov rdi, qword ptr [rsp + 0x78]
    rdi = v3065;

    // 0x142028fe0: imul rsi, rdi
    rsi = t243;

    // 0x142028fe4: imul rsi, r14
    rsi = t244;

    // 0x142028fe8: add rsi, rdi
    rsi = t245;

    // 0x142028ff3: mov rsi, qword ptr [rsp + 0xc8]
    rsi = v3067;

    // 0x142028ffb: sub rsi, rdx
    rsi = t246;

    // 0x142029008: add rsi, rcx
    rsi = t247;

    // 0x14202900b: mov rdx, rsi
    rdx = v6283;

    // 0x14202900e: mov rcx, qword ptr [rsp + 0x20]
    rcx = v4410;

    // 0x142029013: imul rdx, rcx
    rdx = t248;

    // 0x142029017: mov rdi, rbx
    rdi = v6003;

    // 0x14202901a: sub rdi, rdx
    rdi = t249;

    // 0x14202901d: mov rbx, qword ptr [rsp + 0x18]
    rbx = v4714;

    // 0x142029022: imul rdi, rbx
    rdi = v6301;

    // 0x142029026: sub rsi, rdx
    rsi = t250;

    // 0x142029029: sub rsi, rdi
    rsi = t251;

    // 0x14202902c: imul rsi, r10
    rsi = t252;

    // 0x142029030: mov r8, rbp
    r8 = v6019;

    // 0x142029033: sub r8, rdx
    r8 = t253;

    // 0x142029036: sub r8, rdi
    r8 = t254;

    // 0x142029039: sub r8, rsi
    r8 = t255;

    // 0x14202903c: imul r8, rax
    r8 = t256;

    // 0x142029040: add rdx, r13
    rdx = t257;

    // 0x142029043: add rdx, rdi
    rdx = t258;

    // 0x142029046: add rdx, rsi
    rdx = t259;

    // 0x142029049: add rdx, r8
    rdx = t260;

    // 0x142029054: sub r9, r11
    r9 = t261;

    // 0x142029061: add rax, r9
    rax = t262;

    // 0x142029064: add r11, qword ptr [rsp + 0x38]
    r11 = t263;

    // 0x142029073: add rdx, r11
    rdx = t264;

    // 0x142029076: imul rax, r14
    rax = t265;

    // 0x14202907a: add rdx, rax
    rdx = t266;

    // 0x14202908f: imul rax, rcx
    rax = t267;

    // 0x14202909d: imul rdx, rcx
    rdx = t268;

    // 0x1420290ab: add rsi, rdx
    rsi = t269;

    // 0x1420290ae: imul rsi, rbx
    rsi = v6481;

    // 0x1420290b2: sub rdx, rsi
    rdx = t270;

    // 0x1420290bf: add rdi, rdx
    rdi = t271;

    // 0x1420290c2: imul rdi, r10
    rdi = t272;

    // 0x1420290c6: sub rdx, rdi
    rdx = t273;

    // 0x1420290d3: add r8, rdx
    r8 = t274;

    // 0x1420290d6: imul r8, qword ptr [rsp + 0x10]
    r8 = v6525;

    // 0x1420290dc: sub rdx, r8
    rdx = t275;

    // 0x1420290e9: add r9, rdx
    r9 = t276;

    // 0x1420290ec: imul r9, r14
    r9 = t277;

    // 0x1420290f0: add rax, qword ptr [rsp + 0x28]
    rax = t278;

    // 0x1420290f5: add rax, rsi
    rax = t279;

    // 0x1420290f8: add rax, rdi
    rax = t280;

    // 0x1420290fb: add rax, r8
    rax = t281;

    // 0x1420290fe: add rax, r9
    rax = t282;

    // 0x14202910b: add rdx, rax
    rdx = t283;

    // 0x14202910e: add rdx, qword ptr [rsp + 0x58]
    rdx = t284;

    // 0x14202911a: pop rbp
    rbp = v2057;

    // 0x140492a52: mov rsp, r12
    rsp = v2673;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5491;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5764;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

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
    r9 = v5956;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6123;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6221;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6252;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6389;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401c07e9: mov rdi, r9
    rdi = v6673;

    // 0x1401c07ec: mov rsi, r8
    rsi = v6649;

    // 0x1401c07f4: mov r15, rcx
    r15 = v6643;

    // 0x1401c07f7: mov eax, dword ptr [rsp + 0x140]
    rax = t7;

    // 0x1401c07fe: mov rbx, qword ptr [rsp + 0x158]
    rbx = v3047;

    // 0x1401c0810: movabs r10, 0xffffffffffff
    r10 = 0xffffffffffff;

    // 0x1401c0824: mov r8, rbx
    r8 = v6844;

    // 0x1401c0827: imul r8, rdx
    r8 = t285;

    // 0x1401c082b: mov r13, r8
    r13 = v6854;

    // 0x1401c082e: shr r13, 0x20
    r13 = t286;

    // 0x1401c0832: mov rcx, r8
    rcx = v6854;

    // 0x1401c0835: shr rcx, 0x3c
    rcx = t287;

    // 0x1401c0839: shr r13, cl
    r13 = t288;

    // 0x1401c083c: xor r13, r8
    r13 = t289;

    // 0x1401c083f: imul r13, rdx
    r13 = t290;

    // 0x1401c0843: xor r13, rbx
    r13 = t291;

    // 0x1401c0850: imul rcx, r13
    rcx = t292;

    // 0x1401c085e: xor r14, rcx
    r14 = t293;

    // 0x1401c0861: imul r14, rax
    r14 = t294;

    // 0x1401c086f: imul rax, r13
    rax = t295;

    // 0x1401c087a: neg rax
    rax = t296;

    // 0x1401c088b: imul rax, r13
    rax = t297;

    // 0x1401c0896: neg rax
    rax = t298;

    // 0x1401c0899: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1401c08a7: imul rax, r13
    rax = t299;

    // 0x1401c08b5: xor rbp, rbx
    rbp = t300;

    // 0x1401c08b8: xor rbp, rax
    rbp = t301;

    // 0x1401c08bb: mov r9, rcx
    r9 = v6936;

    // 0x1401c08be: and r9, r10
    r9 = 0x0;

    // 0x1401c08c1: shr rcx, 0x30
    rcx = 0x0;

    // 0x1401c08c5: imul r12, r13
    r12 = t302;

    // 0x1401c08d0: sub rax, r12
    rax = t303;

    // 0x1401c08d3: mov r8, rbp
    r8 = v6971;

    // 0x1401c08d6: call rax
    rsp = 0x7fff001feed8;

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
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403a02d4: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141e6ba98: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141e6baa9: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142028426: push rbp
    *(uint8_t*)0x7fff001fee37 = t360;
    *(uint8_t*)0x7fff001fee36 = t361;
    *(uint8_t*)0x7fff001fee35 = t362;
    *(uint8_t*)0x7fff001fee34 = t363;
    *(uint8_t*)0x7fff001fee33 = t364;
    *(uint8_t*)0x7fff001fee32 = t365;
    *(uint8_t*)0x7fff001fee31 = t366;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142028432: mov qword ptr [rsp + 0x38], rax
    *(uint8_t*)0x7fff001fed9f = 0xf9;
    *(uint8_t*)0x7fff001fed9e = 0x6c;
    *(uint8_t*)0x7fff001fed9d = 0x7;
    *(uint8_t*)0x7fff001fed9c = 0xd5;
    *(uint8_t*)0x7fff001fed9b = 0xb4;
    *(uint8_t*)0x7fff001fed9a = 0x13;
    *(uint8_t*)0x7fff001fed99 = 0x94;
    *(uint64_t*)0x7fff001fed98 = v2790;

    // 0x14202843c: mov qword ptr [rsp + 0x88], rax
    *(uint8_t*)0x7fff001fedef = t388;
    *(uint8_t*)0x7fff001fedee = t389;
    *(uint8_t*)0x7fff001feded = t390;
    *(uint8_t*)0x7fff001fedec = t391;
    *(uint8_t*)0x7fff001fedeb = t392;
    *(uint8_t*)0x7fff001fedea = t393;
    *(uint8_t*)0x7fff001fede9 = t394;
    *(uint64_t*)0x7fff001fede8 = v2803;

    // 0x142028449: mov qword ptr [rsp + 0xa8], rax
    *(uint8_t*)0x7fff001fee0f = t395;
    *(uint8_t*)0x7fff001fee0e = t396;
    *(uint8_t*)0x7fff001fee0d = t397;
    *(uint8_t*)0x7fff001fee0c = t398;
    *(uint8_t*)0x7fff001fee0b = t399;
    *(uint8_t*)0x7fff001fee0a = t400;
    *(uint8_t*)0x7fff001fee09 = t401;
    *(uint64_t*)0x7fff001fee08 = v2816;

    // 0x142028482: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xd13ca31aef8b53b9;

    // 0x142028489: mov qword ptr [rsp + 0x30], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v2861;

    // 0x14202849a: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xd13ca31aef8b53ba;

    // 0x1420284d7: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xa5da51188cd4dfa6;

    // 0x142028509: mov qword ptr [rsp + 0xb0], rcx
    *(uint8_t*)0x7fff001fee17 = t402;
    *(uint8_t*)0x7fff001fee16 = t403;
    *(uint8_t*)0x7fff001fee15 = t404;
    *(uint8_t*)0x7fff001fee14 = t405;
    *(uint8_t*)0x7fff001fee13 = t406;
    *(uint8_t*)0x7fff001fee12 = t407;
    *(uint8_t*)0x7fff001fee11 = t408;
    *(uint64_t*)0x7fff001fee10 = v2982;

    // 0x142028514: mov qword ptr [rsp + 0x28], r14
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v2893;

    // 0x142028524: mov qword ptr [rsp + 0xb8], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v3022;

    // 0x142028543: mov qword ptr [rsp + 0xc0], rcx
    *(uint8_t*)0x7fff001fee27 = t409;
    *(uint8_t*)0x7fff001fee26 = t410;
    *(uint8_t*)0x7fff001fee25 = t411;
    *(uint8_t*)0x7fff001fee24 = t412;
    *(uint8_t*)0x7fff001fee23 = t413;
    *(uint8_t*)0x7fff001fee22 = t414;
    *(uint8_t*)0x7fff001fee21 = t415;
    *(uint64_t*)0x7fff001fee20 = v3049;

    // 0x14202854b: mov ecx, dword ptr [r12 + 0x150]
    *(bytes<0>*)<sym> = t416;

    // 0x142028563: mov qword ptr [rsp + 0xc8], r8
    *(uint8_t*)0x7fff001fee2f = t417;
    *(uint8_t*)0x7fff001fee2e = t418;
    *(uint8_t*)0x7fff001fee2d = t419;
    *(uint8_t*)0x7fff001fee2c = t420;
    *(uint8_t*)0x7fff001fee2b = t421;
    *(uint8_t*)0x7fff001fee2a = t422;
    *(uint8_t*)0x7fff001fee29 = t423;
    *(uint64_t*)0x7fff001fee28 = v3067;

    // 0x142028579: mov qword ptr [rsp + 8], rdx
    *(uint64_t*)0x7fff001fed68 = v3082;

    // 0x1420285e3: mov qword ptr [r9 + rdx], rdi
    *(uint8_t*)0x7fff001ff03f = t424;
    *(uint8_t*)0x7fff001ff03e = t425;
    *(uint8_t*)0x7fff001ff03d = t426;
    *(uint8_t*)0x7fff001ff03c = t427;
    *(uint8_t*)0x7fff001ff03b = t428;
    *(uint8_t*)0x7fff001ff03a = t429;
    *(uint8_t*)0x7fff001ff039 = t430;
    *(uint64_t*)0x7fff001ff038 = v3047;

    // 0x142028662: mov qword ptr [rsp + 0x80], r8
    *(uint8_t*)0x7fff001fede7 = 0xb6;
    *(uint8_t*)0x7fff001fede6 = 0x84;
    *(uint8_t*)0x7fff001fede5 = 0x4c;
    *(uint8_t*)0x7fff001fede4 = 0x7b;
    *(uint8_t*)0x7fff001fede3 = 0xac;
    *(uint8_t*)0x7fff001fede2 = 0xf8;
    *(uint8_t*)0x7fff001fede1 = 0x65;
    *(uint64_t*)0x7fff001fede0 = v3316;

    // 0x14202867a: mov qword ptr [rsp + 0x90], r8
    *(uint8_t*)0x7fff001fedf7 = 0xd2;
    *(uint8_t*)0x7fff001fedf6 = 0x7a;
    *(uint8_t*)0x7fff001fedf5 = 0x1c;
    *(uint8_t*)0x7fff001fedf4 = 0x3a;
    *(uint8_t*)0x7fff001fedf3 = 0x7;
    *(uint8_t*)0x7fff001fedf2 = 0x13;
    *(uint8_t*)0x7fff001fedf1 = 0x9b;
    *(uint64_t*)0x7fff001fedf0 = v3355;

    // 0x14202869f: mov qword ptr [rsp + 0x98], r8
    *(uint8_t*)0x7fff001fedff = 0x9a;
    *(uint8_t*)0x7fff001fedfe = 0x96;
    *(uint8_t*)0x7fff001fedfd = 0x3a;
    *(uint8_t*)0x7fff001fedfc = 0x3c;
    *(uint8_t*)0x7fff001fedfb = 0xc;
    *(uint8_t*)0x7fff001fedfa = 0x33;
    *(uint8_t*)0x7fff001fedf9 = 0x2d;
    *(uint64_t*)0x7fff001fedf8 = v3395;

    // 0x1420286c5: mov qword ptr [rsp + 0xa0], r8
    *(uint8_t*)0x7fff001fee07 = 0x65;
    *(uint8_t*)0x7fff001fee06 = 0x69;
    *(uint8_t*)0x7fff001fee05 = 0xc5;
    *(uint8_t*)0x7fff001fee04 = 0xc3;
    *(uint8_t*)0x7fff001fee03 = 0xf3;
    *(uint8_t*)0x7fff001fee02 = 0xcc;
    *(uint8_t*)0x7fff001fee01 = 0xd2;
    *(uint64_t*)0x7fff001fee00 = v3436;

    // 0x1420286dd: mov qword ptr [r9 + rdx], rdi
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint64_t*)0x7fff001ff030 = v3463;

    // 0x142028746: mov qword ptr [r9 + rdx], rdi
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint64_t*)0x7fff001ff028 = v3463;

    // 0x1420287ae: mov qword ptr [rsp + 0x78], rbx
    *(uint8_t*)0x7fff001feddf = t431;
    *(uint8_t*)0x7fff001fedde = t432;
    *(uint8_t*)0x7fff001feddd = t433;
    *(uint8_t*)0x7fff001feddc = t434;
    *(uint8_t*)0x7fff001feddb = t435;
    *(uint8_t*)0x7fff001fedda = t436;
    *(uint8_t*)0x7fff001fedd9 = t437;
    *(uint64_t*)0x7fff001fedd8 = v3065;

    // 0x1420287b3: sub edi, ebx
    *(bytes<0>*)<sym> = t438;

    // 0x1420287b5: add edi, 0x9cf9e5c3
    *(bytes<0>*)<sym> = t439;

    // 0x1420287be: sub ecx, ebx
    *(bytes<0>*)<sym> = t440;

    // 0x1420287c0: sub ecx, edi
    *(bytes<0>*)<sym> = t441;

    // 0x1420287c2: add edi, ebx
    *(bytes<0>*)<sym> = t442;

    // 0x1420287c7: add ecx, edi
    *(bytes<0>*)<sym> = t443;

    // 0x1420287d3: mov dword ptr [rdi + rdx], ecx
    *(uint8_t*)0x7fff001ff023 = t444;
    *(uint8_t*)0x7fff001ff022 = t445;
    *(uint8_t*)0x7fff001ff021 = t446;
    *(uint8_t*)0x7fff001ff020 = t447;
    *(uint32_t*)0x7fff001ff020 = v3776;

    // 0x14202882e: mov qword ptr [rsp], rbp
    *(uint64_t*)0x7fff001fed60 = v2945;

    // 0x1420288cc: mov qword ptr [rcx + rdx], r10
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1c;
    *(uint8_t*)0x7fff001ff009 = 0x7;
    *(uint64_t*)0x7fff001ff008 = v4013;

    // 0x142028977: mov qword ptr [rsp + 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t448;
    *(uint8_t*)0x7fff001fedce = t449;
    *(uint8_t*)0x7fff001fedcd = t450;
    *(uint8_t*)0x7fff001fedcc = t451;
    *(uint8_t*)0x7fff001fedcb = t452;
    *(uint8_t*)0x7fff001fedca = t453;
    *(uint8_t*)0x7fff001fedc9 = t454;
    *(uint64_t*)0x7fff001fedc8 = v4253;

    // 0x142028993: mov qword ptr [rsp + 0x70], rcx
    *(uint8_t*)0x7fff001fedd7 = t455;
    *(uint8_t*)0x7fff001fedd6 = t456;
    *(uint8_t*)0x7fff001fedd5 = t457;
    *(uint8_t*)0x7fff001fedd4 = t458;
    *(uint8_t*)0x7fff001fedd3 = t459;
    *(uint8_t*)0x7fff001fedd2 = t460;
    *(uint8_t*)0x7fff001fedd1 = t461;
    *(uint64_t*)0x7fff001fedd0 = v4293;

    // 0x1420289dc: mov qword ptr [rsp + 0x60], rax
    *(uint8_t*)0x7fff001fedc7 = t462;
    *(uint8_t*)0x7fff001fedc6 = t463;
    *(uint8_t*)0x7fff001fedc5 = t464;
    *(uint8_t*)0x7fff001fedc4 = t465;
    *(uint8_t*)0x7fff001fedc3 = t466;
    *(uint8_t*)0x7fff001fedc2 = t467;
    *(uint8_t*)0x7fff001fedc1 = t468;
    *(uint64_t*)0x7fff001fedc0 = v4387;

    // 0x1420289e9: and eax, edx
    *(bytes<0>*)<sym> = t469;

    // 0x1420289ee: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fed87 = t470;
    *(uint8_t*)0x7fff001fed86 = t471;
    *(uint8_t*)0x7fff001fed85 = t472;
    *(uint8_t*)0x7fff001fed84 = t473;
    *(uint8_t*)0x7fff001fed83 = t474;
    *(uint8_t*)0x7fff001fed82 = t475;
    *(uint8_t*)0x7fff001fed81 = t476;
    *(uint64_t*)0x7fff001fed80 = v4410;

    // 0x142028a83: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fedaf = t477;
    *(uint8_t*)0x7fff001fedae = t478;
    *(uint8_t*)0x7fff001fedad = t479;
    *(uint8_t*)0x7fff001fedac = t480;
    *(uint8_t*)0x7fff001fedab = t481;
    *(uint8_t*)0x7fff001fedaa = t482;
    *(uint8_t*)0x7fff001feda9 = t483;
    *(uint64_t*)0x7fff001feda8 = v4581;

    // 0x142028aa2: mov qword ptr [rsp + 0x40], rcx
    *(uint8_t*)0x7fff001feda7 = t484;
    *(uint8_t*)0x7fff001feda6 = t485;
    *(uint8_t*)0x7fff001feda5 = t486;
    *(uint8_t*)0x7fff001feda4 = t487;
    *(uint8_t*)0x7fff001feda3 = t488;
    *(uint8_t*)0x7fff001feda2 = t489;
    *(uint8_t*)0x7fff001feda1 = t490;
    *(uint64_t*)0x7fff001feda0 = v4621;

    // 0x142028aec: mov qword ptr [rsp + 0x18], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4714;

    // 0x142028b13: and ecx, esi
    *(bytes<0>*)<sym> = t491;

    // 0x142028b18: mov qword ptr [rsp + 0x50], rcx
    *(uint8_t*)0x7fff001fedb7 = t492;
    *(uint8_t*)0x7fff001fedb6 = t493;
    *(uint8_t*)0x7fff001fedb5 = t494;
    *(uint8_t*)0x7fff001fedb4 = t495;
    *(uint8_t*)0x7fff001fedb3 = t496;
    *(uint8_t*)0x7fff001fedb2 = t497;
    *(uint8_t*)0x7fff001fedb1 = t498;
    *(uint64_t*)0x7fff001fedb0 = v4767;

    // 0x142028c6c: mov qword ptr [rsp + 0x10], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5165;

    // 0x142028c9f: and r14d, ebp
    *(bytes<0>*)<sym> = t499;

    // 0x142028cdd: mov qword ptr [rsp], r14
    *(uint8_t*)0x7fff001fed67 = t500;
    *(uint8_t*)0x7fff001fed66 = t501;
    *(uint8_t*)0x7fff001fed65 = t502;
    *(uint8_t*)0x7fff001fed64 = t503;
    *(uint8_t*)0x7fff001fed63 = t504;
    *(uint8_t*)0x7fff001fed62 = t505;
    *(uint8_t*)0x7fff001fed61 = t506;
    *(uint64_t*)0x7fff001fed60 = v5241;

    // 0x142028ceb: mov qword ptr [rsp + 0x58], rax
    *(uint8_t*)0x7fff001fedbf = t507;
    *(uint8_t*)0x7fff001fedbe = t508;
    *(uint8_t*)0x7fff001fedbd = t509;
    *(uint8_t*)0x7fff001fedbc = t510;
    *(uint8_t*)0x7fff001fedbb = t511;
    *(uint8_t*)0x7fff001fedba = t512;
    *(uint8_t*)0x7fff001fedb9 = t513;
    *(uint64_t*)0x7fff001fedb8 = v5351;

    // 0x142028d0e: mov qword ptr [rsp + 8], rdx
    *(uint8_t*)0x7fff001fed6f = t514;
    *(uint8_t*)0x7fff001fed6e = t515;
    *(uint8_t*)0x7fff001fed6d = t516;
    *(uint8_t*)0x7fff001fed6c = t517;
    *(uint8_t*)0x7fff001fed6b = t518;
    *(uint8_t*)0x7fff001fed6a = t519;
    *(uint8_t*)0x7fff001fed69 = t520;
    *(uint64_t*)0x7fff001fed68 = v5393;

    // 0x142028d3d: or edx, r13d
    *(bytes<0>*)<sym> = t521;

    // 0x142028d40: movzx esi, bl
    *(bytes<0>*)<sym> = t522;
    *(bytes<0>*)<sym> = t523;

    // 0x142028d43: and esi, edx
    *(bytes<0>*)<sym> = t524;

    // 0x142028d4f: mov qword ptr [r12], rdi
    *(uint8_t*)0x7fff001fee47 = t525;
    *(uint8_t*)0x7fff001fee46 = t526;
    *(uint8_t*)0x7fff001fee45 = t527;
    *(uint8_t*)0x7fff001fee44 = t528;
    *(uint8_t*)0x7fff001fee43 = t529;
    *(uint8_t*)0x7fff001fee42 = t530;
    *(uint8_t*)0x7fff001fee41 = t531;
    *(uint64_t*)0x7fff001fee40 = v5359;

    // 0x142028d53: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t532;
    *(uint8_t*)0x7fff001fee4e = t533;
    *(uint8_t*)0x7fff001fee4d = t534;
    *(uint8_t*)0x7fff001fee4c = t535;
    *(uint8_t*)0x7fff001fee4b = t536;
    *(uint8_t*)0x7fff001fee4a = t537;
    *(uint8_t*)0x7fff001fee49 = t538;
    *(uint64_t*)0x7fff001fee48 = v5491;

    // 0x142028e36: mov qword ptr [r12 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t539;
    *(uint8_t*)0x7fff001fee76 = t540;
    *(uint8_t*)0x7fff001fee75 = t541;
    *(uint8_t*)0x7fff001fee74 = t542;
    *(uint8_t*)0x7fff001fee73 = t543;
    *(uint8_t*)0x7fff001fee72 = t544;
    *(uint8_t*)0x7fff001fee71 = t545;
    *(uint64_t*)0x7fff001fee70 = v5764;

    // 0x142028edf: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t546;
    *(uint8_t*)0x7fff001fef2e = t547;
    *(uint8_t*)0x7fff001fef2d = t548;
    *(uint8_t*)0x7fff001fef2c = t549;
    *(uint8_t*)0x7fff001fef2b = t550;
    *(uint8_t*)0x7fff001fef2a = t551;
    *(uint8_t*)0x7fff001fef29 = t552;
    *(uint64_t*)0x7fff001fef28 = v5956;

    // 0x142028f6c: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t553;
    *(uint8_t*)0x7fff001fef36 = t554;
    *(uint8_t*)0x7fff001fef35 = t555;
    *(uint8_t*)0x7fff001fef34 = t556;
    *(uint8_t*)0x7fff001fef33 = t557;
    *(uint8_t*)0x7fff001fef32 = t558;
    *(uint8_t*)0x7fff001fef31 = t559;
    *(uint64_t*)0x7fff001fef30 = v6123;

    // 0x142028fc9: mov qword ptr [r12 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t560;
    *(uint8_t*)0x7fff001fef66 = t561;
    *(uint8_t*)0x7fff001fef65 = t562;
    *(uint8_t*)0x7fff001fef64 = t563;
    *(uint8_t*)0x7fff001fef63 = t564;
    *(uint8_t*)0x7fff001fef62 = t565;
    *(uint8_t*)0x7fff001fef61 = t566;
    *(uint64_t*)0x7fff001fef60 = v6221;

    // 0x142028feb: mov qword ptr [r12 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t567;
    *(uint8_t*)0x7fff001fef9e = t568;
    *(uint8_t*)0x7fff001fef9d = t569;
    *(uint8_t*)0x7fff001fef9c = t570;
    *(uint8_t*)0x7fff001fef9b = t571;
    *(uint8_t*)0x7fff001fef9a = t572;
    *(uint8_t*)0x7fff001fef99 = t573;
    *(uint64_t*)0x7fff001fef98 = v6252;

    // 0x14202904c: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t574;
    *(uint8_t*)0x7fff001fefb6 = t575;
    *(uint8_t*)0x7fff001fefb5 = t576;
    *(uint8_t*)0x7fff001fefb4 = t577;
    *(uint8_t*)0x7fff001fefb3 = t578;
    *(uint8_t*)0x7fff001fefb2 = t579;
    *(uint8_t*)0x7fff001fefb1 = t580;
    *(uint64_t*)0x7fff001fefb0 = v6389;

    // 0x14202907d: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t581;
    *(uint8_t*)0x7fff001fefde = t582;
    *(uint8_t*)0x7fff001fefdd = t583;
    *(uint8_t*)0x7fff001fefdc = t584;
    *(uint8_t*)0x7fff001fefdb = t585;
    *(uint8_t*)0x7fff001fefda = t586;
    *(uint8_t*)0x7fff001fefd9 = t587;
    *(uint64_t*)0x7fff001fefd8 = v6448;

    // 0x140492a55: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0x2a;
    *(uint64_t*)0x7fff001fee38 = 0x140492a5a;

    // 0x140492a62: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0x2a;
    *(uint64_t*)0x7fff001feff8 = 0x140492a66;

    // 0x1401c07d6: push r15
    *(uint8_t*)0x7fff001feff7 = t588;
    *(uint8_t*)0x7fff001feff6 = t589;
    *(uint8_t*)0x7fff001feff5 = t590;
    *(uint8_t*)0x7fff001feff4 = t591;
    *(uint8_t*)0x7fff001feff3 = t592;
    *(uint8_t*)0x7fff001feff2 = t593;
    *(uint8_t*)0x7fff001feff1 = t594;
    *(uint64_t*)0x7fff001feff0 = v6679;

    // 0x1401c07d8: push r14
    *(uint8_t*)0x7fff001fefef = t595;
    *(uint8_t*)0x7fff001fefee = t596;
    *(uint8_t*)0x7fff001fefed = t597;
    *(uint8_t*)0x7fff001fefec = t598;
    *(uint8_t*)0x7fff001fefeb = t599;
    *(uint8_t*)0x7fff001fefea = t600;
    *(uint8_t*)0x7fff001fefe9 = t601;
    *(uint64_t*)0x7fff001fefe8 = v6655;

    // 0x1401c07da: push r13
    *(uint8_t*)0x7fff001fefe7 = t602;
    *(uint8_t*)0x7fff001fefe6 = t603;
    *(uint8_t*)0x7fff001fefe5 = t604;
    *(uint8_t*)0x7fff001fefe4 = t605;
    *(uint8_t*)0x7fff001fefe3 = t606;
    *(uint8_t*)0x7fff001fefe2 = t607;
    *(uint8_t*)0x7fff001fefe1 = t608;
    *(uint64_t*)0x7fff001fefe0 = v6677;

    // 0x1401c07dc: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v6653;

    // 0x1401c07de: push rsi
    *(uint8_t*)0x7fff001fefd7 = t609;
    *(uint8_t*)0x7fff001fefd6 = t610;
    *(uint8_t*)0x7fff001fefd5 = t611;
    *(uint8_t*)0x7fff001fefd4 = t612;
    *(uint8_t*)0x7fff001fefd3 = t613;
    *(uint8_t*)0x7fff001fefd2 = t614;
    *(uint8_t*)0x7fff001fefd1 = t615;
    *(uint64_t*)0x7fff001fefd0 = v6663;

    // 0x1401c07df: push rdi
    *(uint8_t*)0x7fff001fefcf = t616;
    *(uint8_t*)0x7fff001fefce = t617;
    *(uint8_t*)0x7fff001fefcd = t618;
    *(uint8_t*)0x7fff001fefcc = t619;
    *(uint8_t*)0x7fff001fefcb = t620;
    *(uint8_t*)0x7fff001fefca = t621;
    *(uint8_t*)0x7fff001fefc9 = t622;
    *(uint64_t*)0x7fff001fefc8 = v6695;

    // 0x1401c07e0: push rbp
    *(uint8_t*)0x7fff001fefc7 = t623;
    *(uint8_t*)0x7fff001fefc6 = t624;
    *(uint8_t*)0x7fff001fefc5 = t625;
    *(uint8_t*)0x7fff001fefc4 = t626;
    *(uint8_t*)0x7fff001fefc3 = t627;
    *(uint8_t*)0x7fff001fefc2 = t628;
    *(uint8_t*)0x7fff001fefc1 = t629;
    *(uint64_t*)0x7fff001fefc0 = v6685;

    // 0x1401c07e1: push rbx
    *(uint8_t*)0x7fff001fefbf = t630;
    *(uint8_t*)0x7fff001fefbe = t631;
    *(uint8_t*)0x7fff001fefbd = t632;
    *(uint8_t*)0x7fff001fefbc = t633;
    *(uint8_t*)0x7fff001fefbb = t634;
    *(uint8_t*)0x7fff001fefba = t635;
    *(uint8_t*)0x7fff001fefb9 = t636;
    *(uint64_t*)0x7fff001fefb8 = v6693;

    // 0x1401c07ef: mov qword ptr [rsp + 0x30], rdx
    *(uint8_t*)0x7fff001fef17 = t637;
    *(uint8_t*)0x7fff001fef16 = t638;
    *(uint8_t*)0x7fff001fef15 = t639;
    *(uint8_t*)0x7fff001fef14 = t640;
    *(uint8_t*)0x7fff001fef13 = t641;
    *(uint8_t*)0x7fff001fef12 = t642;
    *(uint8_t*)0x7fff001fef11 = t643;
    *(uint64_t*)0x7fff001fef10 = v6699;

    // 0x1401c08d6: call rax
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x1;
    *(uint8_t*)0x7fff001feedb = 0x40;
    *(uint8_t*)0x7fff001feeda = 0x1c;
    *(uint8_t*)0x7fff001feed9 = 0x8;
    *(uint64_t*)0x7fff001feed8 = 0x1401c08d8;

    // 0xc7ac146427047829: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t644;
    *(uint8_t*)0xc7ac146427047829 = t644;

    // 0xc7ac14642704782b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t645;
    *(uint8_t*)0xc7ac146427047829 = t645;

    // 0xc7ac14642704782d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t646;
    *(uint8_t*)0xc7ac146427047829 = t646;

    // 0xc7ac14642704782f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t647;
    *(uint8_t*)0xc7ac146427047829 = t647;

    // 0xc7ac146427047831: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t648;
    *(uint8_t*)0xc7ac146427047829 = t648;

    // 0xc7ac146427047833: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t649;
    *(uint8_t*)0xc7ac146427047829 = t649;

    // 0xc7ac146427047835: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t650;
    *(uint8_t*)0xc7ac146427047829 = t650;

    // 0xc7ac146427047837: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t651;
    *(uint8_t*)0xc7ac146427047829 = t651;

    // 0xc7ac146427047839: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t652;
    *(uint8_t*)0xc7ac146427047829 = t652;

    // 0xc7ac14642704783b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t653;
    *(uint8_t*)0xc7ac146427047829 = t653;

    // 0xc7ac14642704783d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t654;
    *(uint8_t*)0xc7ac146427047829 = t654;

    // 0xc7ac14642704783f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t655;
    *(uint8_t*)0xc7ac146427047829 = t655;

    // 0xc7ac146427047841: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t656;
    *(uint8_t*)0xc7ac146427047829 = t656;

    // 0xc7ac146427047843: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t657;
    *(uint8_t*)0xc7ac146427047829 = t657;

    // 0xc7ac146427047845: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t658;
    *(uint8_t*)0xc7ac146427047829 = t658;

    // 0xc7ac146427047847: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t659;
    *(uint8_t*)0xc7ac146427047829 = t659;

    // 0xc7ac146427047849: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t660;
    *(uint8_t*)0xc7ac146427047829 = t660;

    // 0xc7ac14642704784b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t661;
    *(uint8_t*)0xc7ac146427047829 = t661;

    // 0xc7ac14642704784d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t662;
    *(uint8_t*)0xc7ac146427047829 = t662;

    // 0xc7ac14642704784f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t663;
    *(uint8_t*)0xc7ac146427047829 = t663;

    // 0xc7ac146427047851: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t664;
    *(uint8_t*)0xc7ac146427047829 = t664;

    // 0xc7ac146427047853: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t665;
    *(uint8_t*)0xc7ac146427047829 = t665;

    // 0xc7ac146427047855: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t666;
    *(uint8_t*)0xc7ac146427047829 = t666;

    // 0xc7ac146427047857: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t667;
    *(uint8_t*)0xc7ac146427047829 = t667;

    // 0xc7ac146427047859: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t668;
    *(uint8_t*)0xc7ac146427047829 = t668;

    // 0xc7ac14642704785b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t669;
    *(uint8_t*)0xc7ac146427047829 = t669;

    // 0xc7ac14642704785d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t670;
    *(uint8_t*)0xc7ac146427047829 = t670;

    // 0xc7ac14642704785f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t671;
    *(uint8_t*)0xc7ac146427047829 = t671;

    // 0xc7ac146427047861: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t672;
    *(uint8_t*)0xc7ac146427047829 = t672;

    // 0xc7ac146427047863: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t673;
    *(uint8_t*)0xc7ac146427047829 = t673;

    // 0xc7ac146427047865: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t674;
    *(uint8_t*)0xc7ac146427047829 = t674;

    // 0xc7ac146427047867: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t675;
    *(uint8_t*)0xc7ac146427047829 = t675;

    // 0xc7ac146427047869: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t676;
    *(uint8_t*)0xc7ac146427047829 = t676;

    // 0xc7ac14642704786b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t677;
    *(uint8_t*)0xc7ac146427047829 = t677;

    // 0xc7ac14642704786d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t678;
    *(uint8_t*)0xc7ac146427047829 = t678;

    // 0xc7ac14642704786f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t679;
    *(uint8_t*)0xc7ac146427047829 = t679;

    // 0xc7ac146427047871: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t680;
    *(uint8_t*)0xc7ac146427047829 = t680;

    // 0xc7ac146427047873: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t681;
    *(uint8_t*)0xc7ac146427047829 = t681;

    // 0xc7ac146427047875: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t682;
    *(uint8_t*)0xc7ac146427047829 = t682;

    // 0xc7ac146427047877: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t683;
    *(uint8_t*)0xc7ac146427047829 = t683;

    // 0xc7ac146427047879: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t684;
    *(uint8_t*)0xc7ac146427047829 = t684;

    // 0xc7ac14642704787b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t685;
    *(uint8_t*)0xc7ac146427047829 = t685;

    // 0xc7ac14642704787d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t686;
    *(uint8_t*)0xc7ac146427047829 = t686;
```
