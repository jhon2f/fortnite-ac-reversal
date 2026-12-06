# Devirtualized pseudocode — chain driver_1403e6912

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403e6912` |
| seed | `0x1d007289919505a2` |
| insns_emulated | `3644` |
| expected_insns | `1083` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1386` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1016 |
| raw mem_writes | 6215 |
| stmts after lifting | 2317 |
| constant-only writes before fold | 1215 |
| constant-only writes after fold  | 1215 |
| byte-stores coalesced | 116 |
| stmts killed by DCE | 637 |
| CSE duplicate RHS avoided | 65 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.44 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x5b
   rdx = 0x7fff001ff080
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1388
```

## CSE common sub-expressions

```
    t1 = (v2822 - v2818)
    t2 = (v2994 - v2818)
    t3 = (v3007 - v2941)
    t4 = (v2941 + v2818)
    t5 = (v4333 ^ v4331)
    t6 = (v4335 * v4331)
    t7 = (v4346 >> 0x3c)
    t8 = (v4355 >> 0x20)
    t9 = (v4357 >> (zext<64>(extract<7:0>(v4348)) & 0x3f))
   t10 = (v4373 ^ v4371)
   t11 = (v4375 * v4371)
   t12 = (v4386 >> 0x3c)
   t13 = (v4395 >> 0x20)
   t14 = (v4397 >> (zext<64>(extract<7:0>(v4388)) & 0x3f))
   t15 = (v4364 ^ v4342)
   t16 = (v4411 * v4331)
   t17 = (v4404 ^ v4382)
   t18 = (v4422 * v4371)
   t19 = (v4429 ^ v4418)
   t20 = (v4440 ^ v4433)
   t21 = (v4451 ^ v4449)
   t22 = (v4453 * v4449)
   t23 = (v4464 >> 0x3c)
   t24 = (v4473 >> 0x20)
   t25 = (v4475 >> (zext<64>(extract<7:0>(v4466)) & 0x3f))
   t26 = (v4482 ^ v4460)
   t27 = (v4489 * v4449)
   t28 = (v4496 ^ v4418)
   t29 = (v4507 ^ v4500)
   t30 = (v4518 ^ v4516)
   t31 = (v4520 * v4516)
   t32 = (v4531 >> 0x3c)
   t33 = (v4540 >> 0x20)
   t34 = (v4542 >> (zext<64>(extract<7:0>(v4533)) & 0x3f))
   t35 = (v4509 | v4442)
   t36 = (v4549 ^ v4527)
   t37 = (v4563 * v4516)
   t38 = (v4570 ^ v4418)
   t39 = (v4581 ^ v4574)
   t40 = (v4583 | v4556)
   t41 = concat(0x0, ((v4635 == 1) ? 0x1 : 0x0))
   t42 = zext<?>(v4641)
   t43 = (v4664 ^ v4662)
   t44 = (v4666 * v4662)
   t45 = (v4677 >> 0x3c)
   t46 = (v4686 >> 0x20)
   t47 = (v4688 >> (zext<64>(extract<7:0>(v4679)) & 0x3f))
   t48 = (v4695 ^ v4673)
   t49 = (v4702 * v4662)
   t50 = (v4709 ^ v4418)
   t51 = (v4713 - v4323)
   t52 = (v4720 - v4626)
   t53 = (v4736 + v4728)
   t54 = (v4748 ^ v4746)
   t55 = (v4750 * v4746)
   t56 = (v4761 >> 0x3c)
   t57 = (v4770 >> 0x20)
   t58 = (v4772 >> (zext<64>(extract<7:0>(v4763)) & 0x3f))
   t59 = (v4779 ^ v4757)
   t60 = (v4795 ^ v4793)
   t61 = (v4797 * v4793)
   t62 = (v4808 >> 0x3c)
   t63 = (v4817 >> 0x20)
   t64 = (v4819 >> (zext<64>(extract<7:0>(v4810)) & 0x3f))
   t65 = (v4786 * v4746)
   t66 = (v4826 ^ v4804)
   t67 = (v4837 * v4793)
   t68 = (v4844 ^ v4833)
   t69 = (v4857 ^ v4855)
   t70 = (v4859 * v4855)
   t71 = (v4870 >> 0x3c)
   t72 = (v4879 >> 0x20)
   t73 = (v4881 >> (zext<64>(extract<7:0>(v4872)) & 0x3f))
   t74 = (v4895 ^ v4848)
   t75 = (v4888 ^ v4866)
   t76 = (v4904 * v4855)
   t77 = (v4911 ^ v4833)
   t78 = (v4922 ^ v4915)
   t79 = (v4924 | v4897)
   t80 = (v4940 ^ v4938)
   t81 = (v4942 * v4938)
   t82 = (v4953 >> 0x3c)
   t83 = (v4962 >> 0x20)
   t84 = (v4964 >> (zext<64>(extract<7:0>(v4955)) & 0x3f))
   t85 = (v4971 ^ v4949)
   t86 = (v4978 * v4938)
   t87 = (v4985 ^ v4833)
   t88 = (v4996 ^ v4989)
   t89 = (v4738 * v4649)
   t90 = (v4626 + v5005)
   t91 = (v5020 + v4323)
   t92 = (v5030 - v5022)
   t93 = (v4998 | v4931)
   t94 = concat(0x0, ((v5069 == 1) ? 0x1 : 0x0))
   t95 = (v3061 ^ v5075)
   t96 = (v5077 * v5075)
   t97 = (v5088 >> 0x3c)
   t98 = (v5097 >> 0x20)
   t99 = (v5099 >> (zext<64>(extract<7:0>(v5090)) & 0x3f))
  t100 = zext<?>(v5113)
  t101 = (v5106 ^ v5084)
  t102 = (v5121 * v5075)
  t103 = (v5128 ^ v4833)
  t104 = (v5150 - v4323)
  t105 = (v5152 - v4626)
  t106 = (v5160 - v5005)
  t107 = (v5168 - v5042)
  t108 = (v5184 + v5176)
  t109 = (v5022 + v2792)
  t110 = (v5194 + v5042)
  t111 = (v5210 + v5202)
  t112 = (v5186 * v5114)
  t113 = (v5212 + v5220)
  t114 = (v5329 - v5267)
  t115 = (v5331 - v5289)
  t116 = (v5352 + v5360)
  t117 = (v5402 - v5398)
  t118 = (v5410 * v5418)
  t119 = (v5457 - v5420)
  t120 = (v5473 + v5465)
  t121 = (v5520 + v5420)
  t122 = (v5536 | v5040)
  t123 = (v5475 * v5549)
  t124 = (v5528 + v5556)
  t125 = (v5583 - v5581)
  t126 = (v5593 + v5585)
  t127 = (v5581 + v5603)
  t128 = (v5615 - v5607)
  t129 = -(v5637)
  t130 = (v5635 - v5657)
  t131 = (v5657 + v5625)
  t132 = (v5677 - v5625)
  t133 = (v5692 - v5653)
  t134 = (v5708 * v5418)
  t135 = (v5667 + v5710)
  t136 = (v5700 - v5710)
  t137 = (v5730 + v5722)
  t138 = (v5732 * v5560)
  t139 = (v5751 + v5714)
  t140 = (v5783 - v5776)
  t141 = (v5793 + v5785)
  t142 = (v5838 * v5795)
  t143 = (v5887 - v5880)
  t144 = (v5897 + v5889)
  t145 = (v5916 | v5418)
  t146 = (v5930 * v5899)
  t147 = (v5941 - v5937)
  t148 = (v5957 + v5949)
  t149 = (v5937 + v5880)
  t150 = (v5975 + v5967)
  t151 = (v5959 * v5560)
  t152 = (v5977 + v5985)
  t153 = (v6023 & v6008)
  t154 = (v6021 >> 0x1f)
  t155 = (v6046 & v6008)
  t156 = (v6393 >> 0x3e)
  t157 = (v6627 & v6623)
  t158 = (v6663 >> 0x15)
  t159 = (v6665 & v6623)
  t160 = zext<?>(v6775)
  t161 = zext<?>(v6785)
  t162 = zext<?>(v6859)
  t163 = zext<?>(v6862)
  t164 = zext<?>(v6870)
  t165 = zext<?>(v6878)
  t166 = (v6899 >> 0x18)
  t167 = zext<?>(v6908)
  t168 = zext<?>(v6911)
  t169 = zext<?>(v6945)
  t170 = (v6978 >> 0x2a)
  t171 = zext<?>(v6989)
  t172 = zext<?>(v6992)
  t173 = zext<?>(v7004)
  t174 = zext<?>(v7007)
  t175 = zext<?>(v7039)
  t176 = (v7235 >> 0x17)
  t177 = (v7271 << 0x18)
  t178 = (v7288 | v7281)
  t179 = (v7297 >> 0x2f)
  t180 = zext<?>(v7324)
  t181 = zext<?>(v7340)
  t182 = (v7348 >> 0x30)
  t183 = zext<?>(v7560)
  t184 = (v7585 & v7290)
  t185 = (v7577 << 0x30)
  t186 = (v7587 - v7601)
  t187 = (v7603 + v7594)
  t188 = (v7619 - v7621)
  t189 = -(v7651)
  t190 = (v7693 - v7601)
  t191 = (v7706 + v7718)
  t192 = (v7730 - v7722)
  t193 = (v7611 - v7750)
  t194 = (v7850 - v7766)
  t195 = (v7877 - v7875)
  t196 = (v7879 - v7887)
  t197 = (v7875 - v7722)
  t198 = (v7927 + v7868)
  t199 = (v7858 * v7943)
  t200 = (v7960 - v7945)
  t201 = (v7968 - v7766)
  t202 = (v7984 + v7976)
  t203 = (v7834 | v7943)
  t204 = (v7994 | v8001)
  t205 = (v8010 | v8001)
  t206 = (v7986 * v8001)
  t207 = (v8030 | v7943)
  t208 = (v8039 * v8032)
  t209 = (v8041 + v7655)
  t210 = (v8066 - v5267)
  t211 = (v8068 + v8076)
  t212 = (v8086 * v8078)
  t213 = (v8093 + v5485)
  t214 = (v8118 + v7889)
  t215 = (v8024 * v8120)
  t216 = (v8134 + v8128)
  t217 = (v8161 + v7766)
  t218 = (v8169 + v7945)
  t219 = (v8177 + v8026)
  t220 = (v8206 - v8204)
  t221 = (v8216 + v8208)
  t222 = (v8218 * v8246)
  t223 = (v8238 + v8248)
  t224 = (v8287 * v7943)
  t225 = (v8277 - v8295)
  t226 = (v8307 + v8299)
  t227 = (v8299 - v8317)
  t228 = (v8329 + v8321)
  t229 = (v8331 * v8246)
  t230 = (v8367 + v8295)
  t231 = (v8375 + v8317)
  t232 = (v8383 + v8339)
  t233 = (v8399 + v8391)
  t234 = (v8401 + v5226)
  t235 = extract<63:56>(v2048)
  t236 = extract<55:48>(v2048)
  t237 = extract<47:40>(v2048)
  t238 = extract<39:32>(v2048)
  t239 = extract<31:24>(v2048)
  t240 = extract<23:16>(v2048)
  t241 = extract<15:8>(v2048)
  t242 = extract<63:56>(v2050)
  t243 = extract<55:48>(v2050)
  t244 = extract<47:40>(v2050)
  t245 = extract<39:32>(v2050)
  t246 = extract<31:24>(v2050)
  t247 = extract<23:16>(v2050)
  t248 = extract<15:8>(v2050)
  t249 = extract<63:56>(v2054)
  t250 = extract<55:48>(v2054)
  t251 = extract<47:40>(v2054)
  t252 = extract<39:32>(v2054)
  t253 = extract<31:24>(v2054)
  t254 = extract<23:16>(v2054)
  t255 = extract<15:8>(v2054)
  t256 = extract<63:56>(v2058)
  t257 = extract<55:48>(v2058)
  t258 = extract<47:40>(v2058)
  t259 = extract<39:32>(v2058)
  t260 = extract<31:24>(v2058)
  t261 = extract<23:16>(v2058)
  t262 = extract<15:8>(v2058)
  t263 = extract<63:56>(v2056)
  t264 = extract<55:48>(v2056)
  t265 = extract<47:40>(v2056)
  t266 = extract<39:32>(v2056)
  t267 = extract<31:24>(v2056)
  t268 = extract<23:16>(v2056)
  t269 = extract<15:8>(v2056)
  t270 = extract<63:56>(v2051)
  t271 = extract<55:48>(v2051)
  t272 = extract<47:40>(v2051)
  t273 = extract<39:32>(v2051)
  t274 = extract<31:24>(v2051)
  t275 = extract<23:16>(v2051)
  t276 = extract<15:8>(v2051)
  t277 = extract<63:56>(v2053)
  t278 = extract<55:48>(v2053)
  t279 = extract<47:40>(v2053)
  t280 = extract<39:32>(v2053)
  t281 = extract<31:24>(v2053)
  t282 = extract<23:16>(v2053)
  t283 = extract<15:8>(v2053)
  t284 = extract<63:56>(v2055)
  t285 = extract<55:48>(v2055)
  t286 = extract<47:40>(v2055)
  t287 = extract<39:32>(v2055)
  t288 = extract<31:24>(v2055)
  t289 = extract<23:16>(v2055)
  t290 = extract<15:8>(v2055)
  t291 = extract<63:56>(v2057)
  t292 = extract<55:48>(v2057)
  t293 = extract<47:40>(v2057)
  t294 = extract<39:32>(v2057)
  t295 = extract<31:24>(v2057)
  t296 = extract<23:16>(v2057)
  t297 = extract<15:8>(v2057)
  t298 = extract<63:56>(v2403)
  t299 = extract<55:48>(v2403)
  t300 = extract<47:40>(v2403)
  t301 = extract<39:32>(v2403)
  t302 = extract<31:24>(v2403)
  t303 = extract<23:16>(v2403)
  t304 = extract<15:8>(v2403)
  t305 = extract<63:56>(v2059)
  t306 = extract<55:48>(v2059)
  t307 = extract<47:40>(v2059)
  t308 = extract<39:32>(v2059)
  t309 = extract<31:24>(v2059)
  t310 = extract<23:16>(v2059)
  t311 = extract<15:8>(v2059)
  t312 = extract<63:56>(v2049)
  t313 = extract<55:48>(v2049)
  t314 = extract<47:40>(v2049)
  t315 = extract<39:32>(v2049)
  t316 = extract<31:24>(v2049)
  t317 = extract<23:16>(v2049)
  t318 = extract<15:8>(v2049)
  t319 = extract<63:56>(v2805)
  t320 = extract<55:48>(v2805)
  t321 = extract<47:40>(v2805)
  t322 = extract<39:32>(v2805)
  t323 = extract<31:24>(v2805)
  t324 = extract<23:16>(v2805)
  t325 = extract<15:8>(v2805)
  t326 = extract<63:56>(v2818)
  t327 = extract<55:48>(v2818)
  t328 = extract<47:40>(v2818)
  t329 = extract<39:32>(v2818)
  t330 = extract<31:24>(v2818)
  t331 = extract<23:16>(v2818)
  t332 = extract<15:8>(v2818)
  t333 = extract<63:56>(v3035)
  t334 = extract<55:48>(v3035)
  t335 = extract<47:40>(v3035)
  t336 = extract<39:32>(v3035)
  t337 = extract<31:24>(v3035)
  t338 = extract<23:16>(v3035)
  t339 = extract<15:8>(v3035)
  t340 = extract<63:56>(v3048)
  t341 = extract<55:48>(v3048)
  t342 = extract<47:40>(v3048)
  t343 = extract<39:32>(v3048)
  t344 = extract<31:24>(v3048)
  t345 = extract<23:16>(v3048)
  t346 = extract<15:8>(v3048)
  t347 = extract<63:56>(v3078)
  t348 = extract<55:48>(v3078)
  t349 = extract<47:40>(v3078)
  t350 = extract<39:32>(v3078)
  t351 = extract<31:24>(v3078)
  t352 = extract<23:16>(v3078)
  t353 = extract<15:8>(v3078)
  t354 = extract<63:56>(v3093)
  t355 = extract<55:48>(v3093)
  t356 = extract<47:40>(v3093)
  t357 = extract<39:32>(v3093)
  t358 = extract<31:24>(v3093)
  t359 = extract<23:16>(v3093)
  t360 = extract<15:8>(v3093)
  t361 = extract<63:56>(v3106)
  t362 = extract<55:48>(v3106)
  t363 = extract<47:40>(v3106)
  t364 = extract<39:32>(v3106)
  t365 = extract<31:24>(v3106)
  t366 = extract<23:16>(v3106)
  t367 = extract<15:8>(v3106)
  t368 = extract<63:56>(v3119)
  t369 = extract<55:48>(v3119)
  t370 = extract<47:40>(v3119)
  t371 = extract<39:32>(v3119)
  t372 = extract<31:24>(v3119)
  t373 = extract<23:16>(v3119)
  t374 = extract<15:8>(v3119)
  t375 = extract<63:56>(v3132)
  t376 = extract<55:48>(v3132)
  t377 = extract<47:40>(v3132)
  t378 = extract<39:32>(v3132)
  t379 = extract<31:24>(v3132)
  t380 = extract<23:16>(v3132)
  t381 = extract<15:8>(v3132)
  t382 = (extract<31:0>(v4639) & 0x1)
  t383 = extract<63:56>(v4642)
  t384 = extract<55:48>(v4642)
  t385 = extract<47:40>(v4642)
  t386 = extract<39:32>(v4642)
  t387 = extract<31:24>(v4641)
  t388 = extract<23:16>(v4641)
  t389 = extract<15:8>(v4641)
  t390 = (extract<31:0>(v5073) & 0x1)
  t391 = extract<63:56>(v5132)
  t392 = extract<55:48>(v5132)
  t393 = extract<47:40>(v5132)
  t394 = extract<39:32>(v5132)
  t395 = extract<31:24>(v5132)
  t396 = extract<23:16>(v5132)
  t397 = extract<15:8>(v5132)
  t398 = extract<63:56>(v5226)
  t399 = extract<55:48>(v5226)
  t400 = extract<47:40>(v5226)
  t401 = extract<39:32>(v5226)
  t402 = extract<31:24>(v5226)
  t403 = extract<23:16>(v5226)
  t404 = extract<15:8>(v5226)
  t405 = extract<63:56>(v5224)
  t406 = extract<55:48>(v5224)
  t407 = extract<47:40>(v5224)
  t408 = extract<39:32>(v5224)
  t409 = extract<31:24>(v5113)
  t410 = extract<23:16>(v5113)
  t411 = extract<15:8>(v5113)
  t412 = extract<63:56>(v5562)
  t413 = extract<55:48>(v5562)
  t414 = extract<47:40>(v5562)
  t415 = extract<39:32>(v5562)
  t416 = extract<31:24>(v5562)
  t417 = extract<23:16>(v5562)
  t418 = extract<15:8>(v5562)
  t419 = extract<63:56>(v5560)
  t420 = extract<55:48>(v5560)
  t421 = extract<47:40>(v5560)
  t422 = extract<39:32>(v5560)
  t423 = extract<31:24>(v5560)
  t424 = extract<23:16>(v5560)
  t425 = extract<15:8>(v5560)
  t426 = extract<63:56>(v5755)
  t427 = extract<55:48>(v5755)
  t428 = extract<47:40>(v5755)
  t429 = extract<39:32>(v5755)
  t430 = extract<31:24>(v5755)
  t431 = extract<23:16>(v5755)
  t432 = extract<15:8>(v5755)
  t433 = extract<63:56>(v5859)
  t434 = extract<55:48>(v5859)
  t435 = extract<47:40>(v5859)
  t436 = extract<39:32>(v5859)
  t437 = extract<31:24>(v5859)
  t438 = extract<23:16>(v5859)
  t439 = extract<15:8>(v5859)
  t440 = extract<63:56>(v5989)
  t441 = extract<55:48>(v5989)
  t442 = extract<47:40>(v5989)
  t443 = extract<39:32>(v5989)
  t444 = extract<31:24>(v5989)
  t445 = extract<23:16>(v5989)
  t446 = extract<15:8>(v5989)
  t447 = extract<31:0>(v6773)
  t448 = (v6859 & 0xffffff)
  t449 = (v6785 & 0xffffff)
  t450 = extract<63:56>(v6879)
  t451 = extract<55:48>(v6879)
  t452 = extract<47:40>(v6879)
  t453 = extract<39:32>(v6879)
  t454 = extract<31:24>(v6878)
  t455 = extract<23:16>(v6878)
  t456 = extract<15:8>(v6878)
  t457 = extract<31:0>(v6901)
  t458 = (v6908 & 0xffffff)
  t459 = extract<31:24>(v6911)
  t460 = extract<23:16>(v6911)
  t461 = extract<15:8>(v6911)
  t462 = extract<31:0>(v6980)
  t463 = (v6989 & 0x1fffff)
  t464 = (v7004 >> 0x15)
  t465 = extract<31:0>(v6672)
  t466 = (v6945 & 0xffffff)
  t467 = extract<63:56>(v7455)
  t468 = extract<55:48>(v7455)
  t469 = extract<47:40>(v7455)
  t470 = extract<39:32>(v7455)
  t471 = extract<31:24>(v7455)
  t472 = extract<23:16>(v7455)
  t473 = extract<15:8>(v7455)
  t474 = extract<63:56>(v7468)
  t475 = extract<55:48>(v7468)
  t476 = extract<47:40>(v7468)
  t477 = extract<39:32>(v7468)
  t478 = extract<31:24>(v7468)
  t479 = extract<23:16>(v7468)
  t480 = extract<15:8>(v7468)
  t481 = extract<63:56>(v7481)
  t482 = extract<55:48>(v7481)
  t483 = extract<47:40>(v7481)
  t484 = extract<39:32>(v7481)
  t485 = extract<31:24>(v7481)
  t486 = extract<23:16>(v7481)
  t487 = extract<15:8>(v7481)
  t488 = extract<63:56>(v7494)
  t489 = extract<55:48>(v7494)
  t490 = extract<47:40>(v7494)
  t491 = extract<39:32>(v7494)
  t492 = extract<31:24>(v7494)
  t493 = extract<23:16>(v7494)
  t494 = extract<15:8>(v7494)
  t495 = extract<63:56>(v7507)
  t496 = extract<55:48>(v7507)
  t497 = extract<47:40>(v7507)
  t498 = extract<39:32>(v7507)
  t499 = extract<31:24>(v7507)
  t500 = extract<23:16>(v7507)
  t501 = extract<15:8>(v7507)
  t502 = extract<31:0>(v7350)
  t503 = extract<63:56>(v7655)
  t504 = extract<55:48>(v7655)
  t505 = extract<47:40>(v7655)
  t506 = extract<39:32>(v7655)
  t507 = extract<31:24>(v7655)
  t508 = extract<23:16>(v7655)
  t509 = extract<15:8>(v7655)
  t510 = extract<63:56>(v7674)
  t511 = extract<55:48>(v7674)
  t512 = extract<47:40>(v7674)
  t513 = extract<39:32>(v7674)
  t514 = extract<31:24>(v7674)
  t515 = extract<23:16>(v7674)
  t516 = extract<15:8>(v7674)
  t517 = extract<63:56>(v7693)
  t518 = extract<55:48>(v7693)
  t519 = extract<47:40>(v7693)
  t520 = extract<39:32>(v7693)
  t521 = extract<31:24>(v7693)
  t522 = extract<23:16>(v7693)
  t523 = extract<15:8>(v7693)
  t524 = extract<63:56>(v7889)
  t525 = extract<55:48>(v7889)
  t526 = extract<47:40>(v7889)
  t527 = extract<39:32>(v7889)
  t528 = extract<31:24>(v7889)
  t529 = extract<23:16>(v7889)
  t530 = extract<15:8>(v7889)
  t531 = extract<63:56>(v7945)
  t532 = extract<55:48>(v7945)
  t533 = extract<47:40>(v7945)
  t534 = extract<39:32>(v7945)
  t535 = extract<31:24>(v7945)
  t536 = extract<23:16>(v7945)
  t537 = extract<15:8>(v7945)
  t538 = extract<63:56>(v8045)
  t539 = extract<55:48>(v8045)
  t540 = extract<47:40>(v8045)
  t541 = extract<39:32>(v8045)
  t542 = extract<31:24>(v8045)
  t543 = extract<23:16>(v8045)
  t544 = extract<15:8>(v8045)
  t545 = extract<63:56>(v8097)
  t546 = extract<55:48>(v8097)
  t547 = extract<47:40>(v8097)
  t548 = extract<39:32>(v8097)
  t549 = extract<31:24>(v8097)
  t550 = extract<23:16>(v8097)
  t551 = extract<15:8>(v8097)
  t552 = extract<63:56>(v8142)
  t553 = extract<55:48>(v8142)
  t554 = extract<47:40>(v8142)
  t555 = extract<39:32>(v8142)
  t556 = extract<31:24>(v8142)
  t557 = extract<23:16>(v8142)
  t558 = extract<15:8>(v8142)
  t559 = extract<63:56>(v8185)
  t560 = extract<55:48>(v8185)
  t561 = extract<47:40>(v8185)
  t562 = extract<39:32>(v8185)
  t563 = extract<31:24>(v8185)
  t564 = extract<23:16>(v8185)
  t565 = extract<15:8>(v8185)
  t566 = extract<63:56>(v8252)
  t567 = extract<55:48>(v8252)
  t568 = extract<47:40>(v8252)
  t569 = extract<39:32>(v8252)
  t570 = extract<31:24>(v8252)
  t571 = extract<23:16>(v8252)
  t572 = extract<15:8>(v8252)
  t573 = extract<7:0>(v8477)
  t574 = (0x2 * extract<7:0>(v8477))
  t575 = (0x3 * extract<7:0>(v8477))
  t576 = (0x4 * extract<7:0>(v8477))
  t577 = (0x5 * extract<7:0>(v8477))
  t578 = (0x6 * extract<7:0>(v8477))
  t579 = (0x7 * extract<7:0>(v8477))
  t580 = (0x8 * extract<7:0>(v8477))
  t581 = (0x9 * extract<7:0>(v8477))
  t582 = (0xa * extract<7:0>(v8477))
  t583 = (0xb * extract<7:0>(v8477))
  t584 = (0xc * extract<7:0>(v8477))
  t585 = (0xd * extract<7:0>(v8477))
  t586 = (0xe * extract<7:0>(v8477))
  t587 = (0xf * extract<7:0>(v8477))
  t588 = (0x10 * extract<7:0>(v8477))
  t589 = (0x11 * extract<7:0>(v8477))
  t590 = (0x12 * extract<7:0>(v8477))
  t591 = (0x13 * extract<7:0>(v8477))
  t592 = (0x14 * extract<7:0>(v8477))
  t593 = (0x15 * extract<7:0>(v8477))
  t594 = (0x16 * extract<7:0>(v8477))
  t595 = (0x17 * extract<7:0>(v8477))
  t596 = (0x18 * extract<7:0>(v8477))
  t597 = (0x19 * extract<7:0>(v8477))
  t598 = (0x1a * extract<7:0>(v8477))
  t599 = (0x1b * extract<7:0>(v8477))
  t600 = (0x1c * extract<7:0>(v8477))
  t601 = (0x1d * extract<7:0>(v8477))
  t602 = (0x1e * extract<7:0>(v8477))
  t603 = (0x1f * extract<7:0>(v8477))
  t604 = (0x20 * extract<7:0>(v8477))
  t605 = (0x21 * extract<7:0>(v8477))
  t606 = (0x22 * extract<7:0>(v8477))
  t607 = (0x23 * extract<7:0>(v8477))
  t608 = (0x24 * extract<7:0>(v8477))
  t609 = (0x25 * extract<7:0>(v8477))
  t610 = (0x26 * extract<7:0>(v8477))
  t611 = (0x27 * extract<7:0>(v8477))
  t612 = (0x28 * extract<7:0>(v8477))
  t613 = (0x29 * extract<7:0>(v8477))
  t614 = (0x2a * extract<7:0>(v8477))
  t615 = (0x2b * extract<7:0>(v8477))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141aa0d0b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140ac1eb3: mov rbp, rsp
    rbp = v2770;

    // 0x140ac1ebd: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140ac1ec8: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140ac1ed1: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2057;

    // 0x140ac1ed9: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x140ac1ee8: sub rax, rdi
    rax = t1;

    // 0x140ac1f18: mov rbx, rsi
    rbx = v2879;

    // 0x140ac1f46: mov rcx, rsi
    rcx = v2919;

    // 0x140ac1f49: or rcx, rbx
    rcx = v2881;

    // 0x140ac1f4c: imul rcx, rax
    rcx = v2824;

    // 0x140ac1f7b: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x140ac1f87: sub rax, rdi
    rax = t2;

    // 0x140ac1f8a: sub rax, rcx
    rax = t3;

    // 0x140ac1f8d: add rcx, rdi
    rcx = t4;

    // 0x140ac1f90: imul rax, r8
    rax = v3015;

    // 0x140ac1f94: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x140ac1f9d: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x140ac1fa6: mov r11, qword ptr [r12 + 0x88]
    r11 = v2058;

    // 0x140ac1fae: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x140ac1fbd: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x140ac1fc5: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x140ac1fd1: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2406;

    // 0x140ac1fd9: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v2053;

    // 0x140ac1fe8: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x140ac1ff4: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x140ac2000: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x140ac202a: mov r15, r14
    r15 = v2820;

    // 0x140ac2041: imul rdi, r9
    rdi = v3188;

    // 0x140ac2065: imul rcx, rbx
    rcx = v3227;

    // 0x140ac2093: imul r14, r8
    r14 = v3266;

    // 0x140ac20ab: mov rdi, r15
    rdi = v3165;

    // 0x140ac20b8: mov r14, rsi
    r14 = v3145;

    // 0x140ac20d5: mov r14, rcx
    r14 = v3377;

    // 0x140ac20d8: imul r14, r9
    r14 = v3385;

    // 0x140ac210c: imul r12, rbx
    r12 = v3429;

    // 0x140ac2123: imul rcx, r8
    rcx = v3465;

    // 0x140ac213b: mov r15, r13
    r15 = v3091;

    // 0x140ac213e: xor r15, rdx
    r15 = v3514;

    // 0x140ac2145: mov rcx, r15
    rcx = v3525;

    // 0x140ac214c: mov r14, r15
    r14 = v3525;

    // 0x140ac2160: mov rax, r13
    rax = v3091;

    // 0x140ac2163: mov r10, r13
    r10 = v3091;

    // 0x140ac2166: xor rax, r12
    rax = v3554;

    // 0x140ac216d: mov rcx, rax
    rcx = v3567;

    // 0x140ac2174: mov r13, rax
    r13 = v3567;

    // 0x140ac21a6: mov r15, r10
    r15 = v3558;

    // 0x140ac21a9: xor r15, rdx
    r15 = v3635;

    // 0x140ac21b0: mov rcx, r15
    rcx = v3646;

    // 0x140ac21b7: mov r12, r15
    r12 = v3646;

    // 0x140ac21e2: mov r12, r10
    r12 = v3558;

    // 0x140ac21e9: xor r12, r15
    r12 = v3702;

    // 0x140ac21f0: mov rcx, r12
    rcx = v3724;

    // 0x140ac21f7: mov r13, r12
    r13 = v3724;

    // 0x140ac222c: mov r12, r10
    r12 = v3558;

    // 0x140ac222f: xor r12, rdx
    r12 = v3796;

    // 0x140ac2236: mov rcx, r12
    rcx = v3807;

    // 0x140ac223d: mov r13, r12
    r13 = v3807;

    // 0x140ac227a: mov r12, rsi
    r12 = v3145;

    // 0x140ac227d: xor r12, r15
    r12 = v3886;

    // 0x140ac2284: mov rcx, r12
    rcx = v3897;

    // 0x140ac228b: mov r14, r12
    r14 = v3897;

    // 0x140ac229f: mov r10, rsi
    r10 = v3145;

    // 0x140ac22a2: xor r10, rdx
    r10 = v3926;

    // 0x140ac22a9: mov rcx, r10
    rcx = v3937;

    // 0x140ac22b0: mov r13, r10
    r13 = v3937;

    // 0x140ac22b7: shr r13, cl
    r13 = v3952;

    // 0x140ac22e2: mov r10, rsi
    r10 = v3145;

    // 0x140ac22e5: xor r10, rdx
    r10 = v4004;

    // 0x140ac22ec: mov rcx, r10
    rcx = v4015;

    // 0x140ac22f3: mov r15, r10
    r15 = v4015;

    // 0x140ac2318: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3165;

    // 0x140ac2333: sub r15, rdi
    r15 = v4097;

    // 0x140ac2336: imul r15, rax
    r15 = v4099;

    // 0x140ac234a: mov r12, rsi
    r12 = v3145;

    // 0x140ac234d: xor r12, r10
    r12 = v4120;

    // 0x140ac2354: mov rcx, r12
    rcx = v4131;

    // 0x140ac235b: mov r13, r12
    r13 = v4131;

    // 0x140ac2384: mov r12, rax
    r12 = v4202;

    // 0x140ac2391: xor rsi, rdx
    rsi = v4206;

    // 0x140ac2398: mov rcx, rsi
    rcx = v4215;

    // 0x140ac239f: mov rax, rsi
    rax = v4215;

    // 0x140ac23c5: add r15, rdi
    r15 = v4107;

    // 0x140ac23dc: add r10, r15
    r10 = v4293;

    // 0x140ac23e9: mov r14, r11
    r14 = v3061;

    // 0x140ac23ec: xor r14, rax
    r14 = t5;

    // 0x140ac23ef: imul r14, rax
    r14 = t6;

    // 0x140ac23f3: mov rcx, r14
    rcx = v4342;

    // 0x140ac23f6: shr rcx, 0x3c
    rcx = t7;

    // 0x140ac23fa: mov r9, r14
    r9 = v4342;

    // 0x140ac23fd: shr r9, 0x20
    r9 = t8;

    // 0x140ac2401: shr r9, cl
    r9 = t9;

    // 0x140ac240e: mov rsi, r11
    rsi = v3061;

    // 0x140ac2411: xor rsi, rdx
    rsi = t10;

    // 0x140ac2414: imul rsi, rdx
    rsi = t11;

    // 0x140ac2418: mov rcx, rsi
    rcx = v4382;

    // 0x140ac241b: shr rcx, 0x3c
    rcx = t12;

    // 0x140ac241f: mov r15, rsi
    r15 = v4382;

    // 0x140ac2422: shr r15, 0x20
    r15 = t13;

    // 0x140ac2426: shr r15, cl
    r15 = t14;

    // 0x140ac2429: xor r9, r14
    r9 = t15;

    // 0x140ac242c: imul r9, rax
    r9 = t16;

    // 0x140ac2430: xor r15, rsi
    r15 = t17;

    // 0x140ac2433: imul r15, rdx
    r15 = t18;

    // 0x140ac2437: xor r15, r9
    r15 = t19;

    // 0x140ac2444: xor rax, r15
    rax = t20;

    // 0x140ac2451: mov rsi, r11
    rsi = v3061;

    // 0x140ac2454: xor rsi, rdx
    rsi = t21;

    // 0x140ac2457: imul rsi, rdx
    rsi = t22;

    // 0x140ac245b: mov rcx, rsi
    rcx = v4460;

    // 0x140ac245e: shr rcx, 0x3c
    rcx = t23;

    // 0x140ac2462: mov r15, rsi
    r15 = v4460;

    // 0x140ac2465: shr r15, 0x20
    r15 = t24;

    // 0x140ac2469: shr r15, cl
    r15 = t25;

    // 0x140ac246c: xor r15, rsi
    r15 = t26;

    // 0x140ac246f: imul r15, rdx
    r15 = t27;

    // 0x140ac2473: xor r15, r9
    r15 = t28;

    // 0x140ac2480: xor r14, r15
    r14 = t29;

    // 0x140ac248d: mov rsi, r11
    rsi = v3061;

    // 0x140ac2490: xor rsi, rdx
    rsi = t30;

    // 0x140ac2493: imul rsi, rdx
    rsi = t31;

    // 0x140ac2497: mov rcx, rsi
    rcx = v4527;

    // 0x140ac249a: shr rcx, 0x3c
    rcx = t32;

    // 0x140ac249e: mov r15, rsi
    r15 = v4527;

    // 0x140ac24a1: shr r15, 0x20
    r15 = t33;

    // 0x140ac24a5: shr r15, cl
    r15 = t34;

    // 0x140ac24a8: or r14, rax
    r14 = t35;

    // 0x140ac24ab: xor r15, rsi
    r15 = t36;

    // 0x140ac24ae: imul r15, rdx
    r15 = t37;

    // 0x140ac24b2: xor r15, r9
    r15 = t38;

    // 0x140ac24bf: xor rcx, r15
    rcx = t39;

    // 0x140ac24c2: mov rax, rbx
    rax = v2881;

    // 0x140ac24c7: mov rbx, r8
    rbx = v4075;

    // 0x140ac24e3: imul rdi, rdx
    rdi = v4605;

    // 0x140ac24e7: or rcx, r14
    rcx = t40;

    // 0x140ac24ef: sete cl
    rcx = t41;

    // 0x140ac24f2: and ecx, eax
    rcx = t42;

    // 0x140ac24f4: mov rax, rcx
    rax = v4642;

    // 0x140ac2508: mov rsi, r11
    rsi = v3061;

    // 0x140ac250b: xor rsi, rdx
    rsi = t43;

    // 0x140ac250e: imul rsi, rdx
    rsi = t44;

    // 0x140ac2512: mov rcx, rsi
    rcx = v4673;

    // 0x140ac2515: shr rcx, 0x3c
    rcx = t45;

    // 0x140ac2519: mov r14, rsi
    r14 = v4673;

    // 0x140ac251c: shr r14, 0x20
    r14 = t46;

    // 0x140ac2520: shr r14, cl
    r14 = t47;

    // 0x140ac2523: xor r14, rsi
    r14 = t48;

    // 0x140ac2526: imul r14, rdx
    r14 = t49;

    // 0x140ac252a: xor r14, r9
    r14 = t50;

    // 0x140ac252d: sub r14, r10
    r14 = t51;

    // 0x140ac2530: sub r14, rdi
    r14 = t52;

    // 0x140ac253d: add r8, r14
    r8 = t53;

    // 0x140ac254a: mov rdx, r11
    rdx = v3061;

    // 0x140ac254d: xor rdx, r14
    rdx = t54;

    // 0x140ac2550: imul rdx, r14
    rdx = t55;

    // 0x140ac2554: mov rcx, rdx
    rcx = v4757;

    // 0x140ac2557: shr rcx, 0x3c
    rcx = t56;

    // 0x140ac255b: mov r9, rdx
    r9 = v4757;

    // 0x140ac255e: shr r9, 0x20
    r9 = t57;

    // 0x140ac2562: shr r9, cl
    r9 = t58;

    // 0x140ac2565: xor r9, rdx
    r9 = t59;

    // 0x140ac2572: mov rsi, r11
    rsi = v3061;

    // 0x140ac2575: xor rsi, rdx
    rsi = t60;

    // 0x140ac2578: imul rsi, rdx
    rsi = t61;

    // 0x140ac257c: mov rcx, rsi
    rcx = v4804;

    // 0x140ac257f: shr rcx, 0x3c
    rcx = t62;

    // 0x140ac2583: mov r15, rsi
    r15 = v4804;

    // 0x140ac2586: shr r15, 0x20
    r15 = t63;

    // 0x140ac258a: shr r15, cl
    r15 = t64;

    // 0x140ac258d: imul r9, r14
    r9 = t65;

    // 0x140ac2591: xor r15, rsi
    r15 = t66;

    // 0x140ac2594: imul r15, rdx
    r15 = t67;

    // 0x140ac2598: xor r15, r9
    r15 = t68;

    // 0x140ac25a5: mov rsi, r11
    rsi = v3061;

    // 0x140ac25a8: xor rsi, rdx
    rsi = t69;

    // 0x140ac25ab: imul rsi, rdx
    rsi = t70;

    // 0x140ac25af: mov rcx, rsi
    rcx = v4866;

    // 0x140ac25b2: shr rcx, 0x3c
    rcx = t71;

    // 0x140ac25b6: mov r14, rsi
    r14 = v4866;

    // 0x140ac25b9: shr r14, 0x20
    r14 = t72;

    // 0x140ac25bd: shr r14, cl
    r14 = t73;

    // 0x140ac25ca: xor rcx, r15
    rcx = t74;

    // 0x140ac25cd: xor r14, rsi
    r14 = t75;

    // 0x140ac25d0: imul r14, rdx
    r14 = t76;

    // 0x140ac25d4: xor r14, r9
    r14 = t77;

    // 0x140ac25e1: xor r12, r14
    r12 = t78;

    // 0x140ac25e4: or r12, rcx
    r12 = t79;

    // 0x140ac25f1: mov rsi, r11
    rsi = v3061;

    // 0x140ac25f4: xor rsi, rdx
    rsi = t80;

    // 0x140ac25f7: imul rsi, rdx
    rsi = t81;

    // 0x140ac25fb: mov rcx, rsi
    rcx = v4949;

    // 0x140ac25fe: shr rcx, 0x3c
    rcx = t82;

    // 0x140ac2602: mov r14, rsi
    r14 = v4949;

    // 0x140ac2605: shr r14, 0x20
    r14 = t83;

    // 0x140ac2609: shr r14, cl
    r14 = t84;

    // 0x140ac260c: xor r14, rsi
    r14 = t85;

    // 0x140ac260f: imul r14, rdx
    r14 = t86;

    // 0x140ac2613: xor r14, r9
    r14 = t87;

    // 0x140ac2620: xor rcx, r14
    rcx = t88;

    // 0x140ac2623: imul r8, rax
    r8 = t89;

    // 0x140ac2627: mov rax, qword ptr [rbp - 0x28]
    rax = v2992;

    // 0x140ac262f: lea r14, [rdi + r8]
    r14 = t90;

    // 0x140ac2633: add r14, r10
    r14 = t91;

    // 0x140ac2640: sub r15, r14
    r15 = t92;

    // 0x140ac2647: imul r15, r13
    r15 = v5032;

    // 0x140ac2654: or rcx, r12
    rcx = t93;

    // 0x140ac2657: sete dl
    rdx = t94;

    // 0x140ac265a: mov rsi, rdx
    rsi = v5071;

    // 0x140ac2667: xor r11, rdx
    r11 = t95;

    // 0x140ac266a: imul r11, rdx
    r11 = t96;

    // 0x140ac266e: mov rcx, r11
    rcx = v5084;

    // 0x140ac2671: shr rcx, 0x3c
    rcx = t97;

    // 0x140ac2675: mov r12, r11
    r12 = v5084;

    // 0x140ac2678: shr r12, 0x20
    r12 = t98;

    // 0x140ac267c: shr r12, cl
    r12 = t99;

    // 0x140ac267f: and esi, eax
    rsi = t100;

    // 0x140ac2681: xor r12, r11
    r12 = t101;

    // 0x140ac2684: imul r12, rdx
    r12 = t102;

    // 0x140ac2688: xor r12, r9
    r12 = t103;

    // 0x140ac2692: mov rcx, r12
    rcx = v5132;

    // 0x140ac2695: sub rcx, r10
    rcx = t104;

    // 0x140ac2698: sub rcx, rdi
    rcx = t105;

    // 0x140ac269b: sub rcx, r8
    rcx = t106;

    // 0x140ac269e: sub rcx, r15
    rcx = t107;

    // 0x140ac26ab: add rax, rcx
    rax = t108;

    // 0x140ac26ae: add r14, qword ptr [rbp - 0xc8]
    r14 = t109;

    // 0x140ac26b5: add r14, r15
    r14 = t110;

    // 0x140ac26c2: add rcx, r14
    rcx = t111;

    // 0x140ac26c5: imul rax, rsi
    rax = t112;

    // 0x140ac26c9: mov r10, rsi
    r10 = v5114;

    // 0x140ac26cc: add rcx, rax
    rcx = t113;

    // 0x140ac26f0: mov r14, rbx
    r14 = v4594;

    // 0x140ac26f3: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3063;

    // 0x140ac270e: mov r8, qword ptr [rbp - 0x78]
    r8 = v4079;

    // 0x140ac2712: imul r12, r8
    r12 = v5279;

    // 0x140ac272d: mov r11, qword ptr [rbp - 0x60]
    r11 = v2805;

    // 0x140ac2731: sub r11, rsi
    r11 = t114;

    // 0x140ac2734: mov r15, rsi
    r15 = v5267;

    // 0x140ac273e: sub r11, r12
    r11 = t115;

    // 0x140ac274b: add r11, rax
    r11 = t116;

    // 0x140ac274e: mov rdi, qword ptr [rbp - 0x38]
    rdi = v4246;

    // 0x140ac2752: mov rax, rdi
    rax = v5370;

    // 0x140ac2759: sub rdx, rax
    rdx = v5321;

    // 0x140ac2769: mov r9, qword ptr [rbp - 0x90]
    r9 = v4613;

    // 0x140ac2770: imul rcx, r9
    rcx = v5388;

    // 0x140ac2774: sub r11, rax
    r11 = v5362;

    // 0x140ac2777: sub r11, rcx
    r11 = t117;

    // 0x140ac277a: mov rbx, qword ptr [rbp - 0x98]
    rbx = v4642;

    // 0x140ac2781: imul r11, rbx
    r11 = t118;

    // 0x140ac2798: sub rdx, rax
    rdx = v5441;

    // 0x140ac279e: sub rdx, r11
    rdx = t119;

    // 0x140ac27ab: add rsi, rdx
    rsi = t120;

    // 0x140ac27c2: add r12, rax
    r12 = v5504;

    // 0x140ac27c8: add r12, r11
    r12 = t121;

    // 0x140ac27cb: mov rax, r10
    rax = v5224;

    // 0x140ac27d5: or rax, r13
    rax = t122;

    // 0x140ac27d8: imul rsi, rax
    rsi = t123;

    // 0x140ac27dc: mov r11, rax
    r11 = v5549;

    // 0x140ac27df: add r12, rsi
    r12 = t124;

    // 0x140ac27e9: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3106;

    // 0x140ac27ed: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3158;

    // 0x140ac27f1: sub rdx, rcx
    rdx = t125;

    // 0x140ac27fe: add rax, rdx
    rax = t126;

    // 0x140ac2801: imul rax, r8
    rax = v5595;

    // 0x140ac2805: add rcx, rax
    rcx = t127;

    // 0x140ac2808: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3035;

    // 0x140ac280c: sub rdx, rcx
    rdx = t128;

    // 0x140ac280f: mov r8, rcx
    r8 = v5607;

    // 0x140ac2812: mov rcx, rdi
    rcx = v5370;

    // 0x140ac2815: mov r15, rdi
    r15 = v5370;

    // 0x140ac281c: mov rdi, rdx
    rdi = v5617;

    // 0x140ac281f: add rax, rcx
    rax = v5603;

    // 0x140ac2822: neg rax
    rax = t129;

    // 0x140ac2825: imul rax, r9
    rax = v5645;

    // 0x140ac2829: lea rdx, [rcx + rax]
    rdx = v5653;

    // 0x140ac282d: sub rdi, rdx
    rdi = t130;

    // 0x140ac2830: add rdx, r8
    rdx = t131;

    // 0x140ac2840: sub rsi, r8
    rsi = t132;

    // 0x140ac2843: sub rsi, rcx
    rsi = v5684;

    // 0x140ac2846: sub rsi, rax
    rsi = t133;

    // 0x140ac2849: mov rax, rdi
    rax = v5659;

    // 0x140ac284c: imul rax, rbx
    rax = t134;

    // 0x140ac2850: add rdx, rax
    rdx = t135;

    // 0x140ac2853: sub rsi, rax
    rsi = t136;

    // 0x140ac2860: add rax, rsi
    rax = t137;

    // 0x140ac286a: imul rax, r11
    rax = t138;

    // 0x140ac286e: add rax, rdx
    rax = t139;

    // 0x140ac2882: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3048;

    // 0x140ac2886: sub rdx, rax
    rdx = t140;

    // 0x140ac2893: add rcx, rdx
    rcx = t141;

    // 0x140ac28a1: mov rdx, qword ptr [rbp - 8]
    rdx = v2962;

    // 0x140ac28a5: or rdx, rsi
    rdx = v5809;

    // 0x140ac28a8: mov rdi, rsi
    rdi = v5809;

    // 0x140ac28af: or rdx, r10
    rdx = v5224;

    // 0x140ac28b2: imul rdx, rcx
    rdx = t142;

    // 0x140ac28c3: add rcx, rdx
    rcx = v5845;

    // 0x140ac28d7: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3078;

    // 0x140ac28db: sub rsi, rcx
    rsi = t143;

    // 0x140ac28e8: add rdx, rsi
    rdx = t144;

    // 0x140ac28eb: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2919;

    // 0x140ac28ef: or rsi, rdi
    rsi = v5825;

    // 0x140ac28f2: or rsi, r9
    rsi = v5396;

    // 0x140ac28f5: or rsi, rbx
    rsi = t145;

    // 0x140ac28f8: or rsi, r15
    rsi = v5923;

    // 0x140ac28fb: imul rsi, rdx
    rsi = t146;

    // 0x140ac2902: sub rax, rsi
    rax = t147;

    // 0x140ac290f: add rdx, rax
    rdx = t148;

    // 0x140ac2912: add rsi, rcx
    rsi = t149;

    // 0x140ac291f: add rax, rsi
    rax = t150;

    // 0x140ac2922: imul rdx, r11
    rdx = t151;

    // 0x140ac2926: add rax, rdx
    rax = t152;

    // 0x140ac2932: mov r15, qword ptr [rbp - 0x18]
    r15 = v3558;

    // 0x140ac2936: mov r8, r15
    r8 = v6010;

    // 0x140ac293c: mov r14, qword ptr [rbp - 0x30]
    r14 = v3119;

    // 0x140ac2940: mov rdi, r14
    rdi = v6021;

    // 0x140ac2943: and rdi, rcx
    rdi = t153;

    // 0x140ac294d: shr r14, 0x1f
    r14 = t154;

    // 0x140ac2951: and r14, rcx
    r14 = t155;

    // 0x140ac2954: mov rax, rdi
    rax = v6025;

    // 0x140ac295f: mov rsi, rdi
    rsi = v6025;

    // 0x140ac2966: mov r11, rsi
    r11 = v6079;

    // 0x140ac296d: add r11, rax
    r11 = v6062;

    // 0x140ac2974: mov rcx, r8
    rcx = v6100;

    // 0x140ac297b: add rcx, r11
    rcx = v6092;

    // 0x140ac297e: mov rax, r11
    rax = v6092;

    // 0x140ac29be: mov r9, rcx
    r9 = v6113;

    // 0x140ac29cf: mov r12, rcx
    r12 = v6113;

    // 0x140ac2a11: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3558;

    // 0x140ac2a15: mov rax, rdx
    rax = v6355;

    // 0x140ac2a1f: mov rdi, r11
    rdi = v6143;

    // 0x140ac2a2e: mov r15, qword ptr [rbp - 0x30]
    r15 = v3119;

    // 0x140ac2a32: shr r15, 0x3e
    r15 = t156;

    // 0x140ac2a3c: mov rdx, qword ptr [rbp - 0x48]
    rdx = v6125;

    // 0x140ac2aac: mov r15, qword ptr [rbp - 0x30]
    r15 = v3119;

    // 0x140ac2ab0: mov rbx, r15
    rbx = v6625;

    // 0x140ac2ab3: and rbx, rax
    rbx = t157;

    // 0x140ac2ab6: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3558;

    // 0x140ac2aba: mov r12, rdi
    r12 = v6636;

    // 0x140ac2ac0: mov r14, rdi
    r14 = v6636;

    // 0x140ac2aca: mov r8, r15
    r8 = v6625;

    // 0x140ac2acd: shr r8, 0x15
    r8 = t158;

    // 0x140ac2ad1: and r8, rax
    r8 = t159;

    // 0x140ac2ad4: mov rax, rbx
    rax = v6629;

    // 0x140ac2adb: mov rdx, rax
    rdx = v6681;

    // 0x140ac2ae5: mov r13, rbx
    r13 = v6629;

    // 0x140ac2aec: mov rax, r13
    rax = v6700;

    // 0x140ac2af3: mov r11, r8
    r11 = v6672;

    // 0x140ac2afa: mov rcx, r11
    rcx = v6715;

    // 0x140ac2b01: add rcx, rdx
    rcx = v6685;

    // 0x140ac2b04: mov rdx, rcx
    rdx = v6728;

    // 0x140ac2b07: add rcx, rax
    rcx = v6706;

    // 0x140ac2b21: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2818;

    // 0x140ac2b25: mov eax, edx
    rax = t160;

    // 0x140ac2b29: add ecx, edx
    rcx = t161;

    // 0x140ac2b2d: mov esi, ecx
    rsi = t161;

    // 0x140ac2b2f: sub ecx, eax
    rcx = t161;

    // 0x140ac2b31: mov r10, qword ptr [rbp - 0x38]
    r10 = v4246;

    // 0x140ac2b35: or r10, qword ptr [rbp - 0x78]
    r10 = v4079;

    // 0x140ac2b39: mov rax, rdi
    rax = v6636;

    // 0x140ac2b44: imul r10, rax
    r10 = v6823;

    // 0x140ac2b52: mov eax, edx
    rax = t162;

    // 0x140ac2b54: and eax, r10d
    rax = t163;

    // 0x140ac2b57: and esi, r10d
    rsi = t164;

    // 0x140ac2b5a: and ecx, r10d
    rcx = t165;

    // 0x140ac2b69: mov r10, rdx
    r10 = v6773;

    // 0x140ac2b6c: shr r10, 0x18
    r10 = t166;

    // 0x140ac2b70: mov edx, r10d
    rdx = t167;

    // 0x140ac2b73: and edx, edi
    rdx = t168;

    // 0x140ac2b88: add r10d, eax
    r10 = t169;

    // 0x140ac2b98: mov rdx, r15
    rdx = v6625;

    // 0x140ac2b9b: shr rdx, 0x2a
    rdx = t170;

    // 0x140ac2ba4: mov ecx, edx
    rcx = t171;

    // 0x140ac2ba6: and ecx, esi
    rcx = t172;

    // 0x140ac2bac: mov ecx, edx
    rcx = t173;

    // 0x140ac2bae: shr ecx, 0x15
    rcx = t174;

    // 0x140ac2bb1: mov rax, qword ptr [rbp - 0x18]
    rax = v3558;

    // 0x140ac2bc1: mov edi, r8d
    rdi = t175;

    // 0x140ac2bd7: mov rsi, r9
    rsi = v6766;

    // 0x140ac2be8: mov r14, qword ptr [rbp - 0xd0]
    r14 = v6748;

    // 0x140ac2c2a: mov r12, qword ptr [rbp - 0x40]
    r12 = v2818;

    // 0x140ac2c2e: mov rcx, r12
    rcx = v7233;

    // 0x140ac2c31: shr rcx, 0x17
    rcx = t176;

    // 0x140ac2c42: mov ecx, r10d
    rcx = t169;

    // 0x140ac2c45: sub ecx, r9d
    rcx = t169;

    // 0x140ac2c48: add ecx, esi
    rcx = t169;

    // 0x140ac2c4a: mov edx, ecx
    rdx = t169;

    // 0x140ac2c4c: shl rcx, 0x18
    rcx = t177;

    // 0x140ac2c50: mov r15, qword ptr [rbp - 0xe0]
    r15 = v6879;

    // 0x140ac2c57: or r15, rcx
    r15 = t178;

    // 0x140ac2c5a: mov rcx, r12
    rcx = v7233;

    // 0x140ac2c5d: shr rcx, 0x2f
    rcx = t179;

    // 0x140ac2c6e: and edx, ecx
    rdx = t180;

    // 0x140ac2c70: add r10d, esi
    r10 = t169;

    // 0x140ac2c73: and r10d, ecx
    r10 = t181;

    // 0x140ac2c76: mov rcx, r12
    rcx = v7233;

    // 0x140ac2c79: shr rcx, 0x30
    rcx = t182;

    // 0x140ac2c95: mov rbx, qword ptr [rbp - 0x128]
    rbx = v3305;

    // 0x140ac2c9c: mov r14, qword ptr [rbp - 0x120]
    r14 = v3495;

    // 0x140ac2cc6: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v2673;

    // 0x140ac2ccd: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v5226;

    // 0x140ac2cd7: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v5562;

    // 0x140ac2ce2: mov rdi, qword ptr [rbp - 0x68]
    rdi = v5755;

    // 0x140ac2cea: mov rdi, qword ptr [rbp - 0x58]
    rdi = v5859;

    // 0x140ac2cf2: mov rdi, qword ptr [rbp - 0x50]
    rdi = v5989;

    // 0x140ac2d14: add r8d, ecx
    r8 = t183;

    // 0x140ac2d17: add r8d, ebx
    r8 = t183;

    // 0x140ac2d1a: sub r8d, edx
    r8 = t183;

    // 0x140ac2d27: and rsi, r15
    rsi = t184;

    // 0x140ac2d2a: shl r8, 0x30
    r8 = t185;

    // 0x140ac2d2e: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6605;

    // 0x140ac2d32: sub rsi, rdi
    rsi = t186;

    // 0x140ac2d35: add rsi, r8
    rsi = t187;

    // 0x140ac2d38: mov rdx, rsi
    rdx = v7611;

    // 0x140ac2d3b: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6842;

    // 0x140ac2d3f: sub rdx, rcx
    rdx = t188;

    // 0x140ac2d42: mov rax, qword ptr [rbp - 8]
    rax = v6823;

    // 0x140ac2d4c: mov r10, qword ptr [rbp - 0x90]
    r10 = v4613;

    // 0x140ac2d53: imul rdx, r10
    rdx = v7623;

    // 0x140ac2d57: add rcx, rdx
    rcx = v7651;

    // 0x140ac2d5e: sub rax, rdx
    rax = t189;

    // 0x140ac2d65: mov r8, qword ptr [rbp - 0x130]
    r8 = v3093;

    // 0x140ac2d70: mov rdx, rdi
    rdx = v7601;

    // 0x140ac2d73: sub r8, rdi
    r8 = t190;

    // 0x140ac2d76: mov rbx, qword ptr [rbp - 0x78]
    rbx = v4079;

    // 0x140ac2d7a: imul r8, rbx
    r8 = v7708;

    // 0x140ac2d7e: add rdx, r8
    rdx = t191;

    // 0x140ac2d81: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3132;

    // 0x140ac2d85: sub rcx, rdx
    rcx = t192;

    // 0x140ac2d88: mov r13, rcx
    r13 = v7732;

    // 0x140ac2d8b: mov rax, qword ptr [rbp - 0x38]
    rax = v4246;

    // 0x140ac2d93: mov rdi, r8
    rdi = v7718;

    // 0x140ac2d96: add rdi, r13
    rdi = v7748;

    // 0x140ac2d99: sub rsi, rdi
    rsi = t193;

    // 0x140ac2d9c: imul rsi, r10
    rsi = v7758;

    // 0x140ac2dbc: add rdi, r8
    rdi = v7776;

    // 0x140ac2dbf: imul rdi, rbx
    rdi = v7778;

    // 0x140ac2dd7: sub r8, r9
    r8 = v7790;

    // 0x140ac2de7: imul r11, r10
    r11 = v7822;

    // 0x140ac2deb: or r10, rbx
    r10 = v7649;

    // 0x140ac2dee: mov r14, qword ptr [rbp - 0x140]
    r14 = v2849;

    // 0x140ac2df5: or r14, qword ptr [rbp - 0x70]
    r14 = v5809;

    // 0x140ac2df9: sub rcx, r13
    rcx = v7732;

    // 0x140ac2dfc: sub rcx, rsi
    rcx = t194;

    // 0x140ac2e10: mov r15, qword ptr [rbp - 0xc0]
    r15 = v3063;

    // 0x140ac2e17: mov rax, r12
    rax = v7233;

    // 0x140ac2e1a: sub rax, r15
    rax = t195;

    // 0x140ac2e1d: mov r12, qword ptr [rbp - 0x28]
    r12 = v5295;

    // 0x140ac2e21: sub rax, r12
    rax = t196;

    // 0x140ac2e2f: sub r15, rdx
    r15 = t197;

    // 0x140ac2e32: add r15, rbx
    r15 = t198;

    // 0x140ac2e35: mov r12, qword ptr [rbp - 0x98]
    r12 = v4642;

    // 0x140ac2e3c: imul rcx, r12
    rcx = t199;

    // 0x140ac2e44: sub r15, r13
    r15 = v7935;

    // 0x140ac2e47: sub r15, rcx
    r15 = t200;

    // 0x140ac2e4a: sub r15, rsi
    r15 = t201;

    // 0x140ac2e57: add rbx, r15
    rbx = t202;

    // 0x140ac2e5a: or r10, r12
    r10 = t203;

    // 0x140ac2e5d: mov rax, qword ptr [rbp - 0xf0]
    rax = v5560;

    // 0x140ac2e64: or r10, rax
    r10 = t204;

    // 0x140ac2e67: or r14, r12
    r14 = v7943;

    // 0x140ac2e6a: or r14, rax
    r14 = t205;

    // 0x140ac2e6d: mov r15, r14
    r15 = v8017;

    // 0x140ac2e70: imul rbx, rax
    rbx = t206;

    // 0x140ac2e74: mov r14, rax
    r14 = v8001;

    // 0x140ac2e77: or r14, r12
    r14 = t207;

    // 0x140ac2e7a: mov rax, qword ptr [rbp - 8]
    rax = v7674;

    // 0x140ac2e7e: imul rax, r14
    rax = t208;

    // 0x140ac2e82: add rax, qword ptr [rbp - 0x30]
    rax = t209;

    // 0x140ac2e86: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v2673;

    // 0x140ac2e94: mov rax, qword ptr [rbp - 0x18]
    rax = v7693;

    // 0x140ac2e98: sub rax, qword ptr [rbp - 0x100]
    rax = t210;

    // 0x140ac2ea9: add rax, r14
    rax = t211;

    // 0x140ac2eac: or r10, qword ptr [rbp - 0x38]
    r10 = v8003;

    // 0x140ac2eb0: imul r10, rax
    r10 = t212;

    // 0x140ac2eb4: add r10, qword ptr [rbp - 0x60]
    r10 = t213;

    // 0x140ac2eb8: mov r14, rcx
    r14 = v8053;

    // 0x140ac2ecc: add rcx, qword ptr [rbp - 0x40]
    rcx = t214;

    // 0x140ac2ed0: imul r15, rcx
    r15 = t215;

    // 0x140ac2ee2: add rcx, r15
    rcx = t216;

    // 0x140ac2eec: add rdx, r13
    rdx = v7722;

    // 0x140ac2eef: add rdx, rsi
    rdx = t217;

    // 0x140ac2ef2: add rdx, qword ptr [rbp - 0x80]
    rdx = t218;

    // 0x140ac2ef6: add rdx, rbx
    rdx = t219;

    // 0x140ac2f00: mov rcx, qword ptr [rbp - 0x118]
    rcx = v4275;

    // 0x140ac2f07: mov rdx, qword ptr [rbp - 0x110]
    rdx = v5132;

    // 0x140ac2f0e: sub rdx, rcx
    rdx = t220;

    // 0x140ac2f1b: add rax, rdx
    rax = t221;

    // 0x140ac2f25: mov rdx, rcx
    rdx = v8226;

    // 0x140ac2f35: mov r10, qword ptr [rbp - 0xf8]
    r10 = v5224;

    // 0x140ac2f3c: imul rax, r10
    rax = t222;

    // 0x140ac2f40: add rcx, rax
    rcx = t223;

    // 0x140ac2f6c: imul rcx, r12
    rcx = t224;

    // 0x140ac2f70: sub r8, rcx
    r8 = t225;

    // 0x140ac2f7d: add rdx, r8
    rdx = t226;

    // 0x140ac2f80: imul rdx, qword ptr [rbp - 0x108]
    rdx = v8309;

    // 0x140ac2f88: sub r8, rdx
    r8 = t227;

    // 0x140ac2f95: add rsi, r8
    rsi = t228;

    // 0x140ac2f98: imul rsi, r10
    rsi = t229;

    // 0x140ac2f9c: add rax, qword ptr [rbp - 0x138]
    rax = v3076;

    // 0x140ac2fa6: add rax, r9
    rax = v8351;

    // 0x140ac2fac: add rax, rcx
    rax = t230;

    // 0x140ac2faf: add rax, rdx
    rax = t231;

    // 0x140ac2fb2: add rax, rsi
    rax = t232;

    // 0x140ac2fbf: add rcx, rax
    rcx = t233;

    // 0x140ac2fc2: add rcx, qword ptr [rbp - 0xa8]
    rcx = t234;

    // 0x140ac2fc9: mov r12, r14
    r12 = v8105;

    // 0x140ac2fd3: pop rbp
    rbp = v2057;

    // 0x1403a5278: mov rsp, r12
    rsp = v8417;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7468;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7481;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7494;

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
    r9 = v7507;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8045;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8097;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8142;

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
    rdx = v8185;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403a5288: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t235;
    *(uint8_t*)0x7fff001fee4e = t236;
    *(uint8_t*)0x7fff001fee4d = t237;
    *(uint8_t*)0x7fff001fee4c = t238;
    *(uint8_t*)0x7fff001fee4b = t239;
    *(uint8_t*)0x7fff001fee4a = t240;
    *(uint8_t*)0x7fff001fee49 = t241;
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
    *(uint8_t*)0x7fff001fee77 = t242;
    *(uint8_t*)0x7fff001fee76 = t243;
    *(uint8_t*)0x7fff001fee75 = t244;
    *(uint8_t*)0x7fff001fee74 = t245;
    *(uint8_t*)0x7fff001fee73 = t246;
    *(uint8_t*)0x7fff001fee72 = t247;
    *(uint8_t*)0x7fff001fee71 = t248;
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
    *(uint8_t*)0x7fff001fee97 = t249;
    *(uint8_t*)0x7fff001fee96 = t250;
    *(uint8_t*)0x7fff001fee95 = t251;
    *(uint8_t*)0x7fff001fee94 = t252;
    *(uint8_t*)0x7fff001fee93 = t253;
    *(uint8_t*)0x7fff001fee92 = t254;
    *(uint8_t*)0x7fff001fee91 = t255;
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
    *(uint8_t*)0x7fff001feecf = t256;
    *(uint8_t*)0x7fff001feece = t257;
    *(uint8_t*)0x7fff001feecd = t258;
    *(uint8_t*)0x7fff001feecc = t259;
    *(uint8_t*)0x7fff001feecb = t260;
    *(uint8_t*)0x7fff001feeca = t261;
    *(uint8_t*)0x7fff001feec9 = t262;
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
    *(uint8_t*)0x7fff001fee27 = t263;
    *(uint8_t*)0x7fff001fee26 = t264;
    *(uint8_t*)0x7fff001fee25 = t265;
    *(uint8_t*)0x7fff001fee24 = t266;
    *(uint8_t*)0x7fff001fee23 = t267;
    *(uint8_t*)0x7fff001fee22 = t268;
    *(uint8_t*)0x7fff001fee21 = t269;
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
    *(uint8_t*)0x7fff001fef2f = t270;
    *(uint8_t*)0x7fff001fef2e = t271;
    *(uint8_t*)0x7fff001fef2d = t272;
    *(uint8_t*)0x7fff001fef2c = t273;
    *(uint8_t*)0x7fff001fef2b = t274;
    *(uint8_t*)0x7fff001fef2a = t275;
    *(uint8_t*)0x7fff001fef29 = t276;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t277;
    *(uint8_t*)0x7fff001fef3e = t278;
    *(uint8_t*)0x7fff001fef3d = t279;
    *(uint8_t*)0x7fff001fef3c = t280;
    *(uint8_t*)0x7fff001fef3b = t281;
    *(uint8_t*)0x7fff001fef3a = t282;
    *(uint8_t*)0x7fff001fef39 = t283;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t284;
    *(uint8_t*)0x7fff001fef46 = t285;
    *(uint8_t*)0x7fff001fef45 = t286;
    *(uint8_t*)0x7fff001fef44 = t287;
    *(uint8_t*)0x7fff001fef43 = t288;
    *(uint8_t*)0x7fff001fef42 = t289;
    *(uint8_t*)0x7fff001fef41 = t290;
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
    *(uint8_t*)0x7fff001fef67 = t291;
    *(uint8_t*)0x7fff001fef66 = t292;
    *(uint8_t*)0x7fff001fef65 = t293;
    *(uint8_t*)0x7fff001fef64 = t294;
    *(uint8_t*)0x7fff001fef63 = t295;
    *(uint8_t*)0x7fff001fef62 = t296;
    *(uint8_t*)0x7fff001fef61 = t297;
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
    *(uint8_t*)0x7fff001fef97 = t298;
    *(uint8_t*)0x7fff001fef96 = t299;
    *(uint8_t*)0x7fff001fef95 = t300;
    *(uint8_t*)0x7fff001fef94 = t301;
    *(uint8_t*)0x7fff001fef93 = t302;
    *(uint8_t*)0x7fff001fef92 = t303;
    *(uint8_t*)0x7fff001fef91 = t304;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t305;
    *(uint8_t*)0x7fff001fef9e = t306;
    *(uint8_t*)0x7fff001fef9d = t307;
    *(uint8_t*)0x7fff001fef9c = t308;
    *(uint8_t*)0x7fff001fef9b = t309;
    *(uint8_t*)0x7fff001fef9a = t310;
    *(uint8_t*)0x7fff001fef99 = t311;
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
    *(uint8_t*)0x7fff001fefb7 = t312;
    *(uint8_t*)0x7fff001fefb6 = t313;
    *(uint8_t*)0x7fff001fefb5 = t314;
    *(uint8_t*)0x7fff001fefb4 = t315;
    *(uint8_t*)0x7fff001fefb3 = t316;
    *(uint8_t*)0x7fff001fefb2 = t317;
    *(uint8_t*)0x7fff001fefb1 = t318;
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

    // 0x1403e6929: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141aa0d1c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141aa0d2d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140ac1eb2: push rbp
    *(uint8_t*)0x7fff001fee37 = t291;
    *(uint8_t*)0x7fff001fee36 = t292;
    *(uint8_t*)0x7fff001fee35 = t293;
    *(uint8_t*)0x7fff001fee34 = t294;
    *(uint8_t*)0x7fff001fee33 = t295;
    *(uint8_t*)0x7fff001fee32 = t296;
    *(uint8_t*)0x7fff001fee31 = t297;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140ac1ec1: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0xbc;
    *(uint8_t*)0x7fff001fed6e = 0x3d;
    *(uint8_t*)0x7fff001fed6d = 0xfe;
    *(uint8_t*)0x7fff001fed6c = 0x98;
    *(uint8_t*)0x7fff001fed6b = 0x76;
    *(uint8_t*)0x7fff001fed6a = 0x43;
    *(uint8_t*)0x7fff001fed69 = 0xd8;
    *(uint64_t*)0x7fff001fed68 = v2792;

    // 0x140ac1ecd: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t319;
    *(uint8_t*)0x7fff001fedd6 = t320;
    *(uint8_t*)0x7fff001fedd5 = t321;
    *(uint8_t*)0x7fff001fedd4 = t322;
    *(uint8_t*)0x7fff001fedd3 = t323;
    *(uint8_t*)0x7fff001fedd2 = t324;
    *(uint8_t*)0x7fff001fedd1 = t325;
    *(uint64_t*)0x7fff001fedd0 = v2805;

    // 0x140ac1ef7: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x355b65e8917c43d1;

    // 0x140ac1efe: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v2849;

    // 0x140ac1f11: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x355b65e8917c43d2;

    // 0x140ac1f28: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x5fc99ea553931d24;

    // 0x140ac1f3b: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x5fc99ea553931d23;

    // 0x140ac1f42: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2919;

    // 0x140ac1f5c: cmp r14, rax
    *(bytes<0>*)<sym> = 0x12a30a9325881af1;

    // 0x140ac1f63: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v2962;

    // 0x140ac1f74: cmp r14, rax
    *(bytes<0>*)<sym> = 0x12a30a9325881af2;

    // 0x140ac1f83: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t326;
    *(uint8_t*)0x7fff001fedf6 = t327;
    *(uint8_t*)0x7fff001fedf5 = t328;
    *(uint8_t*)0x7fff001fedf4 = t329;
    *(uint8_t*)0x7fff001fedf3 = t330;
    *(uint8_t*)0x7fff001fedf2 = t331;
    *(uint8_t*)0x7fff001fedf1 = t332;
    *(uint64_t*)0x7fff001fedf0 = v2818;

    // 0x140ac1f99: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t333;
    *(uint8_t*)0x7fff001fedce = t334;
    *(uint8_t*)0x7fff001fedcd = t335;
    *(uint8_t*)0x7fff001fedcc = t336;
    *(uint8_t*)0x7fff001fedcb = t337;
    *(uint8_t*)0x7fff001fedca = t338;
    *(uint8_t*)0x7fff001fedc9 = t339;
    *(uint64_t*)0x7fff001fedc8 = v3035;

    // 0x140ac1fa2: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t340;
    *(uint8_t*)0x7fff001fedc6 = t341;
    *(uint8_t*)0x7fff001fedc5 = t342;
    *(uint8_t*)0x7fff001fedc4 = t343;
    *(uint8_t*)0x7fff001fedc3 = t344;
    *(uint8_t*)0x7fff001fedc2 = t345;
    *(uint8_t*)0x7fff001fedc1 = t346;
    *(uint64_t*)0x7fff001fedc0 = v3048;

    // 0x140ac1fb6: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xf0;
    *(uint64_t*)0x7fff001fed70 = v3063;

    // 0x140ac1fcd: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t347;
    *(uint8_t*)0x7fff001fee26 = t348;
    *(uint8_t*)0x7fff001fee25 = t349;
    *(uint8_t*)0x7fff001fee24 = t350;
    *(uint8_t*)0x7fff001fee23 = t351;
    *(uint8_t*)0x7fff001fee22 = t352;
    *(uint8_t*)0x7fff001fee21 = t353;
    *(uint64_t*)0x7fff001fee20 = v3078;

    // 0x140ac1fe1: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = t354;
    *(uint8_t*)0x7fff001fed06 = t355;
    *(uint8_t*)0x7fff001fed05 = t356;
    *(uint8_t*)0x7fff001fed04 = t357;
    *(uint8_t*)0x7fff001fed03 = t358;
    *(uint8_t*)0x7fff001fed02 = t359;
    *(uint8_t*)0x7fff001fed01 = t360;
    *(uint64_t*)0x7fff001fed00 = v3093;

    // 0x140ac1ff0: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t361;
    *(uint8_t*)0x7fff001fedde = t362;
    *(uint8_t*)0x7fff001feddd = t363;
    *(uint8_t*)0x7fff001feddc = t364;
    *(uint8_t*)0x7fff001feddb = t365;
    *(uint8_t*)0x7fff001fedda = t366;
    *(uint8_t*)0x7fff001fedd9 = t367;
    *(uint64_t*)0x7fff001fedd8 = v3106;

    // 0x140ac1ffc: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t368;
    *(uint8_t*)0x7fff001fee06 = t369;
    *(uint8_t*)0x7fff001fee05 = t370;
    *(uint8_t*)0x7fff001fee04 = t371;
    *(uint8_t*)0x7fff001fee03 = t372;
    *(uint8_t*)0x7fff001fee02 = t373;
    *(uint8_t*)0x7fff001fee01 = t374;
    *(uint64_t*)0x7fff001fee00 = v3119;

    // 0x140ac2008: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t375;
    *(uint8_t*)0x7fff001fedb6 = t376;
    *(uint8_t*)0x7fff001fedb5 = t377;
    *(uint8_t*)0x7fff001fedb4 = t378;
    *(uint8_t*)0x7fff001fedb3 = t379;
    *(uint8_t*)0x7fff001fedb2 = t380;
    *(uint8_t*)0x7fff001fedb1 = t381;
    *(uint64_t*)0x7fff001fedb0 = v3132;

    // 0x140ac202d: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3158;

    // 0x140ac208f: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v2992;

    // 0x140ac209a: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = 0xcc;
    *(uint8_t*)0x7fff001fed0e = 0xe;
    *(uint8_t*)0x7fff001fed0d = 0x18;
    *(uint8_t*)0x7fff001fed0c = 0x47;
    *(uint8_t*)0x7fff001fed0b = 0x95;
    *(uint8_t*)0x7fff001fed0a = 0xf6;
    *(uint8_t*)0x7fff001fed09 = 0x7d;
    *(uint64_t*)0x7fff001fed08 = v3305;

    // 0x140ac20ae: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = 0xfe;
    *(uint8_t*)0x7fff001fed96 = 0x65;
    *(uint8_t*)0x7fff001fed95 = 0xd;
    *(uint8_t*)0x7fff001fed94 = 0x5b;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0xf1;
    *(uint8_t*)0x7fff001fed91 = 0x2c;
    *(uint64_t*)0x7fff001fed90 = v3165;

    // 0x140ac20bb: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint8_t*)0x7fff001fecfb = 0x40;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x3d;
    *(uint64_t*)0x7fff001fecf8 = v3076;

    // 0x140ac20ef: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x140ac212a: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3495;

    // 0x140ac21e5: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v3558;

    // 0x140ac225b: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x20344824982101a2;

    // 0x140ac2269: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3868;

    // 0x140ac2325: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4079;

    // 0x140ac237e: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x11291468005ce0ca;

    // 0x140ac23b0: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4246;

    // 0x140ac23be: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0xe8;
    *(uint8_t*)0x7fff001fed1e = 0x50;
    *(uint8_t*)0x7fff001fed1d = 0xd2;
    *(uint8_t*)0x7fff001fed1c = 0xb7;
    *(uint8_t*)0x7fff001fed1b = 0x8;
    *(uint8_t*)0x7fff001fed1a = 0xa9;
    *(uint8_t*)0x7fff001fed19 = 0x32;
    *(uint64_t*)0x7fff001fed18 = v4275;

    // 0x140ac24dc: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4613;

    // 0x140ac24f2: and ecx, eax
    *(bytes<0>*)<sym> = t382;

    // 0x140ac24f7: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t383;
    *(uint8_t*)0x7fff001fed9e = t384;
    *(uint8_t*)0x7fff001fed9d = t385;
    *(uint8_t*)0x7fff001fed9c = t386;
    *(uint8_t*)0x7fff001fed9b = t387;
    *(uint8_t*)0x7fff001fed9a = t388;
    *(uint8_t*)0x7fff001fed99 = t389;
    *(uint64_t*)0x7fff001fed98 = v4642;

    // 0x140ac264b: mov qword ptr [rbp - 0x108], r13
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5040;

    // 0x140ac267f: and esi, eax
    *(bytes<0>*)<sym> = t390;

    // 0x140ac268b: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = t391;
    *(uint8_t*)0x7fff001fed26 = t392;
    *(uint8_t*)0x7fff001fed25 = t393;
    *(uint8_t*)0x7fff001fed24 = t394;
    *(uint8_t*)0x7fff001fed23 = t395;
    *(uint8_t*)0x7fff001fed22 = t396;
    *(uint8_t*)0x7fff001fed21 = t397;
    *(uint64_t*)0x7fff001fed20 = v5132;

    // 0x140ac26cf: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t398;
    *(uint8_t*)0x7fff001fed8e = t399;
    *(uint8_t*)0x7fff001fed8d = t400;
    *(uint8_t*)0x7fff001fed8c = t401;
    *(uint8_t*)0x7fff001fed8b = t402;
    *(uint8_t*)0x7fff001fed8a = t403;
    *(uint8_t*)0x7fff001fed89 = t404;
    *(uint64_t*)0x7fff001fed88 = v5226;

    // 0x140ac2723: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v5295;

    // 0x140ac2737: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x6a;
    *(uint8_t*)0x7fff001fed36 = 0x14;
    *(uint8_t*)0x7fff001fed35 = 0x1f;
    *(uint8_t*)0x7fff001fed34 = 0xf3;
    *(uint8_t*)0x7fff001fed33 = 0x1f;
    *(uint8_t*)0x7fff001fed32 = 0x75;
    *(uint8_t*)0x7fff001fed31 = 0xec;
    *(uint64_t*)0x7fff001fed30 = v5267;

    // 0x140ac27bb: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x78;
    *(uint8_t*)0x7fff001fedd6 = 0x1b;
    *(uint8_t*)0x7fff001fedd5 = 0x29;
    *(uint8_t*)0x7fff001fedd4 = 0x5d;
    *(uint8_t*)0x7fff001fedd3 = 0x31;
    *(uint8_t*)0x7fff001fedd2 = 0xbf;
    *(uint8_t*)0x7fff001fedd1 = 0xd2;
    *(uint64_t*)0x7fff001fedd0 = v5485;

    // 0x140ac27ce: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = t405;
    *(uint8_t*)0x7fff001fed3e = t406;
    *(uint8_t*)0x7fff001fed3d = t407;
    *(uint8_t*)0x7fff001fed3c = t408;
    *(uint8_t*)0x7fff001fed3b = t409;
    *(uint8_t*)0x7fff001fed3a = t410;
    *(uint8_t*)0x7fff001fed39 = t411;
    *(uint64_t*)0x7fff001fed38 = v5224;

    // 0x140ac27e2: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = t412;
    *(uint8_t*)0x7fff001fed4e = t413;
    *(uint8_t*)0x7fff001fed4d = t414;
    *(uint8_t*)0x7fff001fed4c = t415;
    *(uint8_t*)0x7fff001fed4b = t416;
    *(uint8_t*)0x7fff001fed4a = t417;
    *(uint8_t*)0x7fff001fed49 = t418;
    *(uint64_t*)0x7fff001fed48 = v5562;

    // 0x140ac2863: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = t419;
    *(uint8_t*)0x7fff001fed46 = t420;
    *(uint8_t*)0x7fff001fed45 = t421;
    *(uint8_t*)0x7fff001fed44 = t422;
    *(uint8_t*)0x7fff001fed43 = t423;
    *(uint8_t*)0x7fff001fed42 = t424;
    *(uint8_t*)0x7fff001fed41 = t425;
    *(uint64_t*)0x7fff001fed40 = v5560;

    // 0x140ac2871: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t426;
    *(uint8_t*)0x7fff001fedce = t427;
    *(uint8_t*)0x7fff001fedcd = t428;
    *(uint8_t*)0x7fff001fedcc = t429;
    *(uint8_t*)0x7fff001fedcb = t430;
    *(uint8_t*)0x7fff001fedca = t431;
    *(uint8_t*)0x7fff001fedc9 = t432;
    *(uint64_t*)0x7fff001fedc8 = v5755;

    // 0x140ac28ab: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5809;

    // 0x140ac28c6: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t433;
    *(uint8_t*)0x7fff001fedde = t434;
    *(uint8_t*)0x7fff001feddd = t435;
    *(uint8_t*)0x7fff001feddc = t436;
    *(uint8_t*)0x7fff001feddb = t437;
    *(uint8_t*)0x7fff001fedda = t438;
    *(uint8_t*)0x7fff001fedd9 = t439;
    *(uint64_t*)0x7fff001fedd8 = v5859;

    // 0x140ac2929: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t440;
    *(uint8_t*)0x7fff001fede6 = t441;
    *(uint8_t*)0x7fff001fede5 = t442;
    *(uint8_t*)0x7fff001fede4 = t443;
    *(uint8_t*)0x7fff001fede3 = t444;
    *(uint8_t*)0x7fff001fede2 = t445;
    *(uint8_t*)0x7fff001fede1 = t446;
    *(uint64_t*)0x7fff001fede0 = v5989;

    // 0x140ac295b: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v6062;

    // 0x140ac298e: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6125;

    // 0x140ac29cb: mov dword ptr [rbp - 8], r12d
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x140ac29e0: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ac29e6: cmp eax, r10d
    *(bytes<0>*)<sym> = 0x3725e9;

    // 0x140ac2a03: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v6319;

    // 0x140ac2a40: cmp qword ptr [rbp - 0x10], rdx
    *(bytes<0>*)<sym> = v6062;

    // 0x140ac2a53: cmp r11, rdx
    *(bytes<0>*)<sym> = v6143;

    // 0x140ac2a72: cmp r10d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ac2a7f: cmp r9d, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = 0x24ef8b;

    // 0x140ac2aa3: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x99;
    *(uint8_t*)0x7fff001fee26 = 0x5e;
    *(uint8_t*)0x7fff001fee25 = 0xc9;
    *(uint8_t*)0x7fff001fee24 = 0x3b;
    *(uint8_t*)0x7fff001fee23 = 0xe2;
    *(uint8_t*)0x7fff001fee22 = 0xf7;
    *(uint8_t*)0x7fff001fee21 = 0x25;
    *(uint64_t*)0x7fff001fee20 = v6605;

    // 0x140ac2ade: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v6681;

    // 0x140ac2b17: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v6748;

    // 0x140ac2b25: mov eax, edx
    *(bytes<0>*)<sym> = t447;

    // 0x140ac2b29: add ecx, edx
    *(bytes<0>*)<sym> = t447;

    // 0x140ac2b40: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v6823;

    // 0x140ac2b48: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = 0x66;
    *(uint8_t*)0x7fff001fee16 = 0xa1;
    *(uint8_t*)0x7fff001fee15 = 0x36;
    *(uint8_t*)0x7fff001fee14 = 0xc4;
    *(uint8_t*)0x7fff001fee13 = 0x1d;
    *(uint8_t*)0x7fff001fee12 = 0x8;
    *(uint8_t*)0x7fff001fee11 = 0xda;
    *(uint64_t*)0x7fff001fee10 = v6842;

    // 0x140ac2b52: mov eax, edx
    *(bytes<0>*)<sym> = t447;

    // 0x140ac2b54: and eax, r10d
    *(bytes<0>*)<sym> = t448;

    // 0x140ac2b57: and esi, r10d
    *(bytes<0>*)<sym> = t449;

    // 0x140ac2b5a: and ecx, r10d
    *(bytes<0>*)<sym> = t449;

    // 0x140ac2b62: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t450;
    *(uint8_t*)0x7fff001fed56 = t451;
    *(uint8_t*)0x7fff001fed55 = t452;
    *(uint8_t*)0x7fff001fed54 = t453;
    *(uint8_t*)0x7fff001fed53 = t454;
    *(uint8_t*)0x7fff001fed52 = t455;
    *(uint8_t*)0x7fff001fed51 = t456;
    *(uint64_t*)0x7fff001fed50 = v6879;

    // 0x140ac2b70: mov edx, r10d
    *(bytes<0>*)<sym> = t457;

    // 0x140ac2b73: and edx, edi
    *(bytes<0>*)<sym> = t458;

    // 0x140ac2b75: mov dword ptr [rbp - 0x48], edx
    *(uint8_t*)0x7fff001fedeb = t459;
    *(uint8_t*)0x7fff001fedea = t460;
    *(uint8_t*)0x7fff001fede9 = t461;
    *(uint32_t*)0x7fff001fede8 = v6911;

    // 0x140ac2b78: cmp eax, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ac2b82: mov dword ptr [rbp - 0x88], eax
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint8_t*)0x7fff001feda8 = 0x0;
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x140ac2b88: add r10d, eax
    *(bytes<0>*)<sym> = t457;

    // 0x140ac2b8d: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ac2b92: mov dword ptr [rbp - 0x84], eax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint32_t*)0x7fff001fedac = 0x0;

    // 0x140ac2ba4: mov ecx, edx
    *(bytes<0>*)<sym> = t462;

    // 0x140ac2ba6: and ecx, esi
    *(bytes<0>*)<sym> = t463;

    // 0x140ac2bac: mov ecx, edx
    *(bytes<0>*)<sym> = t462;

    // 0x140ac2bae: shr ecx, 0x15
    *(bytes<0>*)<sym> = t464;

    // 0x140ac2bc1: mov edi, r8d
    *(bytes<0>*)<sym> = t465;

    // 0x140ac2bef: cmp qword ptr [rbp - 0xd8], r14
    *(bytes<0>*)<sym> = v6681;

    // 0x140ac2c0f: cmp r9, r14
    *(bytes<0>*)<sym> = v6766;

    // 0x140ac2c6e: and edx, ecx
    *(bytes<0>*)<sym> = t466;

    // 0x140ac2c73: and r10d, ecx
    *(bytes<0>*)<sym> = t466;

    // 0x140ac2c83: cmp dword ptr [rbp - 0x48], r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ac2ca3: mov qword ptr [r11 + rbx], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v7385;

    // 0x140ac2cb3: test esi, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ac2cc3: cmp edx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ac2cd4: mov qword ptr [rdx], rdi
    *(uint8_t*)0x7fff001fee47 = t467;
    *(uint8_t*)0x7fff001fee46 = t468;
    *(uint8_t*)0x7fff001fee45 = t469;
    *(uint8_t*)0x7fff001fee44 = t470;
    *(uint8_t*)0x7fff001fee43 = t471;
    *(uint8_t*)0x7fff001fee42 = t472;
    *(uint8_t*)0x7fff001fee41 = t473;
    *(uint64_t*)0x7fff001fee40 = v7455;

    // 0x140ac2cde: mov qword ptr [rdx + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t474;
    *(uint8_t*)0x7fff001fee4e = t475;
    *(uint8_t*)0x7fff001fee4d = t476;
    *(uint8_t*)0x7fff001fee4c = t477;
    *(uint8_t*)0x7fff001fee4b = t478;
    *(uint8_t*)0x7fff001fee4a = t479;
    *(uint8_t*)0x7fff001fee49 = t480;
    *(uint64_t*)0x7fff001fee48 = v7468;

    // 0x140ac2ce6: mov qword ptr [rdx + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t481;
    *(uint8_t*)0x7fff001fee76 = t482;
    *(uint8_t*)0x7fff001fee75 = t483;
    *(uint8_t*)0x7fff001fee74 = t484;
    *(uint8_t*)0x7fff001fee73 = t485;
    *(uint8_t*)0x7fff001fee72 = t486;
    *(uint8_t*)0x7fff001fee71 = t487;
    *(uint64_t*)0x7fff001fee70 = v7481;

    // 0x140ac2cee: mov qword ptr [rdx + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = t488;
    *(uint8_t*)0x7fff001fee96 = t489;
    *(uint8_t*)0x7fff001fee95 = t490;
    *(uint8_t*)0x7fff001fee94 = t491;
    *(uint8_t*)0x7fff001fee93 = t492;
    *(uint8_t*)0x7fff001fee92 = t493;
    *(uint8_t*)0x7fff001fee91 = t494;
    *(uint64_t*)0x7fff001fee90 = v7494;

    // 0x140ac2cf6: mov qword ptr [rdx + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t495;
    *(uint8_t*)0x7fff001fef2e = t496;
    *(uint8_t*)0x7fff001fef2d = t497;
    *(uint8_t*)0x7fff001fef2c = t498;
    *(uint8_t*)0x7fff001fef2b = t499;
    *(uint8_t*)0x7fff001fef2a = t500;
    *(uint8_t*)0x7fff001fef29 = t501;
    *(uint64_t*)0x7fff001fef28 = v7507;

    // 0x140ac2d03: test r9d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ac2d14: add r8d, ecx
    *(bytes<0>*)<sym> = t502;

    // 0x140ac2d5a: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t503;
    *(uint8_t*)0x7fff001fee06 = t504;
    *(uint8_t*)0x7fff001fee05 = t505;
    *(uint8_t*)0x7fff001fee04 = t506;
    *(uint8_t*)0x7fff001fee03 = t507;
    *(uint8_t*)0x7fff001fee02 = t508;
    *(uint8_t*)0x7fff001fee01 = t509;
    *(uint64_t*)0x7fff001fee00 = v7655;

    // 0x140ac2d61: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t510;
    *(uint8_t*)0x7fff001fee2e = t511;
    *(uint8_t*)0x7fff001fee2d = t512;
    *(uint8_t*)0x7fff001fee2c = t513;
    *(uint8_t*)0x7fff001fee2b = t514;
    *(uint8_t*)0x7fff001fee2a = t515;
    *(uint8_t*)0x7fff001fee29 = t516;
    *(uint64_t*)0x7fff001fee28 = v7674;

    // 0x140ac2d6c: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t517;
    *(uint8_t*)0x7fff001fee1e = t518;
    *(uint8_t*)0x7fff001fee1d = t519;
    *(uint8_t*)0x7fff001fee1c = t520;
    *(uint8_t*)0x7fff001fee1b = t521;
    *(uint8_t*)0x7fff001fee1a = t522;
    *(uint8_t*)0x7fff001fee19 = t523;
    *(uint64_t*)0x7fff001fee18 = v7693;

    // 0x140ac2e24: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t524;
    *(uint8_t*)0x7fff001fedf6 = t525;
    *(uint8_t*)0x7fff001fedf5 = t526;
    *(uint8_t*)0x7fff001fedf4 = t527;
    *(uint8_t*)0x7fff001fedf3 = t528;
    *(uint8_t*)0x7fff001fedf2 = t529;
    *(uint8_t*)0x7fff001fedf1 = t530;
    *(uint64_t*)0x7fff001fedf0 = v7889;

    // 0x140ac2e2b: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = 0x95;
    *(uint8_t*)0x7fff001fee0e = 0xe6;
    *(uint8_t*)0x7fff001fee0d = 0x3f;
    *(uint8_t*)0x7fff001fee0c = 0x17;
    *(uint8_t*)0x7fff001fee0b = 0x93;
    *(uint8_t*)0x7fff001fee0a = 0x34;
    *(uint8_t*)0x7fff001fee09 = 0x67;
    *(uint64_t*)0x7fff001fee08 = v7908;

    // 0x140ac2e40: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t531;
    *(uint8_t*)0x7fff001fedb6 = t532;
    *(uint8_t*)0x7fff001fedb5 = t533;
    *(uint8_t*)0x7fff001fedb4 = t534;
    *(uint8_t*)0x7fff001fedb3 = t535;
    *(uint8_t*)0x7fff001fedb2 = t536;
    *(uint8_t*)0x7fff001fedb1 = t537;
    *(uint64_t*)0x7fff001fedb0 = v7945;

    // 0x140ac2e8d: mov qword ptr [rcx + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t538;
    *(uint8_t*)0x7fff001fef36 = t539;
    *(uint8_t*)0x7fff001fef35 = t540;
    *(uint8_t*)0x7fff001fef34 = t541;
    *(uint8_t*)0x7fff001fef33 = t542;
    *(uint8_t*)0x7fff001fef32 = t543;
    *(uint8_t*)0x7fff001fef31 = t544;
    *(uint64_t*)0x7fff001fef30 = v8045;

    // 0x140ac2ebb: mov qword ptr [rcx + 0xf8], r10
    *(uint8_t*)0x7fff001fef3f = t545;
    *(uint8_t*)0x7fff001fef3e = t546;
    *(uint8_t*)0x7fff001fef3d = t547;
    *(uint8_t*)0x7fff001fef3c = t548;
    *(uint8_t*)0x7fff001fef3b = t549;
    *(uint8_t*)0x7fff001fef3a = t550;
    *(uint8_t*)0x7fff001fef39 = t551;
    *(uint64_t*)0x7fff001fef38 = v8097;

    // 0x140ac2ee5: mov qword ptr [r14 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t552;
    *(uint8_t*)0x7fff001fef66 = t553;
    *(uint8_t*)0x7fff001fef65 = t554;
    *(uint8_t*)0x7fff001fef64 = t555;
    *(uint8_t*)0x7fff001fef63 = t556;
    *(uint8_t*)0x7fff001fef62 = t557;
    *(uint8_t*)0x7fff001fef61 = t558;
    *(uint64_t*)0x7fff001fef60 = v8142;

    // 0x140ac2ef9: mov qword ptr [r14 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t559;
    *(uint8_t*)0x7fff001fefb6 = t560;
    *(uint8_t*)0x7fff001fefb5 = t561;
    *(uint8_t*)0x7fff001fefb4 = t562;
    *(uint8_t*)0x7fff001fefb3 = t563;
    *(uint8_t*)0x7fff001fefb2 = t564;
    *(uint8_t*)0x7fff001fefb1 = t565;
    *(uint64_t*)0x7fff001fefb0 = v8185;

    // 0x140ac2f43: mov qword ptr [r14 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t566;
    *(uint8_t*)0x7fff001fefde = t567;
    *(uint8_t*)0x7fff001fefdd = t568;
    *(uint8_t*)0x7fff001fefdc = t569;
    *(uint8_t*)0x7fff001fefdb = t570;
    *(uint8_t*)0x7fff001fefda = t571;
    *(uint8_t*)0x7fff001fefd9 = t572;
    *(uint64_t*)0x7fff001fefd8 = v8252;

    // 0x1403a527b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x52;
    *(uint64_t*)0x7fff001fee38 = 0x1403a5280;

    // 0x1403a5288: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x52;
    *(uint64_t*)0x7fff001feff8 = 0x1403a528c;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t573;
    *(uint8_t*)0x0 = t573;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t574;
    *(uint8_t*)0x0 = t574;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t575;
    *(uint8_t*)0x0 = t575;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t576;
    *(uint8_t*)0x0 = t576;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t577;
    *(uint8_t*)0x0 = t577;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t578;
    *(uint8_t*)0x0 = t578;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t579;
    *(uint8_t*)0x0 = t579;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t580;
    *(uint8_t*)0x0 = t580;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t581;
    *(uint8_t*)0x0 = t581;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t582;
    *(uint8_t*)0x0 = t582;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t583;
    *(uint8_t*)0x0 = t583;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t584;
    *(uint8_t*)0x0 = t584;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t585;
    *(uint8_t*)0x0 = t585;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t586;
    *(uint8_t*)0x0 = t586;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t587;
    *(uint8_t*)0x0 = t587;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t588;
    *(uint8_t*)0x0 = t588;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t589;
    *(uint8_t*)0x0 = t589;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t590;
    *(uint8_t*)0x0 = t590;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t591;
    *(uint8_t*)0x0 = t591;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t592;
    *(uint8_t*)0x0 = t592;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t593;
    *(uint8_t*)0x0 = t593;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t594;
    *(uint8_t*)0x0 = t594;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t595;
    *(uint8_t*)0x0 = t595;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t596;
    *(uint8_t*)0x0 = t596;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t597;
    *(uint8_t*)0x0 = t597;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t598;
    *(uint8_t*)0x0 = t598;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t599;
    *(uint8_t*)0x0 = t599;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t600;
    *(uint8_t*)0x0 = t600;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t601;
    *(uint8_t*)0x0 = t601;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t602;
    *(uint8_t*)0x0 = t602;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t603;
    *(uint8_t*)0x0 = t603;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t604;
    *(uint8_t*)0x0 = t604;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t605;
    *(uint8_t*)0x0 = t605;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t606;
    *(uint8_t*)0x0 = t606;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t607;
    *(uint8_t*)0x0 = t607;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t608;
    *(uint8_t*)0x0 = t608;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t609;
    *(uint8_t*)0x0 = t609;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t610;
    *(uint8_t*)0x0 = t610;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t611;
    *(uint8_t*)0x0 = t611;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t612;
    *(uint8_t*)0x0 = t612;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t613;
    *(uint8_t*)0x0 = t613;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t614;
    *(uint8_t*)0x0 = t614;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t615;
    *(uint8_t*)0x0 = t615;
```
