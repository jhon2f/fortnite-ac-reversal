# Devirtualized pseudocode — chain driver_140455e90

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140455e90` |
| seed | `0xc099dbb744155c9b` |
| insns_emulated | `3562` |
| expected_insns | `908` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xe19d4d24663fe12e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 867 |
| raw mem_writes | 6206 |
| stmts after lifting | 1973 |
| constant-only writes before fold | 1053 |
| constant-only writes after fold  | 1053 |
| byte-stores coalesced | 96 |
| stmts killed by DCE | 512 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.44 |

## Final register state (meta.final_regs)

```
   rax = 0xe19d4d24663fccee
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xe19d4d24663fe130
```

## CSE common sub-expressions

```
    t1 = (v4377 ^ v4373)
    t2 = (v4379 * v4373)
    t3 = (v4390 >> 0x3c)
    t4 = (v4399 >> 0x20)
    t5 = (v4401 >> (zext<64>(extract<7:0>(v4392)) & 0x3f))
    t6 = (v4417 ^ v4415)
    t7 = (v4419 * v4415)
    t8 = (v4430 >> 0x3c)
    t9 = (v4439 >> 0x20)
   t10 = (v4441 >> (zext<64>(extract<7:0>(v4432)) & 0x3f))
   t11 = (v4408 ^ v4386)
   t12 = (v4455 * v4373)
   t13 = (v4448 ^ v4426)
   t14 = (v4466 * v4415)
   t15 = (v4473 ^ v4462)
   t16 = (v4484 + v4477)
   t17 = (v4496 ^ v4494)
   t18 = (v4498 * v4494)
   t19 = (v4509 >> 0x3c)
   t20 = (v4518 >> 0x20)
   t21 = (v4520 >> (zext<64>(extract<7:0>(v4511)) & 0x3f))
   t22 = (v4527 ^ v4505)
   t23 = (v4534 * v4494)
   t24 = (v4541 ^ v4462)
   t25 = (v4552 ^ v4545)
   t26 = (v4563 ^ v4561)
   t27 = (v4565 * v4561)
   t28 = (v4576 >> 0x3c)
   t29 = (v4585 >> 0x20)
   t30 = (v4587 >> (zext<64>(extract<7:0>(v4578)) & 0x3f))
   t31 = (v4594 ^ v4572)
   t32 = (v4601 * v4561)
   t33 = (v4608 ^ v4462)
   t34 = (v4619 ^ v4612)
   t35 = (v4621 | v4554)
   t36 = concat(0x0, ((v4640 == 1) ? 0x1 : 0x0))
   t37 = (v4646 ^ v4644)
   t38 = (v4648 * v4644)
   t39 = (v4659 >> 0x3c)
   t40 = (v4668 >> 0x20)
   t41 = (v4670 >> (zext<64>(extract<7:0>(v4661)) & 0x3f))
   t42 = (v4677 ^ v4655)
   t43 = (v4684 * v4644)
   t44 = (v4691 ^ v4462)
   t45 = concat(0x0, ((v4717 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v4721)
   t47 = (v4722 * v4486)
   t48 = (v4737 ^ v4733)
   t49 = (v4739 * v4733)
   t50 = (v4750 >> 0x3c)
   t51 = (v4759 >> 0x20)
   t52 = (v4761 >> (zext<64>(extract<7:0>(v4752)) & 0x3f))
   t53 = (v4768 ^ v4746)
   t54 = (v4784 ^ v4782)
   t55 = (v4786 * v4782)
   t56 = (v4797 >> 0x3c)
   t57 = (v4806 >> 0x20)
   t58 = (v4808 >> (zext<64>(extract<7:0>(v4799)) & 0x3f))
   t59 = (v4775 * v4733)
   t60 = (v4815 ^ v4793)
   t61 = (v4826 * v4782)
   t62 = (v4833 ^ v4822)
   t63 = (v4846 ^ v4844)
   t64 = (v4850 * v4844)
   t65 = (v4861 >> 0x3c)
   t66 = (v4870 >> 0x20)
   t67 = (v4872 >> (zext<64>(extract<7:0>(v4863)) & 0x3f))
   t68 = (v4886 ^ v4837)
   t69 = (v4879 ^ v4857)
   t70 = (v4895 * v4844)
   t71 = (v4902 ^ v4822)
   t72 = (v4913 ^ v4906)
   t73 = (v4944 - v4729)
   t74 = (v4946 + 0x6501d)
   t75 = (v4915 | v4888)
   t76 = concat(0x0, ((v4971 == 1) ? 0x1 : 0x0))
   t77 = (v4977 ^ v4975)
   t78 = (v4979 * v4975)
   t79 = (v4990 >> 0x3c)
   t80 = (v4999 >> 0x20)
   t81 = (v5001 >> (zext<64>(extract<7:0>(v4992)) & 0x3f))
   t82 = (v5008 ^ v4986)
   t83 = (v5015 * v4975)
   t84 = concat(0x0, (0x1 & ((v4971 == 1) ? 0x1 : 0x0)))
   t85 = (v5022 ^ v4822)
   t86 = concat(0x0, ((v5050 == 1) ? 0x1 : 0x0))
   t87 = zext<?>(v5057)
   t88 = zext<?>(v5060)
   t89 = (v5083 ^ v5081)
   t90 = (v5085 * v5081)
   t91 = (v5096 >> 0x3c)
   t92 = (v5105 >> 0x20)
   t93 = (v5107 >> (zext<64>(extract<7:0>(v5098)) & 0x3f))
   t94 = (v5114 ^ v5092)
   t95 = (v5121 * v5081)
   t96 = (v5128 ^ v4822)
   t97 = (v4962 + v4729)
   t98 = (v5158 - v5150)
   t99 = (v5168 + v5160)
  t100 = (v5170 * v5068)
  t101 = (v5188 ^ v5184)
  t102 = (v5190 * v5184)
  t103 = (v5201 >> 0x3c)
  t104 = (v5210 >> 0x20)
  t105 = (v5212 >> (zext<64>(extract<7:0>(v5203)) & 0x3f))
  t106 = (v5182 + v5150)
  t107 = (v5219 ^ v5197)
  t108 = (v5234 * v5184)
  t109 = (v5247 ^ v5245)
  t110 = (v5251 * v5245)
  t111 = (v5262 >> 0x3c)
  t112 = (v5271 >> 0x20)
  t113 = (v5273 >> (zext<64>(extract<7:0>(v5264)) & 0x3f))
  t114 = (v5280 ^ v5258)
  t115 = (v5287 * v5245)
  t116 = (v5241 ^ v5294)
  t117 = (v5305 ^ v5298)
  t118 = (v5186 ^ v5314)
  t119 = (v5316 * v5314)
  t120 = (v5327 >> 0x3c)
  t121 = (v5336 >> 0x20)
  t122 = (v5338 >> (zext<64>(extract<7:0>(v5329)) & 0x3f))
  t123 = (v5345 ^ v5323)
  t124 = (v5352 * v5314)
  t125 = (v5359 ^ v5294)
  t126 = (v5372 ^ v5370)
  t127 = (v5374 * v5370)
  t128 = (v5385 >> 0x3c)
  t129 = (v5394 >> 0x20)
  t130 = (v5396 >> (zext<64>(extract<7:0>(v5387)) & 0x3f))
  t131 = (v5410 ^ v5363)
  t132 = (v5412 | v5307)
  t133 = (v5403 ^ v5381)
  t134 = (v5426 * v5370)
  t135 = (v5433 ^ v5294)
  t136 = (v5444 ^ v5437)
  t137 = (v5464 - v5226)
  t138 = (v5446 | v5419)
  t139 = concat(0x0, ((v5505 == 1) ? 0x1 : 0x0))
  t140 = (v5513 ^ v5511)
  t141 = (v5515 * v5511)
  t142 = (v5526 >> 0x3c)
  t143 = (v5535 >> 0x20)
  t144 = (v5537 >> (zext<64>(extract<7:0>(v5528)) & 0x3f))
  t145 = (v5544 ^ v5522)
  t146 = (v5571 * v5511)
  t147 = (v5578 ^ v5294)
  t148 = (v5600 - v5466)
  t149 = (v5673 + v5623)
  t150 = (v5855 - v5847)
  t151 = (v6061 - v5466)
  t152 = (v6095 + v6087)
  t153 = (v5847 + v3044)
  t154 = (v6148 - v6146)
  t155 = (v6176 * v6150)
  t156 = (v6146 + v6178)
  t157 = (v6193 - v6191)
  t158 = (v6150 - v6233)
  t159 = -(v6191)
  t160 = (v6309 + v6125)
  t161 = (v6311 + 0x65963)
  t162 = (v6146 - v6356)
  t163 = (v6370 - v6356)
  t164 = (v6450 - v6452)
  t165 = (v6462 | v6167)
  t166 = (v6471 * v6454)
  t167 = (v6452 + v6478)
  t168 = (v6484 - v6478)
  t169 = (v6542 - v6549)
  t170 = (v6559 + v6551)
  t171 = (v6608 & v6610)
  t172 = (v6584 & v6610)
  t173 = (v6633 >> 0x23)
  t174 = zext<?>(v6646)
  t175 = zext<?>(v6662)
  t176 = zext<?>(v6688)
  t177 = (v6689 << 0x23)
  t178 = (v6711 - v6600)
  t179 = (v6169 * v6782)
  t180 = (v6780 + v6790)
  t181 = (v6802 - v6790)
  t182 = (v6782 - v6790)
  t183 = (v6704 - v6635)
  t184 = -(v6896)
  t185 = (v6946 - v6956)
  t186 = (v6958 + v6931)
  t187 = (v6974 + v6966)
  t188 = -(v6956)
  t189 = (v7061 + v5582)
  t190 = (v6054 - v7126)
  t191 = (v7136 + v7128)
  t192 = (v7126 + v7059)
  t193 = (v7154 + v7146)
  t194 = (v7197 * v5061)
  t195 = (v7191 - v7199)
  t196 = (v7211 + v7203)
  t197 = (v7233 + v7225)
  t198 = (v7255 + v7247)
  t199 = (v7269 + v7195)
  t200 = (v6948 + v7199)
  t201 = (v7329 + v7321)
  t202 = (v7331 + v6313)
  t203 = extract<63:56>(v2048)
  t204 = extract<55:48>(v2048)
  t205 = extract<47:40>(v2048)
  t206 = extract<39:32>(v2048)
  t207 = extract<31:24>(v2048)
  t208 = extract<23:16>(v2048)
  t209 = extract<15:8>(v2048)
  t210 = extract<63:56>(v2050)
  t211 = extract<55:48>(v2050)
  t212 = extract<47:40>(v2050)
  t213 = extract<39:32>(v2050)
  t214 = extract<31:24>(v2050)
  t215 = extract<23:16>(v2050)
  t216 = extract<15:8>(v2050)
  t217 = extract<63:56>(v2054)
  t218 = extract<55:48>(v2054)
  t219 = extract<47:40>(v2054)
  t220 = extract<39:32>(v2054)
  t221 = extract<31:24>(v2054)
  t222 = extract<23:16>(v2054)
  t223 = extract<15:8>(v2054)
  t224 = extract<63:56>(v2058)
  t225 = extract<55:48>(v2058)
  t226 = extract<47:40>(v2058)
  t227 = extract<39:32>(v2058)
  t228 = extract<31:24>(v2058)
  t229 = extract<23:16>(v2058)
  t230 = extract<15:8>(v2058)
  t231 = extract<63:56>(v2056)
  t232 = extract<55:48>(v2056)
  t233 = extract<47:40>(v2056)
  t234 = extract<39:32>(v2056)
  t235 = extract<31:24>(v2056)
  t236 = extract<23:16>(v2056)
  t237 = extract<15:8>(v2056)
  t238 = extract<63:56>(v2051)
  t239 = extract<55:48>(v2051)
  t240 = extract<47:40>(v2051)
  t241 = extract<39:32>(v2051)
  t242 = extract<31:24>(v2051)
  t243 = extract<23:16>(v2051)
  t244 = extract<15:8>(v2051)
  t245 = extract<63:56>(v2053)
  t246 = extract<55:48>(v2053)
  t247 = extract<47:40>(v2053)
  t248 = extract<39:32>(v2053)
  t249 = extract<31:24>(v2053)
  t250 = extract<23:16>(v2053)
  t251 = extract<15:8>(v2053)
  t252 = extract<63:56>(v2055)
  t253 = extract<55:48>(v2055)
  t254 = extract<47:40>(v2055)
  t255 = extract<39:32>(v2055)
  t256 = extract<31:24>(v2055)
  t257 = extract<23:16>(v2055)
  t258 = extract<15:8>(v2055)
  t259 = extract<63:56>(v2057)
  t260 = extract<55:48>(v2057)
  t261 = extract<47:40>(v2057)
  t262 = extract<39:32>(v2057)
  t263 = extract<31:24>(v2057)
  t264 = extract<23:16>(v2057)
  t265 = extract<15:8>(v2057)
  t266 = extract<63:56>(v2403)
  t267 = extract<55:48>(v2403)
  t268 = extract<47:40>(v2403)
  t269 = extract<39:32>(v2403)
  t270 = extract<31:24>(v2403)
  t271 = extract<23:16>(v2403)
  t272 = extract<15:8>(v2403)
  t273 = extract<63:56>(v2059)
  t274 = extract<55:48>(v2059)
  t275 = extract<47:40>(v2059)
  t276 = extract<39:32>(v2059)
  t277 = extract<31:24>(v2059)
  t278 = extract<23:16>(v2059)
  t279 = extract<15:8>(v2059)
  t280 = extract<63:56>(v2049)
  t281 = extract<55:48>(v2049)
  t282 = extract<47:40>(v2049)
  t283 = extract<39:32>(v2049)
  t284 = extract<31:24>(v2049)
  t285 = extract<23:16>(v2049)
  t286 = extract<15:8>(v2049)
  t287 = extract<63:56>(v3057)
  t288 = extract<55:48>(v3057)
  t289 = extract<47:40>(v3057)
  t290 = extract<39:32>(v3057)
  t291 = extract<31:24>(v3057)
  t292 = extract<23:16>(v3057)
  t293 = extract<15:8>(v3057)
  t294 = extract<63:56>(v3070)
  t295 = extract<55:48>(v3070)
  t296 = extract<47:40>(v3070)
  t297 = extract<39:32>(v3070)
  t298 = extract<31:24>(v3070)
  t299 = extract<23:16>(v3070)
  t300 = extract<15:8>(v3070)
  t301 = extract<63:56>(v3083)
  t302 = extract<55:48>(v3083)
  t303 = extract<47:40>(v3083)
  t304 = extract<39:32>(v3083)
  t305 = extract<31:24>(v3083)
  t306 = extract<23:16>(v3083)
  t307 = extract<15:8>(v3083)
  t308 = extract<63:56>(v3096)
  t309 = extract<55:48>(v3096)
  t310 = extract<47:40>(v3096)
  t311 = extract<39:32>(v3096)
  t312 = extract<31:24>(v3096)
  t313 = extract<23:16>(v3096)
  t314 = extract<15:8>(v3096)
  t315 = extract<63:56>(v3109)
  t316 = extract<55:48>(v3109)
  t317 = extract<47:40>(v3109)
  t318 = extract<39:32>(v3109)
  t319 = extract<31:24>(v3109)
  t320 = extract<23:16>(v3109)
  t321 = extract<15:8>(v3109)
  t322 = extract<63:56>(v3124)
  t323 = extract<55:48>(v3124)
  t324 = extract<47:40>(v3124)
  t325 = extract<39:32>(v3124)
  t326 = extract<31:24>(v3124)
  t327 = extract<23:16>(v3124)
  t328 = extract<15:8>(v3124)
  t329 = extract<63:56>(v3137)
  t330 = extract<55:48>(v3137)
  t331 = extract<47:40>(v3137)
  t332 = extract<39:32>(v3137)
  t333 = extract<31:24>(v3137)
  t334 = extract<23:16>(v3137)
  t335 = extract<15:8>(v3137)
  t336 = extract<63:56>(v3150)
  t337 = extract<55:48>(v3150)
  t338 = extract<47:40>(v3150)
  t339 = extract<39:32>(v3150)
  t340 = extract<31:24>(v3150)
  t341 = extract<23:16>(v3150)
  t342 = extract<15:8>(v3150)
  t343 = (v4695 - v4702)
  t344 = (extract<31:0>(v4719) & extract<31:0>(v4642))
  t345 = (v5035 - v5042)
  t346 = (0x1 & ((v4971 == 1) ? 0x1 : 0x0))
  t347 = zext<?>(v5056)
  t348 = (extract<31:0>(v5054) & v5057)
  t349 = extract<63:56>(v5061)
  t350 = extract<55:48>(v5061)
  t351 = extract<47:40>(v5061)
  t352 = extract<39:32>(v5061)
  t353 = extract<31:24>(v5060)
  t354 = extract<23:16>(v5060)
  t355 = extract<15:8>(v5060)
  t356 = extract<63:56>(v5132)
  t357 = extract<55:48>(v5132)
  t358 = extract<47:40>(v5132)
  t359 = extract<39:32>(v5132)
  t360 = extract<31:24>(v5132)
  t361 = extract<23:16>(v5132)
  t362 = extract<15:8>(v5132)
  t363 = extract<63:56>(v5582)
  t364 = extract<55:48>(v5582)
  t365 = extract<47:40>(v5582)
  t366 = extract<39:32>(v5582)
  t367 = extract<31:24>(v5582)
  t368 = extract<23:16>(v5582)
  t369 = extract<15:8>(v5582)
  t370 = extract<63:56>(v5466)
  t371 = extract<55:48>(v5466)
  t372 = extract<47:40>(v5466)
  t373 = extract<39:32>(v5466)
  t374 = extract<31:24>(v5466)
  t375 = extract<23:16>(v5466)
  t376 = extract<15:8>(v5466)
  t377 = extract<63:56>(v6313)
  t378 = extract<55:48>(v6313)
  t379 = extract<47:40>(v6313)
  t380 = extract<39:32>(v6313)
  t381 = extract<31:24>(v6313)
  t382 = extract<23:16>(v6313)
  t383 = extract<15:8>(v6313)
  t384 = extract<63:56>(v6301)
  t385 = extract<55:48>(v6301)
  t386 = extract<47:40>(v6301)
  t387 = extract<39:32>(v6301)
  t388 = extract<31:24>(v6301)
  t389 = extract<23:16>(v6301)
  t390 = extract<15:8>(v6301)
  t391 = extract<63:56>(v6431)
  t392 = extract<55:48>(v6431)
  t393 = extract<47:40>(v6431)
  t394 = extract<39:32>(v6431)
  t395 = extract<31:24>(v6431)
  t396 = extract<23:16>(v6431)
  t397 = extract<15:8>(v6431)
  t398 = extract<63:56>(v6521)
  t399 = extract<55:48>(v6521)
  t400 = extract<47:40>(v6521)
  t401 = extract<39:32>(v6521)
  t402 = extract<31:24>(v6521)
  t403 = extract<23:16>(v6521)
  t404 = extract<15:8>(v6521)
  t405 = extract<31:0>(v6637)
  t406 = (v6619 - v6612)
  t407 = (extract<31:0>(v6637) + zext<?>(v6656))
  t408 = (v6662 - (v6646 + zext<?>(v6682)))
  t409 = extract<63:56>(v6757)
  t410 = extract<55:48>(v6757)
  t411 = extract<47:40>(v6757)
  t412 = extract<39:32>(v6757)
  t413 = extract<31:24>(v6757)
  t414 = extract<23:16>(v6757)
  t415 = extract<15:8>(v6757)
  t416 = extract<63:56>(v6844)
  t417 = extract<55:48>(v6844)
  t418 = extract<47:40>(v6844)
  t419 = extract<39:32>(v6844)
  t420 = extract<31:24>(v6844)
  t421 = extract<23:16>(v6844)
  t422 = extract<15:8>(v6844)
  t423 = extract<63:56>(v6875)
  t424 = extract<55:48>(v6875)
  t425 = extract<47:40>(v6875)
  t426 = extract<39:32>(v6875)
  t427 = extract<31:24>(v6875)
  t428 = extract<23:16>(v6875)
  t429 = extract<15:8>(v6875)
  t430 = extract<63:56>(v6910)
  t431 = extract<55:48>(v6910)
  t432 = extract<47:40>(v6910)
  t433 = extract<39:32>(v6910)
  t434 = extract<31:24>(v6910)
  t435 = extract<23:16>(v6910)
  t436 = extract<15:8>(v6910)
  t437 = extract<63:56>(v7038)
  t438 = extract<55:48>(v7038)
  t439 = extract<47:40>(v7038)
  t440 = extract<39:32>(v7038)
  t441 = extract<31:24>(v7038)
  t442 = extract<23:16>(v7038)
  t443 = extract<15:8>(v7038)
  t444 = extract<63:56>(v7168)
  t445 = extract<55:48>(v7168)
  t446 = extract<47:40>(v7168)
  t447 = extract<39:32>(v7168)
  t448 = extract<31:24>(v7168)
  t449 = extract<23:16>(v7168)
  t450 = extract<15:8>(v7168)
  t451 = extract<7:0>(v7407)
  t452 = (0x2 * extract<7:0>(v7407))
  t453 = (0x3 * extract<7:0>(v7407))
  t454 = (0x4 * extract<7:0>(v7407))
  t455 = (0x5 * extract<7:0>(v7407))
  t456 = (0x6 * extract<7:0>(v7407))
  t457 = (0x7 * extract<7:0>(v7407))
  t458 = (0x8 * extract<7:0>(v7407))
  t459 = (0x9 * extract<7:0>(v7407))
  t460 = (0xa * extract<7:0>(v7407))
  t461 = (0xb * extract<7:0>(v7407))
  t462 = (0xc * extract<7:0>(v7407))
  t463 = (0xd * extract<7:0>(v7407))
  t464 = (0xe * extract<7:0>(v7407))
  t465 = (0xf * extract<7:0>(v7407))
  t466 = (0x10 * extract<7:0>(v7407))
  t467 = (0x11 * extract<7:0>(v7407))
  t468 = (0x12 * extract<7:0>(v7407))
  t469 = (0x13 * extract<7:0>(v7407))
  t470 = (0x14 * extract<7:0>(v7407))
  t471 = (0x15 * extract<7:0>(v7407))
  t472 = (0x16 * extract<7:0>(v7407))
  t473 = (0x17 * extract<7:0>(v7407))
  t474 = (0x18 * extract<7:0>(v7407))
  t475 = (0x19 * extract<7:0>(v7407))
  t476 = (0x1a * extract<7:0>(v7407))
  t477 = (0x1b * extract<7:0>(v7407))
  t478 = (0x1c * extract<7:0>(v7407))
  t479 = (0x1d * extract<7:0>(v7407))
  t480 = (0x1e * extract<7:0>(v7407))
  t481 = (0x1f * extract<7:0>(v7407))
  t482 = (0x20 * extract<7:0>(v7407))
  t483 = (0x21 * extract<7:0>(v7407))
  t484 = (0x22 * extract<7:0>(v7407))
  t485 = (0x23 * extract<7:0>(v7407))
  t486 = (0x24 * extract<7:0>(v7407))
  t487 = (0x25 * extract<7:0>(v7407))
  t488 = (0x26 * extract<7:0>(v7407))
  t489 = (0x27 * extract<7:0>(v7407))
  t490 = (0x28 * extract<7:0>(v7407))
  t491 = (0x29 * extract<7:0>(v7407))
  t492 = (0x2a * extract<7:0>(v7407))
  t493 = (0x2b * extract<7:0>(v7407))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140198489: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140a4fca9: mov rbp, rsp
    rbp = v2783;

    // 0x140a4fcb3: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x140a4fcc2: mov r8, qword ptr [r12 + 0x1a0]
    r8 = v2744;

    // 0x140a4fcdc: mov r9, rcx
    r9 = v2837;

    // 0x140a4fd4c: mov r15, r9
    r15 = v2839;

    // 0x140a4fd5d: mov rsi, r8
    rsi = v2818;

    // 0x140a4fd7b: mov rbx, r8
    rbx = v2990;

    // 0x140a4fd82: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x140a4fd97: mov r9, rsi
    r9 = v2959;

    // 0x140a4fdad: mov r8, qword ptr [r12]
    r8 = v2710;

    // 0x140a4fdb8: mov r8, qword ptr [r12 + 8]
    r8 = v2048;

    // 0x140a4fdc4: mov r8, qword ptr [r12 + 0x30]
    r8 = v2050;

    // 0x140a4fdd0: mov r8, qword ptr [r12 + 0x50]
    r8 = v2054;

    // 0x140a4fdd9: mov r8, qword ptr [r12 + 0x88]
    r8 = v2058;

    // 0x140a4fde5: mov r8, qword ptr [r12 + 0xe8]
    r8 = v2051;

    // 0x140a4fdf4: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x140a4fdfc: mov r10, qword ptr [r12 + 0x150]
    r10 = v2403;

    // 0x140a4fe0b: mov r10, qword ptr [r12 + 0x158]
    r10 = v2059;

    // 0x140a4fe17: mov r10, qword ptr [r12 + 0x170]
    r10 = v2049;

    // 0x140a4fe23: mov r10, qword ptr [r12 + 0x198]
    r10 = v2729;

    // 0x140a4fe4d: imul rsi, rbx
    rsi = v3036;

    // 0x140a4fe66: mov rdi, rdx
    rdi = v3244;

    // 0x140a4fea8: add r11, rdx
    r11 = v3219;

    // 0x140a4feaf: sub rax, rdx
    rax = v3322;

    // 0x140a4febf: mov rdx, rcx
    rdx = v3363;

    // 0x140a4fec7: mov rbx, r8
    rbx = v3122;

    // 0x140a4fece: mov r14, r8
    r14 = v3122;

    // 0x140a4fee2: mov rax, r8
    rax = v3411;

    // 0x140a4fef0: mov rcx, r10
    rcx = v3424;

    // 0x140a4ff02: add rcx, rsi
    rcx = v3437;

    // 0x140a4ff05: mov r13, rcx
    r13 = v3452;

    // 0x140a4ff08: add rcx, rax
    rcx = v3417;

    // 0x140a4ff57: mov rdx, rcx
    rdx = v3462;

    // 0x140a4ffb5: mov rax, qword ptr [rbp - 0x48]
    rax = v3122;

    // 0x140a4ffdc: mov r10, rdi
    r10 = v3494;

    // 0x140a5004b: mov r9, rax
    r9 = v3995;

    // 0x140a5004e: mov r8, qword ptr [rbp - 0x48]
    r8 = v3122;

    // 0x140a50052: mov rax, r8
    rax = v4004;

    // 0x140a5006c: mov rsi, rax
    rsi = v4021;

    // 0x140a5006f: mov rcx, rdx
    rcx = v4022;

    // 0x140a5007e: mov rdx, r8
    rdx = v4004;

    // 0x140a50081: mov rax, r8
    rax = v4004;

    // 0x140a5009e: add rax, rsi
    rax = v4026;

    // 0x140a500b0: add rsi, rsi
    rsi = v4101;

    // 0x140a500bd: add rcx, rax
    rcx = v4116;

    // 0x140a500c0: mov rdi, rcx
    rdi = v4118;

    // 0x140a500c3: sub rcx, rsi
    rcx = v4118;

    // 0x140a500cc: mov r8, rax
    r8 = v4083;

    // 0x140a500e0: mov rsi, rax
    rsi = v4083;

    // 0x140a50121: mov rax, r8
    rax = v4270;

    // 0x140a50124: mov r12, qword ptr [rbp - 0x10]
    r12 = v3244;

    // 0x140a50136: mov r11, qword ptr [rbp - 0x30]
    r11 = v3016;

    // 0x140a50147: sub rcx, rax
    rcx = v4316;

    // 0x140a50157: add rax, r9
    rax = v4002;

    // 0x140a5015f: add rdx, rax
    rdx = v4342;

    // 0x140a50173: mov r9, qword ptr [rbp - 0x70]
    r9 = v3150;

    // 0x140a50177: mov rsi, r9
    rsi = v4375;

    // 0x140a5017a: xor rsi, rdx
    rsi = t1;

    // 0x140a5017d: imul rsi, rdx
    rsi = t2;

    // 0x140a50181: mov rcx, rsi
    rcx = v4386;

    // 0x140a50184: shr rcx, 0x3c
    rcx = t3;

    // 0x140a50188: mov rax, rsi
    rax = v4386;

    // 0x140a5018b: shr rax, 0x20
    rax = t4;

    // 0x140a5018f: shr rax, cl
    rax = t5;

    // 0x140a5019c: mov r8, r9
    r8 = v4375;

    // 0x140a5019f: xor r8, rdi
    r8 = t6;

    // 0x140a501a2: imul r8, rdi
    r8 = t7;

    // 0x140a501a6: mov rcx, r8
    rcx = v4426;

    // 0x140a501a9: shr rcx, 0x3c
    rcx = t8;

    // 0x140a501ad: mov r10, r8
    r10 = v4426;

    // 0x140a501b0: shr r10, 0x20
    r10 = t9;

    // 0x140a501b4: shr r10, cl
    r10 = t10;

    // 0x140a501b7: xor rax, rsi
    rax = t11;

    // 0x140a501ba: imul rax, rdx
    rax = t12;

    // 0x140a501be: xor r10, r8
    r10 = t13;

    // 0x140a501c1: imul r10, rdi
    r10 = t14;

    // 0x140a501c5: xor r10, rax
    r10 = t15;

    // 0x140a501d2: add rdx, r10
    rdx = t16;

    // 0x140a501df: mov rdi, r9
    rdi = v4375;

    // 0x140a501e2: xor rdi, rsi
    rdi = t17;

    // 0x140a501e5: imul rdi, rsi
    rdi = t18;

    // 0x140a501e9: mov rcx, rdi
    rcx = v4505;

    // 0x140a501ec: shr rcx, 0x3c
    rcx = t19;

    // 0x140a501f0: mov r8, rdi
    r8 = v4505;

    // 0x140a501f3: shr r8, 0x20
    r8 = t20;

    // 0x140a501f7: shr r8, cl
    r8 = t21;

    // 0x140a501fa: xor r8, rdi
    r8 = t22;

    // 0x140a501fd: imul r8, rsi
    r8 = t23;

    // 0x140a50201: xor r8, rax
    r8 = t24;

    // 0x140a5020e: xor rdi, r8
    rdi = t25;

    // 0x140a5021b: mov r8, r9
    r8 = v4375;

    // 0x140a5021e: xor r8, rsi
    r8 = t26;

    // 0x140a50221: imul r8, rsi
    r8 = t27;

    // 0x140a50225: mov rcx, r8
    rcx = v4572;

    // 0x140a50228: shr rcx, 0x3c
    rcx = t28;

    // 0x140a5022c: mov r10, r8
    r10 = v4572;

    // 0x140a5022f: shr r10, 0x20
    r10 = t29;

    // 0x140a50233: shr r10, cl
    r10 = t30;

    // 0x140a50236: xor r10, r8
    r10 = t31;

    // 0x140a50239: imul r10, rsi
    r10 = t32;

    // 0x140a5023d: xor r10, rax
    r10 = t33;

    // 0x140a5024a: xor rcx, r10
    rcx = t34;

    // 0x140a5024f: or rcx, rdi
    rcx = t35;

    // 0x140a50252: sete sil
    rsi = t36;

    // 0x140a50260: mov r8, r9
    r8 = v4375;

    // 0x140a50263: xor r8, rdi
    r8 = t37;

    // 0x140a50266: imul r8, rdi
    r8 = t38;

    // 0x140a5026a: mov rcx, r8
    rcx = v4655;

    // 0x140a5026d: shr rcx, 0x3c
    rcx = t39;

    // 0x140a50271: mov r10, r8
    r10 = v4655;

    // 0x140a50274: shr r10, 0x20
    r10 = t40;

    // 0x140a50278: shr r10, cl
    r10 = t41;

    // 0x140a5027b: xor r10, r8
    r10 = t42;

    // 0x140a5027e: imul r10, rdi
    r10 = t43;

    // 0x140a50282: xor r10, rax
    r10 = t44;

    // 0x140a50294: sete al
    rax = t45;

    // 0x140a50297: and eax, esi
    rax = t46;

    // 0x140a50299: imul rax, rdx
    rax = t47;

    // 0x140a502a7: mov r9, qword ptr [rbp - 0x40]
    r9 = v3137;

    // 0x140a502ab: mov rdi, r9
    rdi = v4735;

    // 0x140a502ae: xor rdi, rsi
    rdi = t48;

    // 0x140a502b1: imul rdi, rsi
    rdi = t49;

    // 0x140a502b5: mov rcx, rdi
    rcx = v4746;

    // 0x140a502b8: shr rcx, 0x3c
    rcx = t50;

    // 0x140a502bc: mov rdx, rdi
    rdx = v4746;

    // 0x140a502bf: shr rdx, 0x20
    rdx = t51;

    // 0x140a502c3: shr rdx, cl
    rdx = t52;

    // 0x140a502c6: xor rdx, rdi
    rdx = t53;

    // 0x140a502d3: mov r10, r9
    r10 = v4735;

    // 0x140a502d6: xor r10, r8
    r10 = t54;

    // 0x140a502d9: imul r10, r8
    r10 = t55;

    // 0x140a502dd: mov rcx, r10
    rcx = v4793;

    // 0x140a502e0: shr rcx, 0x3c
    rcx = t56;

    // 0x140a502e4: mov rdi, r10
    rdi = v4793;

    // 0x140a502e7: shr rdi, 0x20
    rdi = t57;

    // 0x140a502eb: shr rdi, cl
    rdi = t58;

    // 0x140a502ee: imul rdx, rsi
    rdx = t59;

    // 0x140a502f2: xor rdi, r10
    rdi = t60;

    // 0x140a502f5: imul rdi, r8
    rdi = t61;

    // 0x140a502f9: xor rdi, rdx
    rdi = t62;

    // 0x140a50306: mov r8, r9
    r8 = v4735;

    // 0x140a50309: mov r14, r9
    r14 = v4735;

    // 0x140a5030c: xor r8, rsi
    r8 = t63;

    // 0x140a5030f: imul r8, rsi
    r8 = t64;

    // 0x140a50313: mov rcx, r8
    rcx = v4857;

    // 0x140a50316: shr rcx, 0x3c
    rcx = t65;

    // 0x140a5031a: mov r10, r8
    r10 = v4857;

    // 0x140a5031d: shr r10, 0x20
    r10 = t66;

    // 0x140a50321: shr r10, cl
    r10 = t67;

    // 0x140a5032e: xor rcx, rdi
    rcx = t68;

    // 0x140a50331: xor r10, r8
    r10 = t69;

    // 0x140a50334: imul r10, rsi
    r10 = t70;

    // 0x140a50338: xor r10, rdx
    r10 = t71;

    // 0x140a50345: xor rdi, r10
    rdi = t72;

    // 0x140a5034b: mov r9, qword ptr [rbp - 0x20]
    r9 = v2990;

    // 0x140a50360: sub rsi, rax
    rsi = t73;

    // 0x140a50363: add rsi, 0x6501d
    rsi = t74;

    // 0x140a5036a: imul rsi, r8
    rsi = v4954;

    // 0x140a5036e: or rdi, rcx
    rdi = t75;

    // 0x140a50371: sete bl
    rbx = t76;

    // 0x140a5037e: mov r8, r14
    r8 = v4848;

    // 0x140a50381: xor r8, rdi
    r8 = t77;

    // 0x140a50384: imul r8, rdi
    r8 = t78;

    // 0x140a50388: mov rcx, r8
    rcx = v4986;

    // 0x140a5038b: shr rcx, 0x3c
    rcx = t79;

    // 0x140a5038f: mov r10, r8
    r10 = v4986;

    // 0x140a50392: shr r10, 0x20
    r10 = t80;

    // 0x140a50396: shr r10, cl
    r10 = t81;

    // 0x140a50399: xor r10, r8
    r10 = t82;

    // 0x140a5039c: imul r10, rdi
    r10 = t83;

    // 0x140a503a0: mov r8, r9
    r8 = v4924;

    // 0x140a503a3: and r8b, bl
    r8 = t84;

    // 0x140a503a6: xor r10, rdx
    r10 = t85;

    // 0x140a503bb: sete dil
    rdi = t86;

    // 0x140a503bf: movzx ecx, r8b
    rcx = t87;

    // 0x140a503c3: and edi, ecx
    rdi = t88;

    // 0x140a503c5: mov r9, rdi
    r9 = v5061;

    // 0x140a503d6: mov r8, r14
    r8 = v4848;

    // 0x140a503d9: xor r8, rdi
    r8 = t89;

    // 0x140a503dc: imul r8, rdi
    r8 = t90;

    // 0x140a503e0: mov rcx, r8
    rcx = v5092;

    // 0x140a503e3: shr rcx, 0x3c
    rcx = t91;

    // 0x140a503e7: mov r10, r8
    r10 = v5092;

    // 0x140a503ea: shr r10, 0x20
    r10 = t92;

    // 0x140a503ee: shr r10, cl
    r10 = t93;

    // 0x140a503f1: xor r10, r8
    r10 = t94;

    // 0x140a503f4: imul r10, rdi
    r10 = t95;

    // 0x140a503f8: xor r10, rdx
    r10 = t96;

    // 0x140a50402: add rsi, rax
    rsi = t97;

    // 0x140a50405: mov rax, r10
    rax = v5132;

    // 0x140a50408: sub rax, rsi
    rax = t98;

    // 0x140a50415: add rcx, rax
    rcx = t99;

    // 0x140a50418: imul rcx, r9
    rcx = t100;

    // 0x140a5041c: mov rbx, rcx
    rbx = v5178;

    // 0x140a50429: mov r8, qword ptr [rbp - 0x60]
    r8 = v3096;

    // 0x140a5042d: mov rdx, r8
    rdx = v5186;

    // 0x140a50430: xor rdx, rax
    rdx = t101;

    // 0x140a50433: imul rdx, rax
    rdx = t102;

    // 0x140a50437: mov rcx, rdx
    rcx = v5197;

    // 0x140a5043a: shr rcx, 0x3c
    rcx = t103;

    // 0x140a5043e: mov rdi, rdx
    rdi = v5197;

    // 0x140a50441: shr rdi, 0x20
    rdi = t104;

    // 0x140a50445: shr rdi, cl
    rdi = t105;

    // 0x140a50448: add rbx, rsi
    rbx = t106;

    // 0x140a5044b: xor rdi, rdx
    rdi = t107;

    // 0x140a5044e: imul rdi, rax
    rdi = t108;

    // 0x140a5045c: mov rsi, r8
    rsi = v5186;

    // 0x140a5045f: mov r9, r8
    r9 = v5186;

    // 0x140a50462: xor rsi, rdx
    rsi = t109;

    // 0x140a50465: imul rsi, rdx
    rsi = t110;

    // 0x140a50469: mov rcx, rsi
    rcx = v5258;

    // 0x140a5046c: shr rcx, 0x3c
    rcx = t111;

    // 0x140a50470: mov rax, rsi
    rax = v5258;

    // 0x140a50473: shr rax, 0x20
    rax = t112;

    // 0x140a50477: shr rax, cl
    rax = t113;

    // 0x140a5047a: xor rax, rsi
    rax = t114;

    // 0x140a5047d: imul rax, rdx
    rax = t115;

    // 0x140a50481: xor rdi, rax
    rdi = t116;

    // 0x140a5048e: xor rdx, rdi
    rdx = t117;

    // 0x140a5049b: xor r8, rdi
    r8 = t118;

    // 0x140a5049e: imul r8, rdi
    r8 = t119;

    // 0x140a504a2: mov rcx, r8
    rcx = v5323;

    // 0x140a504a5: shr rcx, 0x3c
    rcx = t120;

    // 0x140a504a9: mov rsi, r8
    rsi = v5323;

    // 0x140a504ac: shr rsi, 0x20
    rsi = t121;

    // 0x140a504b0: shr rsi, cl
    rsi = t122;

    // 0x140a504b3: xor rsi, r8
    rsi = t123;

    // 0x140a504b6: imul rsi, rdi
    rsi = t124;

    // 0x140a504ba: xor rsi, rax
    rsi = t125;

    // 0x140a504c7: mov r8, r9
    r8 = v5249;

    // 0x140a504ca: xor r8, rdi
    r8 = t126;

    // 0x140a504cd: imul r8, rdi
    r8 = t127;

    // 0x140a504d1: mov rcx, r8
    rcx = v5381;

    // 0x140a504d4: shr rcx, 0x3c
    rcx = t128;

    // 0x140a504d8: mov r10, r8
    r10 = v5381;

    // 0x140a504db: shr r10, 0x20
    r10 = t129;

    // 0x140a504df: shr r10, cl
    r10 = t130;

    // 0x140a504ec: xor rcx, rsi
    rcx = t131;

    // 0x140a504ef: or rcx, rdx
    rcx = t132;

    // 0x140a504f2: xor r10, r8
    r10 = t133;

    // 0x140a504f5: imul r10, rdi
    r10 = t134;

    // 0x140a504f9: xor r10, rax
    r10 = t135;

    // 0x140a50506: xor rdx, r10
    rdx = t136;

    // 0x140a50509: mov rdi, r12
    rdi = v4291;

    // 0x140a5051b: mov r10, rbx
    r10 = v5226;

    // 0x140a5051e: sub r14, rbx
    r14 = t137;

    // 0x140a5052f: or rdx, rcx
    rdx = t138;

    // 0x140a50532: sete sil
    rsi = t139;

    // 0x140a50536: mov r8, rsi
    r8 = v5507;

    // 0x140a50543: mov rsi, r9
    rsi = v5249;

    // 0x140a50546: xor rsi, rdx
    rsi = t140;

    // 0x140a50549: imul rsi, rdx
    rsi = t141;

    // 0x140a5054d: mov rcx, rsi
    rcx = v5522;

    // 0x140a50550: shr rcx, 0x3c
    rcx = t142;

    // 0x140a50554: mov r9, rsi
    r9 = v5522;

    // 0x140a50557: shr r9, 0x20
    r9 = t143;

    // 0x140a5055b: shr r9, cl
    r9 = t144;

    // 0x140a50561: mov rbx, r8
    rbx = v5551;

    // 0x140a50568: xor r9, rsi
    r9 = t145;

    // 0x140a5056b: imul r9, rdx
    r9 = t146;

    // 0x140a5056f: xor r9, rax
    r9 = t147;

    // 0x140a50579: mov rdx, r9
    rdx = v5582;

    // 0x140a5057c: sub rdx, r10
    rdx = t148;

    // 0x140a5057f: mov r8, r10
    r8 = v5466;

    // 0x140a50589: sub rdx, r14
    rdx = v5602;

    // 0x140a50596: mov rax, qword ptr [rbp - 0x68]
    rax = v3202;

    // 0x140a5059a: mov r12, rax
    r12 = v5633;

    // 0x140a5059d: xor r12, rdi
    r12 = v5631;

    // 0x140a505a4: mov rcx, r12
    rcx = v5644;

    // 0x140a505ab: mov rsi, r12
    rsi = v5644;

    // 0x140a505bf: add r10, rdx
    r10 = t149;

    // 0x140a505d3: mov rdi, rax
    rdi = v5633;

    // 0x140a505d6: xor rdi, rdx
    rdi = v5694;

    // 0x140a505dd: mov rcx, rdi
    rcx = v5705;

    // 0x140a505e4: mov r12, rdi
    r12 = v5705;

    // 0x140a5060f: mov r12, rax
    r12 = v5633;

    // 0x140a50612: mov r15, rax
    r15 = v5633;

    // 0x140a50615: xor r12, rdx
    r12 = v5761;

    // 0x140a5061c: mov rcx, r12
    rcx = v5774;

    // 0x140a50623: mov r13, r12
    r13 = v5774;

    // 0x140a5064b: mov rbx, qword ptr [rbp - 0x28]
    rbx = v2839;

    // 0x140a50656: add r9, r8
    r9 = v5610;

    // 0x140a50663: sub r12, r9
    r12 = t150;

    // 0x140a50683: mov rdx, r15
    rdx = v5765;

    // 0x140a50686: mov r8, r15
    r8 = v5765;

    // 0x140a50689: xor rdx, r13
    rdx = v5891;

    // 0x140a50690: mov rcx, rdx
    rcx = v5904;

    // 0x140a50697: mov rax, rdx
    rax = v5904;

    // 0x140a5069e: shr rax, cl
    rax = v5919;

    // 0x140a506a1: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3334;

    // 0x140a506a5: mov r11, qword ptr [rbp - 0xc8]
    r11 = v3470;

    // 0x140a506ac: mov r15, qword ptr [rbp - 0xa8]
    r15 = v4354;

    // 0x140a506dc: mov r13, rdx
    r13 = v5996;

    // 0x140a506e9: xor r8, rax
    r8 = v6005;

    // 0x140a506f0: mov rcx, r8
    rcx = v6014;

    // 0x140a506f7: mov rbx, r8
    rbx = v6014;

    // 0x140a5070b: mov rax, rbx
    rax = v6054;

    // 0x140a5070e: sub rax, qword ptr [rbp - 0x98]
    rax = t151;

    // 0x140a50715: sub rax, r14
    rax = v6063;

    // 0x140a50718: sub rax, r10
    rax = v6071;

    // 0x140a5071b: sub rax, r12
    rax = v6079;

    // 0x140a50728: add rcx, rax
    rcx = t152;

    // 0x140a5072b: add r9, qword ptr [rbp - 0x88]
    r9 = t153;

    // 0x140a50732: add r9, r12
    r9 = v6105;

    // 0x140a50739: add r9, rcx
    r9 = v6113;

    // 0x140a5073c: mov r10, qword ptr [rbp - 0x30]
    r10 = v3016;

    // 0x140a50748: mov r11, qword ptr [rbp - 0x40]
    r11 = v3137;

    // 0x140a5074c: mov r14, qword ptr [rbp - 0xd8]
    r14 = v3057;

    // 0x140a50753: sub r14, r11
    r14 = t154;

    // 0x140a5075c: mov r12, qword ptr [rbp - 0x58]
    r12 = v5061;

    // 0x140a50760: or rdi, r12
    rdi = v6167;

    // 0x140a50763: mov rdx, rdi
    rdx = v6169;

    // 0x140a50766: imul rdx, r14
    rdx = t155;

    // 0x140a5076a: mov rax, qword ptr [rbp - 0x10]
    rax = v5551;

    // 0x140a5076e: or rax, qword ptr [rbp - 0x20]
    rax = v5476;

    // 0x140a50772: lea r8, [r11 + rdx]
    r8 = t156;

    // 0x140a50776: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3083;

    // 0x140a5077a: sub rsi, r8
    rsi = t157;

    // 0x140a5078a: mov r10, qword ptr [rbp - 0x78]
    r10 = v3189;

    // 0x140a50791: add rdx, rsi
    rdx = v6178;

    // 0x140a50794: sub r14, rdx
    r14 = t158;

    // 0x140a50797: sub r10, r8
    r10 = t159;

    // 0x140a5079a: sub r10, rsi
    r10 = v6249;

    // 0x140a5079d: add rsi, r8
    rsi = v6191;

    // 0x140a507a0: mov r15, qword ptr [rbp - 0x50]
    r15 = v5865;

    // 0x140a507a8: mov rcx, r14
    rcx = v6241;

    // 0x140a507ab: sub rcx, r10
    rcx = v6279;

    // 0x140a507ae: add rsi, r10
    rsi = v6265;

    // 0x140a507b5: add rsi, rcx
    rsi = v6289;

    // 0x140a507c2: lea rdx, [rcx + r9]
    rdx = t160;

    // 0x140a507c6: add rdx, 0x65963
    rdx = t161;

    // 0x140a507d1: mov r14, qword ptr [rbp - 0xd0]
    r14 = v2673;

    // 0x140a507df: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3070;

    // 0x140a507e6: sub r11, rcx
    r11 = t162;

    // 0x140a507ed: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3096;

    // 0x140a507f1: sub rsi, rcx
    rsi = t163;

    // 0x140a507f4: sub rsi, r11
    rsi = v6372;

    // 0x140a507fb: add rsi, r11
    rsi = v6366;

    // 0x140a507fe: add rcx, rsi
    rcx = v6356;

    // 0x140a5080c: add rsi, rcx
    rsi = v6400;

    // 0x140a50813: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3083;

    // 0x140a50817: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v3163;

    // 0x140a5081e: sub rcx, rsi
    rcx = t164;

    // 0x140a50821: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4926;

    // 0x140a50825: or rdx, r12
    rdx = t165;

    // 0x140a50828: or rdx, rax
    rdx = v6464;

    // 0x140a5082b: imul rdx, rcx
    rdx = t166;

    // 0x140a5082f: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3176;

    // 0x140a50839: add rsi, rdx
    rsi = t167;

    // 0x140a5083c: sub rcx, rdx
    rcx = t168;

    // 0x140a5083f: mov rdx, r13
    rdx = v6003;

    // 0x140a50842: or rdx, r15
    rdx = v6273;

    // 0x140a50849: add rcx, rsi
    rcx = v6492;

    // 0x140a5085e: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3109;

    // 0x140a50865: sub r8, rcx
    r8 = t169;

    // 0x140a50872: add rsi, r8
    rsi = t170;

    // 0x140a50875: mov r9, qword ptr [rbp - 0x78]
    r9 = v3189;

    // 0x140a50879: mov r11, r9
    r11 = v6569;

    // 0x140a5087c: mov r13, qword ptr [rbp - 0x100]
    r13 = v3124;

    // 0x140a50883: or r11, r13
    r11 = v6573;

    // 0x140a50886: lea r8, [r9 + r13]
    r8 = v6573;

    // 0x140a5088a: mov r10, r8
    r10 = v6582;

    // 0x140a50894: mov r15, rax
    r15 = v6184;

    // 0x140a50897: add rcx, rsi
    rcx = v6549;

    // 0x140a5089a: mov rax, r13
    rax = v6573;

    // 0x140a508a7: and rax, r11
    rax = t171;

    // 0x140a508aa: and r10, r11
    r10 = t172;

    // 0x140a508b1: mov r12, r13
    r12 = v6573;

    // 0x140a508b4: mov r11, r13
    r11 = v6573;

    // 0x140a508b7: shr r12, 0x23
    r12 = t173;

    // 0x140a508be: or r13d, r12d
    r13 = t174;

    // 0x140a508c4: adc r9d, r12d
    r9 = t175;

    // 0x140a508d7: sbb r9d, r13d
    r9 = t176;

    // 0x140a508da: shl r9, 0x23
    r9 = t177;

    // 0x140a508de: or r9, r8
    r9 = v6697;

    // 0x140a508e1: mov r8, r9
    r8 = v6704;

    // 0x140a508e4: sub r8, rcx
    r8 = t178;

    // 0x140a508e7: mov r13, qword ptr [rbp - 0x50]
    r13 = v5865;

    // 0x140a508ef: add rcx, r8
    rcx = v6600;

    // 0x140a508f2: add r8, rsi
    r8 = v6594;

    // 0x140a508f8: mov r12, qword ptr [rbp - 0x38]
    r12 = v6003;

    // 0x140a50900: add r8, rcx
    r8 = v6727;

    // 0x140a5090a: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3122;

    // 0x140a5090e: mov rsi, rcx
    rsi = v6776;

    // 0x140a50911: mov rax, qword ptr [rbp - 0xb8]
    rax = v4002;

    // 0x140a5091b: imul rdi, rsi
    rdi = t179;

    // 0x140a5091f: add rax, rdi
    rax = t180;

    // 0x140a50922: mov r8, qword ptr [rbp - 0xc0]
    r8 = v4270;

    // 0x140a50929: sub r8, rdi
    r8 = t181;

    // 0x140a5092c: sub rsi, rdi
    rsi = t182;

    // 0x140a50933: add rax, r8
    rax = v6794;

    // 0x140a50936: sub rsi, r8
    rsi = v6812;

    // 0x140a5093d: add rsi, rax
    rsi = v6824;

    // 0x140a50947: sub r9, r11
    r9 = t183;

    // 0x140a5094e: add r9, r11
    r9 = v6635;

    // 0x140a50958: mov rax, rcx
    rax = v6776;

    // 0x140a5095b: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3137;

    // 0x140a5095f: sub rax, rsi
    rax = t184;

    // 0x140a50966: add rax, rsi
    rax = v6896;

    // 0x140a50988: mov rdi, qword ptr [rbp - 0x18]
    rdi = v4926;

    // 0x140a5098c: imul rax, rdi
    rax = v6938;

    // 0x140a50990: mov rsi, qword ptr [rbp - 0x90]
    rsi = v2805;

    // 0x140a5099a: mov r8, qword ptr [rbp - 0x70]
    r8 = v3150;

    // 0x140a5099e: sub rsi, r8
    rsi = t185;

    // 0x140a509a1: add rsi, rdx
    rsi = t186;

    // 0x140a509ae: add rdx, rsi
    rdx = t187;

    // 0x140a509b5: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3202;

    // 0x140a509b9: sub rsi, r8
    rsi = t188;

    // 0x140a509bc: sub rsi, rdx
    rsi = v6990;

    // 0x140a509c3: add rsi, rdx
    rsi = v6984;

    // 0x140a509c6: add r8, rsi
    r8 = v6956;

    // 0x140a509d0: add rsi, r8
    rsi = v7018;

    // 0x140a509e4: mov r9, qword ptr [rbp - 0x88]
    r9 = v3044;

    // 0x140a509ee: add rdx, qword ptr [rbp - 0xa0]
    rdx = t189;

    // 0x140a509f5: mov r10, qword ptr [rbp - 0x10]
    r10 = v5551;

    // 0x140a50a07: sub rsi, rdx
    rsi = v7083;

    // 0x140a50a14: add r8, rdx
    r8 = v7093;

    // 0x140a50a1b: add r8, rsi
    r8 = v7095;

    // 0x140a50a25: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v5132;

    // 0x140a50a2c: sub rbx, rcx
    rbx = t190;

    // 0x140a50a39: add rdx, rbx
    rdx = t191;

    // 0x140a50a3c: add rcx, r9
    rcx = t192;

    // 0x140a50a49: add rsi, rcx
    rsi = t193;

    // 0x140a50a50: add rsi, rdx
    rsi = v7156;

    // 0x140a50a64: mov r9, rdi
    r9 = v6940;

    // 0x140a50a67: imul r9, rcx
    r9 = v7187;

    // 0x140a50a79: imul rdx, qword ptr [rbp - 0x58]
    rdx = t194;

    // 0x140a50a7e: sub r9, rdx
    r9 = t195;

    // 0x140a50a8b: add rsi, r9
    rsi = t196;

    // 0x140a50a93: sub r9, rsi
    r9 = v7203;

    // 0x140a50aa0: add rdi, r9
    rdi = t197;

    // 0x140a50aa7: sub r9, rdi
    r9 = v7225;

    // 0x140a50ab4: add r8, r9
    r8 = t198;

    // 0x140a50abb: sub r9, r8
    r9 = v7247;

    // 0x140a50abe: add r9, rcx
    r9 = t199;

    // 0x140a50ac5: add rax, rdx
    rax = t200;

    // 0x140a50ac8: add rax, rsi
    rax = v7289;

    // 0x140a50acb: add rax, rdi
    rax = v7297;

    // 0x140a50ace: add rax, r8
    rax = v7305;

    // 0x140a50ad1: add rax, r9
    rax = v7313;

    // 0x140a50ade: add rdx, rax
    rdx = t201;

    // 0x140a50ae1: add rdx, qword ptr [rbp - 0x28]
    rdx = t202;

    // 0x140a50ae5: mov r12, r14
    r12 = v6332;

    // 0x140a50aef: pop rbp
    rbp = v2057;

    // 0x1404846ac: mov rsp, r12
    rsp = v7347;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6301;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6431;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6521;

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
    r9 = v6757;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6844;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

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
    rbx = v6875;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6910;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7038;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1404846bc: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t203;
    *(uint8_t*)0x7fff001fee4e = t204;
    *(uint8_t*)0x7fff001fee4d = t205;
    *(uint8_t*)0x7fff001fee4c = t206;
    *(uint8_t*)0x7fff001fee4b = t207;
    *(uint8_t*)0x7fff001fee4a = t208;
    *(uint8_t*)0x7fff001fee49 = t209;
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
    *(uint8_t*)0x7fff001fee77 = t210;
    *(uint8_t*)0x7fff001fee76 = t211;
    *(uint8_t*)0x7fff001fee75 = t212;
    *(uint8_t*)0x7fff001fee74 = t213;
    *(uint8_t*)0x7fff001fee73 = t214;
    *(uint8_t*)0x7fff001fee72 = t215;
    *(uint8_t*)0x7fff001fee71 = t216;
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
    *(uint8_t*)0x7fff001fee97 = t217;
    *(uint8_t*)0x7fff001fee96 = t218;
    *(uint8_t*)0x7fff001fee95 = t219;
    *(uint8_t*)0x7fff001fee94 = t220;
    *(uint8_t*)0x7fff001fee93 = t221;
    *(uint8_t*)0x7fff001fee92 = t222;
    *(uint8_t*)0x7fff001fee91 = t223;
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
    *(uint8_t*)0x7fff001feecf = t224;
    *(uint8_t*)0x7fff001feece = t225;
    *(uint8_t*)0x7fff001feecd = t226;
    *(uint8_t*)0x7fff001feecc = t227;
    *(uint8_t*)0x7fff001feecb = t228;
    *(uint8_t*)0x7fff001feeca = t229;
    *(uint8_t*)0x7fff001feec9 = t230;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t231;
    *(uint8_t*)0x7fff001fee26 = t232;
    *(uint8_t*)0x7fff001fee25 = t233;
    *(uint8_t*)0x7fff001fee24 = t234;
    *(uint8_t*)0x7fff001fee23 = t235;
    *(uint8_t*)0x7fff001fee22 = t236;
    *(uint8_t*)0x7fff001fee21 = t237;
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
    *(uint8_t*)0x7fff001fef2f = t238;
    *(uint8_t*)0x7fff001fef2e = t239;
    *(uint8_t*)0x7fff001fef2d = t240;
    *(uint8_t*)0x7fff001fef2c = t241;
    *(uint8_t*)0x7fff001fef2b = t242;
    *(uint8_t*)0x7fff001fef2a = t243;
    *(uint8_t*)0x7fff001fef29 = t244;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t245;
    *(uint8_t*)0x7fff001fef3e = t246;
    *(uint8_t*)0x7fff001fef3d = t247;
    *(uint8_t*)0x7fff001fef3c = t248;
    *(uint8_t*)0x7fff001fef3b = t249;
    *(uint8_t*)0x7fff001fef3a = t250;
    *(uint8_t*)0x7fff001fef39 = t251;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t252;
    *(uint8_t*)0x7fff001fef46 = t253;
    *(uint8_t*)0x7fff001fef45 = t254;
    *(uint8_t*)0x7fff001fef44 = t255;
    *(uint8_t*)0x7fff001fef43 = t256;
    *(uint8_t*)0x7fff001fef42 = t257;
    *(uint8_t*)0x7fff001fef41 = t258;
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
    *(uint8_t*)0x7fff001fef67 = t259;
    *(uint8_t*)0x7fff001fef66 = t260;
    *(uint8_t*)0x7fff001fef65 = t261;
    *(uint8_t*)0x7fff001fef64 = t262;
    *(uint8_t*)0x7fff001fef63 = t263;
    *(uint8_t*)0x7fff001fef62 = t264;
    *(uint8_t*)0x7fff001fef61 = t265;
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
    *(uint8_t*)0x7fff001fef97 = t266;
    *(uint8_t*)0x7fff001fef96 = t267;
    *(uint8_t*)0x7fff001fef95 = t268;
    *(uint8_t*)0x7fff001fef94 = t269;
    *(uint8_t*)0x7fff001fef93 = t270;
    *(uint8_t*)0x7fff001fef92 = t271;
    *(uint8_t*)0x7fff001fef91 = t272;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t273;
    *(uint8_t*)0x7fff001fef9e = t274;
    *(uint8_t*)0x7fff001fef9d = t275;
    *(uint8_t*)0x7fff001fef9c = t276;
    *(uint8_t*)0x7fff001fef9b = t277;
    *(uint8_t*)0x7fff001fef9a = t278;
    *(uint8_t*)0x7fff001fef99 = t279;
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
    *(uint8_t*)0x7fff001fefb7 = t280;
    *(uint8_t*)0x7fff001fefb6 = t281;
    *(uint8_t*)0x7fff001fefb5 = t282;
    *(uint8_t*)0x7fff001fefb4 = t283;
    *(uint8_t*)0x7fff001fefb3 = t284;
    *(uint8_t*)0x7fff001fefb2 = t285;
    *(uint8_t*)0x7fff001fefb1 = t286;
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

    // 0x140455ea7: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14019849a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401984a8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1401984bd: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x140a4fca8: push rbp
    *(uint8_t*)0x7fff001fee37 = t259;
    *(uint8_t*)0x7fff001fee36 = t260;
    *(uint8_t*)0x7fff001fee35 = t261;
    *(uint8_t*)0x7fff001fee34 = t262;
    *(uint8_t*)0x7fff001fee33 = t263;
    *(uint8_t*)0x7fff001fee32 = t264;
    *(uint8_t*)0x7fff001fee31 = t265;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140a4fcbb: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x40;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x3d;
    *(uint64_t*)0x7fff001feda0 = v2805;

    // 0x140a4fcd6: cmp r8, rax
    *(bytes<0>*)<sym> = 0xc1eb606042cd3e02;

    // 0x140a4fd4f: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v2839;

    // 0x140a4fd60: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x1100e724d586d92b;

    // 0x140a4fd63: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x140a4fd74: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x1100e724d586d92c;

    // 0x140a4fd7e: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v2990;

    // 0x140a4fdb1: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x45;
    *(uint8_t*)0x7fff001fedae = 0x8f;
    *(uint8_t*)0x7fff001fedad = 0x64;
    *(uint8_t*)0x7fff001fedac = 0xad;
    *(uint8_t*)0x7fff001fedab = 0x94;
    *(uint8_t*)0x7fff001fedaa = 0xab;
    *(uint8_t*)0x7fff001feda9 = 0x10;
    *(uint64_t*)0x7fff001feda8 = v3044;

    // 0x140a4fdbd: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = t287;
    *(uint8_t*)0x7fff001fed5e = t288;
    *(uint8_t*)0x7fff001fed5d = t289;
    *(uint8_t*)0x7fff001fed5c = t290;
    *(uint8_t*)0x7fff001fed5b = t291;
    *(uint8_t*)0x7fff001fed5a = t292;
    *(uint8_t*)0x7fff001fed59 = t293;
    *(uint64_t*)0x7fff001fed58 = v3057;

    // 0x140a4fdc9: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = t294;
    *(uint8_t*)0x7fff001fed56 = t295;
    *(uint8_t*)0x7fff001fed55 = t296;
    *(uint8_t*)0x7fff001fed54 = t297;
    *(uint8_t*)0x7fff001fed53 = t298;
    *(uint8_t*)0x7fff001fed52 = t299;
    *(uint8_t*)0x7fff001fed51 = t300;
    *(uint64_t*)0x7fff001fed50 = v3070;

    // 0x140a4fdd5: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = t301;
    *(uint8_t*)0x7fff001fedb6 = t302;
    *(uint8_t*)0x7fff001fedb5 = t303;
    *(uint8_t*)0x7fff001fedb4 = t304;
    *(uint8_t*)0x7fff001fedb3 = t305;
    *(uint8_t*)0x7fff001fedb2 = t306;
    *(uint8_t*)0x7fff001fedb1 = t307;
    *(uint64_t*)0x7fff001fedb0 = v3083;

    // 0x140a4fde1: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t308;
    *(uint8_t*)0x7fff001fedd6 = t309;
    *(uint8_t*)0x7fff001fedd5 = t310;
    *(uint8_t*)0x7fff001fedd4 = t311;
    *(uint8_t*)0x7fff001fedd3 = t312;
    *(uint8_t*)0x7fff001fedd2 = t313;
    *(uint8_t*)0x7fff001fedd1 = t314;
    *(uint64_t*)0x7fff001fedd0 = v3096;

    // 0x140a4fded: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = t315;
    *(uint8_t*)0x7fff001fed3e = t316;
    *(uint8_t*)0x7fff001fed3d = t317;
    *(uint8_t*)0x7fff001fed3c = t318;
    *(uint8_t*)0x7fff001fed3b = t319;
    *(uint8_t*)0x7fff001fed3a = t320;
    *(uint8_t*)0x7fff001fed39 = t321;
    *(uint64_t*)0x7fff001fed38 = v3109;

    // 0x140a4fe04: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = t322;
    *(uint8_t*)0x7fff001fed36 = t323;
    *(uint8_t*)0x7fff001fed35 = t324;
    *(uint8_t*)0x7fff001fed34 = t325;
    *(uint8_t*)0x7fff001fed33 = t326;
    *(uint8_t*)0x7fff001fed32 = t327;
    *(uint8_t*)0x7fff001fed31 = t328;
    *(uint64_t*)0x7fff001fed30 = v3124;

    // 0x140a4fe13: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = t329;
    *(uint8_t*)0x7fff001fedf6 = t330;
    *(uint8_t*)0x7fff001fedf5 = t331;
    *(uint8_t*)0x7fff001fedf4 = t332;
    *(uint8_t*)0x7fff001fedf3 = t333;
    *(uint8_t*)0x7fff001fedf2 = t334;
    *(uint8_t*)0x7fff001fedf1 = t335;
    *(uint64_t*)0x7fff001fedf0 = v3137;

    // 0x140a4fe1f: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = t336;
    *(uint8_t*)0x7fff001fedc6 = t337;
    *(uint8_t*)0x7fff001fedc5 = t338;
    *(uint8_t*)0x7fff001fedc4 = t339;
    *(uint8_t*)0x7fff001fedc3 = t340;
    *(uint8_t*)0x7fff001fedc2 = t341;
    *(uint8_t*)0x7fff001fedc1 = t342;
    *(uint64_t*)0x7fff001fedc0 = v3150;

    // 0x140a4fe2b: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = 0x8;
    *(uint8_t*)0x7fff001fed4e = 0xf1;
    *(uint8_t*)0x7fff001fed4d = 0xb2;
    *(uint8_t*)0x7fff001fed4c = 0x9b;
    *(uint8_t*)0x7fff001fed4b = 0xe;
    *(uint8_t*)0x7fff001fed4a = 0xb;
    *(uint8_t*)0x7fff001fed49 = 0x99;
    *(uint64_t*)0x7fff001fed48 = v3163;

    // 0x140a4fe36: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3176;

    // 0x140a4fe41: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3189;

    // 0x140a4fe49: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3202;

    // 0x140a4fe60: cmp r9, rax
    *(bytes<0>*)<sym> = 0xfeb0219c25418cf4;

    // 0x140a4fe69: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3244;

    // 0x140a4fe7a: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x9d;
    *(uint8_t*)0x7fff001fee06 = 0xd2;
    *(uint8_t*)0x7fff001fee05 = 0x4;
    *(uint8_t*)0x7fff001fee04 = 0xde;
    *(uint8_t*)0x7fff001fee03 = 0x41;
    *(uint8_t*)0x7fff001fee02 = 0x9;
    *(uint8_t*)0x7fff001fee01 = 0x37;
    *(uint64_t*)0x7fff001fee00 = v3016;

    // 0x140a4feab: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v3334;

    // 0x140a4feca: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3122;

    // 0x140a4fefe: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3437;

    // 0x140a4ff0f: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3470;

    // 0x140a4ff42: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v2673;

    // 0x140a4ff6a: cmp r9d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a4ff74: cmp r12d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a4ff9b: test edx, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a4ffad: cmp r9d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a4ffe5: cmp qword ptr [rbp - 0x18], r13
    *(bytes<0>*)<sym> = v3437;

    // 0x140a4ffed: cmp rdi, r13
    *(bytes<0>*)<sym> = v3494;

    // 0x140a5000e: test ecx, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a5001d: cmp r11d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a500f2: cmp rdi, rsi
    *(bytes<0>*)<sym> = v4177;

    // 0x140a500fc: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a50110: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0xe1;
    *(uint8_t*)0x7fff001fed7e = 0x9d;
    *(uint8_t*)0x7fff001fed7d = 0x4d;
    *(uint8_t*)0x7fff001fed7c = 0x24;
    *(uint8_t*)0x7fff001fed7b = 0x66;
    *(uint8_t*)0x7fff001fed7a = 0x3f;
    *(uint8_t*)0x7fff001fed79 = 0xcc;
    *(uint64_t*)0x7fff001fed78 = v4002;

    // 0x140a5011a: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x42;
    *(uint8_t*)0x7fff001fed76 = 0x87;
    *(uint8_t*)0x7fff001fed75 = 0xba;
    *(uint8_t*)0x7fff001fed74 = 0x17;
    *(uint8_t*)0x7fff001fed73 = 0xb9;
    *(uint8_t*)0x7fff001fed72 = 0xe1;
    *(uint8_t*)0x7fff001fed71 = 0x55;
    *(uint64_t*)0x7fff001fed70 = v4270;

    // 0x140a50162: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0xe1;
    *(uint8_t*)0x7fff001fed8e = 0x9d;
    *(uint8_t*)0x7fff001fed8d = 0x4d;
    *(uint8_t*)0x7fff001fed8c = 0x24;
    *(uint8_t*)0x7fff001fed8b = 0x66;
    *(uint8_t*)0x7fff001fed8a = 0x3f;
    *(uint8_t*)0x7fff001fed89 = 0xcc;
    *(uint64_t*)0x7fff001fed88 = v4354;

    // 0x140a50291: cmp r10, rcx
    *(bytes<0>*)<sym> = t343;

    // 0x140a50297: and eax, esi
    *(bytes<0>*)<sym> = t344;

    // 0x140a50352: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4926;

    // 0x140a503b3: cmp r10, rcx
    *(bytes<0>*)<sym> = t345;

    // 0x140a503bf: movzx ecx, r8b
    *(bytes<0>*)<sym> = t346;
    *(bytes<0>*)<sym> = t347;

    // 0x140a503c3: and edi, ecx
    *(bytes<0>*)<sym> = t348;

    // 0x140a503c8: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t349;
    *(uint8_t*)0x7fff001fedde = t350;
    *(uint8_t*)0x7fff001feddd = t351;
    *(uint8_t*)0x7fff001feddc = t352;
    *(uint8_t*)0x7fff001feddb = t353;
    *(uint8_t*)0x7fff001fedda = t354;
    *(uint8_t*)0x7fff001fedd9 = t355;
    *(uint64_t*)0x7fff001fedd8 = v5061;

    // 0x140a503fb: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = t356;
    *(uint8_t*)0x7fff001fed86 = t357;
    *(uint8_t*)0x7fff001fed85 = t358;
    *(uint8_t*)0x7fff001fed84 = t359;
    *(uint8_t*)0x7fff001fed83 = t360;
    *(uint8_t*)0x7fff001fed82 = t361;
    *(uint8_t*)0x7fff001fed81 = t362;
    *(uint64_t*)0x7fff001fed80 = v5132;

    // 0x140a50525: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5476;

    // 0x140a50564: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5551;

    // 0x140a50572: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = t363;
    *(uint8_t*)0x7fff001fed96 = t364;
    *(uint8_t*)0x7fff001fed95 = t365;
    *(uint8_t*)0x7fff001fed94 = t366;
    *(uint8_t*)0x7fff001fed93 = t367;
    *(uint8_t*)0x7fff001fed92 = t368;
    *(uint8_t*)0x7fff001fed91 = t369;
    *(uint64_t*)0x7fff001fed90 = v5582;

    // 0x140a50582: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = t370;
    *(uint8_t*)0x7fff001fed9e = t371;
    *(uint8_t*)0x7fff001fed9d = t372;
    *(uint8_t*)0x7fff001fed9c = t373;
    *(uint8_t*)0x7fff001fed9b = t374;
    *(uint8_t*)0x7fff001fed9a = t375;
    *(uint8_t*)0x7fff001fed99 = t376;
    *(uint64_t*)0x7fff001fed98 = v5466;

    // 0x140a5066a: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5865;

    // 0x140a506b3: mov qword ptr [r11 + rcx], r15
    *(uint8_t*)0x7fff001ff00f = 0xe1;
    *(uint8_t*)0x7fff001ff00e = 0x9d;
    *(uint8_t*)0x7fff001ff00d = 0x4d;
    *(uint8_t*)0x7fff001ff00c = 0x24;
    *(uint8_t*)0x7fff001ff00b = 0x66;
    *(uint8_t*)0x7fff001ff00a = 0x3f;
    *(uint8_t*)0x7fff001ff009 = 0xcc;
    *(uint64_t*)0x7fff001ff008 = v5937;

    // 0x140a506d0: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xb2c35d2bb242421e;

    // 0x140a507cd: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t377;
    *(uint8_t*)0x7fff001fee0e = t378;
    *(uint8_t*)0x7fff001fee0d = t379;
    *(uint8_t*)0x7fff001fee0c = t380;
    *(uint8_t*)0x7fff001fee0b = t381;
    *(uint8_t*)0x7fff001fee0a = t382;
    *(uint8_t*)0x7fff001fee09 = t383;
    *(uint64_t*)0x7fff001fee08 = v6313;

    // 0x140a507d8: mov qword ptr [r14], rdx
    *(uint8_t*)0x7fff001fee47 = t377;
    *(uint8_t*)0x7fff001fee46 = t378;
    *(uint8_t*)0x7fff001fee45 = t379;
    *(uint8_t*)0x7fff001fee44 = t380;
    *(uint8_t*)0x7fff001fee43 = t381;
    *(uint8_t*)0x7fff001fee42 = t382;
    *(uint8_t*)0x7fff001fee41 = t383;
    *(uint64_t*)0x7fff001fee40 = v6313;

    // 0x140a507db: mov qword ptr [r14 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t384;
    *(uint8_t*)0x7fff001fee4e = t385;
    *(uint8_t*)0x7fff001fee4d = t386;
    *(uint8_t*)0x7fff001fee4c = t387;
    *(uint8_t*)0x7fff001fee4b = t388;
    *(uint8_t*)0x7fff001fee4a = t389;
    *(uint8_t*)0x7fff001fee49 = t390;
    *(uint64_t*)0x7fff001fee48 = v6301;

    // 0x140a50808: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6003;

    // 0x140a5080f: mov qword ptr [r14 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t391;
    *(uint8_t*)0x7fff001fee76 = t392;
    *(uint8_t*)0x7fff001fee75 = t393;
    *(uint8_t*)0x7fff001fee74 = t394;
    *(uint8_t*)0x7fff001fee73 = t395;
    *(uint8_t*)0x7fff001fee72 = t396;
    *(uint8_t*)0x7fff001fee71 = t397;
    *(uint64_t*)0x7fff001fee70 = v6431;

    // 0x140a5084c: mov qword ptr [r14 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t398;
    *(uint8_t*)0x7fff001fee96 = t399;
    *(uint8_t*)0x7fff001fee95 = t400;
    *(uint8_t*)0x7fff001fee94 = t401;
    *(uint8_t*)0x7fff001fee93 = t402;
    *(uint8_t*)0x7fff001fee92 = t403;
    *(uint8_t*)0x7fff001fee91 = t404;
    *(uint64_t*)0x7fff001fee90 = v6521;

    // 0x140a508be: or r13d, r12d
    *(bytes<0>*)<sym> = t405;

    // 0x140a508c1: cmp r10, rax
    *(bytes<0>*)<sym> = t406;

    // 0x140a508c4: adc r9d, r12d
    *(bytes<0>*)<sym> = t407;

    // 0x140a508d4: cmp r10, r8
    *(bytes<0>*)<sym> = v6619;

    // 0x140a508d7: sbb r9d, r13d
    *(bytes<0>*)<sym> = t408;

    // 0x140a50903: mov qword ptr [r14 + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = t409;
    *(uint8_t*)0x7fff001fef2e = t410;
    *(uint8_t*)0x7fff001fef2d = t411;
    *(uint8_t*)0x7fff001fef2c = t412;
    *(uint8_t*)0x7fff001fef2b = t413;
    *(uint8_t*)0x7fff001fef2a = t414;
    *(uint8_t*)0x7fff001fef29 = t415;
    *(uint64_t*)0x7fff001fef28 = v6757;

    // 0x140a50940: mov qword ptr [r14 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t416;
    *(uint8_t*)0x7fff001fef36 = t417;
    *(uint8_t*)0x7fff001fef35 = t418;
    *(uint8_t*)0x7fff001fef34 = t419;
    *(uint8_t*)0x7fff001fef33 = t420;
    *(uint8_t*)0x7fff001fef32 = t421;
    *(uint8_t*)0x7fff001fef31 = t422;
    *(uint64_t*)0x7fff001fef30 = v6844;

    // 0x140a50951: mov qword ptr [r14 + 0x150], r9
    *(uint8_t*)0x7fff001fef97 = t423;
    *(uint8_t*)0x7fff001fef96 = t424;
    *(uint8_t*)0x7fff001fef95 = t425;
    *(uint8_t*)0x7fff001fef94 = t426;
    *(uint8_t*)0x7fff001fef93 = t427;
    *(uint8_t*)0x7fff001fef92 = t428;
    *(uint8_t*)0x7fff001fef91 = t429;
    *(uint64_t*)0x7fff001fef90 = v6875;

    // 0x140a50969: mov qword ptr [r14 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t430;
    *(uint8_t*)0x7fff001fef9e = t431;
    *(uint8_t*)0x7fff001fef9d = t432;
    *(uint8_t*)0x7fff001fef9c = t433;
    *(uint8_t*)0x7fff001fef9b = t434;
    *(uint8_t*)0x7fff001fef9a = t435;
    *(uint8_t*)0x7fff001fef99 = t436;
    *(uint64_t*)0x7fff001fef98 = v6910;

    // 0x140a509d3: mov qword ptr [r14 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t437;
    *(uint8_t*)0x7fff001fefb6 = t438;
    *(uint8_t*)0x7fff001fefb5 = t439;
    *(uint8_t*)0x7fff001fefb4 = t440;
    *(uint8_t*)0x7fff001fefb3 = t441;
    *(uint8_t*)0x7fff001fefb2 = t442;
    *(uint8_t*)0x7fff001fefb1 = t443;
    *(uint64_t*)0x7fff001fefb0 = v7038;

    // 0x140a50a1e: mov qword ptr [r14 + 0x198], r8
    *(uint8_t*)0x7fff001fefdf = 0x5a;
    *(uint8_t*)0x7fff001fefde = 0x6a;
    *(uint8_t*)0x7fff001fefdd = 0x85;
    *(uint8_t*)0x7fff001fefdc = 0xe2;
    *(uint8_t*)0x7fff001fefdb = 0xe1;
    *(uint8_t*)0x7fff001fefda = 0x27;
    *(uint8_t*)0x7fff001fefd9 = 0xbb;
    *(uint64_t*)0x7fff001fefd8 = v7107;

    // 0x140a50a53: mov qword ptr [r14 + 0x1a0], rsi
    *(uint8_t*)0x7fff001fefe7 = t444;
    *(uint8_t*)0x7fff001fefe6 = t445;
    *(uint8_t*)0x7fff001fefe5 = t446;
    *(uint8_t*)0x7fff001fefe4 = t447;
    *(uint8_t*)0x7fff001fefe3 = t448;
    *(uint8_t*)0x7fff001fefe2 = t449;
    *(uint8_t*)0x7fff001fefe1 = t450;
    *(uint64_t*)0x7fff001fefe0 = v7168;

    // 0x1404846af: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0x46;
    *(uint64_t*)0x7fff001fee38 = 0x1404846b4;

    // 0x1404846bc: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0x46;
    *(uint64_t*)0x7fff001feff8 = 0x1404846c0;

    // 0xe19d4d24663fccee: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t451;
    *(uint8_t*)0xe19d4d24663fccee = t451;

    // 0xe19d4d24663fccf0: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t452;
    *(uint8_t*)0xe19d4d24663fccee = t452;

    // 0xe19d4d24663fccf2: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t453;
    *(uint8_t*)0xe19d4d24663fccee = t453;

    // 0xe19d4d24663fccf4: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t454;
    *(uint8_t*)0xe19d4d24663fccee = t454;

    // 0xe19d4d24663fccf6: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t455;
    *(uint8_t*)0xe19d4d24663fccee = t455;

    // 0xe19d4d24663fccf8: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t456;
    *(uint8_t*)0xe19d4d24663fccee = t456;

    // 0xe19d4d24663fccfa: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t457;
    *(uint8_t*)0xe19d4d24663fccee = t457;

    // 0xe19d4d24663fccfc: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t458;
    *(uint8_t*)0xe19d4d24663fccee = t458;

    // 0xe19d4d24663fccfe: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t459;
    *(uint8_t*)0xe19d4d24663fccee = t459;

    // 0xe19d4d24663fcd00: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t460;
    *(uint8_t*)0xe19d4d24663fccee = t460;

    // 0xe19d4d24663fcd02: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t461;
    *(uint8_t*)0xe19d4d24663fccee = t461;

    // 0xe19d4d24663fcd04: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t462;
    *(uint8_t*)0xe19d4d24663fccee = t462;

    // 0xe19d4d24663fcd06: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t463;
    *(uint8_t*)0xe19d4d24663fccee = t463;

    // 0xe19d4d24663fcd08: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t464;
    *(uint8_t*)0xe19d4d24663fccee = t464;

    // 0xe19d4d24663fcd0a: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t465;
    *(uint8_t*)0xe19d4d24663fccee = t465;

    // 0xe19d4d24663fcd0c: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t466;
    *(uint8_t*)0xe19d4d24663fccee = t466;

    // 0xe19d4d24663fcd0e: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t467;
    *(uint8_t*)0xe19d4d24663fccee = t467;

    // 0xe19d4d24663fcd10: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t468;
    *(uint8_t*)0xe19d4d24663fccee = t468;

    // 0xe19d4d24663fcd12: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t469;
    *(uint8_t*)0xe19d4d24663fccee = t469;

    // 0xe19d4d24663fcd14: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t470;
    *(uint8_t*)0xe19d4d24663fccee = t470;

    // 0xe19d4d24663fcd16: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t471;
    *(uint8_t*)0xe19d4d24663fccee = t471;

    // 0xe19d4d24663fcd18: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t472;
    *(uint8_t*)0xe19d4d24663fccee = t472;

    // 0xe19d4d24663fcd1a: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t473;
    *(uint8_t*)0xe19d4d24663fccee = t473;

    // 0xe19d4d24663fcd1c: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t474;
    *(uint8_t*)0xe19d4d24663fccee = t474;

    // 0xe19d4d24663fcd1e: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t475;
    *(uint8_t*)0xe19d4d24663fccee = t475;

    // 0xe19d4d24663fcd20: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t476;
    *(uint8_t*)0xe19d4d24663fccee = t476;

    // 0xe19d4d24663fcd22: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t477;
    *(uint8_t*)0xe19d4d24663fccee = t477;

    // 0xe19d4d24663fcd24: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t478;
    *(uint8_t*)0xe19d4d24663fccee = t478;

    // 0xe19d4d24663fcd26: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t479;
    *(uint8_t*)0xe19d4d24663fccee = t479;

    // 0xe19d4d24663fcd28: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t480;
    *(uint8_t*)0xe19d4d24663fccee = t480;

    // 0xe19d4d24663fcd2a: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t481;
    *(uint8_t*)0xe19d4d24663fccee = t481;

    // 0xe19d4d24663fcd2c: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t482;
    *(uint8_t*)0xe19d4d24663fccee = t482;

    // 0xe19d4d24663fcd2e: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t483;
    *(uint8_t*)0xe19d4d24663fccee = t483;

    // 0xe19d4d24663fcd30: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t484;
    *(uint8_t*)0xe19d4d24663fccee = t484;

    // 0xe19d4d24663fcd32: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t485;
    *(uint8_t*)0xe19d4d24663fccee = t485;

    // 0xe19d4d24663fcd34: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t486;
    *(uint8_t*)0xe19d4d24663fccee = t486;

    // 0xe19d4d24663fcd36: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t487;
    *(uint8_t*)0xe19d4d24663fccee = t487;

    // 0xe19d4d24663fcd38: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t488;
    *(uint8_t*)0xe19d4d24663fccee = t488;

    // 0xe19d4d24663fcd3a: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t489;
    *(uint8_t*)0xe19d4d24663fccee = t489;

    // 0xe19d4d24663fcd3c: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t490;
    *(uint8_t*)0xe19d4d24663fccee = t490;

    // 0xe19d4d24663fcd3e: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t491;
    *(uint8_t*)0xe19d4d24663fccee = t491;

    // 0xe19d4d24663fcd40: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t492;
    *(uint8_t*)0xe19d4d24663fccee = t492;

    // 0xe19d4d24663fcd42: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t493;
    *(uint8_t*)0xe19d4d24663fccee = t493;
```
