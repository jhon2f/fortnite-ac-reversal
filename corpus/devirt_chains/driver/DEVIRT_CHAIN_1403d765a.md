# Devirtualized pseudocode — chain driver_1403d765a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d765a` |
| seed | `0x8629646a8f961abf` |
| insns_emulated | `3549` |
| expected_insns | `1083` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x82d64af29ae08324` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1045 |
| raw mem_writes | 6017 |
| stmts after lifting | 2398 |
| constant-only writes before fold | 1377 |
| constant-only writes after fold  | 1377 |
| byte-stores coalesced | 123 |
| stmts killed by DCE | 685 |
| CSE duplicate RHS avoided | 65 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.72 |

## Final register state (meta.final_regs)

```
   rax = 0x82d64af29ae07098
   rcx = 0xf41b50660d318485
   rdx = 0x995ec93be2f725e9
   r12 = 0x600000000400
   r13 = 0x7fff001ff0b0
   rsp = 0x7fff001fefa8
   rip = 0x82d64af29ae08326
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
   t42 = (v4663 ^ v4661)
   t43 = (v4665 * v4661)
   t44 = (v4676 >> 0x3c)
   t45 = (v4685 >> 0x20)
   t46 = (v4687 >> (zext<64>(extract<7:0>(v4678)) & 0x3f))
   t47 = (v4694 ^ v4672)
   t48 = (v4701 * v4661)
   t49 = (v4708 ^ v4418)
   t50 = (v4735 + v4727)
   t51 = (v4747 ^ v4745)
   t52 = (v4749 * v4745)
   t53 = (v4760 >> 0x3c)
   t54 = (v4769 >> 0x20)
   t55 = (v4771 >> (zext<64>(extract<7:0>(v4762)) & 0x3f))
   t56 = (v4778 ^ v4756)
   t57 = (v4794 ^ v4792)
   t58 = (v4796 * v4792)
   t59 = (v4807 >> 0x3c)
   t60 = (v4816 >> 0x20)
   t61 = (v4818 >> (zext<64>(extract<7:0>(v4809)) & 0x3f))
   t62 = (v4785 * v4745)
   t63 = (v4825 ^ v4803)
   t64 = (v4836 * v4792)
   t65 = (v4843 ^ v4832)
   t66 = (v4856 ^ v4854)
   t67 = (v4858 * v4854)
   t68 = (v4869 >> 0x3c)
   t69 = (v4878 >> 0x20)
   t70 = (v4880 >> (zext<64>(extract<7:0>(v4871)) & 0x3f))
   t71 = (v4894 ^ v4847)
   t72 = (v4887 ^ v4865)
   t73 = (v4903 * v4854)
   t74 = (v4910 ^ v4832)
   t75 = (v4921 ^ v4914)
   t76 = (v4923 | v4896)
   t77 = (v4939 ^ v4937)
   t78 = (v4941 * v4937)
   t79 = (v4952 >> 0x3c)
   t80 = (v4961 >> 0x20)
   t81 = (v4963 >> (zext<64>(extract<7:0>(v4954)) & 0x3f))
   t82 = (v4970 ^ v4948)
   t83 = (v4977 * v4937)
   t84 = (v4984 ^ v4832)
   t85 = (v4995 ^ v4988)
   t86 = (v4997 | v4930)
   t87 = concat(0x0, ((v5068 == 1) ? 0x1 : 0x0))
   t88 = (v3061 ^ v5074)
   t89 = (v5076 * v5074)
   t90 = (v5087 >> 0x3c)
   t91 = (v5096 >> 0x20)
   t92 = (v5098 >> (zext<64>(extract<7:0>(v5089)) & 0x3f))
   t93 = (v5105 ^ v5083)
   t94 = (v5119 * v5074)
   t95 = (v5126 ^ v4832)
   t96 = (v5182 + v5174)
   t97 = (v5327 - v5265)
   t98 = (v5350 + v5358)
   t99 = (v5581 - v5579)
  t100 = (v5591 + v5583)
  t101 = (v5613 - v5605)
  t102 = (v5675 - v5623)
  t103 = (v5728 + v5720)
  t104 = (v5781 - v5774)
  t105 = (v5791 + v5783)
  t106 = (v5849 + v5843)
  t107 = (v5885 - v5878)
  t108 = (v5895 + v5887)
  t109 = (v5939 - v5935)
  t110 = (v5955 + v5947)
  t111 = (v5935 + v5878)
  t112 = (v5973 + v5965)
  t113 = (v6021 & v6006)
  t114 = (v6019 >> 0x1f)
  t115 = (v6044 & v6006)
  t116 = (v6391 >> 0x3e)
  t117 = (v6625 & v6621)
  t118 = (v6661 >> 0x15)
  t119 = (v6663 & v6621)
  t120 = zext<?>(v6773)
  t121 = zext<?>(v6783)
  t122 = zext<?>(v6857)
  t123 = zext<?>(v6860)
  t124 = zext<?>(v6868)
  t125 = zext<?>(v6876)
  t126 = (v6897 >> 0x18)
  t127 = zext<?>(v6906)
  t128 = zext<?>(v6909)
  t129 = zext<?>(v6943)
  t130 = (v6976 >> 0x2a)
  t131 = zext<?>(v6987)
  t132 = zext<?>(v6990)
  t133 = zext<?>(v7002)
  t134 = zext<?>(v7005)
  t135 = zext<?>(v7037)
  t136 = (v7233 >> 0x17)
  t137 = (v7269 << 0x18)
  t138 = (v7286 | v7279)
  t139 = (v7295 >> 0x2f)
  t140 = zext<?>(v7322)
  t141 = zext<?>(v7338)
  t142 = (v7346 >> 0x30)
  t143 = zext<?>(v7558)
  t144 = (v7583 & v7288)
  t145 = (v7575 << 0x30)
  t146 = (v7585 - v7599)
  t147 = (v7601 + v7592)
  t148 = (v7691 - v7599)
  t149 = (v7728 - v7720)
  t150 = (v7875 - v7873)
  t151 = (v7877 - v7885)
  t152 = (v8064 - v5265)
  t153 = (v8066 + v8074)
  t154 = (v8116 + v7887)
  t155 = (v8132 + v8126)
  t156 = (v8204 - v8202)
  t157 = (v8214 + v8206)
  t158 = (v8583 * v8581)
  t159 = (v8589 >> 0x20)
  t160 = (v8598 >> 0x3c)
  t161 = (v8591 >> (zext<64>(extract<7:0>(v8600)) & 0x3f))
  t162 = (v8607 ^ v8585)
  t163 = (v8614 * v8581)
  t164 = (v8621 ^ v8449)
  t165 = (v8645 * v8625)
  t166 = (v8651 ^ v8449)
  t167 = (v8653 ^ v8647)
  t168 = (v8625 * v8579)
  t169 = (v8671 - v8667)
  t170 = extract<63:56>(v2048)
  t171 = extract<55:48>(v2048)
  t172 = extract<47:40>(v2048)
  t173 = extract<39:32>(v2048)
  t174 = extract<31:24>(v2048)
  t175 = extract<23:16>(v2048)
  t176 = extract<15:8>(v2048)
  t177 = extract<63:56>(v2050)
  t178 = extract<55:48>(v2050)
  t179 = extract<47:40>(v2050)
  t180 = extract<39:32>(v2050)
  t181 = extract<31:24>(v2050)
  t182 = extract<23:16>(v2050)
  t183 = extract<15:8>(v2050)
  t184 = extract<63:56>(v2054)
  t185 = extract<55:48>(v2054)
  t186 = extract<47:40>(v2054)
  t187 = extract<39:32>(v2054)
  t188 = extract<31:24>(v2054)
  t189 = extract<23:16>(v2054)
  t190 = extract<15:8>(v2054)
  t191 = extract<63:56>(v2058)
  t192 = extract<55:48>(v2058)
  t193 = extract<47:40>(v2058)
  t194 = extract<39:32>(v2058)
  t195 = extract<31:24>(v2058)
  t196 = extract<23:16>(v2058)
  t197 = extract<15:8>(v2058)
  t198 = extract<63:56>(v2056)
  t199 = extract<55:48>(v2056)
  t200 = extract<47:40>(v2056)
  t201 = extract<39:32>(v2056)
  t202 = extract<31:24>(v2056)
  t203 = extract<23:16>(v2056)
  t204 = extract<15:8>(v2056)
  t205 = extract<63:56>(v2051)
  t206 = extract<55:48>(v2051)
  t207 = extract<47:40>(v2051)
  t208 = extract<39:32>(v2051)
  t209 = extract<31:24>(v2051)
  t210 = extract<23:16>(v2051)
  t211 = extract<15:8>(v2051)
  t212 = extract<63:56>(v2053)
  t213 = extract<55:48>(v2053)
  t214 = extract<47:40>(v2053)
  t215 = extract<39:32>(v2053)
  t216 = extract<31:24>(v2053)
  t217 = extract<23:16>(v2053)
  t218 = extract<15:8>(v2053)
  t219 = extract<63:56>(v2055)
  t220 = extract<55:48>(v2055)
  t221 = extract<47:40>(v2055)
  t222 = extract<39:32>(v2055)
  t223 = extract<31:24>(v2055)
  t224 = extract<23:16>(v2055)
  t225 = extract<15:8>(v2055)
  t226 = extract<63:56>(v2057)
  t227 = extract<55:48>(v2057)
  t228 = extract<47:40>(v2057)
  t229 = extract<39:32>(v2057)
  t230 = extract<31:24>(v2057)
  t231 = extract<23:16>(v2057)
  t232 = extract<15:8>(v2057)
  t233 = extract<63:56>(v2403)
  t234 = extract<55:48>(v2403)
  t235 = extract<47:40>(v2403)
  t236 = extract<39:32>(v2403)
  t237 = extract<31:24>(v2403)
  t238 = extract<23:16>(v2403)
  t239 = extract<15:8>(v2403)
  t240 = extract<63:56>(v2059)
  t241 = extract<55:48>(v2059)
  t242 = extract<47:40>(v2059)
  t243 = extract<39:32>(v2059)
  t244 = extract<31:24>(v2059)
  t245 = extract<23:16>(v2059)
  t246 = extract<15:8>(v2059)
  t247 = extract<63:56>(v2049)
  t248 = extract<55:48>(v2049)
  t249 = extract<47:40>(v2049)
  t250 = extract<39:32>(v2049)
  t251 = extract<31:24>(v2049)
  t252 = extract<23:16>(v2049)
  t253 = extract<15:8>(v2049)
  t254 = extract<63:56>(v2805)
  t255 = extract<55:48>(v2805)
  t256 = extract<47:40>(v2805)
  t257 = extract<39:32>(v2805)
  t258 = extract<31:24>(v2805)
  t259 = extract<23:16>(v2805)
  t260 = extract<15:8>(v2805)
  t261 = extract<63:56>(v2818)
  t262 = extract<55:48>(v2818)
  t263 = extract<47:40>(v2818)
  t264 = extract<39:32>(v2818)
  t265 = extract<31:24>(v2818)
  t266 = extract<23:16>(v2818)
  t267 = extract<15:8>(v2818)
  t268 = extract<63:56>(v3035)
  t269 = extract<55:48>(v3035)
  t270 = extract<47:40>(v3035)
  t271 = extract<39:32>(v3035)
  t272 = extract<31:24>(v3035)
  t273 = extract<23:16>(v3035)
  t274 = extract<15:8>(v3035)
  t275 = extract<63:56>(v3048)
  t276 = extract<55:48>(v3048)
  t277 = extract<47:40>(v3048)
  t278 = extract<39:32>(v3048)
  t279 = extract<31:24>(v3048)
  t280 = extract<23:16>(v3048)
  t281 = extract<15:8>(v3048)
  t282 = extract<63:56>(v3078)
  t283 = extract<55:48>(v3078)
  t284 = extract<47:40>(v3078)
  t285 = extract<39:32>(v3078)
  t286 = extract<31:24>(v3078)
  t287 = extract<23:16>(v3078)
  t288 = extract<15:8>(v3078)
  t289 = extract<63:56>(v3093)
  t290 = extract<55:48>(v3093)
  t291 = extract<47:40>(v3093)
  t292 = extract<39:32>(v3093)
  t293 = extract<31:24>(v3093)
  t294 = extract<23:16>(v3093)
  t295 = extract<15:8>(v3093)
  t296 = extract<63:56>(v3106)
  t297 = extract<55:48>(v3106)
  t298 = extract<47:40>(v3106)
  t299 = extract<39:32>(v3106)
  t300 = extract<31:24>(v3106)
  t301 = extract<23:16>(v3106)
  t302 = extract<15:8>(v3106)
  t303 = extract<63:56>(v3119)
  t304 = extract<55:48>(v3119)
  t305 = extract<47:40>(v3119)
  t306 = extract<39:32>(v3119)
  t307 = extract<31:24>(v3119)
  t308 = extract<23:16>(v3119)
  t309 = extract<15:8>(v3119)
  t310 = extract<63:56>(v3132)
  t311 = extract<55:48>(v3132)
  t312 = extract<47:40>(v3132)
  t313 = extract<39:32>(v3132)
  t314 = extract<31:24>(v3132)
  t315 = extract<23:16>(v3132)
  t316 = extract<15:8>(v3132)
  t317 = extract<63:56>(v5130)
  t318 = extract<55:48>(v5130)
  t319 = extract<47:40>(v5130)
  t320 = extract<39:32>(v5130)
  t321 = extract<31:24>(v5130)
  t322 = extract<23:16>(v5130)
  t323 = extract<15:8>(v5130)
  t324 = extract<63:56>(v5753)
  t325 = extract<55:48>(v5753)
  t326 = extract<47:40>(v5753)
  t327 = extract<39:32>(v5753)
  t328 = extract<31:24>(v5753)
  t329 = extract<23:16>(v5753)
  t330 = extract<15:8>(v5753)
  t331 = extract<63:56>(v5857)
  t332 = extract<55:48>(v5857)
  t333 = extract<47:40>(v5857)
  t334 = extract<39:32>(v5857)
  t335 = extract<31:24>(v5857)
  t336 = extract<23:16>(v5857)
  t337 = extract<15:8>(v5857)
  t338 = extract<63:56>(v5987)
  t339 = extract<55:48>(v5987)
  t340 = extract<47:40>(v5987)
  t341 = extract<39:32>(v5987)
  t342 = extract<31:24>(v5987)
  t343 = extract<23:16>(v5987)
  t344 = extract<15:8>(v5987)
  t345 = extract<31:0>(v6771)
  t346 = (v6857 & 0xffffff)
  t347 = (v6783 & 0xffffff)
  t348 = extract<63:56>(v6877)
  t349 = extract<55:48>(v6877)
  t350 = extract<47:40>(v6877)
  t351 = extract<39:32>(v6877)
  t352 = extract<31:24>(v6876)
  t353 = extract<23:16>(v6876)
  t354 = extract<15:8>(v6876)
  t355 = extract<31:0>(v6899)
  t356 = (v6906 & 0xffffff)
  t357 = extract<31:24>(v6909)
  t358 = extract<23:16>(v6909)
  t359 = extract<15:8>(v6909)
  t360 = extract<31:0>(v6978)
  t361 = (v6987 & 0x1fffff)
  t362 = (v7002 >> 0x15)
  t363 = extract<31:0>(v6670)
  t364 = (v6943 & 0xffffff)
  t365 = extract<63:56>(v7479)
  t366 = extract<55:48>(v7479)
  t367 = extract<47:40>(v7479)
  t368 = extract<39:32>(v7479)
  t369 = extract<31:24>(v7479)
  t370 = extract<23:16>(v7479)
  t371 = extract<15:8>(v7479)
  t372 = extract<63:56>(v7492)
  t373 = extract<55:48>(v7492)
  t374 = extract<47:40>(v7492)
  t375 = extract<39:32>(v7492)
  t376 = extract<31:24>(v7492)
  t377 = extract<23:16>(v7492)
  t378 = extract<15:8>(v7492)
  t379 = extract<63:56>(v7505)
  t380 = extract<55:48>(v7505)
  t381 = extract<47:40>(v7505)
  t382 = extract<39:32>(v7505)
  t383 = extract<31:24>(v7505)
  t384 = extract<23:16>(v7505)
  t385 = extract<15:8>(v7505)
  t386 = extract<31:0>(v7348)
  t387 = extract<63:56>(v7691)
  t388 = extract<55:48>(v7691)
  t389 = extract<47:40>(v7691)
  t390 = extract<39:32>(v7691)
  t391 = extract<31:24>(v7691)
  t392 = extract<23:16>(v7691)
  t393 = extract<15:8>(v7691)
  t394 = extract<63:56>(v7887)
  t395 = extract<55:48>(v7887)
  t396 = extract<47:40>(v7887)
  t397 = extract<39:32>(v7887)
  t398 = extract<31:24>(v7887)
  t399 = extract<23:16>(v7887)
  t400 = extract<15:8>(v7887)
  t401 = extract<63:56>(v8140)
  t402 = extract<55:48>(v8140)
  t403 = extract<47:40>(v8140)
  t404 = extract<39:32>(v8140)
  t405 = extract<31:24>(v8140)
  t406 = extract<23:16>(v8140)
  t407 = extract<15:8>(v8140)
  t408 = extract<63:56>(v8455)
  t409 = extract<55:48>(v8455)
  t410 = extract<47:40>(v8455)
  t411 = extract<39:32>(v8455)
  t412 = extract<31:24>(v8455)
  t413 = extract<23:16>(v8455)
  t414 = extract<15:8>(v8455)
  t415 = extract<63:56>(v8463)
  t416 = extract<55:48>(v8463)
  t417 = extract<47:40>(v8463)
  t418 = extract<39:32>(v8463)
  t419 = extract<31:24>(v8463)
  t420 = extract<23:16>(v8463)
  t421 = extract<15:8>(v8463)
  t422 = extract<63:56>(v8495)
  t423 = extract<55:48>(v8495)
  t424 = extract<47:40>(v8495)
  t425 = extract<39:32>(v8495)
  t426 = extract<31:24>(v8495)
  t427 = extract<23:16>(v8495)
  t428 = extract<15:8>(v8495)
  t429 = extract<63:56>(v8493)
  t430 = extract<55:48>(v8493)
  t431 = extract<47:40>(v8493)
  t432 = extract<39:32>(v8493)
  t433 = extract<31:24>(v8493)
  t434 = extract<23:16>(v8493)
  t435 = extract<15:8>(v8493)
  t436 = extract<7:0>(v8673)
  t437 = (0x2 * extract<7:0>(v8673))
  t438 = (0x3 * extract<7:0>(v8673))
  t439 = (0x4 * extract<7:0>(v8673))
  t440 = (0x5 * extract<7:0>(v8673))
  t441 = (0x6 * extract<7:0>(v8673))
  t442 = (0x7 * extract<7:0>(v8673))
  t443 = (0x8 * extract<7:0>(v8673))
  t444 = (0x9 * extract<7:0>(v8673))
  t445 = (0xa * extract<7:0>(v8673))
  t446 = (0xb * extract<7:0>(v8673))
  t447 = (0xc * extract<7:0>(v8673))
  t448 = (0xd * extract<7:0>(v8673))
  t449 = (0xe * extract<7:0>(v8673))
  t450 = (0xf * extract<7:0>(v8673))
  t451 = (0x10 * extract<7:0>(v8673))
  t452 = (0x11 * extract<7:0>(v8673))
  t453 = (0x12 * extract<7:0>(v8673))
  t454 = (0x13 * extract<7:0>(v8673))
  t455 = (0x14 * extract<7:0>(v8673))
  t456 = (0x15 * extract<7:0>(v8673))
  t457 = (0x16 * extract<7:0>(v8673))
  t458 = (0x17 * extract<7:0>(v8673))
  t459 = (0x18 * extract<7:0>(v8673))
  t460 = (0x19 * extract<7:0>(v8673))
  t461 = (0x1a * extract<7:0>(v8673))
  t462 = (0x1b * extract<7:0>(v8673))
  t463 = (0x1c * extract<7:0>(v8673))
  t464 = (0x1d * extract<7:0>(v8673))
  t465 = (0x1e * extract<7:0>(v8673))
  t466 = (0x1f * extract<7:0>(v8673))
  t467 = (0x20 * extract<7:0>(v8673))
  t468 = (0x21 * extract<7:0>(v8673))
  t469 = (0x22 * extract<7:0>(v8673))
  t470 = (0x23 * extract<7:0>(v8673))
  t471 = (0x24 * extract<7:0>(v8673))
  t472 = (0x25 * extract<7:0>(v8673))
  t473 = (0x26 * extract<7:0>(v8673))
  t474 = (0x27 * extract<7:0>(v8673))
  t475 = (0x28 * extract<7:0>(v8673))
  t476 = (0x29 * extract<7:0>(v8673))
  t477 = (0x2a * extract<7:0>(v8673))
  t478 = (0x2b * extract<7:0>(v8673))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140169a48: mov rax, qword ptr [r12]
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
    rcx = v2932;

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

    // 0x140ac2045: add rdi, rax
    rdi = v3149;

    // 0x140ac2079: sub rax, rcx
    rax = v3248;

    // 0x140ac208c: add rdi, rcx
    rdi = v3274;

    // 0x140ac2097: add rdi, r14
    rdi = v3282;

    // 0x140ac20ab: mov rdi, r15
    rdi = v3165;

    // 0x140ac20b8: mov r14, rsi
    r14 = v3145;

    // 0x140ac20d5: mov r14, rcx
    r14 = v3377;

    // 0x140ac20ec: sub r15, r14
    r15 = v3400;

    // 0x140ac2103: sub rcx, r14
    rcx = v3377;

    // 0x140ac2109: add rax, r14
    rax = v3445;

    // 0x140ac2110: sub rcx, r12
    rcx = v3437;

    // 0x140ac2113: add rax, r12
    rax = v3453;

    // 0x140ac2127: add rdx, rcx
    rdx = v3483;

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
    r15 = v4071;

    // 0x140ac23c8: sub rax, r15
    rax = v4275;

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

    // 0x140ac24d6: sub rdi, r10
    rdi = v4603;

    // 0x140ac24e7: or rcx, r14
    rcx = t40;

    // 0x140ac24ef: sete cl
    rcx = t41;

    // 0x140ac24f4: mov rax, rcx
    rax = v4641;

    // 0x140ac2508: mov rsi, r11
    rsi = v3061;

    // 0x140ac250b: xor rsi, rdx
    rsi = t42;

    // 0x140ac250e: imul rsi, rdx
    rsi = t43;

    // 0x140ac2512: mov rcx, rsi
    rcx = v4672;

    // 0x140ac2515: shr rcx, 0x3c
    rcx = t44;

    // 0x140ac2519: mov r14, rsi
    r14 = v4672;

    // 0x140ac251c: shr r14, 0x20
    r14 = t45;

    // 0x140ac2520: shr r14, cl
    r14 = t46;

    // 0x140ac2523: xor r14, rsi
    r14 = t47;

    // 0x140ac2526: imul r14, rdx
    r14 = t48;

    // 0x140ac252a: xor r14, r9
    r14 = t49;

    // 0x140ac252d: sub r14, r10
    r14 = v4712;

    // 0x140ac2530: sub r14, rdi
    r14 = v4719;

    // 0x140ac253d: add r8, r14
    r8 = t50;

    // 0x140ac254a: mov rdx, r11
    rdx = v3061;

    // 0x140ac254d: xor rdx, r14
    rdx = t51;

    // 0x140ac2550: imul rdx, r14
    rdx = t52;

    // 0x140ac2554: mov rcx, rdx
    rcx = v4756;

    // 0x140ac2557: shr rcx, 0x3c
    rcx = t53;

    // 0x140ac255b: mov r9, rdx
    r9 = v4756;

    // 0x140ac255e: shr r9, 0x20
    r9 = t54;

    // 0x140ac2562: shr r9, cl
    r9 = t55;

    // 0x140ac2565: xor r9, rdx
    r9 = t56;

    // 0x140ac2572: mov rsi, r11
    rsi = v3061;

    // 0x140ac2575: xor rsi, rdx
    rsi = t57;

    // 0x140ac2578: imul rsi, rdx
    rsi = t58;

    // 0x140ac257c: mov rcx, rsi
    rcx = v4803;

    // 0x140ac257f: shr rcx, 0x3c
    rcx = t59;

    // 0x140ac2583: mov r15, rsi
    r15 = v4803;

    // 0x140ac2586: shr r15, 0x20
    r15 = t60;

    // 0x140ac258a: shr r15, cl
    r15 = t61;

    // 0x140ac258d: imul r9, r14
    r9 = t62;

    // 0x140ac2591: xor r15, rsi
    r15 = t63;

    // 0x140ac2594: imul r15, rdx
    r15 = t64;

    // 0x140ac2598: xor r15, r9
    r15 = t65;

    // 0x140ac25a5: mov rsi, r11
    rsi = v3061;

    // 0x140ac25a8: xor rsi, rdx
    rsi = t66;

    // 0x140ac25ab: imul rsi, rdx
    rsi = t67;

    // 0x140ac25af: mov rcx, rsi
    rcx = v4865;

    // 0x140ac25b2: shr rcx, 0x3c
    rcx = t68;

    // 0x140ac25b6: mov r14, rsi
    r14 = v4865;

    // 0x140ac25b9: shr r14, 0x20
    r14 = t69;

    // 0x140ac25bd: shr r14, cl
    r14 = t70;

    // 0x140ac25ca: xor rcx, r15
    rcx = t71;

    // 0x140ac25cd: xor r14, rsi
    r14 = t72;

    // 0x140ac25d0: imul r14, rdx
    r14 = t73;

    // 0x140ac25d4: xor r14, r9
    r14 = t74;

    // 0x140ac25e1: xor r12, r14
    r12 = t75;

    // 0x140ac25e4: or r12, rcx
    r12 = t76;

    // 0x140ac25f1: mov rsi, r11
    rsi = v3061;

    // 0x140ac25f4: xor rsi, rdx
    rsi = t77;

    // 0x140ac25f7: imul rsi, rdx
    rsi = t78;

    // 0x140ac25fb: mov rcx, rsi
    rcx = v4948;

    // 0x140ac25fe: shr rcx, 0x3c
    rcx = t79;

    // 0x140ac2602: mov r14, rsi
    r14 = v4948;

    // 0x140ac2605: shr r14, 0x20
    r14 = t80;

    // 0x140ac2609: shr r14, cl
    r14 = t81;

    // 0x140ac260c: xor r14, rsi
    r14 = t82;

    // 0x140ac260f: imul r14, rdx
    r14 = t83;

    // 0x140ac2613: xor r14, r9
    r14 = t84;

    // 0x140ac2620: xor rcx, r14
    rcx = t85;

    // 0x140ac2627: mov rax, qword ptr [rbp - 0x28]
    rax = v2992;

    // 0x140ac2633: add r14, r10
    r14 = v4323;

    // 0x140ac2640: sub r15, r14
    r15 = v5029;

    // 0x140ac2654: or rcx, r12
    rcx = t86;

    // 0x140ac2657: sete dl
    rdx = t87;

    // 0x140ac265a: mov rsi, rdx
    rsi = v5070;

    // 0x140ac2667: xor r11, rdx
    r11 = t88;

    // 0x140ac266a: imul r11, rdx
    r11 = t89;

    // 0x140ac266e: mov rcx, r11
    rcx = v5083;

    // 0x140ac2671: shr rcx, 0x3c
    rcx = t90;

    // 0x140ac2675: mov r12, r11
    r12 = v5083;

    // 0x140ac2678: shr r12, 0x20
    r12 = t91;

    // 0x140ac267c: shr r12, cl
    r12 = t92;

    // 0x140ac2681: xor r12, r11
    r12 = t93;

    // 0x140ac2684: imul r12, rdx
    r12 = t94;

    // 0x140ac2688: xor r12, r9
    r12 = t95;

    // 0x140ac2692: mov rcx, r12
    rcx = v5130;

    // 0x140ac2695: sub rcx, r10
    rcx = v5148;

    // 0x140ac2698: sub rcx, rdi
    rcx = v5150;

    // 0x140ac269b: sub rcx, r8
    rcx = v5158;

    // 0x140ac269e: sub rcx, r15
    rcx = v5166;

    // 0x140ac26ab: add rax, rcx
    rax = t96;

    // 0x140ac26ae: add r14, qword ptr [rbp - 0xc8]
    r14 = v2792;

    // 0x140ac26b5: add r14, r15
    r14 = v5192;

    // 0x140ac26c9: mov r10, rsi
    r10 = v5112;

    // 0x140ac26cc: add rcx, rax
    rcx = v5210;

    // 0x140ac26f0: mov r14, rbx
    r14 = v4594;

    // 0x140ac26f3: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3063;

    // 0x140ac270e: mov r8, qword ptr [rbp - 0x78]
    r8 = v4079;

    // 0x140ac2727: add rax, r12
    rax = v5245;

    // 0x140ac272d: mov r11, qword ptr [rbp - 0x60]
    r11 = v2805;

    // 0x140ac2731: sub r11, rsi
    r11 = t97;

    // 0x140ac2734: mov r15, rsi
    r15 = v5265;

    // 0x140ac273e: sub r11, r12
    r11 = v5329;

    // 0x140ac274b: add r11, rax
    r11 = t98;

    // 0x140ac274e: mov rdi, qword ptr [rbp - 0x38]
    rdi = v4246;

    // 0x140ac2752: mov rax, rdi
    rax = v5368;

    // 0x140ac2759: sub rdx, rax
    rdx = v5319;

    // 0x140ac2769: mov r9, qword ptr [rbp - 0x90]
    r9 = v4613;

    // 0x140ac2774: sub r11, rax
    r11 = v5360;

    // 0x140ac2777: sub r11, rcx
    r11 = v5400;

    // 0x140ac277a: mov rbx, qword ptr [rbp - 0x98]
    rbx = v4641;

    // 0x140ac2795: sub rdx, r12
    rdx = v5431;

    // 0x140ac2798: sub rdx, rax
    rdx = v5439;

    // 0x140ac279b: sub rdx, rcx
    rdx = v5447;

    // 0x140ac279e: sub rdx, r11
    rdx = v5455;

    // 0x140ac27bf: add r12, rdx
    r12 = v5483;

    // 0x140ac27c2: add r12, rax
    r12 = v5502;

    // 0x140ac27c5: add r12, rcx
    r12 = v5510;

    // 0x140ac27c8: add r12, r11
    r12 = v5518;

    // 0x140ac27cb: mov rax, r10
    rax = v5222;

    // 0x140ac27d5: or rax, r13
    rax = v5039;

    // 0x140ac27dc: mov r11, rax
    r11 = v5547;

    // 0x140ac27df: add r12, rsi
    r12 = v5526;

    // 0x140ac27e9: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3106;

    // 0x140ac27ed: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3158;

    // 0x140ac27f1: sub rdx, rcx
    rdx = t99;

    // 0x140ac27fe: add rax, rdx
    rax = t100;

    // 0x140ac2805: add rcx, rax
    rcx = v5579;

    // 0x140ac2808: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3035;

    // 0x140ac280c: sub rdx, rcx
    rdx = t101;

    // 0x140ac280f: mov r8, rcx
    r8 = v5605;

    // 0x140ac2812: mov rcx, rdi
    rcx = v5368;

    // 0x140ac2815: mov r15, rdi
    r15 = v5368;

    // 0x140ac281c: mov rdi, rdx
    rdi = v5615;

    // 0x140ac281f: add rax, rcx
    rax = v5629;

    // 0x140ac282d: sub rdi, rdx
    rdi = v5633;

    // 0x140ac2830: add rdx, r8
    rdx = v5623;

    // 0x140ac2840: sub rsi, r8
    rsi = t102;

    // 0x140ac2843: sub rsi, rcx
    rsi = v5682;

    // 0x140ac2846: sub rsi, rax
    rsi = v5690;

    // 0x140ac2849: mov rax, rdi
    rax = v5657;

    // 0x140ac2850: add rdx, rax
    rdx = v5665;

    // 0x140ac2853: sub rsi, rax
    rsi = v5698;

    // 0x140ac2860: add rax, rsi
    rax = t103;

    // 0x140ac286e: add rax, rdx
    rax = v5712;

    // 0x140ac2882: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3048;

    // 0x140ac2886: sub rdx, rax
    rdx = t104;

    // 0x140ac2893: add rcx, rdx
    rcx = t105;

    // 0x140ac28a1: mov rdx, qword ptr [rbp - 8]
    rdx = v2962;

    // 0x140ac28a5: or rdx, rsi
    rdx = v5814;

    // 0x140ac28a8: mov rdi, rsi
    rdi = v5807;

    // 0x140ac28af: or rdx, r10
    rdx = v5816;

    // 0x140ac28b2: imul rdx, rcx
    rdx = v5793;

    // 0x140ac28c3: add rcx, rdx
    rcx = t106;

    // 0x140ac28d7: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3078;

    // 0x140ac28db: sub rsi, rcx
    rsi = t107;

    // 0x140ac28e8: add rdx, rsi
    rdx = t108;

    // 0x140ac28eb: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2919;

    // 0x140ac28ef: or rsi, rdi
    rsi = v5905;

    // 0x140ac28f2: or rsi, r9
    rsi = v5907;

    // 0x140ac28f5: or rsi, rbx
    rsi = v5914;

    // 0x140ac28f8: or rsi, r15
    rsi = v5921;

    // 0x140ac28fb: imul rsi, rdx
    rsi = v5897;

    // 0x140ac2902: sub rax, rsi
    rax = t109;

    // 0x140ac290f: add rdx, rax
    rdx = t110;

    // 0x140ac2912: add rsi, rcx
    rsi = t111;

    // 0x140ac291f: add rax, rsi
    rax = t112;

    // 0x140ac2926: add rax, rdx
    rax = v5975;

    // 0x140ac2932: mov r15, qword ptr [rbp - 0x18]
    r15 = v3558;

    // 0x140ac2936: mov r8, r15
    r8 = v6008;

    // 0x140ac293c: mov r14, qword ptr [rbp - 0x30]
    r14 = v3119;

    // 0x140ac2940: mov rdi, r14
    rdi = v6019;

    // 0x140ac2943: and rdi, rcx
    rdi = t113;

    // 0x140ac294d: shr r14, 0x1f
    r14 = t114;

    // 0x140ac2951: and r14, rcx
    r14 = t115;

    // 0x140ac2954: mov rax, rdi
    rax = v6023;

    // 0x140ac295f: mov rsi, rdi
    rsi = v6023;

    // 0x140ac2966: mov r11, rsi
    r11 = v6077;

    // 0x140ac296d: add r11, rax
    r11 = v6060;

    // 0x140ac2974: mov rcx, r8
    rcx = v6098;

    // 0x140ac297b: add rcx, r11
    rcx = v6090;

    // 0x140ac297e: mov rax, r11
    rax = v6090;

    // 0x140ac29be: mov r9, rcx
    r9 = v6111;

    // 0x140ac29cf: mov r12, rcx
    r12 = v6111;

    // 0x140ac2a11: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3558;

    // 0x140ac2a15: mov rax, rdx
    rax = v6353;

    // 0x140ac2a1f: mov rdi, r11
    rdi = v6141;

    // 0x140ac2a2e: mov r15, qword ptr [rbp - 0x30]
    r15 = v3119;

    // 0x140ac2a32: shr r15, 0x3e
    r15 = t116;

    // 0x140ac2a3c: mov rdx, qword ptr [rbp - 0x48]
    rdx = v6123;

    // 0x140ac2aac: mov r15, qword ptr [rbp - 0x30]
    r15 = v3119;

    // 0x140ac2ab0: mov rbx, r15
    rbx = v6623;

    // 0x140ac2ab3: and rbx, rax
    rbx = t117;

    // 0x140ac2ab6: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3558;

    // 0x140ac2aba: mov r12, rdi
    r12 = v6634;

    // 0x140ac2ac0: mov r14, rdi
    r14 = v6634;

    // 0x140ac2aca: mov r8, r15
    r8 = v6623;

    // 0x140ac2acd: shr r8, 0x15
    r8 = t118;

    // 0x140ac2ad1: and r8, rax
    r8 = t119;

    // 0x140ac2ad4: mov rax, rbx
    rax = v6627;

    // 0x140ac2adb: mov rdx, rax
    rdx = v6679;

    // 0x140ac2ae5: mov r13, rbx
    r13 = v6627;

    // 0x140ac2aec: mov rax, r13
    rax = v6698;

    // 0x140ac2af3: mov r11, r8
    r11 = v6670;

    // 0x140ac2afa: mov rcx, r11
    rcx = v6713;

    // 0x140ac2b01: add rcx, rdx
    rcx = v6683;

    // 0x140ac2b04: mov rdx, rcx
    rdx = v6726;

    // 0x140ac2b07: add rcx, rax
    rcx = v6704;

    // 0x140ac2b21: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2818;

    // 0x140ac2b25: mov eax, edx
    rax = t120;

    // 0x140ac2b29: add ecx, edx
    rcx = t121;

    // 0x140ac2b2d: mov esi, ecx
    rsi = t121;

    // 0x140ac2b2f: sub ecx, eax
    rcx = t121;

    // 0x140ac2b31: mov r10, qword ptr [rbp - 0x38]
    r10 = v4246;

    // 0x140ac2b35: or r10, qword ptr [rbp - 0x78]
    r10 = v4079;

    // 0x140ac2b39: mov rax, rdi
    rax = v6634;

    // 0x140ac2b52: mov eax, edx
    rax = t122;

    // 0x140ac2b54: and eax, r10d
    rax = t123;

    // 0x140ac2b57: and esi, r10d
    rsi = t124;

    // 0x140ac2b5a: and ecx, r10d
    rcx = t125;

    // 0x140ac2b69: mov r10, rdx
    r10 = v6771;

    // 0x140ac2b6c: shr r10, 0x18
    r10 = t126;

    // 0x140ac2b70: mov edx, r10d
    rdx = t127;

    // 0x140ac2b73: and edx, edi
    rdx = t128;

    // 0x140ac2b88: add r10d, eax
    r10 = t129;

    // 0x140ac2b98: mov rdx, r15
    rdx = v6623;

    // 0x140ac2b9b: shr rdx, 0x2a
    rdx = t130;

    // 0x140ac2ba4: mov ecx, edx
    rcx = t131;

    // 0x140ac2ba6: and ecx, esi
    rcx = t132;

    // 0x140ac2bac: mov ecx, edx
    rcx = t133;

    // 0x140ac2bae: shr ecx, 0x15
    rcx = t134;

    // 0x140ac2bb1: mov rax, qword ptr [rbp - 0x18]
    rax = v3558;

    // 0x140ac2bc1: mov edi, r8d
    rdi = t135;

    // 0x140ac2bd7: mov rsi, r9
    rsi = v6764;

    // 0x140ac2be8: mov r14, qword ptr [rbp - 0xd0]
    r14 = v6746;

    // 0x140ac2c2a: mov r12, qword ptr [rbp - 0x40]
    r12 = v2818;

    // 0x140ac2c2e: mov rcx, r12
    rcx = v7231;

    // 0x140ac2c31: shr rcx, 0x17
    rcx = t136;

    // 0x140ac2c42: mov ecx, r10d
    rcx = t129;

    // 0x140ac2c45: sub ecx, r9d
    rcx = t129;

    // 0x140ac2c48: add ecx, esi
    rcx = t129;

    // 0x140ac2c4a: mov edx, ecx
    rdx = t129;

    // 0x140ac2c4c: shl rcx, 0x18
    rcx = t137;

    // 0x140ac2c50: mov r15, qword ptr [rbp - 0xe0]
    r15 = v6877;

    // 0x140ac2c57: or r15, rcx
    r15 = t138;

    // 0x140ac2c5a: mov rcx, r12
    rcx = v7231;

    // 0x140ac2c5d: shr rcx, 0x2f
    rcx = t139;

    // 0x140ac2c6e: and edx, ecx
    rdx = t140;

    // 0x140ac2c70: add r10d, esi
    r10 = t129;

    // 0x140ac2c73: and r10d, ecx
    r10 = t141;

    // 0x140ac2c76: mov rcx, r12
    rcx = v7231;

    // 0x140ac2c79: shr rcx, 0x30
    rcx = t142;

    // 0x140ac2c95: mov rbx, qword ptr [rbp - 0x128]
    rbx = v3305;

    // 0x140ac2c9c: mov r14, qword ptr [rbp - 0x120]
    r14 = v3495;

    // 0x140ac2cc6: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v2673;

    // 0x140ac2ccd: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v5224;

    // 0x140ac2cd7: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v5560;

    // 0x140ac2ce2: mov rdi, qword ptr [rbp - 0x68]
    rdi = v5753;

    // 0x140ac2cea: mov rdi, qword ptr [rbp - 0x58]
    rdi = v5857;

    // 0x140ac2cf2: mov rdi, qword ptr [rbp - 0x50]
    rdi = v5987;

    // 0x140ac2d14: add r8d, ecx
    r8 = t143;

    // 0x140ac2d17: add r8d, ebx
    r8 = t143;

    // 0x140ac2d1a: sub r8d, edx
    r8 = t143;

    // 0x140ac2d27: and rsi, r15
    rsi = t144;

    // 0x140ac2d2a: shl r8, 0x30
    r8 = t145;

    // 0x140ac2d2e: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6603;

    // 0x140ac2d32: sub rsi, rdi
    rsi = t146;

    // 0x140ac2d35: add rsi, r8
    rsi = t147;

    // 0x140ac2d38: mov rdx, rsi
    rdx = v7609;

    // 0x140ac2d3b: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6840;

    // 0x140ac2d3f: sub rdx, rcx
    rdx = v7617;

    // 0x140ac2d42: mov rax, qword ptr [rbp - 8]
    rax = v6821;

    // 0x140ac2d46: sub rax, rcx
    rax = v7629;

    // 0x140ac2d49: add rcx, rdi
    rcx = v7599;

    // 0x140ac2d4c: mov r10, qword ptr [rbp - 0x90]
    r10 = v4613;

    // 0x140ac2d57: add rcx, rdx
    rcx = v7639;

    // 0x140ac2d5e: sub rax, rdx
    rax = v7631;

    // 0x140ac2d65: mov r8, qword ptr [rbp - 0x130]
    r8 = v3093;

    // 0x140ac2d70: mov rdx, rdi
    rdx = v7599;

    // 0x140ac2d73: sub r8, rdi
    r8 = t148;

    // 0x140ac2d76: mov rbx, qword ptr [rbp - 0x78]
    rbx = v4079;

    // 0x140ac2d7e: add rdx, r8
    rdx = v7704;

    // 0x140ac2d81: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3132;

    // 0x140ac2d85: sub rcx, rdx
    rcx = t149;

    // 0x140ac2d88: mov r13, rcx
    r13 = v7730;

    // 0x140ac2d8b: mov rax, qword ptr [rbp - 0x38]
    rax = v4246;

    // 0x140ac2d93: mov rdi, r8
    rdi = v7716;

    // 0x140ac2d96: add rdi, r13
    rdi = v7742;

    // 0x140ac2d99: sub rsi, rdi
    rsi = v7609;

    // 0x140ac2dbc: add rdi, r8
    rdi = v7774;

    // 0x140ac2dc3: sub r8, rdi
    r8 = v7770;

    // 0x140ac2dd0: add r9, r8
    r9 = v7796;

    // 0x140ac2dd7: sub r8, r9
    r8 = v7788;

    // 0x140ac2de4: add r11, r8
    r11 = v7818;

    // 0x140ac2deb: or r10, rbx
    r10 = v7714;

    // 0x140ac2dee: mov r14, qword ptr [rbp - 0x140]
    r14 = v2849;

    // 0x140ac2df5: or r14, qword ptr [rbp - 0x70]
    r14 = v7839;

    // 0x140ac2df9: sub rcx, r13
    rcx = v7730;

    // 0x140ac2dfc: sub rcx, rsi
    rcx = v7848;

    // 0x140ac2e10: mov r15, qword ptr [rbp - 0xc0]
    r15 = v3063;

    // 0x140ac2e17: mov rax, r12
    rax = v7231;

    // 0x140ac2e1a: sub rax, r15
    rax = t150;

    // 0x140ac2e1d: mov r12, qword ptr [rbp - 0x28]
    r12 = v5293;

    // 0x140ac2e21: sub rax, r12
    rax = t151;

    // 0x140ac2e35: mov r12, qword ptr [rbp - 0x98]
    r12 = v4641;

    // 0x140ac2e44: sub r15, r13
    r15 = v7933;

    // 0x140ac2e47: sub r15, rcx
    r15 = v7958;

    // 0x140ac2e4a: sub r15, rsi
    r15 = v7966;

    // 0x140ac2e5a: or r10, r12
    r10 = v7941;

    // 0x140ac2e5d: mov rax, qword ptr [rbp - 0xf0]
    rax = v5558;

    // 0x140ac2e64: or r10, rax
    r10 = v7999;

    // 0x140ac2e67: or r14, r12
    r14 = v7841;

    // 0x140ac2e6a: or r14, rax
    r14 = v8008;

    // 0x140ac2e6d: mov r15, r14
    r15 = v8015;

    // 0x140ac2e74: mov r14, rax
    r14 = v7999;

    // 0x140ac2e77: or r14, r12
    r14 = v7941;

    // 0x140ac2e7a: mov rax, qword ptr [rbp - 8]
    rax = v7672;

    // 0x140ac2e82: add rax, qword ptr [rbp - 0x30]
    rax = v7653;

    // 0x140ac2e86: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v2673;

    // 0x140ac2e94: mov rax, qword ptr [rbp - 0x18]
    rax = v7691;

    // 0x140ac2e98: sub rax, qword ptr [rbp - 0x100]
    rax = t152;

    // 0x140ac2ea9: add rax, r14
    rax = t153;

    // 0x140ac2eac: or r10, qword ptr [rbp - 0x38]
    r10 = v4246;

    // 0x140ac2eb4: add r10, qword ptr [rbp - 0x60]
    r10 = v5483;

    // 0x140ac2eb8: mov r14, rcx
    r14 = v8051;

    // 0x140ac2ecc: add rcx, qword ptr [rbp - 0x40]
    rcx = t154;

    // 0x140ac2ed0: imul r15, rcx
    r15 = v8118;

    // 0x140ac2ee2: add rcx, r15
    rcx = t155;

    // 0x140ac2eec: add rdx, r13
    rdx = v7720;

    // 0x140ac2eef: add rdx, rsi
    rdx = v8159;

    // 0x140ac2ef2: add rdx, qword ptr [rbp - 0x80]
    rdx = v8167;

    // 0x140ac2ef6: add rdx, rbx
    rdx = v8175;

    // 0x140ac2f00: mov rcx, qword ptr [rbp - 0x118]
    rcx = v4275;

    // 0x140ac2f07: mov rdx, qword ptr [rbp - 0x110]
    rdx = v5130;

    // 0x140ac2f0e: sub rdx, rcx
    rdx = t156;

    // 0x140ac2f1b: add rax, rdx
    rax = t157;

    // 0x140ac2f25: mov rdx, rcx
    rdx = v8224;

    // 0x140ac2f35: mov r10, qword ptr [rbp - 0xf8]
    r10 = v5222;

    // 0x140ac2f40: add rcx, rax
    rcx = v8236;

    // 0x140ac2f5c: sub r8, r11
    r8 = v7810;

    // 0x140ac2f69: add rcx, r8
    rcx = v8283;

    // 0x140ac2f70: sub r8, rcx
    r8 = v8275;

    // 0x140ac2f7d: add rdx, r8
    rdx = v8305;

    // 0x140ac2f88: sub r8, rdx
    r8 = v8297;

    // 0x140ac2f95: add rsi, r8
    rsi = v8327;

    // 0x140ac2f9c: add rax, qword ptr [rbp - 0x138]
    rax = v3076;

    // 0x140ac2fa3: add rax, rdi
    rax = v8341;

    // 0x140ac2fa6: add rax, r9
    rax = v8349;

    // 0x140ac2fa9: add rax, r11
    rax = v8357;

    // 0x140ac2fac: add rax, rcx
    rax = v8365;

    // 0x140ac2faf: add rax, rdx
    rax = v8373;

    // 0x140ac2fb2: add rax, rsi
    rax = v8381;

    // 0x140ac2fc9: mov r12, r14
    r12 = v8103;

    // 0x140ac2fd3: pop rbp
    rbp = v2057;

    // 0x14043844b: mov rsp, r12
    rsp = v8415;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7466;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7479;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7492;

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
    r9 = v7505;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8043;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8095;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8140;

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
    rdx = v8183;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14000fb85: mov rsi, rcx
    rsi = v8443;

    // 0x14000fb92: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x14000fb9c: mov r10, r8
    r10 = v8449;

    // 0x14000fb9f: imul r10, r9
    r10 = t158;

    // 0x14000fba3: mov rbx, r10
    rbx = v8585;

    // 0x14000fba6: shr rbx, 0x20
    rbx = t159;

    // 0x14000fbaa: mov rcx, r10
    rcx = v8585;

    // 0x14000fbad: shr rcx, 0x3c
    rcx = t160;

    // 0x14000fbb1: shr rbx, cl
    rbx = t161;

    // 0x14000fbb4: xor rbx, r10
    rbx = t162;

    // 0x14000fbb7: imul rbx, r9
    rbx = t163;

    // 0x14000fbbb: xor rbx, r8
    rbx = t164;

    // 0x14000fbc1: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x14000fbd4: imul rcx, rbx
    rcx = t165;

    // 0x14000fbe2: xor rdi, r8
    rdi = t166;

    // 0x14000fbe5: xor rdi, rcx
    rdi = t167;

    // 0x14000fbe8: imul rbx, rax
    rbx = t168;

    // 0x14000fbf3: sub rax, rbx
    rax = t169;

    // 0x14000fbf6: mov rcx, rdi
    rcx = v8660;

    // 0x14000fbf9: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t170;
    *(uint8_t*)0x7fff001fee4e = t171;
    *(uint8_t*)0x7fff001fee4d = t172;
    *(uint8_t*)0x7fff001fee4c = t173;
    *(uint8_t*)0x7fff001fee4b = t174;
    *(uint8_t*)0x7fff001fee4a = t175;
    *(uint8_t*)0x7fff001fee49 = t176;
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
    *(uint8_t*)0x7fff001fee77 = t177;
    *(uint8_t*)0x7fff001fee76 = t178;
    *(uint8_t*)0x7fff001fee75 = t179;
    *(uint8_t*)0x7fff001fee74 = t180;
    *(uint8_t*)0x7fff001fee73 = t181;
    *(uint8_t*)0x7fff001fee72 = t182;
    *(uint8_t*)0x7fff001fee71 = t183;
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
    *(uint8_t*)0x7fff001fee97 = t184;
    *(uint8_t*)0x7fff001fee96 = t185;
    *(uint8_t*)0x7fff001fee95 = t186;
    *(uint8_t*)0x7fff001fee94 = t187;
    *(uint8_t*)0x7fff001fee93 = t188;
    *(uint8_t*)0x7fff001fee92 = t189;
    *(uint8_t*)0x7fff001fee91 = t190;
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
    *(uint8_t*)0x7fff001feecf = t191;
    *(uint8_t*)0x7fff001feece = t192;
    *(uint8_t*)0x7fff001feecd = t193;
    *(uint8_t*)0x7fff001feecc = t194;
    *(uint8_t*)0x7fff001feecb = t195;
    *(uint8_t*)0x7fff001feeca = t196;
    *(uint8_t*)0x7fff001feec9 = t197;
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
    *(uint8_t*)0x7fff001fee27 = t198;
    *(uint8_t*)0x7fff001fee26 = t199;
    *(uint8_t*)0x7fff001fee25 = t200;
    *(uint8_t*)0x7fff001fee24 = t201;
    *(uint8_t*)0x7fff001fee23 = t202;
    *(uint8_t*)0x7fff001fee22 = t203;
    *(uint8_t*)0x7fff001fee21 = t204;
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
    *(uint8_t*)0x7fff001fef2f = t205;
    *(uint8_t*)0x7fff001fef2e = t206;
    *(uint8_t*)0x7fff001fef2d = t207;
    *(uint8_t*)0x7fff001fef2c = t208;
    *(uint8_t*)0x7fff001fef2b = t209;
    *(uint8_t*)0x7fff001fef2a = t210;
    *(uint8_t*)0x7fff001fef29 = t211;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t212;
    *(uint8_t*)0x7fff001fef3e = t213;
    *(uint8_t*)0x7fff001fef3d = t214;
    *(uint8_t*)0x7fff001fef3c = t215;
    *(uint8_t*)0x7fff001fef3b = t216;
    *(uint8_t*)0x7fff001fef3a = t217;
    *(uint8_t*)0x7fff001fef39 = t218;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t219;
    *(uint8_t*)0x7fff001fef46 = t220;
    *(uint8_t*)0x7fff001fef45 = t221;
    *(uint8_t*)0x7fff001fef44 = t222;
    *(uint8_t*)0x7fff001fef43 = t223;
    *(uint8_t*)0x7fff001fef42 = t224;
    *(uint8_t*)0x7fff001fef41 = t225;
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
    *(uint8_t*)0x7fff001fef67 = t226;
    *(uint8_t*)0x7fff001fef66 = t227;
    *(uint8_t*)0x7fff001fef65 = t228;
    *(uint8_t*)0x7fff001fef64 = t229;
    *(uint8_t*)0x7fff001fef63 = t230;
    *(uint8_t*)0x7fff001fef62 = t231;
    *(uint8_t*)0x7fff001fef61 = t232;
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
    *(uint8_t*)0x7fff001fef97 = t233;
    *(uint8_t*)0x7fff001fef96 = t234;
    *(uint8_t*)0x7fff001fef95 = t235;
    *(uint8_t*)0x7fff001fef94 = t236;
    *(uint8_t*)0x7fff001fef93 = t237;
    *(uint8_t*)0x7fff001fef92 = t238;
    *(uint8_t*)0x7fff001fef91 = t239;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t240;
    *(uint8_t*)0x7fff001fef9e = t241;
    *(uint8_t*)0x7fff001fef9d = t242;
    *(uint8_t*)0x7fff001fef9c = t243;
    *(uint8_t*)0x7fff001fef9b = t244;
    *(uint8_t*)0x7fff001fef9a = t245;
    *(uint8_t*)0x7fff001fef99 = t246;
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
    *(uint8_t*)0x7fff001fefb7 = t247;
    *(uint8_t*)0x7fff001fefb6 = t248;
    *(uint8_t*)0x7fff001fefb5 = t249;
    *(uint8_t*)0x7fff001fefb4 = t250;
    *(uint8_t*)0x7fff001fefb3 = t251;
    *(uint8_t*)0x7fff001fefb2 = t252;
    *(uint8_t*)0x7fff001fefb1 = t253;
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

    // 0x1403d7671: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140169a59: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140169a6a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140ac1eb2: push rbp
    *(uint8_t*)0x7fff001fee37 = t226;
    *(uint8_t*)0x7fff001fee36 = t227;
    *(uint8_t*)0x7fff001fee35 = t228;
    *(uint8_t*)0x7fff001fee34 = t229;
    *(uint8_t*)0x7fff001fee33 = t230;
    *(uint8_t*)0x7fff001fee32 = t231;
    *(uint8_t*)0x7fff001fee31 = t232;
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
    *(uint8_t*)0x7fff001fedd7 = t254;
    *(uint8_t*)0x7fff001fedd6 = t255;
    *(uint8_t*)0x7fff001fedd5 = t256;
    *(uint8_t*)0x7fff001fedd4 = t257;
    *(uint8_t*)0x7fff001fedd3 = t258;
    *(uint8_t*)0x7fff001fedd2 = t259;
    *(uint8_t*)0x7fff001fedd1 = t260;
    *(uint64_t*)0x7fff001fedd0 = v2805;

    // 0x140ac1ef7: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x9c84bcc8029de1a5;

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
    *(bytes<0>*)<sym> = 0x9c84bcc8029de1a6;

    // 0x140ac1f28: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xc6f2f584c4b4baf8;

    // 0x140ac1f3b: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xc6f2f584c4b4baf7;

    // 0x140ac1f42: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2919;

    // 0x140ac1f5c: cmp r14, rax
    *(bytes<0>*)<sym> = 0x79cc617296a9b8c5;

    // 0x140ac1f63: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v2962;

    // 0x140ac1f74: cmp r14, rax
    *(bytes<0>*)<sym> = 0x79cc617296a9b8c6;

    // 0x140ac1f83: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t261;
    *(uint8_t*)0x7fff001fedf6 = t262;
    *(uint8_t*)0x7fff001fedf5 = t263;
    *(uint8_t*)0x7fff001fedf4 = t264;
    *(uint8_t*)0x7fff001fedf3 = t265;
    *(uint8_t*)0x7fff001fedf2 = t266;
    *(uint8_t*)0x7fff001fedf1 = t267;
    *(uint64_t*)0x7fff001fedf0 = v2818;

    // 0x140ac1f99: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t268;
    *(uint8_t*)0x7fff001fedce = t269;
    *(uint8_t*)0x7fff001fedcd = t270;
    *(uint8_t*)0x7fff001fedcc = t271;
    *(uint8_t*)0x7fff001fedcb = t272;
    *(uint8_t*)0x7fff001fedca = t273;
    *(uint8_t*)0x7fff001fedc9 = t274;
    *(uint64_t*)0x7fff001fedc8 = v3035;

    // 0x140ac1fa2: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t275;
    *(uint8_t*)0x7fff001fedc6 = t276;
    *(uint8_t*)0x7fff001fedc5 = t277;
    *(uint8_t*)0x7fff001fedc4 = t278;
    *(uint8_t*)0x7fff001fedc3 = t279;
    *(uint8_t*)0x7fff001fedc2 = t280;
    *(uint8_t*)0x7fff001fedc1 = t281;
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
    *(uint8_t*)0x7fff001fee27 = t282;
    *(uint8_t*)0x7fff001fee26 = t283;
    *(uint8_t*)0x7fff001fee25 = t284;
    *(uint8_t*)0x7fff001fee24 = t285;
    *(uint8_t*)0x7fff001fee23 = t286;
    *(uint8_t*)0x7fff001fee22 = t287;
    *(uint8_t*)0x7fff001fee21 = t288;
    *(uint64_t*)0x7fff001fee20 = v3078;

    // 0x140ac1fe1: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = t289;
    *(uint8_t*)0x7fff001fed06 = t290;
    *(uint8_t*)0x7fff001fed05 = t291;
    *(uint8_t*)0x7fff001fed04 = t292;
    *(uint8_t*)0x7fff001fed03 = t293;
    *(uint8_t*)0x7fff001fed02 = t294;
    *(uint8_t*)0x7fff001fed01 = t295;
    *(uint64_t*)0x7fff001fed00 = v3093;

    // 0x140ac1ff0: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t296;
    *(uint8_t*)0x7fff001fedde = t297;
    *(uint8_t*)0x7fff001feddd = t298;
    *(uint8_t*)0x7fff001feddc = t299;
    *(uint8_t*)0x7fff001feddb = t300;
    *(uint8_t*)0x7fff001fedda = t301;
    *(uint8_t*)0x7fff001fedd9 = t302;
    *(uint64_t*)0x7fff001fedd8 = v3106;

    // 0x140ac1ffc: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t303;
    *(uint8_t*)0x7fff001fee06 = t304;
    *(uint8_t*)0x7fff001fee05 = t305;
    *(uint8_t*)0x7fff001fee04 = t306;
    *(uint8_t*)0x7fff001fee03 = t307;
    *(uint8_t*)0x7fff001fee02 = t308;
    *(uint8_t*)0x7fff001fee01 = t309;
    *(uint64_t*)0x7fff001fee00 = v3119;

    // 0x140ac2008: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t310;
    *(uint8_t*)0x7fff001fedb6 = t311;
    *(uint8_t*)0x7fff001fedb5 = t312;
    *(uint8_t*)0x7fff001fedb4 = t313;
    *(uint8_t*)0x7fff001fedb3 = t314;
    *(uint8_t*)0x7fff001fedb2 = t315;
    *(uint8_t*)0x7fff001fedb1 = t316;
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
    *(uint8_t*)0x7fff001fed97 = 0x65;
    *(uint8_t*)0x7fff001fed96 = 0x8e;
    *(uint8_t*)0x7fff001fed95 = 0x64;
    *(uint8_t*)0x7fff001fed94 = 0x3a;
    *(uint8_t*)0x7fff001fed93 = 0xb2;
    *(uint8_t*)0x7fff001fed92 = 0x12;
    *(uint8_t*)0x7fff001fed91 = 0xca;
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
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x40;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0xfb;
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

    // 0x140ac24f7: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4641;

    // 0x140ac264b: mov qword ptr [rbp - 0x108], r13
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5039;

    // 0x140ac268b: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = t317;
    *(uint8_t*)0x7fff001fed26 = t318;
    *(uint8_t*)0x7fff001fed25 = t319;
    *(uint8_t*)0x7fff001fed24 = t320;
    *(uint8_t*)0x7fff001fed23 = t321;
    *(uint8_t*)0x7fff001fed22 = t322;
    *(uint8_t*)0x7fff001fed21 = t323;
    *(uint64_t*)0x7fff001fed20 = v5130;

    // 0x140ac26cf: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x95;
    *(uint8_t*)0x7fff001fed8e = 0x14;
    *(uint8_t*)0x7fff001fed8d = 0xdc;
    *(uint8_t*)0x7fff001fed8c = 0xa7;
    *(uint8_t*)0x7fff001fed8b = 0x12;
    *(uint8_t*)0x7fff001fed8a = 0xaf;
    *(uint8_t*)0x7fff001fed89 = 0xc9;
    *(uint64_t*)0x7fff001fed88 = v5224;

    // 0x140ac2723: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v5293;

    // 0x140ac2737: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0xf1;
    *(uint8_t*)0x7fff001fed36 = 0xf9;
    *(uint8_t*)0x7fff001fed35 = 0x76;
    *(uint8_t*)0x7fff001fed34 = 0x94;
    *(uint8_t*)0x7fff001fed33 = 0xed;
    *(uint8_t*)0x7fff001fed32 = 0xd6;
    *(uint8_t*)0x7fff001fed31 = 0xa;
    *(uint64_t*)0x7fff001fed30 = v5265;

    // 0x140ac27bb: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xf0;
    *(uint64_t*)0x7fff001fedd0 = v5483;

    // 0x140ac27ce: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5222;

    // 0x140ac27e2: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xf0;
    *(uint64_t*)0x7fff001fed48 = v5560;

    // 0x140ac2863: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5558;

    // 0x140ac2871: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t324;
    *(uint8_t*)0x7fff001fedce = t325;
    *(uint8_t*)0x7fff001fedcd = t326;
    *(uint8_t*)0x7fff001fedcc = t327;
    *(uint8_t*)0x7fff001fedcb = t328;
    *(uint8_t*)0x7fff001fedca = t329;
    *(uint8_t*)0x7fff001fedc9 = t330;
    *(uint64_t*)0x7fff001fedc8 = v5753;

    // 0x140ac28ab: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5807;

    // 0x140ac28c6: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t331;
    *(uint8_t*)0x7fff001fedde = t332;
    *(uint8_t*)0x7fff001feddd = t333;
    *(uint8_t*)0x7fff001feddc = t334;
    *(uint8_t*)0x7fff001feddb = t335;
    *(uint8_t*)0x7fff001fedda = t336;
    *(uint8_t*)0x7fff001fedd9 = t337;
    *(uint64_t*)0x7fff001fedd8 = v5857;

    // 0x140ac2929: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t338;
    *(uint8_t*)0x7fff001fede6 = t339;
    *(uint8_t*)0x7fff001fede5 = t340;
    *(uint8_t*)0x7fff001fede4 = t341;
    *(uint8_t*)0x7fff001fede3 = t342;
    *(uint8_t*)0x7fff001fede2 = t343;
    *(uint8_t*)0x7fff001fede1 = t344;
    *(uint64_t*)0x7fff001fede0 = v5987;

    // 0x140ac295b: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v6060;

    // 0x140ac298e: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6123;

    // 0x140ac29cb: mov dword ptr [rbp - 8], r12d
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x140ac29e0: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ac29e6: cmp eax, r10d
    *(bytes<0>*)<sym> = 0x3725e9;

    // 0x140ac2a03: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v6317;

    // 0x140ac2a40: cmp qword ptr [rbp - 0x10], rdx
    *(bytes<0>*)<sym> = v6060;

    // 0x140ac2a53: cmp r11, rdx
    *(bytes<0>*)<sym> = v6141;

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
    *(uint64_t*)0x7fff001fee20 = v6603;

    // 0x140ac2ade: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v6679;

    // 0x140ac2b17: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v6746;

    // 0x140ac2b25: mov eax, edx
    *(bytes<0>*)<sym> = t345;

    // 0x140ac2b29: add ecx, edx
    *(bytes<0>*)<sym> = t345;

    // 0x140ac2b40: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v6821;

    // 0x140ac2b48: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6840;

    // 0x140ac2b52: mov eax, edx
    *(bytes<0>*)<sym> = t345;

    // 0x140ac2b54: and eax, r10d
    *(bytes<0>*)<sym> = t346;

    // 0x140ac2b57: and esi, r10d
    *(bytes<0>*)<sym> = t347;

    // 0x140ac2b5a: and ecx, r10d
    *(bytes<0>*)<sym> = t347;

    // 0x140ac2b62: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t348;
    *(uint8_t*)0x7fff001fed56 = t349;
    *(uint8_t*)0x7fff001fed55 = t350;
    *(uint8_t*)0x7fff001fed54 = t351;
    *(uint8_t*)0x7fff001fed53 = t352;
    *(uint8_t*)0x7fff001fed52 = t353;
    *(uint8_t*)0x7fff001fed51 = t354;
    *(uint64_t*)0x7fff001fed50 = v6877;

    // 0x140ac2b70: mov edx, r10d
    *(bytes<0>*)<sym> = t355;

    // 0x140ac2b73: and edx, edi
    *(bytes<0>*)<sym> = t356;

    // 0x140ac2b75: mov dword ptr [rbp - 0x48], edx
    *(uint8_t*)0x7fff001fedeb = t357;
    *(uint8_t*)0x7fff001fedea = t358;
    *(uint8_t*)0x7fff001fede9 = t359;
    *(uint32_t*)0x7fff001fede8 = v6909;

    // 0x140ac2b78: cmp eax, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ac2b82: mov dword ptr [rbp - 0x88], eax
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint8_t*)0x7fff001feda8 = 0x0;
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x140ac2b88: add r10d, eax
    *(bytes<0>*)<sym> = t355;

    // 0x140ac2b8d: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ac2b92: mov dword ptr [rbp - 0x84], eax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint32_t*)0x7fff001fedac = 0x0;

    // 0x140ac2ba4: mov ecx, edx
    *(bytes<0>*)<sym> = t360;

    // 0x140ac2ba6: and ecx, esi
    *(bytes<0>*)<sym> = t361;

    // 0x140ac2bac: mov ecx, edx
    *(bytes<0>*)<sym> = t360;

    // 0x140ac2bae: shr ecx, 0x15
    *(bytes<0>*)<sym> = t362;

    // 0x140ac2bc1: mov edi, r8d
    *(bytes<0>*)<sym> = t363;

    // 0x140ac2bef: cmp qword ptr [rbp - 0xd8], r14
    *(bytes<0>*)<sym> = v6679;

    // 0x140ac2c0f: cmp r9, r14
    *(bytes<0>*)<sym> = v6764;

    // 0x140ac2c6e: and edx, ecx
    *(bytes<0>*)<sym> = t364;

    // 0x140ac2c73: and r10d, ecx
    *(bytes<0>*)<sym> = t364;

    // 0x140ac2c83: cmp dword ptr [rbp - 0x48], r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ac2ca3: mov qword ptr [r11 + rbx], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0xfb;
    *(uint64_t*)0x7fff001ff008 = v7383;

    // 0x140ac2cb3: test esi, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ac2cc3: cmp edx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ac2cd4: mov qword ptr [rdx], rdi
    *(uint8_t*)0x7fff001fee47 = 0x95;
    *(uint8_t*)0x7fff001fee46 = 0x14;
    *(uint8_t*)0x7fff001fee45 = 0xdc;
    *(uint8_t*)0x7fff001fee44 = 0xa7;
    *(uint8_t*)0x7fff001fee43 = 0x12;
    *(uint8_t*)0x7fff001fee42 = 0xaf;
    *(uint8_t*)0x7fff001fee41 = 0xc9;
    *(uint64_t*)0x7fff001fee40 = v7453;

    // 0x140ac2cde: mov qword ptr [rdx + 8], rdi
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x7f;
    *(uint8_t*)0x7fff001fee4c = 0xff;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x1f;
    *(uint8_t*)0x7fff001fee49 = 0xf0;
    *(uint64_t*)0x7fff001fee48 = v7466;

    // 0x140ac2ce6: mov qword ptr [rdx + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t365;
    *(uint8_t*)0x7fff001fee76 = t366;
    *(uint8_t*)0x7fff001fee75 = t367;
    *(uint8_t*)0x7fff001fee74 = t368;
    *(uint8_t*)0x7fff001fee73 = t369;
    *(uint8_t*)0x7fff001fee72 = t370;
    *(uint8_t*)0x7fff001fee71 = t371;
    *(uint64_t*)0x7fff001fee70 = v7479;

    // 0x140ac2cee: mov qword ptr [rdx + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = t372;
    *(uint8_t*)0x7fff001fee96 = t373;
    *(uint8_t*)0x7fff001fee95 = t374;
    *(uint8_t*)0x7fff001fee94 = t375;
    *(uint8_t*)0x7fff001fee93 = t376;
    *(uint8_t*)0x7fff001fee92 = t377;
    *(uint8_t*)0x7fff001fee91 = t378;
    *(uint64_t*)0x7fff001fee90 = v7492;

    // 0x140ac2cf6: mov qword ptr [rdx + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t379;
    *(uint8_t*)0x7fff001fef2e = t380;
    *(uint8_t*)0x7fff001fef2d = t381;
    *(uint8_t*)0x7fff001fef2c = t382;
    *(uint8_t*)0x7fff001fef2b = t383;
    *(uint8_t*)0x7fff001fef2a = t384;
    *(uint8_t*)0x7fff001fef29 = t385;
    *(uint64_t*)0x7fff001fef28 = v7505;

    // 0x140ac2d03: test r9d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ac2d14: add r8d, ecx
    *(bytes<0>*)<sym> = t386;

    // 0x140ac2d5a: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x99;
    *(uint8_t*)0x7fff001fee06 = 0x5e;
    *(uint8_t*)0x7fff001fee05 = 0xc9;
    *(uint8_t*)0x7fff001fee04 = 0x3b;
    *(uint8_t*)0x7fff001fee03 = 0xe2;
    *(uint8_t*)0x7fff001fee02 = 0xf7;
    *(uint8_t*)0x7fff001fee01 = 0x25;
    *(uint64_t*)0x7fff001fee00 = v7653;

    // 0x140ac2d61: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x66;
    *(uint8_t*)0x7fff001fee2e = 0xa1;
    *(uint8_t*)0x7fff001fee2d = 0x36;
    *(uint8_t*)0x7fff001fee2c = 0xc4;
    *(uint8_t*)0x7fff001fee2b = 0x1d;
    *(uint8_t*)0x7fff001fee2a = 0x8;
    *(uint8_t*)0x7fff001fee29 = 0xda;
    *(uint64_t*)0x7fff001fee28 = v7672;

    // 0x140ac2d6c: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t387;
    *(uint8_t*)0x7fff001fee1e = t388;
    *(uint8_t*)0x7fff001fee1d = t389;
    *(uint8_t*)0x7fff001fee1c = t390;
    *(uint8_t*)0x7fff001fee1b = t391;
    *(uint8_t*)0x7fff001fee1a = t392;
    *(uint8_t*)0x7fff001fee19 = t393;
    *(uint64_t*)0x7fff001fee18 = v7691;

    // 0x140ac2e24: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t394;
    *(uint8_t*)0x7fff001fedf6 = t395;
    *(uint8_t*)0x7fff001fedf5 = t396;
    *(uint8_t*)0x7fff001fedf4 = t397;
    *(uint8_t*)0x7fff001fedf3 = t398;
    *(uint8_t*)0x7fff001fedf2 = t399;
    *(uint8_t*)0x7fff001fedf1 = t400;
    *(uint64_t*)0x7fff001fedf0 = v7887;

    // 0x140ac2e2b: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = 0xe;
    *(uint8_t*)0x7fff001fee0e = 0xf;
    *(uint8_t*)0x7fff001fee0d = 0x56;
    *(uint8_t*)0x7fff001fee0c = 0x78;
    *(uint8_t*)0x7fff001fee0b = 0x62;
    *(uint8_t*)0x7fff001fee0a = 0x17;
    *(uint8_t*)0x7fff001fee09 = 0x81;
    *(uint64_t*)0x7fff001fee08 = v7906;

    // 0x140ac2e40: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7943;

    // 0x140ac2e8d: mov qword ptr [rcx + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x99;
    *(uint8_t*)0x7fff001fef36 = 0x5e;
    *(uint8_t*)0x7fff001fef35 = 0xc9;
    *(uint8_t*)0x7fff001fef34 = 0x3b;
    *(uint8_t*)0x7fff001fef33 = 0xe2;
    *(uint8_t*)0x7fff001fef32 = 0xf7;
    *(uint8_t*)0x7fff001fef31 = 0x25;
    *(uint64_t*)0x7fff001fef30 = v8043;

    // 0x140ac2ebb: mov qword ptr [rcx + 0xf8], r10
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x7f;
    *(uint8_t*)0x7fff001fef3c = 0xff;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x1f;
    *(uint8_t*)0x7fff001fef39 = 0xf0;
    *(uint64_t*)0x7fff001fef38 = v8095;

    // 0x140ac2ee5: mov qword ptr [r14 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t401;
    *(uint8_t*)0x7fff001fef66 = t402;
    *(uint8_t*)0x7fff001fef65 = t403;
    *(uint8_t*)0x7fff001fef64 = t404;
    *(uint8_t*)0x7fff001fef63 = t405;
    *(uint8_t*)0x7fff001fef62 = t406;
    *(uint8_t*)0x7fff001fef61 = t407;
    *(uint64_t*)0x7fff001fef60 = v8140;

    // 0x140ac2ef9: mov qword ptr [r14 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x99;
    *(uint8_t*)0x7fff001fefb6 = 0x5e;
    *(uint8_t*)0x7fff001fefb5 = 0xc9;
    *(uint8_t*)0x7fff001fefb4 = 0x3b;
    *(uint8_t*)0x7fff001fefb3 = 0xe2;
    *(uint8_t*)0x7fff001fefb2 = 0xf7;
    *(uint8_t*)0x7fff001fefb1 = 0x25;
    *(uint64_t*)0x7fff001fefb0 = v8183;

    // 0x140ac2f43: mov qword ptr [r14 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v8250;

    // 0x14043844e: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0x84;
    *(uint64_t*)0x7fff001fee38 = 0x140438453;

    // 0x14043845b: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0x84;
    *(uint64_t*)0x7fff001feff8 = 0x14043845f;

    // 0x14000fb7c: push r14
    *(uint8_t*)0x7fff001feff7 = t408;
    *(uint8_t*)0x7fff001feff6 = t409;
    *(uint8_t*)0x7fff001feff5 = t410;
    *(uint8_t*)0x7fff001feff4 = t411;
    *(uint8_t*)0x7fff001feff3 = t412;
    *(uint8_t*)0x7fff001feff2 = t413;
    *(uint8_t*)0x7fff001feff1 = t414;
    *(uint64_t*)0x7fff001feff0 = v8455;

    // 0x14000fb7e: push rsi
    *(uint8_t*)0x7fff001fefef = t415;
    *(uint8_t*)0x7fff001fefee = t416;
    *(uint8_t*)0x7fff001fefed = t417;
    *(uint8_t*)0x7fff001fefec = t418;
    *(uint8_t*)0x7fff001fefeb = t419;
    *(uint8_t*)0x7fff001fefea = t420;
    *(uint8_t*)0x7fff001fefe9 = t421;
    *(uint64_t*)0x7fff001fefe8 = v8463;

    // 0x14000fb7f: push rdi
    *(uint8_t*)0x7fff001fefe7 = t422;
    *(uint8_t*)0x7fff001fefe6 = t423;
    *(uint8_t*)0x7fff001fefe5 = t424;
    *(uint8_t*)0x7fff001fefe4 = t425;
    *(uint8_t*)0x7fff001fefe3 = t426;
    *(uint8_t*)0x7fff001fefe2 = t427;
    *(uint8_t*)0x7fff001fefe1 = t428;
    *(uint64_t*)0x7fff001fefe0 = v8495;

    // 0x14000fb80: push rbx
    *(uint8_t*)0x7fff001fefdf = t429;
    *(uint8_t*)0x7fff001fefde = t430;
    *(uint8_t*)0x7fff001fefdd = t431;
    *(uint8_t*)0x7fff001fefdc = t432;
    *(uint8_t*)0x7fff001fefdb = t433;
    *(uint8_t*)0x7fff001fefda = t434;
    *(uint8_t*)0x7fff001fefd9 = t435;
    *(uint64_t*)0x7fff001fefd8 = v8493;

    // 0x14000fbbe: mov qword ptr [rsi], rdx
    *(uint8_t*)0x7fff001ff0b7 = 0x99;
    *(uint8_t*)0x7fff001ff0b6 = 0x5e;
    *(uint8_t*)0x7fff001ff0b5 = 0xc9;
    *(uint8_t*)0x7fff001ff0b4 = 0x3b;
    *(uint8_t*)0x7fff001ff0b3 = 0xe2;
    *(uint8_t*)0x7fff001ff0b2 = 0xf7;
    *(uint8_t*)0x7fff001ff0b1 = 0x25;
    *(uint64_t*)0x7fff001ff0b0 = v8499;

    // 0x14000fbf9: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0xfb;
    *(uint64_t*)0x7fff001fefa8 = 0x14000fbfb;

    // 0x82d64af29ae07098: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t436;
    *(uint8_t*)0x82d64af29ae07098 = t436;

    // 0x82d64af29ae0709a: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t437;
    *(uint8_t*)0x82d64af29ae07098 = t437;

    // 0x82d64af29ae0709c: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t438;
    *(uint8_t*)0x82d64af29ae07098 = t438;

    // 0x82d64af29ae0709e: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t439;
    *(uint8_t*)0x82d64af29ae07098 = t439;

    // 0x82d64af29ae070a0: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t440;
    *(uint8_t*)0x82d64af29ae07098 = t440;

    // 0x82d64af29ae070a2: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t441;
    *(uint8_t*)0x82d64af29ae07098 = t441;

    // 0x82d64af29ae070a4: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t442;
    *(uint8_t*)0x82d64af29ae07098 = t442;

    // 0x82d64af29ae070a6: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t443;
    *(uint8_t*)0x82d64af29ae07098 = t443;

    // 0x82d64af29ae070a8: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t444;
    *(uint8_t*)0x82d64af29ae07098 = t444;

    // 0x82d64af29ae070aa: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t445;
    *(uint8_t*)0x82d64af29ae07098 = t445;

    // 0x82d64af29ae070ac: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t446;
    *(uint8_t*)0x82d64af29ae07098 = t446;

    // 0x82d64af29ae070ae: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t447;
    *(uint8_t*)0x82d64af29ae07098 = t447;

    // 0x82d64af29ae070b0: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t448;
    *(uint8_t*)0x82d64af29ae07098 = t448;

    // 0x82d64af29ae070b2: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t449;
    *(uint8_t*)0x82d64af29ae07098 = t449;

    // 0x82d64af29ae070b4: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t450;
    *(uint8_t*)0x82d64af29ae07098 = t450;

    // 0x82d64af29ae070b6: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t451;
    *(uint8_t*)0x82d64af29ae07098 = t451;

    // 0x82d64af29ae070b8: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t452;
    *(uint8_t*)0x82d64af29ae07098 = t452;

    // 0x82d64af29ae070ba: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t453;
    *(uint8_t*)0x82d64af29ae07098 = t453;

    // 0x82d64af29ae070bc: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t454;
    *(uint8_t*)0x82d64af29ae07098 = t454;

    // 0x82d64af29ae070be: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t455;
    *(uint8_t*)0x82d64af29ae07098 = t455;

    // 0x82d64af29ae070c0: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t456;
    *(uint8_t*)0x82d64af29ae07098 = t456;

    // 0x82d64af29ae070c2: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t457;
    *(uint8_t*)0x82d64af29ae07098 = t457;

    // 0x82d64af29ae070c4: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t458;
    *(uint8_t*)0x82d64af29ae07098 = t458;

    // 0x82d64af29ae070c6: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t459;
    *(uint8_t*)0x82d64af29ae07098 = t459;

    // 0x82d64af29ae070c8: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t460;
    *(uint8_t*)0x82d64af29ae07098 = t460;

    // 0x82d64af29ae070ca: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t461;
    *(uint8_t*)0x82d64af29ae07098 = t461;

    // 0x82d64af29ae070cc: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t462;
    *(uint8_t*)0x82d64af29ae07098 = t462;

    // 0x82d64af29ae070ce: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t463;
    *(uint8_t*)0x82d64af29ae07098 = t463;

    // 0x82d64af29ae070d0: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t464;
    *(uint8_t*)0x82d64af29ae07098 = t464;

    // 0x82d64af29ae070d2: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t465;
    *(uint8_t*)0x82d64af29ae07098 = t465;

    // 0x82d64af29ae070d4: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t466;
    *(uint8_t*)0x82d64af29ae07098 = t466;

    // 0x82d64af29ae070d6: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t467;
    *(uint8_t*)0x82d64af29ae07098 = t467;

    // 0x82d64af29ae070d8: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t468;
    *(uint8_t*)0x82d64af29ae07098 = t468;

    // 0x82d64af29ae070da: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t469;
    *(uint8_t*)0x82d64af29ae07098 = t469;

    // 0x82d64af29ae070dc: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t470;
    *(uint8_t*)0x82d64af29ae07098 = t470;

    // 0x82d64af29ae070de: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t471;
    *(uint8_t*)0x82d64af29ae07098 = t471;

    // 0x82d64af29ae070e0: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t472;
    *(uint8_t*)0x82d64af29ae07098 = t472;

    // 0x82d64af29ae070e2: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t473;
    *(uint8_t*)0x82d64af29ae07098 = t473;

    // 0x82d64af29ae070e4: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t474;
    *(uint8_t*)0x82d64af29ae07098 = t474;

    // 0x82d64af29ae070e6: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t475;
    *(uint8_t*)0x82d64af29ae07098 = t475;

    // 0x82d64af29ae070e8: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t476;
    *(uint8_t*)0x82d64af29ae07098 = t476;

    // 0x82d64af29ae070ea: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t477;
    *(uint8_t*)0x82d64af29ae07098 = t477;

    // 0x82d64af29ae070ec: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t478;
    *(uint8_t*)0x82d64af29ae07098 = t478;
```
