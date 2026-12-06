# Devirtualized pseudocode — chain driver_1403f7803

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403f7803` |
| seed | `0x9ed06b27789c2932` |
| insns_emulated | `3570` |
| expected_insns | `921` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x540a93c084095e8e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 903 |
| raw mem_writes | 6289 |
| stmts after lifting | 2168 |
| constant-only writes before fold | 1078 |
| constant-only writes after fold  | 1078 |
| byte-stores coalesced | 116 |
| stmts killed by DCE | 548 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.56 |

## Final register state (meta.final_regs)

```
   rax = 0x540a93c084094a9a
   rcx = 0x86bfd8adfb17d631
   rdx = 0x0
   r12 = 0x1f806f20e5
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x540a93c084095e90
```

## CSE common sub-expressions

```
    t1 = (v2805 - v2853)
    t2 = (v2865 + v2855)
    t3 = (v2880 + v2872)
    t4 = (v2958 + v2855)
    t5 = (v2965 - v2890)
    t6 = (v2981 + v2973)
    t7 = (v2991 + v2890)
    t8 = (0xfffffffffffffec8 + (v2782 + v2995))
    t9 = -(v2995)
   t10 = (v4320 ^ v4318)
   t11 = (v4322 * v4318)
   t12 = (v4333 >> 0x3c)
   t13 = (v4342 >> 0x20)
   t14 = (v4344 >> (zext<64>(extract<7:0>(v4335)) & 0x3f))
   t15 = (v4351 ^ v4329)
   t16 = (v4366 * v4318)
   t17 = (v4379 ^ v4377)
   t18 = (v4381 * v4377)
   t19 = (v4392 >> 0x3c)
   t20 = (v4401 >> 0x20)
   t21 = (v4403 >> (zext<64>(extract<7:0>(v4394)) & 0x3f))
   t22 = (v4410 ^ v4388)
   t23 = (v4417 * v4377)
   t24 = (v4373 ^ v4424)
   t25 = (v4435 ^ v4428)
   t26 = (v4446 ^ v4444)
   t27 = (v4448 * v4444)
   t28 = (v4459 >> 0x3c)
   t29 = (v4468 >> 0x20)
   t30 = (v4470 >> (zext<64>(extract<7:0>(v4461)) & 0x3f))
   t31 = (v4477 ^ v4455)
   t32 = (v4484 * v4444)
   t33 = (v4491 ^ v4424)
   t34 = (v4504 ^ v4502)
   t35 = (v4506 * v4502)
   t36 = (v4517 >> 0x3c)
   t37 = (v4526 >> 0x20)
   t38 = (v4528 >> (zext<64>(extract<7:0>(v4519)) & 0x3f))
   t39 = (v4542 ^ v4495)
   t40 = (v4544 | v4437)
   t41 = (v4535 ^ v4513)
   t42 = (v4558 * v4502)
   t43 = (v4565 ^ v4424)
   t44 = (v4576 ^ v4569)
   t45 = (v4578 | v4551)
   t46 = concat(0x0, ((v4628 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v4634)
   t48 = (v3075 ^ v4653)
   t49 = (v4655 * v4653)
   t50 = (v4666 >> 0x3c)
   t51 = (v4675 >> 0x20)
   t52 = (v4677 >> (zext<64>(extract<7:0>(v4668)) & 0x3f))
   t53 = (v4684 ^ v4662)
   t54 = (v4691 * v4653)
   t55 = (v4698 ^ v4424)
   t56 = (v4720 - v4358)
   t57 = (v4722 - v4619)
   t58 = (v4738 + v4730)
   t59 = (v4752 ^ v4748)
   t60 = (v4754 * v4748)
   t61 = (v4765 >> 0x3c)
   t62 = (v4774 >> 0x20)
   t63 = (v4776 >> (zext<64>(extract<7:0>(v4767)) & 0x3f))
   t64 = (v4792 ^ v4790)
   t65 = (v4794 * v4790)
   t66 = (v4805 >> 0x3c)
   t67 = (v4814 >> 0x20)
   t68 = (v4816 >> (zext<64>(extract<7:0>(v4807)) & 0x3f))
   t69 = (v4783 ^ v4761)
   t70 = (v4830 * v4748)
   t71 = (v4823 ^ v4801)
   t72 = (v4841 * v4790)
   t73 = (v4837 ^ v4848)
   t74 = (v4859 ^ v4852)
   t75 = (v4872 ^ v4868)
   t76 = (v4874 * v4868)
   t77 = (v4885 >> 0x3c)
   t78 = (v4894 >> 0x20)
   t79 = (v4896 >> (zext<64>(extract<7:0>(v4887)) & 0x3f))
   t80 = (v4903 ^ v4881)
   t81 = (v4910 * v4868)
   t82 = (v4917 ^ v4848)
   t83 = (v4928 ^ v4921)
   t84 = (v4740 * v4635)
   t85 = (v4619 + v4937)
   t86 = (v4952 + v4358)
   t87 = (v4962 - v4954)
   t88 = (v4930 | v4861)
   t89 = concat(0x0, ((v4994 == 1) ? 0x1 : 0x0))
   t90 = (v5007 ^ v5005)
   t91 = (v5011 * v5005)
   t92 = (v5022 >> 0x3c)
   t93 = (v5031 >> 0x20)
   t94 = (v5033 >> (zext<64>(extract<7:0>(v5024)) & 0x3f))
   t95 = (v5040 ^ v5018)
   t96 = (v5047 * v5005)
   t97 = (v5054 ^ v4848)
   t98 = concat(0x0, ((v5080 == 1) ? 0x1 : 0x0))
   t99 = (v5088 ^ v5086)
  t100 = (v5090 * v5086)
  t101 = (v5101 >> 0x3c)
  t102 = (v5110 >> 0x20)
  t103 = (v5112 >> (zext<64>(extract<7:0>(v5103)) & 0x3f))
  t104 = (v5119 ^ v5097)
  t105 = (v5146 * v5086)
  t106 = (v5153 ^ v4848)
  t107 = (v5175 - v4358)
  t108 = (v5177 - v4619)
  t109 = (v5185 - v4937)
  t110 = (v5209 + v5201)
  t111 = (v4954 + v2792)
  t112 = (v5235 + v5227)
  t113 = (v5279 ^ v3131)
  t114 = (v5305 - v5287)
  t115 = (v5347 - v5319)
  t116 = (v5357 + v5319)
  t117 = (v5833 * v5825)
  t118 = (v5904 * v5895)
  t119 = (v5912 + v5818)
  t120 = (v5818 - v5935)
  t121 = (v5829 - v5935)
  t122 = (v5835 - v5935)
  t123 = (v5935 + v5947)
  t124 = (v5951 - v5947)
  t125 = (v5959 - v5947)
  t126 = (v5975 * v5886)
  t127 = (v5967 + v5991)
  t128 = (v5983 - v5991)
  t129 = (v6036 + v6045)
  t130 = (v6055 + v6047)
  t131 = (v6065 - v6047)
  t132 = (v6075 + v6067)
  t133 = (v6077 * v5895)
  t134 = (v6085 + v6057)
  t135 = (v6057 - v6108)
  t136 = (v6124 * v6045)
  t137 = (v6126 - v6108)
  t138 = (v6130 - v6118)
  t139 = (v6146 + v6138)
  t140 = (v6122 * v6108)
  t141 = (v6118 + v6108)
  t142 = (v6156 - v6118)
  t143 = (v6148 * v5886)
  t144 = (v6160 + v6172)
  t145 = (v6162 - v6172)
  t146 = (v6219 * v6208)
  t147 = (v6223 + v6217)
  t148 = (v6375 - v6390)
  t149 = (v6386 - v6390)
  t150 = (v6382 * v6390)
  t151 = (v6402 + v6390)
  t152 = (v6406 - v6402)
  t153 = (v6414 - v6402)
  t154 = (v6420 * v6170)
  t155 = (v6418 + v6438)
  t156 = (v6428 - v6438)
  t157 = (v6506 * v5895)
  t158 = (v6520 + v6514)
  t159 = (v6536 | v6436)
  t160 = (v6538 | v5329)
  t161 = (v6563 - v6565)
  t162 = (v6567 * v6575)
  t163 = (v6582 + v6565)
  t164 = (v6598 * v6575)
  t165 = (v6610 * v6612)
  t166 = (v6614 * v6227)
  t167 = (v6618 + v6612)
  t168 = concat(extract<63:8>(v6436), 0x0)
  t169 = concat(extract<63:8>(v6729), 0x1)
  t170 = concat(extract<63:8>(v6729), 0x0)
  t171 = (v6905 * v6647)
  t172 = (v6930 - v6928)
  t173 = (v6940 + v6932)
  t174 = (v6907 - v6911)
  t175 = (v6942 * v6958)
  t176 = (v6958 * v6950)
  t177 = (v6921 - v6911)
  t178 = (v6968 - v6964)
  t179 = (v6984 + v6976)
  t180 = (v6950 - v6964)
  t181 = (v6964 + v6911)
  t182 = (v7061 - v7059)
  t183 = -(v7059)
  t184 = (v7087 * v6545)
  t185 = (v7099 + v7095)
  t186 = (v7107 - v7095)
  t187 = (v7154 * v7156)
  t188 = (v7162 + v7158)
  t189 = (v7183 * v7156)
  t190 = (v7189 + v7185)
  t191 = (v7210 * v7156)
  t192 = (v7216 + v7212)
  t193 = (v6960 + v6928)
  t194 = (v7245 - v7237)
  t195 = (v7259 - v7237)
  t196 = (v7279 + v7277)
  t197 = (v7237 + v2792)
  t198 = (v7309 + v7301)
  t199 = (v7354 * v7156)
  t200 = (v7390 + v7362)
  t201 = (v7406 + v7398)
  t202 = (v7408 + v5249)
  t203 = (v7592 * v7590)
  t204 = (v7598 >> 0x20)
  t205 = (v7607 >> 0x3c)
  t206 = (v7600 >> (zext<64>(extract<7:0>(v7609)) & 0x3f))
  t207 = (v7616 ^ v7594)
  t208 = (v7625 * v7590)
  t209 = (v7632 ^ v7508)
  t210 = (v7588 << 0x1a)
  t211 = (v7643 | v7482)
  t212 = (v7670 * v7636)
  t213 = (v7676 ^ v7508)
  t214 = (v7678 ^ v7672)
  t215 = (v7636 * v7623)
  t216 = (v7696 - v7692)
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
  t301 = extract<63:56>(v2805)
  t302 = extract<55:48>(v2805)
  t303 = extract<47:40>(v2805)
  t304 = extract<39:32>(v2805)
  t305 = extract<31:24>(v2805)
  t306 = extract<23:16>(v2805)
  t307 = extract<15:8>(v2805)
  t308 = extract<63:56>(v2943)
  t309 = extract<55:48>(v2943)
  t310 = extract<47:40>(v2943)
  t311 = extract<39:32>(v2943)
  t312 = extract<31:24>(v2943)
  t313 = extract<23:16>(v2943)
  t314 = extract<15:8>(v2943)
  t315 = extract<63:56>(v3047)
  t316 = extract<55:48>(v3047)
  t317 = extract<47:40>(v3047)
  t318 = extract<39:32>(v3047)
  t319 = extract<31:24>(v3047)
  t320 = extract<23:16>(v3047)
  t321 = extract<15:8>(v3047)
  t322 = extract<63:56>(v3062)
  t323 = extract<55:48>(v3062)
  t324 = extract<47:40>(v3062)
  t325 = extract<39:32>(v3062)
  t326 = extract<31:24>(v3062)
  t327 = extract<23:16>(v3062)
  t328 = extract<15:8>(v3062)
  t329 = extract<63:56>(v3092)
  t330 = extract<55:48>(v3092)
  t331 = extract<47:40>(v3092)
  t332 = extract<39:32>(v3092)
  t333 = extract<31:24>(v3092)
  t334 = extract<23:16>(v3092)
  t335 = extract<15:8>(v3092)
  t336 = extract<63:56>(v3118)
  t337 = extract<55:48>(v3118)
  t338 = extract<47:40>(v3118)
  t339 = extract<39:32>(v3118)
  t340 = extract<31:24>(v3118)
  t341 = extract<23:16>(v3118)
  t342 = extract<15:8>(v3118)
  t343 = extract<63:56>(v3131)
  t344 = extract<55:48>(v3131)
  t345 = extract<47:40>(v3131)
  t346 = extract<39:32>(v3131)
  t347 = extract<31:24>(v3131)
  t348 = extract<23:16>(v3131)
  t349 = extract<15:8>(v3131)
  t350 = extract<63:56>(v3144)
  t351 = extract<55:48>(v3144)
  t352 = extract<47:40>(v3144)
  t353 = extract<39:32>(v3144)
  t354 = extract<31:24>(v3144)
  t355 = extract<23:16>(v3144)
  t356 = extract<15:8>(v3144)
  t357 = extract<63:56>(v3157)
  t358 = extract<55:48>(v3157)
  t359 = extract<47:40>(v3157)
  t360 = extract<39:32>(v3157)
  t361 = extract<31:24>(v3157)
  t362 = extract<23:16>(v3157)
  t363 = extract<15:8>(v3157)
  t364 = (extract<31:0>(v4632) & 0x1)
  t365 = extract<63:56>(v4635)
  t366 = extract<55:48>(v4635)
  t367 = extract<47:40>(v4635)
  t368 = extract<39:32>(v4635)
  t369 = extract<31:24>(v4634)
  t370 = extract<23:16>(v4634)
  t371 = extract<15:8>(v4634)
  t372 = extract<63:56>(v4702)
  t373 = extract<55:48>(v4702)
  t374 = extract<47:40>(v4702)
  t375 = extract<39:32>(v4702)
  t376 = extract<31:24>(v4702)
  t377 = extract<23:16>(v4702)
  t378 = extract<15:8>(v4702)
  t379 = (v5058 - v5065)
  t380 = extract<63:56>(v5157)
  t381 = extract<55:48>(v5157)
  t382 = extract<47:40>(v5157)
  t383 = extract<39:32>(v5157)
  t384 = extract<31:24>(v5157)
  t385 = extract<23:16>(v5157)
  t386 = extract<15:8>(v5157)
  t387 = extract<63:56>(v5249)
  t388 = extract<55:48>(v5249)
  t389 = extract<47:40>(v5249)
  t390 = extract<39:32>(v5249)
  t391 = extract<31:24>(v5249)
  t392 = extract<23:16>(v5249)
  t393 = extract<15:8>(v5249)
  t394 = extract<63:56>(v5287)
  t395 = extract<55:48>(v5287)
  t396 = extract<47:40>(v5287)
  t397 = extract<39:32>(v5287)
  t398 = extract<31:24>(v5287)
  t399 = extract<23:16>(v5287)
  t400 = extract<15:8>(v5287)
  t401 = extract<63:56>(v5361)
  t402 = extract<55:48>(v5361)
  t403 = extract<47:40>(v5361)
  t404 = extract<39:32>(v5361)
  t405 = extract<31:24>(v5361)
  t406 = extract<23:16>(v5361)
  t407 = extract<15:8>(v5361)
  t408 = extract<63:56>(v5916)
  t409 = extract<55:48>(v5916)
  t410 = extract<47:40>(v5916)
  t411 = extract<39:32>(v5916)
  t412 = extract<31:24>(v5916)
  t413 = extract<23:16>(v5916)
  t414 = extract<15:8>(v5916)
  t415 = extract<63:56>(v6015)
  t416 = extract<55:48>(v6015)
  t417 = extract<47:40>(v6015)
  t418 = extract<39:32>(v6015)
  t419 = extract<31:24>(v6015)
  t420 = extract<23:16>(v6015)
  t421 = extract<15:8>(v6015)
  t422 = extract<63:56>(v6089)
  t423 = extract<55:48>(v6089)
  t424 = extract<47:40>(v6089)
  t425 = extract<39:32>(v6089)
  t426 = extract<31:24>(v6089)
  t427 = extract<23:16>(v6089)
  t428 = extract<15:8>(v6089)
  t429 = extract<63:56>(v6208)
  t430 = extract<55:48>(v6208)
  t431 = extract<47:40>(v6208)
  t432 = extract<39:32>(v6208)
  t433 = extract<63:56>(v6545)
  t434 = extract<55:48>(v6545)
  t435 = extract<47:40>(v6545)
  t436 = extract<39:32>(v6545)
  t437 = extract<31:24>(v6545)
  t438 = extract<23:16>(v6545)
  t439 = extract<15:8>(v6545)
  t440 = extract<63:56>(v6677)
  t441 = extract<55:48>(v6677)
  t442 = extract<47:40>(v6677)
  t443 = extract<39:32>(v6677)
  t444 = extract<31:24>(v6677)
  t445 = extract<23:16>(v6677)
  t446 = extract<15:8>(v6677)
  t447 = extract<63:56>(v6692)
  t448 = extract<55:48>(v6692)
  t449 = extract<47:40>(v6692)
  t450 = extract<39:32>(v6692)
  t451 = extract<31:24>(v6692)
  t452 = extract<23:16>(v6692)
  t453 = extract<15:8>(v6692)
  t454 = extract<63:56>(v6196)
  t455 = extract<55:48>(v6196)
  t456 = extract<47:40>(v6196)
  t457 = extract<39:32>(v6196)
  t458 = extract<31:24>(v6196)
  t459 = extract<23:16>(v6196)
  t460 = extract<15:8>(v6196)
  t461 = extract<63:56>(v6716)
  t462 = extract<55:48>(v6716)
  t463 = extract<47:40>(v6716)
  t464 = extract<39:32>(v6716)
  t465 = extract<31:24>(v6716)
  t466 = extract<23:16>(v6716)
  t467 = extract<15:8>(v6716)
  t468 = extract<63:56>(v6729)
  t469 = extract<55:48>(v6729)
  t470 = extract<47:40>(v6729)
  t471 = extract<39:32>(v6729)
  t472 = extract<31:24>(v6729)
  t473 = extract<23:16>(v6729)
  t474 = extract<15:8>(v6729)
  t475 = extract<63:56>(v6240)
  t476 = extract<55:48>(v6240)
  t477 = extract<47:40>(v6240)
  t478 = extract<39:32>(v6240)
  t479 = extract<31:24>(v6240)
  t480 = extract<23:16>(v6240)
  t481 = extract<15:8>(v6240)
  t482 = extract<63:56>(v6475)
  t483 = extract<55:48>(v6475)
  t484 = extract<47:40>(v6475)
  t485 = extract<39:32>(v6475)
  t486 = extract<31:24>(v6475)
  t487 = extract<23:16>(v6475)
  t488 = extract<15:8>(v6475)
  t489 = extract<63:56>(v6528)
  t490 = extract<55:48>(v6528)
  t491 = extract<47:40>(v6528)
  t492 = extract<39:32>(v6528)
  t493 = extract<31:24>(v6528)
  t494 = extract<23:16>(v6528)
  t495 = extract<15:8>(v6528)
  t496 = extract<63:56>(v6586)
  t497 = extract<55:48>(v6586)
  t498 = extract<47:40>(v6586)
  t499 = extract<39:32>(v6586)
  t500 = extract<31:24>(v6586)
  t501 = extract<23:16>(v6586)
  t502 = extract<15:8>(v6586)
  t503 = extract<63:56>(v6639)
  t504 = extract<55:48>(v6639)
  t505 = extract<47:40>(v6639)
  t506 = extract<39:32>(v6639)
  t507 = extract<31:24>(v6639)
  t508 = extract<23:16>(v6639)
  t509 = extract<15:8>(v6639)
  t510 = extract<63:56>(v6622)
  t511 = extract<55:48>(v6622)
  t512 = extract<47:40>(v6622)
  t513 = extract<39:32>(v6622)
  t514 = extract<31:24>(v6622)
  t515 = extract<23:16>(v6622)
  t516 = extract<15:8>(v6622)
  t517 = extract<63:56>(v7038)
  t518 = extract<55:48>(v7038)
  t519 = extract<47:40>(v7038)
  t520 = extract<39:32>(v7038)
  t521 = extract<31:24>(v7038)
  t522 = extract<23:16>(v7038)
  t523 = extract<15:8>(v7038)
  t524 = extract<63:56>(v7135)
  t525 = extract<55:48>(v7135)
  t526 = extract<47:40>(v7135)
  t527 = extract<39:32>(v7135)
  t528 = extract<31:24>(v7135)
  t529 = extract<23:16>(v7135)
  t530 = extract<15:8>(v7135)
  t531 = extract<63:56>(v7164)
  t532 = extract<55:48>(v7164)
  t533 = extract<47:40>(v7164)
  t534 = extract<39:32>(v7164)
  t535 = extract<31:24>(v7164)
  t536 = extract<23:16>(v7164)
  t537 = extract<15:8>(v7164)
  t538 = extract<63:56>(v7191)
  t539 = extract<55:48>(v7191)
  t540 = extract<47:40>(v7191)
  t541 = extract<39:32>(v7191)
  t542 = extract<31:24>(v7191)
  t543 = extract<23:16>(v7191)
  t544 = extract<15:8>(v7191)
  t545 = extract<63:56>(v7218)
  t546 = extract<55:48>(v7218)
  t547 = extract<47:40>(v7218)
  t548 = extract<39:32>(v7218)
  t549 = extract<31:24>(v7218)
  t550 = extract<23:16>(v7218)
  t551 = extract<15:8>(v7218)
  t552 = extract<63:56>(v7319)
  t553 = extract<55:48>(v7319)
  t554 = extract<47:40>(v7319)
  t555 = extract<39:32>(v7319)
  t556 = extract<31:24>(v7319)
  t557 = extract<23:16>(v7319)
  t558 = extract<15:8>(v7319)
  t559 = extract<63:56>(v7464)
  t560 = extract<55:48>(v7464)
  t561 = extract<47:40>(v7464)
  t562 = extract<39:32>(v7464)
  t563 = extract<31:24>(v7464)
  t564 = extract<23:16>(v7464)
  t565 = extract<15:8>(v7464)
  t566 = extract<63:56>(v7472)
  t567 = extract<55:48>(v7472)
  t568 = extract<47:40>(v7472)
  t569 = extract<39:32>(v7472)
  t570 = extract<31:24>(v7472)
  t571 = extract<23:16>(v7472)
  t572 = extract<15:8>(v7472)
  t573 = extract<63:56>(v7504)
  t574 = extract<55:48>(v7504)
  t575 = extract<47:40>(v7504)
  t576 = extract<39:32>(v7504)
  t577 = extract<31:24>(v7504)
  t578 = extract<23:16>(v7504)
  t579 = extract<15:8>(v7504)
  t580 = extract<63:56>(v7502)
  t581 = extract<55:48>(v7502)
  t582 = extract<47:40>(v7502)
  t583 = extract<39:32>(v7502)
  t584 = extract<31:24>(v7502)
  t585 = extract<23:16>(v7502)
  t586 = extract<15:8>(v7502)
  t587 = extract<63:56>(v7650)
  t588 = extract<55:48>(v7650)
  t589 = extract<47:40>(v7650)
  t590 = extract<39:32>(v7650)
  t591 = extract<31:24>(v7650)
  t592 = extract<23:16>(v7650)
  t593 = extract<15:8>(v7650)
  t594 = extract<7:0>(v7698)
  t595 = (0x2 * extract<7:0>(v7698))
  t596 = (0x3 * extract<7:0>(v7698))
  t597 = (0x4 * extract<7:0>(v7698))
  t598 = (0x5 * extract<7:0>(v7698))
  t599 = (0x6 * extract<7:0>(v7698))
  t600 = (0x7 * extract<7:0>(v7698))
  t601 = (0x8 * extract<7:0>(v7698))
  t602 = (0x9 * extract<7:0>(v7698))
  t603 = (0xa * extract<7:0>(v7698))
  t604 = (0xb * extract<7:0>(v7698))
  t605 = (0xc * extract<7:0>(v7698))
  t606 = (0xd * extract<7:0>(v7698))
  t607 = (0xe * extract<7:0>(v7698))
  t608 = (0xf * extract<7:0>(v7698))
  t609 = (0x10 * extract<7:0>(v7698))
  t610 = (0x11 * extract<7:0>(v7698))
  t611 = (0x12 * extract<7:0>(v7698))
  t612 = (0x13 * extract<7:0>(v7698))
  t613 = (0x14 * extract<7:0>(v7698))
  t614 = (0x15 * extract<7:0>(v7698))
  t615 = (0x16 * extract<7:0>(v7698))
  t616 = (0x17 * extract<7:0>(v7698))
  t617 = (0x18 * extract<7:0>(v7698))
  t618 = (0x19 * extract<7:0>(v7698))
  t619 = (0x1a * extract<7:0>(v7698))
  t620 = (0x1b * extract<7:0>(v7698))
  t621 = (0x1c * extract<7:0>(v7698))
  t622 = (0x1d * extract<7:0>(v7698))
  t623 = (0x1e * extract<7:0>(v7698))
  t624 = (0x1f * extract<7:0>(v7698))
  t625 = (0x20 * extract<7:0>(v7698))
  t626 = (0x21 * extract<7:0>(v7698))
  t627 = (0x22 * extract<7:0>(v7698))
  t628 = (0x23 * extract<7:0>(v7698))
  t629 = (0x24 * extract<7:0>(v7698))
  t630 = (0x25 * extract<7:0>(v7698))
  t631 = (0x26 * extract<7:0>(v7698))
  t632 = (0x27 * extract<7:0>(v7698))
  t633 = (0x28 * extract<7:0>(v7698))
  t634 = (0x29 * extract<7:0>(v7698))
  t635 = (0x2a * extract<7:0>(v7698))
  t636 = (0x2b * extract<7:0>(v7698))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400bf813: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1407ee88c: mov rbp, rsp
    rbp = v2770;

    // 0x1407ee896: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1407ee8a1: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2057;

    // 0x1407ee8b0: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x1407ee8e3: sub rdi, rcx
    rdi = t1;

    // 0x1407ee8f3: add rdx, rdi
    rdx = t2;

    // 0x1407ee900: add rax, rdx
    rax = t3;

    // 0x1407ee903: imul rax, rsi
    rax = v2882;

    // 0x1407ee931: mov r8, qword ptr [r12 + 8]
    r8 = v2048;

    // 0x1407ee947: add r8, rdi
    r8 = t4;

    // 0x1407ee94a: sub r8, rax
    r8 = t5;

    // 0x1407ee957: add rdi, r8
    rdi = t6;

    // 0x1407ee95a: imul rdi, rdx
    rdi = v2983;

    // 0x1407ee95e: add rdi, rax
    rdi = t7;

    // 0x1407ee971: lea r8, [rbp + rdi - 0x138]
    r8 = t8;

    // 0x1407ee97d: neg rdi
    rdi = t9;

    // 0x1407ee988: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1407ee996: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x1407ee99f: mov r9, qword ptr [r12 + 0x88]
    r9 = v2058;

    // 0x1407ee9a7: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x1407ee9af: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2390;

    // 0x1407ee9be: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x1407ee9ca: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1407ee9d6: mov r10, qword ptr [r12 + 0xf8]
    r10 = v2053;

    // 0x1407ee9e5: mov r10, qword ptr [r12 + 0x100]
    r10 = v2055;

    // 0x1407ee9f4: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x1407eea00: mov r10, qword ptr [r12 + 0x170]
    r10 = v2049;

    // 0x1407eea44: imul rdi, rsi
    rdi = v3211;

    // 0x1407eea68: imul r10, rdx
    r10 = v3250;

    // 0x1407eea93: add rdi, r8
    rdi = v3315;

    // 0x1407eeac4: imul r10, rsi
    r10 = v3374;

    // 0x1407eeafb: imul r11, rdx
    r11 = v3413;

    // 0x1407eeb1a: mov r10, r15
    r10 = v3060;

    // 0x1407eeb24: mov rcx, r10
    rcx = v3483;

    // 0x1407eeb2b: mov r14, r10
    r14 = v3483;

    // 0x1407eeb3f: mov rbx, r15
    rbx = v3060;

    // 0x1407eeb49: mov rcx, rbx
    rcx = v3523;

    // 0x1407eeb50: mov r8, rbx
    r8 = v3523;

    // 0x1407eeb72: mov r11, r15
    r11 = v3060;

    // 0x1407eeb7c: mov rcx, r11
    rcx = v3585;

    // 0x1407eeb83: mov rdi, r11
    rdi = v3585;

    // 0x1407eeba1: mov r11, r15
    r11 = v3060;

    // 0x1407eebaf: mov rcx, r11
    rcx = v3654;

    // 0x1407eebb6: mov rbx, r11
    rbx = v3654;

    // 0x1407eec0d: mov r11, r15
    r11 = v3060;

    // 0x1407eec17: mov rcx, r11
    rcx = v3774;

    // 0x1407eec1e: mov r14, r11
    r14 = v3774;

    // 0x1407eec5a: mov r14, qword ptr [rbp - 0x48]
    r14 = v3105;

    // 0x1407eec5e: mov r11, r14
    r11 = v3855;

    // 0x1407eec61: xor r11, r10
    r11 = v3853;

    // 0x1407eec68: mov rcx, r11
    rcx = v3866;

    // 0x1407eec6f: mov r8, r11
    r8 = v3866;

    // 0x1407eec79: mov rbx, r14
    rbx = v3855;

    // 0x1407eec7c: mov r12, r14
    r12 = v3855;

    // 0x1407eec89: xor rbx, r14
    rbx = v3899;

    // 0x1407eec90: mov rcx, rbx
    rcx = v3908;

    // 0x1407eec97: mov r15, rbx
    r15 = v3908;

    // 0x1407eecbf: mov r14, rcx
    r14 = v3968;

    // 0x1407eecc9: mov r15, r12
    r15 = v3897;

    // 0x1407eeccc: mov r10, r12
    r10 = v3897;

    // 0x1407eecd9: xor r10, r11
    r10 = v3992;

    // 0x1407eece0: mov rcx, r10
    rcx = v4001;

    // 0x1407eece7: mov rbx, r10
    rbx = v4001;

    // 0x1407eed15: mov r12, qword ptr [rbp - 0x40]
    r12 = v2818;

    // 0x1407eed26: sub r10, rdi
    r10 = v4083;

    // 0x1407eed33: imul r10, rax
    r10 = v4085;

    // 0x1407eed37: mov rcx, r14
    rcx = v3975;

    // 0x1407eed43: mov rsi, r15
    rsi = v3988;

    // 0x1407eed50: xor rsi, r11
    rsi = v4130;

    // 0x1407eed57: mov rcx, rsi
    rcx = v4139;

    // 0x1407eed5e: mov r14, rsi
    r14 = v4139;

    // 0x1407eed9a: mov rsi, r15
    rsi = v3988;

    // 0x1407eeda7: xor rsi, r11
    rsi = v4232;

    // 0x1407eedae: mov rcx, rsi
    rcx = v4241;

    // 0x1407eedb5: mov rbx, rsi
    rbx = v4241;

    // 0x1407eedbc: shr rbx, cl
    rbx = v4256;

    // 0x1407eedc9: add r10, rdi
    r10 = v4106;

    // 0x1407eedea: mov r8, r9
    r8 = v3075;

    // 0x1407eeded: xor r8, rdi
    r8 = t10;

    // 0x1407eedf0: imul r8, rdi
    r8 = t11;

    // 0x1407eedf4: mov rcx, r8
    rcx = v4329;

    // 0x1407eedf7: shr rcx, 0x3c
    rcx = t12;

    // 0x1407eedfb: mov r11, r8
    r11 = v4329;

    // 0x1407eedfe: shr r11, 0x20
    r11 = t13;

    // 0x1407eee02: shr r11, cl
    r11 = t14;

    // 0x1407eee05: add rsi, r10
    rsi = v4288;

    // 0x1407eee08: xor r11, r8
    r11 = t15;

    // 0x1407eee0b: imul r11, rdi
    r11 = t16;

    // 0x1407eee19: mov r10, r9
    r10 = v3075;

    // 0x1407eee1c: xor r10, r8
    r10 = t17;

    // 0x1407eee1f: imul r10, r8
    r10 = t18;

    // 0x1407eee23: mov rcx, r10
    rcx = v4388;

    // 0x1407eee26: shr rcx, 0x3c
    rcx = t19;

    // 0x1407eee2a: mov rdi, r10
    rdi = v4388;

    // 0x1407eee2d: shr rdi, 0x20
    rdi = t20;

    // 0x1407eee31: shr rdi, cl
    rdi = t21;

    // 0x1407eee34: xor rdi, r10
    rdi = t22;

    // 0x1407eee37: imul rdi, r8
    rdi = t23;

    // 0x1407eee3b: xor r11, rdi
    r11 = t24;

    // 0x1407eee48: xor r8, r11
    r8 = t25;

    // 0x1407eee55: mov rbx, r9
    rbx = v3075;

    // 0x1407eee58: xor rbx, r11
    rbx = t26;

    // 0x1407eee5b: imul rbx, r11
    rbx = t27;

    // 0x1407eee5f: mov rcx, rbx
    rcx = v4455;

    // 0x1407eee62: shr rcx, 0x3c
    rcx = t28;

    // 0x1407eee66: mov r10, rbx
    r10 = v4455;

    // 0x1407eee69: shr r10, 0x20
    r10 = t29;

    // 0x1407eee6d: shr r10, cl
    r10 = t30;

    // 0x1407eee70: xor r10, rbx
    r10 = t31;

    // 0x1407eee73: imul r10, r11
    r10 = t32;

    // 0x1407eee77: xor r10, rdi
    r10 = t33;

    // 0x1407eee84: mov rbx, r9
    rbx = v3075;

    // 0x1407eee87: xor rbx, r11
    rbx = t34;

    // 0x1407eee8a: imul rbx, r11
    rbx = t35;

    // 0x1407eee8e: mov rcx, rbx
    rcx = v4513;

    // 0x1407eee91: shr rcx, 0x3c
    rcx = t36;

    // 0x1407eee95: mov r14, rbx
    r14 = v4513;

    // 0x1407eee98: shr r14, 0x20
    r14 = t37;

    // 0x1407eee9c: shr r14, cl
    r14 = t38;

    // 0x1407eeea9: xor rcx, r10
    rcx = t39;

    // 0x1407eeeac: or rcx, r8
    rcx = t40;

    // 0x1407eeeaf: xor r14, rbx
    r14 = t41;

    // 0x1407eeeb2: imul r14, r11
    r14 = t42;

    // 0x1407eeeb6: xor r14, rdi
    r14 = t43;

    // 0x1407eeec3: xor r10, r14
    r10 = t44;

    // 0x1407eeec8: mov r15, r12
    r15 = v4074;

    // 0x1407eeee2: imul r8, rax
    r8 = v4598;

    // 0x1407eeee6: or r10, rcx
    r10 = t45;

    // 0x1407eeeef: sete r12b
    r12 = t46;

    // 0x1407eeef3: and r12d, edx
    r12 = t47;

    // 0x1407eef04: xor r9, rdx
    r9 = t48;

    // 0x1407eef07: imul r9, rdx
    r9 = t49;

    // 0x1407eef0b: mov rcx, r9
    rcx = v4662;

    // 0x1407eef0e: shr rcx, 0x3c
    rcx = t50;

    // 0x1407eef12: mov r10, r9
    r10 = v4662;

    // 0x1407eef15: shr r10, 0x20
    r10 = t51;

    // 0x1407eef19: shr r10, cl
    r10 = t52;

    // 0x1407eef1c: xor r10, r9
    r10 = t53;

    // 0x1407eef1f: imul r10, rdx
    r10 = t54;

    // 0x1407eef23: xor r10, rdi
    r10 = t55;

    // 0x1407eef2d: mov rcx, r10
    rcx = v4702;

    // 0x1407eef30: sub rcx, rsi
    rcx = t56;

    // 0x1407eef33: sub rcx, r8
    rcx = t57;

    // 0x1407eef40: add rdx, rcx
    rdx = t58;

    // 0x1407eef4d: mov rax, qword ptr [rbp - 0x70]
    rax = v3144;

    // 0x1407eef51: mov r11, rax
    r11 = v4750;

    // 0x1407eef54: xor r11, r10
    r11 = t59;

    // 0x1407eef57: imul r11, r10
    r11 = t60;

    // 0x1407eef5b: mov rcx, r11
    rcx = v4761;

    // 0x1407eef5e: shr rcx, 0x3c
    rcx = t61;

    // 0x1407eef62: mov rdi, r11
    rdi = v4761;

    // 0x1407eef65: shr rdi, 0x20
    rdi = t62;

    // 0x1407eef69: shr rdi, cl
    rdi = t63;

    // 0x1407eef76: mov r14, rax
    r14 = v4750;

    // 0x1407eef79: xor r14, rbx
    r14 = t64;

    // 0x1407eef7c: imul r14, rbx
    r14 = t65;

    // 0x1407eef80: mov rcx, r14
    rcx = v4801;

    // 0x1407eef83: shr rcx, 0x3c
    rcx = t66;

    // 0x1407eef87: mov r9, r14
    r9 = v4801;

    // 0x1407eef8a: shr r9, 0x20
    r9 = t67;

    // 0x1407eef8e: shr r9, cl
    r9 = t68;

    // 0x1407eef91: xor rdi, r11
    rdi = t69;

    // 0x1407eef94: imul rdi, r10
    rdi = t70;

    // 0x1407eef98: xor r9, r14
    r9 = t71;

    // 0x1407eef9b: imul r9, rbx
    r9 = t72;

    // 0x1407eef9f: xor rdi, r9
    rdi = t73;

    // 0x1407eefac: xor r11, rdi
    r11 = t74;

    // 0x1407eefb9: mov r14, rax
    r14 = v4750;

    // 0x1407eefbc: mov r10, rax
    r10 = v4750;

    // 0x1407eefbf: xor r10, rdi
    r10 = t75;

    // 0x1407eefc2: imul r10, rdi
    r10 = t76;

    // 0x1407eefc6: mov rcx, r10
    rcx = v4881;

    // 0x1407eefc9: shr rcx, 0x3c
    rcx = t77;

    // 0x1407eefcd: mov rbx, r10
    rbx = v4881;

    // 0x1407eefd0: shr rbx, 0x20
    rbx = t78;

    // 0x1407eefd4: shr rbx, cl
    rbx = t79;

    // 0x1407eefd7: xor rbx, r10
    rbx = t80;

    // 0x1407eefda: imul rbx, rdi
    rbx = t81;

    // 0x1407eefde: xor rbx, r9
    rbx = t82;

    // 0x1407eefeb: xor rcx, rbx
    rcx = t83;

    // 0x1407eefee: imul rdx, r12
    rdx = t84;

    // 0x1407eeff8: mov r12, r15
    r12 = v4587;

    // 0x1407eeffb: lea rdi, [r8 + rdx]
    rdi = t85;

    // 0x1407eefff: add rdi, rsi
    rdi = t86;

    // 0x1407ef00c: sub r10, rdi
    r10 = t87;

    // 0x1407ef01d: or rcx, r11
    rcx = t88;

    // 0x1407ef020: sete bl
    rbx = t89;

    // 0x1407ef030: mov r11, r14
    r11 = v4870;

    // 0x1407ef033: mov r15, r14
    r15 = v4870;

    // 0x1407ef036: xor r11, rax
    r11 = t90;

    // 0x1407ef039: imul r11, rax
    r11 = t91;

    // 0x1407ef03d: mov rcx, r11
    rcx = v5018;

    // 0x1407ef040: shr rcx, 0x3c
    rcx = t92;

    // 0x1407ef044: mov r14, r11
    r14 = v5018;

    // 0x1407ef047: shr r14, 0x20
    r14 = t93;

    // 0x1407ef04b: shr r14, cl
    r14 = t94;

    // 0x1407ef04e: xor r14, r11
    r14 = t95;

    // 0x1407ef051: imul r14, rax
    r14 = t96;

    // 0x1407ef055: xor r14, r9
    r14 = t97;

    // 0x1407ef067: sete cl
    rcx = t98;

    // 0x1407ef06a: mov r14, rcx
    r14 = v5082;

    // 0x1407ef077: mov r11, r15
    r11 = v5009;

    // 0x1407ef07a: xor r11, rax
    r11 = t99;

    // 0x1407ef07d: imul r11, rax
    r11 = t100;

    // 0x1407ef081: mov rcx, r11
    rcx = v5097;

    // 0x1407ef084: shr rcx, 0x3c
    rcx = t101;

    // 0x1407ef088: mov r15, r11
    r15 = v5097;

    // 0x1407ef08b: shr r15, 0x20
    r15 = t102;

    // 0x1407ef08f: shr r15, cl
    r15 = t103;

    // 0x1407ef09c: xor r15, r11
    r15 = t104;

    // 0x1407ef09f: imul r15, rax
    r15 = t105;

    // 0x1407ef0a3: xor r15, r9
    r15 = t106;

    // 0x1407ef0ad: mov rax, r15
    rax = v5157;

    // 0x1407ef0b0: sub rax, rsi
    rax = t107;

    // 0x1407ef0b3: sub rax, r8
    rax = t108;

    // 0x1407ef0b6: sub rax, rdx
    rax = t109;

    // 0x1407ef0b9: sub rax, r10
    rax = v5193;

    // 0x1407ef0c6: add rcx, rax
    rcx = t110;

    // 0x1407ef0c9: add rdi, qword ptr [rbp - 0xb8]
    rdi = t111;

    // 0x1407ef0d0: add rdi, r10
    rdi = v5219;

    // 0x1407ef0dd: add rax, rdi
    rax = t112;

    // 0x1407ef0e4: add rax, rcx
    rax = v5237;

    // 0x1407ef105: xor rcx, qword ptr [rbp - 0xb0]
    rcx = t113;

    // 0x1407ef113: mov rax, qword ptr [rbp - 0x20]
    rax = v2943;

    // 0x1407ef117: sub rax, rcx
    rax = t114;

    // 0x1407ef122: add rax, rcx
    rax = v5287;

    // 0x1407ef125: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4212;

    // 0x1407ef12c: or rcx, qword ptr [rbp - 0xa0]
    rcx = v4093;

    // 0x1407ef13a: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3062;

    // 0x1407ef13e: sub rdx, rax
    rdx = t115;

    // 0x1407ef141: imul rdx, rcx
    rdx = v5349;

    // 0x1407ef145: add rdx, rax
    rdx = t116;

    // 0x1407ef14f: mov r13, qword ptr [rbp - 0x48]
    r13 = v3105;

    // 0x1407ef153: mov r10, r13
    r10 = v5380;

    // 0x1407ef15e: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3060;

    // 0x1407ef162: mov r14, rcx
    r14 = v5393;

    // 0x1407ef168: mov rsi, rcx
    rsi = v5393;

    // 0x1407ef16b: mov rdi, rcx
    rdi = v5393;

    // 0x1407ef175: mov r8, r13
    r8 = v5380;

    // 0x1407ef178: mov rcx, r13
    rcx = v5380;

    // 0x1407ef182: mov r13, rdi
    r13 = v5406;

    // 0x1407ef18d: mov rbx, r10
    rbx = v5386;

    // 0x1407ef198: mov rax, rbx
    rax = v5459;

    // 0x1407ef19f: mov rdi, r8
    rdi = v5433;

    // 0x1407ef1a6: mov r15, rdi
    r15 = v5474;

    // 0x1407ef1ad: add r15, r10
    r15 = v5455;

    // 0x1407ef1b0: mov r11, r15
    r11 = v5487;

    // 0x1407ef1b3: add r15, rax
    r15 = v5465;

    // 0x1407ef1c3: add rax, rax
    rax = v5507;

    // 0x1407ef1d0: add r9, r15
    r9 = v5522;

    // 0x1407ef1d7: sub r9, rax
    r9 = v5524;

    // 0x1407ef20b: mov r12, r15
    r12 = v5497;

    // 0x1407ef215: mov rsi, rdx
    rsi = v5592;

    // 0x1407ef287: mov rcx, rsi
    rcx = v5818;

    // 0x1407ef28e: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2943;

    // 0x1407ef292: imul rdx, rax
    rdx = t117;

    // 0x1407ef296: mov r12, qword ptr [rbp - 0x40]
    r12 = v2818;

    // 0x1407ef2ae: or r8, qword ptr [rbp - 0x28]
    r8 = v2911;

    // 0x1407ef2b2: mov r10, qword ptr [rbp - 0x78]
    r10 = v5128;

    // 0x1407ef2b6: or r10, qword ptr [rbp - 0x88]
    r10 = v4972;

    // 0x1407ef2bd: mov r11, qword ptr [rbp - 0x60]
    r11 = v4635;

    // 0x1407ef2c1: or r8, r11
    r8 = v5886;

    // 0x1407ef2c4: or r8, r10
    r8 = v5888;

    // 0x1407ef2c7: mov rax, qword ptr [rbp - 0x18]
    rax = v3060;

    // 0x1407ef2ce: imul rax, r8
    rax = t118;

    // 0x1407ef2d2: add rax, rsi
    rax = t119;

    // 0x1407ef2d9: mov rax, qword ptr [rbp - 0xc8]
    rax = v5361;

    // 0x1407ef2e0: sub rsi, rax
    rsi = t120;

    // 0x1407ef2e3: mov rdi, qword ptr [rbp - 0x50]
    rdi = v4606;

    // 0x1407ef2e7: imul rsi, rdi
    rsi = v5937;

    // 0x1407ef2eb: sub rcx, rax
    rcx = t121;

    // 0x1407ef2ee: sub rdx, rax
    rdx = t122;

    // 0x1407ef2f1: add rax, rsi
    rax = t123;

    // 0x1407ef2f4: sub rcx, rsi
    rcx = t124;

    // 0x1407ef2f7: sub rdx, rsi
    rdx = t125;

    // 0x1407ef2fa: imul rcx, r11
    rcx = t126;

    // 0x1407ef2fe: add rax, rcx
    rax = t127;

    // 0x1407ef301: sub rdx, rcx
    rdx = t128;

    // 0x1407ef308: add rdx, rax
    rdx = v5995;

    // 0x1407ef31c: mov r14, r12
    r14 = v5839;

    // 0x1407ef31f: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v2805;

    // 0x1407ef326: add rax, rsi
    rax = t129;

    // 0x1407ef333: add rcx, rax
    rcx = t130;

    // 0x1407ef336: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3062;

    // 0x1407ef33a: sub rdx, rax
    rdx = t131;

    // 0x1407ef347: add rax, rdx
    rax = t132;

    // 0x1407ef34a: imul rax, r8
    rax = t133;

    // 0x1407ef34e: add rax, rcx
    rax = t134;

    // 0x1407ef355: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3047;

    // 0x1407ef359: sub rcx, rdx
    rcx = t135;

    // 0x1407ef35c: imul rcx, rdi
    rcx = v6110;

    // 0x1407ef36e: imul rax, rsi
    rax = t136;

    // 0x1407ef372: sub rax, rdx
    rax = t137;

    // 0x1407ef375: sub rax, rcx
    rax = t138;

    // 0x1407ef382: add rsi, rax
    rsi = t139;

    // 0x1407ef385: imul r9, rdx
    r9 = t140;

    // 0x1407ef389: lea rax, [rcx + rdx]
    rax = t141;

    // 0x1407ef38d: sub r9, rcx
    r9 = t142;

    // 0x1407ef390: mov r12, r11
    r12 = v5886;

    // 0x1407ef393: imul rsi, r11
    rsi = t143;

    // 0x1407ef397: add rax, rsi
    rax = t144;

    // 0x1407ef39a: sub r9, rsi
    r9 = t145;

    // 0x1407ef3a1: add r9, rax
    r9 = v6176;

    // 0x1407ef3a4: mov rdx, r10
    rdx = v5879;

    // 0x1407ef3a7: mov rdi, r10
    rdi = v5879;

    // 0x1407ef3aa: or rdx, r11
    rdx = v5886;

    // 0x1407ef3b7: mov rax, qword ptr [rbp - 0x108]
    rax = v3077;

    // 0x1407ef3c2: imul rbx, rdx
    rbx = t146;

    // 0x1407ef3c6: mov r13, rdx
    r13 = v6208;

    // 0x1407ef3cd: add rbx, rax
    rbx = t147;

    // 0x1407ef3da: add r15, r15
    r15 = v6250;

    // 0x1407ef3dd: sub rcx, r15
    rcx = v6248;

    // 0x1407ef3e5: add rax, rcx
    rax = v6273;

    // 0x1407ef3f5: mov r10, rcx
    r10 = v6285;

    // 0x1407ef3ff: mov r11, rax
    r11 = v6275;

    // 0x1407ef42a: or rcx, rax
    rcx = v6345;

    // 0x1407ef43f: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3092;

    // 0x1407ef443: sub rcx, rdx
    rcx = t148;

    // 0x1407ef446: mov rax, qword ptr [rbp - 0x50]
    rax = v4606;

    // 0x1407ef44a: imul rcx, rax
    rcx = v6392;

    // 0x1407ef44e: sub r10, rdx
    r10 = t149;

    // 0x1407ef451: imul rsi, rdx
    rsi = t150;

    // 0x1407ef455: lea r11, [rcx + rdx]
    r11 = t151;

    // 0x1407ef459: sub r10, rcx
    r10 = t152;

    // 0x1407ef45c: sub rsi, rcx
    rsi = t153;

    // 0x1407ef45f: mov r15, r12
    r15 = v6170;

    // 0x1407ef462: imul r10, r12
    r10 = t154;

    // 0x1407ef466: add r11, r10
    r11 = t155;

    // 0x1407ef469: sub rsi, r10
    rsi = t156;

    // 0x1407ef46c: mov r12, rdi
    r12 = v6206;

    // 0x1407ef477: add rsi, r11
    rsi = v6442;

    // 0x1407ef487: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3105;

    // 0x1407ef48b: mov rcx, rdx
    rcx = v6492;

    // 0x1407ef49e: imul r11, r8
    r11 = t157;

    // 0x1407ef4af: add rdi, r11
    rdi = t158;

    // 0x1407ef4b2: mov r11, rax
    r11 = v6400;

    // 0x1407ef4b5: or r11, r15
    r11 = t159;

    // 0x1407ef4b8: or r11, qword ptr [rbp - 0xd0]
    r11 = t160;

    // 0x1407ef4c3: mov r8, qword ptr [rbp - 0x110]
    r8 = v3118;

    // 0x1407ef4ca: mov rax, qword ptr [rbp - 0xd8]
    rax = v5287;

    // 0x1407ef4d1: sub r8, rax
    r8 = t161;

    // 0x1407ef4d4: or r11, r12
    r11 = v6545;

    // 0x1407ef4d7: imul r8, r11
    r8 = t162;

    // 0x1407ef4db: add r8, rax
    r8 = t163;

    // 0x1407ef4e1: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3131;

    // 0x1407ef4e8: sub rdx, r12
    rdx = v6596;

    // 0x1407ef4eb: imul rdx, r11
    rdx = t164;

    // 0x1407ef4f9: mov r11, qword ptr [rbp - 0xa8]
    r11 = v2805;

    // 0x1407ef500: imul r14, r11
    r14 = t165;

    // 0x1407ef504: imul r14, r13
    r14 = t166;

    // 0x1407ef508: add r14, r11
    r14 = t167;

    // 0x1407ef50b: mov rax, qword ptr [rbp - 0xe8]
    rax = v4188;

    // 0x1407ef519: add rdx, r12
    rdx = v6606;

    // 0x1407ef51c: mov r10, qword ptr [rbp - 0x70]
    r10 = v3144;

    // 0x1407ef520: mov r11, r10
    r11 = v6647;

    // 0x1407ef523: sub r11, r12
    r11 = v6649;

    // 0x1407ef526: mov r15b, byte ptr [rbp - 1]
    r15 = t168;

    // 0x1407ef52a: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v5850;

    // 0x1407ef53b: mov rax, qword ptr [rbp - 0x80]
    rax = v5249;

    // 0x1407ef53f: mov r13, qword ptr [rbp - 0x68]
    r13 = v2673;

    // 0x1407ef547: mov rax, qword ptr [rbp - 0x20]
    rax = v6015;

    // 0x1407ef553: mov rax, qword ptr [rbp - 0x18]
    rax = v5916;

    // 0x1407ef55b: mov rax, qword ptr [rbp - 0x28]
    rax = v6089;

    // 0x1407ef58d: setne al
    rax = t169;

    // 0x1407ef590: or al, r15b
    rax = t169;

    // 0x1407ef593: and al, cl
    rax = t170;

    // 0x1407ef59f: mov r13, qword ptr [rbp - 0x98]
    r13 = v3835;

    // 0x1407ef5b4: add rcx, rsi
    rcx = v6832;

    // 0x1407ef5b7: imul rcx, qword ptr [rbp - 0xa0]
    rcx = v6834;

    // 0x1407ef5d7: sub rsi, rdi
    rsi = v6846;

    // 0x1407ef5e7: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4606;

    // 0x1407ef5eb: imul rbx, rdx
    rbx = v6878;

    // 0x1407ef5f4: imul rdx, r11
    rdx = v6651;

    // 0x1407ef602: imul r11, r10
    r11 = t171;

    // 0x1407ef606: add rdx, r12
    rdx = v6901;

    // 0x1407ef617: mov r12, qword ptr [rbp - 0x118]
    r12 = v3719;

    // 0x1407ef61e: mov r14, qword ptr [rbp - 0xf0]
    r14 = v4702;

    // 0x1407ef625: sub r14, r12
    r14 = t172;

    // 0x1407ef632: add rax, r14
    rax = t173;

    // 0x1407ef635: sub r11, rdx
    r11 = t174;

    // 0x1407ef638: mov r14, qword ptr [rbp - 0x60]
    r14 = v4635;

    // 0x1407ef63c: imul rax, r14
    rax = t175;

    // 0x1407ef640: imul r14, r11
    r14 = t176;

    // 0x1407ef644: sub r8, rdx
    r8 = t177;

    // 0x1407ef647: sub r8, r14
    r8 = t178;

    // 0x1407ef654: add r15, r8
    r15 = t179;

    // 0x1407ef657: sub r11, r14
    r11 = t180;

    // 0x1407ef65a: add r14, rdx
    r14 = t181;

    // 0x1407ef65d: mov r9, qword ptr [rbp - 0x88]
    r9 = v4972;

    // 0x1407ef668: sub r11, r15
    r11 = v6994;

    // 0x1407ef66b: add r14, r15
    r14 = v7002;

    // 0x1407ef66e: mov r10, qword ptr [rbp - 0x78]
    r10 = v5128;

    // 0x1407ef676: add r14, r11
    r14 = v7024;

    // 0x1407ef679: mov r15, qword ptr [rbp - 0x68]
    r15 = v2673;

    // 0x1407ef684: mov r8, qword ptr [rbp - 0x58]
    r8 = v3062;

    // 0x1407ef688: mov r11, qword ptr [rbp - 0x128]
    r11 = v3157;

    // 0x1407ef68f: sub r11, r8
    r11 = t182;

    // 0x1407ef692: mov rdx, r11
    rdx = v7063;

    // 0x1407ef699: mov r14, qword ptr [rbp - 0x130]
    r14 = v3170;

    // 0x1407ef6a0: sub r14, r8
    r14 = t183;

    // 0x1407ef6a3: sub r14, rdx
    r14 = v7079;

    // 0x1407ef6a6: imul r14, qword ptr [rbp - 0x38]
    r14 = t184;

    // 0x1407ef6ab: add r8, rdx
    r8 = v7059;

    // 0x1407ef6ae: sub r11, rdx
    r11 = v7063;

    // 0x1407ef6b1: add r8, r14
    r8 = t185;

    // 0x1407ef6b4: sub r11, r14
    r11 = t186;

    // 0x1407ef6bc: add r11, r8
    r11 = v7115;

    // 0x1407ef6d0: mov r11, qword ptr [rbp - 0x30]
    r11 = v6208;

    // 0x1407ef6d4: imul rdx, r11
    rdx = t187;

    // 0x1407ef6e2: add r8, rdx
    r8 = t188;

    // 0x1407ef6f6: imul rdx, r11
    rdx = t189;

    // 0x1407ef704: add r8, rdx
    r8 = t190;

    // 0x1407ef718: imul rdx, r11
    rdx = t191;

    // 0x1407ef726: add r8, rdx
    r8 = t192;

    // 0x1407ef730: add rax, r12
    rax = t193;

    // 0x1407ef73d: sub rdx, rax
    rdx = t194;

    // 0x1407ef744: mov r8, qword ptr [rbp - 0xe0]
    r8 = v5157;

    // 0x1407ef74b: sub r8, rax
    r8 = t195;

    // 0x1407ef74e: sub r8, rdx
    r8 = v7261;

    // 0x1407ef751: mov r9, r8
    r9 = v7269;

    // 0x1407ef75e: add r8, r9
    r8 = t196;

    // 0x1407ef765: add rax, qword ptr [rbp - 0xb8]
    rax = t197;

    // 0x1407ef76c: add rax, rdx
    rax = v7293;

    // 0x1407ef779: add rdx, rax
    rdx = t198;

    // 0x1407ef77c: add rdx, r8
    rdx = v7311;

    // 0x1407ef7a4: imul rdx, r11
    rdx = t199;

    // 0x1407ef7a8: add rax, qword ptr [rbp - 0x120]
    rax = v3079;

    // 0x1407ef7b2: add rax, rdi
    rax = v7374;

    // 0x1407ef7b8: add rax, rdx
    rax = t200;

    // 0x1407ef7c5: add rcx, rax
    rcx = t201;

    // 0x1407ef7c8: add rcx, qword ptr [rbp - 0x80]
    rcx = t202;

    // 0x1407ef7cc: mov r12, r15
    r12 = v7046;

    // 0x1407ef7d6: pop rbp
    rbp = v2057;

    // 0x1403b3855: mov rsp, r12
    rsp = v7424;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6692;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6196;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6716;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6729;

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
    r9 = v6475;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6528;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6586;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6639;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6622;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7038;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7135;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14000b5b3: mov rsi, r8
    rsi = v7458;

    // 0x14000b5b6: mov rax, rcx
    rax = v7452;

    // 0x14000b5b9: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14000b5c3: mov r10, rdx
    r10 = v7508;

    // 0x14000b5c6: imul r10, r8
    r10 = t203;

    // 0x14000b5ca: mov rbx, r10
    rbx = v7594;

    // 0x14000b5cd: shr rbx, 0x20
    rbx = t204;

    // 0x14000b5d1: mov rcx, r10
    rcx = v7594;

    // 0x14000b5d4: shr rcx, 0x3c
    rcx = t205;

    // 0x14000b5d8: shr rbx, cl
    rbx = t206;

    // 0x14000b5e5: xor rbx, r10
    rbx = t207;

    // 0x14000b5e8: imul rbx, r8
    rbx = t208;

    // 0x14000b5ec: xor rbx, rdx
    rbx = t209;

    // 0x14000b5ef: shl rax, 0x1a
    rax = t210;

    // 0x14000b5f3: or rax, r9
    rax = t211;

    // 0x14000b5f9: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x14000b60c: imul rax, rbx
    rax = t212;

    // 0x14000b61a: xor rdi, rdx
    rdi = t213;

    // 0x14000b61d: xor rdi, rax
    rdi = t214;

    // 0x14000b620: imul rbx, rcx
    rbx = t215;

    // 0x14000b62b: sub rax, rbx
    rax = t216;

    // 0x14000b62e: mov rcx, rdi
    rcx = v7685;

    // 0x14000b631: call rax
    rsp = 0x7fff001fefa8;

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

    // 0x1403f781a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400bf824: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400bf835: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1407ee88b: push rbp
    *(uint8_t*)0x7fff001fee37 = t273;
    *(uint8_t*)0x7fff001fee36 = t274;
    *(uint8_t*)0x7fff001fee35 = t275;
    *(uint8_t*)0x7fff001fee34 = t276;
    *(uint8_t*)0x7fff001fee33 = t277;
    *(uint8_t*)0x7fff001fee32 = t278;
    *(uint8_t*)0x7fff001fee31 = t279;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1407ee89a: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0xf6;
    *(uint8_t*)0x7fff001fed7e = 0x3f;
    *(uint8_t*)0x7fff001fed7d = 0xa3;
    *(uint8_t*)0x7fff001fed7c = 0xed;
    *(uint8_t*)0x7fff001fed7b = 0x48;
    *(uint8_t*)0x7fff001fed7a = 0x3f;
    *(uint8_t*)0x7fff001fed79 = 0xe2;
    *(uint64_t*)0x7fff001fed78 = v2792;

    // 0x1407ee8a9: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t301;
    *(uint8_t*)0x7fff001fed8e = t302;
    *(uint8_t*)0x7fff001fed8d = t303;
    *(uint8_t*)0x7fff001fed8c = t304;
    *(uint8_t*)0x7fff001fed8b = t305;
    *(uint8_t*)0x7fff001fed8a = t306;
    *(uint8_t*)0x7fff001fed89 = t307;
    *(uint64_t*)0x7fff001fed88 = v2805;

    // 0x1407ee8c2: cmp r11, rax
    *(bytes<0>*)<sym> = 0x6e1095309dfaa083;

    // 0x1407ee8c5: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1407ee8d5: cmp r11, rax
    *(bytes<0>*)<sym> = 0x6e1095309dfaa084;

    // 0x1407ee914: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x21950f0ec534debd;

    // 0x1407ee91b: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v2911;

    // 0x1407ee92b: cmp r11, r8
    *(bytes<0>*)<sym> = 0x21950f0ec534debe;

    // 0x1407ee936: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t308;
    *(uint8_t*)0x7fff001fee16 = t309;
    *(uint8_t*)0x7fff001fee15 = t310;
    *(uint8_t*)0x7fff001fee14 = t311;
    *(uint8_t*)0x7fff001fee13 = t312;
    *(uint8_t*)0x7fff001fee12 = t313;
    *(uint8_t*)0x7fff001fee11 = t314;
    *(uint64_t*)0x7fff001fee10 = v2943;

    // 0x1407ee96e: cmp r11, r8
    *(bytes<0>*)<sym> = 0xd11b23646a3f0274;

    // 0x1407ee984: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xee;
    *(uint64_t*)0x7fff001fedc8 = v2673;

    // 0x1407ee98d: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t315;
    *(uint8_t*)0x7fff001fee06 = t316;
    *(uint8_t*)0x7fff001fee05 = t317;
    *(uint8_t*)0x7fff001fee04 = t318;
    *(uint8_t*)0x7fff001fee03 = t319;
    *(uint8_t*)0x7fff001fee02 = t320;
    *(uint8_t*)0x7fff001fee01 = t321;
    *(uint64_t*)0x7fff001fee00 = v3047;

    // 0x1407ee99b: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t322;
    *(uint8_t*)0x7fff001fedde = t323;
    *(uint8_t*)0x7fff001feddd = t324;
    *(uint8_t*)0x7fff001feddc = t325;
    *(uint8_t*)0x7fff001feddb = t326;
    *(uint8_t*)0x7fff001fedda = t327;
    *(uint8_t*)0x7fff001fedd9 = t328;
    *(uint64_t*)0x7fff001fedd8 = v3062;

    // 0x1407ee9b7: mov qword ptr [rbp - 0x120], rbx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x40;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x3d;
    *(uint64_t*)0x7fff001fed10 = v3079;

    // 0x1407ee9c6: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t329;
    *(uint8_t*)0x7fff001fedfe = t330;
    *(uint8_t*)0x7fff001fedfd = t331;
    *(uint8_t*)0x7fff001fedfc = t332;
    *(uint8_t*)0x7fff001fedfb = t333;
    *(uint8_t*)0x7fff001fedfa = t334;
    *(uint8_t*)0x7fff001fedf9 = t335;
    *(uint64_t*)0x7fff001fedf8 = v3092;

    // 0x1407ee9d2: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3105;

    // 0x1407ee9de: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = t336;
    *(uint8_t*)0x7fff001fed26 = t337;
    *(uint8_t*)0x7fff001fed25 = t338;
    *(uint8_t*)0x7fff001fed24 = t339;
    *(uint8_t*)0x7fff001fed23 = t340;
    *(uint8_t*)0x7fff001fed22 = t341;
    *(uint8_t*)0x7fff001fed21 = t342;
    *(uint64_t*)0x7fff001fed20 = v3118;

    // 0x1407ee9ed: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = t343;
    *(uint8_t*)0x7fff001fed86 = t344;
    *(uint8_t*)0x7fff001fed85 = t345;
    *(uint8_t*)0x7fff001fed84 = t346;
    *(uint8_t*)0x7fff001fed83 = t347;
    *(uint8_t*)0x7fff001fed82 = t348;
    *(uint8_t*)0x7fff001fed81 = t349;
    *(uint64_t*)0x7fff001fed80 = v3131;

    // 0x1407ee9fc: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t350;
    *(uint8_t*)0x7fff001fedc6 = t351;
    *(uint8_t*)0x7fff001fedc5 = t352;
    *(uint8_t*)0x7fff001fedc4 = t353;
    *(uint8_t*)0x7fff001fedc3 = t354;
    *(uint8_t*)0x7fff001fedc2 = t355;
    *(uint8_t*)0x7fff001fedc1 = t356;
    *(uint64_t*)0x7fff001fedc0 = v3144;

    // 0x1407eea08: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = t357;
    *(uint8_t*)0x7fff001fed0e = t358;
    *(uint8_t*)0x7fff001fed0d = t359;
    *(uint8_t*)0x7fff001fed0c = t360;
    *(uint8_t*)0x7fff001fed0b = t361;
    *(uint8_t*)0x7fff001fed0a = t362;
    *(uint8_t*)0x7fff001fed09 = t363;
    *(uint64_t*)0x7fff001fed08 = v3157;

    // 0x1407eea13: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3170;

    // 0x1407eea6f: mov qword ptr [rbp - 0x108], r14
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xf0;
    *(uint64_t*)0x7fff001fed28 = v3077;

    // 0x1407eeab0: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0xad;
    *(uint8_t*)0x7fff001fedf6 = 0x67;
    *(uint8_t*)0x7fff001fedf5 = 0xf;
    *(uint8_t*)0x7fff001fedf4 = 0xd9;
    *(uint8_t*)0x7fff001fedf3 = 0x12;
    *(uint8_t*)0x7fff001fedf2 = 0x93;
    *(uint8_t*)0x7fff001fedf1 = 0xaa;
    *(uint64_t*)0x7fff001fedf0 = v2818;

    // 0x1407eeb0c: mov qword ptr [rcx + rdi], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0xb5;
    *(uint64_t*)0x7fff001ff008 = v3451;

    // 0x1407eeba4: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v3060;

    // 0x1407eebe7: mov qword ptr [rbp - 0x118], r14
    *(uint8_t*)0x7fff001fed1f = 0xe7;
    *(uint8_t*)0x7fff001fed1e = 0x10;
    *(uint8_t*)0x7fff001fed1d = 0x19;
    *(uint8_t*)0x7fff001fed1c = 0xc1;
    *(uint8_t*)0x7fff001fed1b = 0xa7;
    *(uint8_t*)0x7fff001fed1a = 0xf0;
    *(uint8_t*)0x7fff001fed19 = 0xae;
    *(uint64_t*)0x7fff001fed18 = v3719;

    // 0x1407eec3c: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xb97917d33070e74e;

    // 0x1407eec49: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3835;

    // 0x1407eecc2: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x97;
    *(uint8_t*)0x7fff001fed36 = 0xaf;
    *(uint8_t*)0x7fff001fed35 = 0x94;
    *(uint8_t*)0x7fff001fed34 = 0x47;
    *(uint8_t*)0x7fff001fed33 = 0xc2;
    *(uint8_t*)0x7fff001fed32 = 0x5a;
    *(uint8_t*)0x7fff001fed31 = 0x77;
    *(uint64_t*)0x7fff001fed30 = v3968;

    // 0x1407eed08: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = 0x30;
    *(uint8_t*)0x7fff001fed3e = 0x91;
    *(uint8_t*)0x7fff001fed3d = 0x4b;
    *(uint8_t*)0x7fff001fed3c = 0x5a;
    *(uint8_t*)0x7fff001fed3b = 0x9e;
    *(uint8_t*)0x7fff001fed3a = 0x8d;
    *(uint8_t*)0x7fff001fed39 = 0xa4;
    *(uint64_t*)0x7fff001fed38 = v4050;

    // 0x1407eed2c: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4093;

    // 0x1407eed7f: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0xd5;
    *(uint8_t*)0x7fff001fed4e = 0x4a;
    *(uint8_t*)0x7fff001fed4d = 0x19;
    *(uint8_t*)0x7fff001fed4c = 0xf7;
    *(uint8_t*)0x7fff001fed4b = 0x74;
    *(uint8_t*)0x7fff001fed4a = 0x23;
    *(uint8_t*)0x7fff001fed49 = 0xa0;
    *(uint64_t*)0x7fff001fed48 = v4188;

    // 0x1407eed93: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4212;

    // 0x1407eeede: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4606;

    // 0x1407eeef3: and r12d, edx
    *(bytes<0>*)<sym> = t364;

    // 0x1407eeef6: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = t365;
    *(uint8_t*)0x7fff001fedd6 = t366;
    *(uint8_t*)0x7fff001fedd5 = t367;
    *(uint8_t*)0x7fff001fedd4 = t368;
    *(uint8_t*)0x7fff001fedd3 = t369;
    *(uint8_t*)0x7fff001fedd2 = t370;
    *(uint8_t*)0x7fff001fedd1 = t371;
    *(uint64_t*)0x7fff001fedd0 = v4635;

    // 0x1407eef26: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = t372;
    *(uint8_t*)0x7fff001fed46 = t373;
    *(uint8_t*)0x7fff001fed45 = t374;
    *(uint8_t*)0x7fff001fed44 = t375;
    *(uint8_t*)0x7fff001fed43 = t376;
    *(uint8_t*)0x7fff001fed42 = t377;
    *(uint8_t*)0x7fff001fed41 = t378;
    *(uint64_t*)0x7fff001fed40 = v4702;

    // 0x1407ef012: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4972;

    // 0x1407ef064: cmp r14, rax
    *(bytes<0>*)<sym> = t379;

    // 0x1407ef098: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5128;

    // 0x1407ef0a6: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed57 = t380;
    *(uint8_t*)0x7fff001fed56 = t381;
    *(uint8_t*)0x7fff001fed55 = t382;
    *(uint8_t*)0x7fff001fed54 = t383;
    *(uint8_t*)0x7fff001fed53 = t384;
    *(uint8_t*)0x7fff001fed52 = t385;
    *(uint8_t*)0x7fff001fed51 = t386;
    *(uint64_t*)0x7fff001fed50 = v5157;

    // 0x1407ef0e7: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t387;
    *(uint8_t*)0x7fff001fedb6 = t388;
    *(uint8_t*)0x7fff001fedb5 = t389;
    *(uint8_t*)0x7fff001fedb4 = t390;
    *(uint8_t*)0x7fff001fedb3 = t391;
    *(uint8_t*)0x7fff001fedb2 = t392;
    *(uint8_t*)0x7fff001fedb1 = t393;
    *(uint64_t*)0x7fff001fedb0 = v5249;

    // 0x1407ef10c: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t394;
    *(uint8_t*)0x7fff001fed5e = t395;
    *(uint8_t*)0x7fff001fed5d = t396;
    *(uint8_t*)0x7fff001fed5c = t397;
    *(uint8_t*)0x7fff001fed5b = t398;
    *(uint8_t*)0x7fff001fed5a = t399;
    *(uint8_t*)0x7fff001fed59 = t400;
    *(uint64_t*)0x7fff001fed58 = v5287;

    // 0x1407ef133: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5329;

    // 0x1407ef148: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t401;
    *(uint8_t*)0x7fff001fed6e = t402;
    *(uint8_t*)0x7fff001fed6d = t403;
    *(uint8_t*)0x7fff001fed6c = t404;
    *(uint8_t*)0x7fff001fed6b = t405;
    *(uint8_t*)0x7fff001fed6a = t406;
    *(uint8_t*)0x7fff001fed69 = t407;
    *(uint64_t*)0x7fff001fed68 = v5361;

    // 0x1407ef1d3: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v5524;

    // 0x1407ef226: cmp r10, r11
    *(bytes<0>*)<sym> = v5455;

    // 0x1407ef236: cmp rdx, r11
    *(bytes<0>*)<sym> = v5592;

    // 0x1407ef253: cmp rdi, r12
    *(bytes<0>*)<sym> = v5751;

    // 0x1407ef265: cmp rdi, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407ef2a3: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5850;

    // 0x1407ef2d5: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t408;
    *(uint8_t*)0x7fff001fee1e = t409;
    *(uint8_t*)0x7fff001fee1d = t410;
    *(uint8_t*)0x7fff001fee1c = t411;
    *(uint8_t*)0x7fff001fee1b = t412;
    *(uint8_t*)0x7fff001fee1a = t413;
    *(uint8_t*)0x7fff001fee19 = t414;
    *(uint64_t*)0x7fff001fee18 = v5916;

    // 0x1407ef30b: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t415;
    *(uint8_t*)0x7fff001fee16 = t416;
    *(uint8_t*)0x7fff001fee15 = t417;
    *(uint8_t*)0x7fff001fee14 = t418;
    *(uint8_t*)0x7fff001fee13 = t419;
    *(uint8_t*)0x7fff001fee12 = t420;
    *(uint8_t*)0x7fff001fee11 = t421;
    *(uint64_t*)0x7fff001fee10 = v6015;

    // 0x1407ef351: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t422;
    *(uint8_t*)0x7fff001fee0e = t423;
    *(uint8_t*)0x7fff001fee0d = t424;
    *(uint8_t*)0x7fff001fee0c = t425;
    *(uint8_t*)0x7fff001fee0b = t426;
    *(uint8_t*)0x7fff001fee0a = t427;
    *(uint8_t*)0x7fff001fee09 = t428;
    *(uint64_t*)0x7fff001fee08 = v6089;

    // 0x1407ef3c9: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t429;
    *(uint8_t*)0x7fff001fee06 = t430;
    *(uint8_t*)0x7fff001fee05 = t431;
    *(uint8_t*)0x7fff001fee04 = t432;
    *(uint8_t*)0x7fff001fee03 = t369;
    *(uint8_t*)0x7fff001fee02 = t370;
    *(uint8_t*)0x7fff001fee01 = t371;
    *(uint64_t*)0x7fff001fee00 = v6208;

    // 0x1407ef417: cmp r10, r11
    *(bytes<0>*)<sym> = 0xfffffffffc000001;

    // 0x1407ef420: cmp r11, rax
    *(bytes<0>*)<sym> = 0x97ffffff;

    // 0x1407ef46f: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6206;

    // 0x1407ef4bf: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = t433;
    *(uint8_t*)0x7fff001fedfe = t434;
    *(uint8_t*)0x7fff001fedfd = t435;
    *(uint8_t*)0x7fff001fedfc = t436;
    *(uint8_t*)0x7fff001fedfb = t437;
    *(uint8_t*)0x7fff001fedfa = t438;
    *(uint8_t*)0x7fff001fedf9 = t439;
    *(uint64_t*)0x7fff001fedf8 = v6545;

    // 0x1407ef543: mov qword ptr [r13], rax
    *(uint8_t*)0x7fff001fee47 = t440;
    *(uint8_t*)0x7fff001fee46 = t441;
    *(uint8_t*)0x7fff001fee45 = t442;
    *(uint8_t*)0x7fff001fee44 = t443;
    *(uint8_t*)0x7fff001fee43 = t444;
    *(uint8_t*)0x7fff001fee42 = t445;
    *(uint8_t*)0x7fff001fee41 = t446;
    *(uint64_t*)0x7fff001fee40 = v6677;

    // 0x1407ef54b: mov qword ptr [r13 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t447;
    *(uint8_t*)0x7fff001fee4e = t448;
    *(uint8_t*)0x7fff001fee4d = t449;
    *(uint8_t*)0x7fff001fee4c = t450;
    *(uint8_t*)0x7fff001fee4b = t451;
    *(uint8_t*)0x7fff001fee4a = t452;
    *(uint8_t*)0x7fff001fee49 = t453;
    *(uint64_t*)0x7fff001fee48 = v6692;

    // 0x1407ef54f: mov qword ptr [r13 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t454;
    *(uint8_t*)0x7fff001fee76 = t455;
    *(uint8_t*)0x7fff001fee75 = t456;
    *(uint8_t*)0x7fff001fee74 = t457;
    *(uint8_t*)0x7fff001fee73 = t458;
    *(uint8_t*)0x7fff001fee72 = t459;
    *(uint8_t*)0x7fff001fee71 = t460;
    *(uint64_t*)0x7fff001fee70 = v6196;

    // 0x1407ef557: mov qword ptr [r13 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = t461;
    *(uint8_t*)0x7fff001fee8e = t462;
    *(uint8_t*)0x7fff001fee8d = t463;
    *(uint8_t*)0x7fff001fee8c = t464;
    *(uint8_t*)0x7fff001fee8b = t465;
    *(uint8_t*)0x7fff001fee8a = t466;
    *(uint8_t*)0x7fff001fee89 = t467;
    *(uint64_t*)0x7fff001fee88 = v6716;

    // 0x1407ef55f: mov qword ptr [r13 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t468;
    *(uint8_t*)0x7fff001fee96 = t469;
    *(uint8_t*)0x7fff001fee95 = t470;
    *(uint8_t*)0x7fff001fee94 = t471;
    *(uint8_t*)0x7fff001fee93 = t472;
    *(uint8_t*)0x7fff001fee92 = t473;
    *(uint8_t*)0x7fff001fee91 = t474;
    *(uint64_t*)0x7fff001fee90 = v6729;

    // 0x1407ef563: mov qword ptr [r13 + 0xa8], rbx
    *(uint8_t*)0x7fff001feeef = t475;
    *(uint8_t*)0x7fff001feeee = t476;
    *(uint8_t*)0x7fff001feeed = t477;
    *(uint8_t*)0x7fff001feeec = t478;
    *(uint8_t*)0x7fff001feeeb = t479;
    *(uint8_t*)0x7fff001feeea = t480;
    *(uint8_t*)0x7fff001feee9 = t481;
    *(uint64_t*)0x7fff001feee8 = v6240;

    // 0x1407ef56a: mov qword ptr [r13 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t482;
    *(uint8_t*)0x7fff001fef2e = t483;
    *(uint8_t*)0x7fff001fef2d = t484;
    *(uint8_t*)0x7fff001fef2c = t485;
    *(uint8_t*)0x7fff001fef2b = t486;
    *(uint8_t*)0x7fff001fef2a = t487;
    *(uint8_t*)0x7fff001fef29 = t488;
    *(uint64_t*)0x7fff001fef28 = v6475;

    // 0x1407ef571: mov qword ptr [r13 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t489;
    *(uint8_t*)0x7fff001fef36 = t490;
    *(uint8_t*)0x7fff001fef35 = t491;
    *(uint8_t*)0x7fff001fef34 = t492;
    *(uint8_t*)0x7fff001fef33 = t493;
    *(uint8_t*)0x7fff001fef32 = t494;
    *(uint8_t*)0x7fff001fef31 = t495;
    *(uint64_t*)0x7fff001fef30 = v6528;

    // 0x1407ef578: mov qword ptr [r13 + 0xf8], r8
    *(uint8_t*)0x7fff001fef3f = t496;
    *(uint8_t*)0x7fff001fef3e = t497;
    *(uint8_t*)0x7fff001fef3d = t498;
    *(uint8_t*)0x7fff001fef3c = t499;
    *(uint8_t*)0x7fff001fef3b = t500;
    *(uint8_t*)0x7fff001fef3a = t501;
    *(uint8_t*)0x7fff001fef39 = t502;
    *(uint64_t*)0x7fff001fef38 = v6586;

    // 0x1407ef57f: mov qword ptr [r13 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t503;
    *(uint8_t*)0x7fff001fef46 = t504;
    *(uint8_t*)0x7fff001fef45 = t505;
    *(uint8_t*)0x7fff001fef44 = t506;
    *(uint8_t*)0x7fff001fef43 = t507;
    *(uint8_t*)0x7fff001fef42 = t508;
    *(uint8_t*)0x7fff001fef41 = t509;
    *(uint64_t*)0x7fff001fef40 = v6639;

    // 0x1407ef586: mov qword ptr [r13 + 0x120], r14
    *(uint8_t*)0x7fff001fef67 = t510;
    *(uint8_t*)0x7fff001fef66 = t511;
    *(uint8_t*)0x7fff001fef65 = t512;
    *(uint8_t*)0x7fff001fef64 = t513;
    *(uint8_t*)0x7fff001fef63 = t514;
    *(uint8_t*)0x7fff001fef62 = t515;
    *(uint8_t*)0x7fff001fef61 = t516;
    *(uint64_t*)0x7fff001fef60 = v6622;

    // 0x1407ef67d: mov qword ptr [r15 + 0x158], r14
    *(uint8_t*)0x7fff001fef9f = t517;
    *(uint8_t*)0x7fff001fef9e = t518;
    *(uint8_t*)0x7fff001fef9d = t519;
    *(uint8_t*)0x7fff001fef9c = t520;
    *(uint8_t*)0x7fff001fef9b = t521;
    *(uint8_t*)0x7fff001fef9a = t522;
    *(uint8_t*)0x7fff001fef99 = t523;
    *(uint64_t*)0x7fff001fef98 = v7038;

    // 0x1407ef6bf: mov qword ptr [r15 + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = t524;
    *(uint8_t*)0x7fff001fefb6 = t525;
    *(uint8_t*)0x7fff001fefb5 = t526;
    *(uint8_t*)0x7fff001fefb4 = t527;
    *(uint8_t*)0x7fff001fefb3 = t528;
    *(uint8_t*)0x7fff001fefb2 = t529;
    *(uint8_t*)0x7fff001fefb1 = t530;
    *(uint64_t*)0x7fff001fefb0 = v7135;

    // 0x1407ef6e5: mov qword ptr [r15 + 0x198], r8
    *(uint8_t*)0x7fff001fefdf = t531;
    *(uint8_t*)0x7fff001fefde = t532;
    *(uint8_t*)0x7fff001fefdd = t533;
    *(uint8_t*)0x7fff001fefdc = t534;
    *(uint8_t*)0x7fff001fefdb = t535;
    *(uint8_t*)0x7fff001fefda = t536;
    *(uint8_t*)0x7fff001fefd9 = t537;
    *(uint64_t*)0x7fff001fefd8 = v7164;

    // 0x1407ef707: mov qword ptr [r15 + 0x1a0], r8
    *(uint8_t*)0x7fff001fefe7 = t538;
    *(uint8_t*)0x7fff001fefe6 = t539;
    *(uint8_t*)0x7fff001fefe5 = t540;
    *(uint8_t*)0x7fff001fefe4 = t541;
    *(uint8_t*)0x7fff001fefe3 = t542;
    *(uint8_t*)0x7fff001fefe2 = t543;
    *(uint8_t*)0x7fff001fefe1 = t544;
    *(uint64_t*)0x7fff001fefe0 = v7191;

    // 0x1407ef729: mov qword ptr [r15 + 0x1a8], r8
    *(uint8_t*)0x7fff001fefef = t545;
    *(uint8_t*)0x7fff001fefee = t546;
    *(uint8_t*)0x7fff001fefed = t547;
    *(uint8_t*)0x7fff001fefec = t548;
    *(uint8_t*)0x7fff001fefeb = t549;
    *(uint8_t*)0x7fff001fefea = t550;
    *(uint8_t*)0x7fff001fefe9 = t551;
    *(uint64_t*)0x7fff001fefe8 = v7218;

    // 0x1407ef77f: mov qword ptr [r15 + 0x1b0], rdx
    *(uint8_t*)0x7fff001feff7 = t552;
    *(uint8_t*)0x7fff001feff6 = t553;
    *(uint8_t*)0x7fff001feff5 = t554;
    *(uint8_t*)0x7fff001feff4 = t555;
    *(uint8_t*)0x7fff001feff3 = t556;
    *(uint8_t*)0x7fff001feff2 = t557;
    *(uint8_t*)0x7fff001feff1 = t558;
    *(uint64_t*)0x7fff001feff0 = v7319;

    // 0x1403b3858: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x38;
    *(uint64_t*)0x7fff001fee38 = 0x1403b385d;

    // 0x1403b3865: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x38;
    *(uint64_t*)0x7fff001feff8 = 0x1403b3869;

    // 0x14000b5aa: push r14
    *(uint8_t*)0x7fff001feff7 = t559;
    *(uint8_t*)0x7fff001feff6 = t560;
    *(uint8_t*)0x7fff001feff5 = t561;
    *(uint8_t*)0x7fff001feff4 = t562;
    *(uint8_t*)0x7fff001feff3 = t563;
    *(uint8_t*)0x7fff001feff2 = t564;
    *(uint8_t*)0x7fff001feff1 = t565;
    *(uint64_t*)0x7fff001feff0 = v7464;

    // 0x14000b5ac: push rsi
    *(uint8_t*)0x7fff001fefef = t566;
    *(uint8_t*)0x7fff001fefee = t567;
    *(uint8_t*)0x7fff001fefed = t568;
    *(uint8_t*)0x7fff001fefec = t569;
    *(uint8_t*)0x7fff001fefeb = t570;
    *(uint8_t*)0x7fff001fefea = t571;
    *(uint8_t*)0x7fff001fefe9 = t572;
    *(uint64_t*)0x7fff001fefe8 = v7472;

    // 0x14000b5ad: push rdi
    *(uint8_t*)0x7fff001fefe7 = t573;
    *(uint8_t*)0x7fff001fefe6 = t574;
    *(uint8_t*)0x7fff001fefe5 = t575;
    *(uint8_t*)0x7fff001fefe4 = t576;
    *(uint8_t*)0x7fff001fefe3 = t577;
    *(uint8_t*)0x7fff001fefe2 = t578;
    *(uint8_t*)0x7fff001fefe1 = t579;
    *(uint64_t*)0x7fff001fefe0 = v7504;

    // 0x14000b5ae: push rbx
    *(uint8_t*)0x7fff001fefdf = t580;
    *(uint8_t*)0x7fff001fefde = t581;
    *(uint8_t*)0x7fff001fefdd = t582;
    *(uint8_t*)0x7fff001fefdc = t583;
    *(uint8_t*)0x7fff001fefdb = t584;
    *(uint8_t*)0x7fff001fefda = t585;
    *(uint8_t*)0x7fff001fefd9 = t586;
    *(uint64_t*)0x7fff001fefd8 = v7502;

    // 0x14000b5f6: mov qword ptr [rsi], rax
    *(uint8_t*)0xffffffffffffffe7 = t587;
    *(uint8_t*)0xffffffffffffffe6 = t588;
    *(uint8_t*)0xffffffffffffffe5 = t589;
    *(uint8_t*)0xffffffffffffffe4 = t590;
    *(uint8_t*)0xffffffffffffffe3 = t591;
    *(uint8_t*)0xffffffffffffffe2 = t592;
    *(uint8_t*)0xffffffffffffffe1 = t593;
    *(uint64_t*)0xffffffffffffffe0 = v7650;

    // 0x14000b631: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0xb6;
    *(uint64_t*)0x7fff001fefa8 = 0x14000b633;

    // 0x540a93c084094a9a: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t594;
    *(uint8_t*)0x540a93c084094a9a = t594;

    // 0x540a93c084094a9c: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t595;
    *(uint8_t*)0x540a93c084094a9a = t595;

    // 0x540a93c084094a9e: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t596;
    *(uint8_t*)0x540a93c084094a9a = t596;

    // 0x540a93c084094aa0: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t597;
    *(uint8_t*)0x540a93c084094a9a = t597;

    // 0x540a93c084094aa2: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t598;
    *(uint8_t*)0x540a93c084094a9a = t598;

    // 0x540a93c084094aa4: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t599;
    *(uint8_t*)0x540a93c084094a9a = t599;

    // 0x540a93c084094aa6: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t600;
    *(uint8_t*)0x540a93c084094a9a = t600;

    // 0x540a93c084094aa8: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t601;
    *(uint8_t*)0x540a93c084094a9a = t601;

    // 0x540a93c084094aaa: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t602;
    *(uint8_t*)0x540a93c084094a9a = t602;

    // 0x540a93c084094aac: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t603;
    *(uint8_t*)0x540a93c084094a9a = t603;

    // 0x540a93c084094aae: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t604;
    *(uint8_t*)0x540a93c084094a9a = t604;

    // 0x540a93c084094ab0: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t605;
    *(uint8_t*)0x540a93c084094a9a = t605;

    // 0x540a93c084094ab2: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t606;
    *(uint8_t*)0x540a93c084094a9a = t606;

    // 0x540a93c084094ab4: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t607;
    *(uint8_t*)0x540a93c084094a9a = t607;

    // 0x540a93c084094ab6: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t608;
    *(uint8_t*)0x540a93c084094a9a = t608;

    // 0x540a93c084094ab8: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t609;
    *(uint8_t*)0x540a93c084094a9a = t609;

    // 0x540a93c084094aba: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t610;
    *(uint8_t*)0x540a93c084094a9a = t610;

    // 0x540a93c084094abc: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t611;
    *(uint8_t*)0x540a93c084094a9a = t611;

    // 0x540a93c084094abe: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t612;
    *(uint8_t*)0x540a93c084094a9a = t612;

    // 0x540a93c084094ac0: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t613;
    *(uint8_t*)0x540a93c084094a9a = t613;

    // 0x540a93c084094ac2: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t614;
    *(uint8_t*)0x540a93c084094a9a = t614;

    // 0x540a93c084094ac4: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t615;
    *(uint8_t*)0x540a93c084094a9a = t615;

    // 0x540a93c084094ac6: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t616;
    *(uint8_t*)0x540a93c084094a9a = t616;

    // 0x540a93c084094ac8: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t617;
    *(uint8_t*)0x540a93c084094a9a = t617;

    // 0x540a93c084094aca: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t618;
    *(uint8_t*)0x540a93c084094a9a = t618;

    // 0x540a93c084094acc: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t619;
    *(uint8_t*)0x540a93c084094a9a = t619;

    // 0x540a93c084094ace: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t620;
    *(uint8_t*)0x540a93c084094a9a = t620;

    // 0x540a93c084094ad0: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t621;
    *(uint8_t*)0x540a93c084094a9a = t621;

    // 0x540a93c084094ad2: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t622;
    *(uint8_t*)0x540a93c084094a9a = t622;

    // 0x540a93c084094ad4: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t623;
    *(uint8_t*)0x540a93c084094a9a = t623;

    // 0x540a93c084094ad6: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t624;
    *(uint8_t*)0x540a93c084094a9a = t624;

    // 0x540a93c084094ad8: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t625;
    *(uint8_t*)0x540a93c084094a9a = t625;

    // 0x540a93c084094ada: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t626;
    *(uint8_t*)0x540a93c084094a9a = t626;

    // 0x540a93c084094adc: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t627;
    *(uint8_t*)0x540a93c084094a9a = t627;

    // 0x540a93c084094ade: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t628;
    *(uint8_t*)0x540a93c084094a9a = t628;

    // 0x540a93c084094ae0: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t629;
    *(uint8_t*)0x540a93c084094a9a = t629;

    // 0x540a93c084094ae2: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t630;
    *(uint8_t*)0x540a93c084094a9a = t630;

    // 0x540a93c084094ae4: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t631;
    *(uint8_t*)0x540a93c084094a9a = t631;

    // 0x540a93c084094ae6: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t632;
    *(uint8_t*)0x540a93c084094a9a = t632;

    // 0x540a93c084094ae8: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t633;
    *(uint8_t*)0x540a93c084094a9a = t633;

    // 0x540a93c084094aea: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t634;
    *(uint8_t*)0x540a93c084094a9a = t634;

    // 0x540a93c084094aec: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t635;
    *(uint8_t*)0x540a93c084094a9a = t635;

    // 0x540a93c084094aee: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t636;
    *(uint8_t*)0x540a93c084094a9a = t636;
```
